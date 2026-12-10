#!/usr/bin/env python3
"""Regenerate the open source section of index.html from GitHub data.

Finds the pull requests the user opened in other people's repositories
(merged and still open) with the GitHub search API, then rewrites the block
between <!-- oss:start --> and <!-- oss:end --> in index.html.

Hand-written text (the featured repo's intro and highlights, and short notes
per repo or PR) lives in scripts/oss.config.json. Everything else (counts,
repos, recent PRs, "in review") comes from GitHub.

Uses only the standard library. Set GITHUB_TOKEN for a higher rate limit.
Exits 0 whether or not the file changed; prints what it did.
"""
from __future__ import annotations

import html
import json
import os
import re
import sys
import time
import urllib.parse
import urllib.request
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / "index.html"
CONFIG = Path(__file__).resolve().parent / "oss.config.json"
START, END = "<!-- oss:start -->", "<!-- oss:end -->"
API = "https://api.github.com/search/issues"


def search(query: str) -> list[dict]:
    """Return every item for a search query, following pagination."""
    items: list[dict] = []
    page = 1
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "homepage-oss-updater",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    while True:
        url = f"{API}?{urllib.parse.urlencode({'q': query, 'per_page': 100, 'page': page, 'sort': 'created', 'order': 'desc'})}"
        req = urllib.request.Request(url, headers=headers)
        for attempt in range(3):
            try:
                with urllib.request.urlopen(req, timeout=30) as resp:
                    data = json.load(resp)
                break
            except urllib.error.HTTPError as err:
                if err.code in (403, 429) and attempt < 2:
                    time.sleep(30)
                    continue
                raise
        if data.get("incomplete_results"):
            raise SystemExit(f"GitHub returned incomplete results for {query!r}; not updating.")
        items.extend(data["items"])
        if len(items) >= data["total_count"] or not data["items"]:
            return items
        page += 1


def repo_of(item: dict) -> str:
    # repository_url looks like https://api.github.com/repos/<owner>/<name>
    return "/".join(item["repository_url"].rsplit("/", 2)[-2:])


def clean_title(title: str) -> str:
    # Drop leading emoji or symbol runs some repos' PR templates add.
    return re.sub(r"^[^\w(\[]+", "", title).strip()


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def pr_search_url(repo: str, user: str, state: str = "is%3Amerged") -> str:
    return f"https://github.com/{repo}/pulls?q=is%3Apr+{state}+author%3A{user}"


def join_and(parts: list[str]) -> str:
    if len(parts) <= 1:
        return "".join(parts)
    return ", ".join(parts[:-1]) + " and " + parts[-1]


def render(cfg: dict, merged: list[dict], open_prs: list[dict]) -> str:
    user = cfg["user"]
    feat = cfg["featured"]
    notes = cfg.get("notes", {})

    by_repo: dict[str, list[dict]] = defaultdict(list)
    for pr in merged:
        by_repo[repo_of(pr)].append(pr)
    for prs in by_repo.values():
        prs.sort(key=lambda p: p["pull_request"].get("merged_at") or p["closed_at"], reverse=True)

    featured = by_repo.pop(feat["repo"], [])
    count = len(featured)
    i = "    "  # base indent inside <section>
    out: list[str] = []

    if featured:
        out += [
            f'{i}<div class="card feature">',
            f'{i}  <p class="stat">{count}<small>merged PR{"s" if count != 1 else ""}</small></p>',
            f"{i}  <div>",
            f'{i}    <h3>to <a href="https://github.com/{feat["repo"]}">{esc(feat["repo"])}</a></h3>',
            f'{i}    <p>{feat["intro"]}</p>',
            f'{i}    <ul class="plain contrib">',
            *[f"{i}      <li>{h}</li>" for h in feat.get("highlights", [])],
            f"{i}    </ul>",
        ]
        recent = featured[: feat.get("recent", 5)]
        if recent:
            out.append(f'{i}    <p class="recent-k">Latest merged</p>')
            out.append(f'{i}    <ol class="recent">')
            for pr in recent:
                when = (pr["pull_request"].get("merged_at") or pr["closed_at"])[:10]
                out.append(
                    f'{i}      <li><time datetime="{when}">{when}</time> '
                    f'<a href="{pr["html_url"]}">{esc(clean_title(pr["title"]))}</a></li>'
                )
            out.append(f"{i}    </ol>")
        out += [
            f'{i}    <p class="more"><a href="{pr_search_url(feat["repo"], user)}">See all {count} pull requests →</a></p>',
            f"{i}  </div>",
            f"{i}</div>",
        ]

    # Other merged repos: most PRs first, then most recent.
    others = sorted(
        by_repo.items(),
        key=lambda kv: (-len(kv[1]), kv[1][0]["closed_at"]),
    )
    parts = []
    for repo, prs in others:
        if len(prs) == 1:
            link = prs[0]["html_url"]
            note = notes.get(f"{repo}#{prs[0]['number']}") or notes.get(repo) or esc(clean_title(prs[0]["title"]))
            parts.append(f'<a href="{link}">{esc(repo)}</a> ({note})')
        else:
            note = notes.get(repo)
            label = f"{len(prs)} PRs" + (f": {note}" if note else "")
            parts.append(f'<a href="{pr_search_url(repo, user)}">{esc(repo)}</a> ({label})')
    if parts:
        out.append(f'{i}<p class="also">Also merged: {join_and(parts)}.</p>')

    review = []
    for pr in sorted(open_prs, key=lambda p: p["created_at"], reverse=True):
        repo = repo_of(pr)
        note = notes.get(f"{repo}#{pr['number']}") or esc(clean_title(pr["title"]))
        review.append(f'<a href="{pr["html_url"]}">{esc(repo)}</a> ({note})')
    if review:
        out.append(f'{i}<p class="also">In review: {join_and(review)}.</p>')

    stamp = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    out.append(f'{i}<p class="synced">Updated from GitHub on <time datetime="{stamp}">{stamp}</time>.</p>')
    return "\n".join(out)


def main() -> int:
    cfg = json.loads(CONFIG.read_text())
    user = cfg["user"]
    excluded = set(cfg.get("exclude_repos", []))
    base = f"type:pr author:{user} -user:{user}"

    merged = [p for p in search(f"{base} is:merged") if repo_of(p) not in excluded]
    open_prs = [
        p for p in search(f"{base} is:open")
        if repo_of(p) not in excluded and not p.get("draft")
    ]

    page = INDEX.read_text()
    if START not in page or END not in page:
        print(f"Markers {START} / {END} not found in {INDEX}", file=sys.stderr)
        return 1

    block = render(cfg, merged, open_prs)
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    new_page = pattern.sub(lambda _: f"{START}\n{block}\n    {END}", page, count=1)

    def strip_stamp(s: str) -> str:
        return re.sub(r'<p class="synced">.*?</p>', "", s)

    if strip_stamp(new_page) == strip_stamp(page):
        print(f"No change: {len(merged)} merged, {len(open_prs)} open.")
        return 0
    INDEX.write_text(new_page)
    print(f"Updated index.html: {len(merged)} merged, {len(open_prs)} open.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
