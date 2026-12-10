# fabriciolelis.github.io

Personal homepage of Fabrício Lélis, served by GitHub Pages from `master`.

- `index.html`: the whole site, one static page, no build step (`.nojekyll` turns Jekyll off).
- `404.html`: not-found page.
- `docs/brand-guidelines.md`: brand guide ("Copper Trace"): colours, type, voice.
- `assets/design-tokens.json`, `assets/design-tokens.css`: tokens generated from the brand guide.

Preview locally:

```
python3 -m http.server 8000
```

Then open http://localhost:8000.

The open source section between `<!-- oss:start -->` and `<!-- oss:end -->` is generated: edit `scripts/oss.config.json` (featured repo text, notes, excluded repos), not the HTML. `.github/workflows/update-oss.yml` reruns `scripts/update_oss.py` daily and commits when the data changed. Run it locally with:

```
GITHUB_TOKEN=$(gh auth token) python3 scripts/update_oss.py
```
