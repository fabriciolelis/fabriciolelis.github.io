# Brand Guidelines v1.0 · Fabrício Lélis

> Last updated: 2026-12-10
> Status: Active

## Quick Reference

| Element | Value |
|---------|-------|
| Theme | Copper Trace |
| Primary Color | #9C4A14 |
| Secondary Color | #2A6E4D |
| Accent Color | #E59155 |
| Primary Font | IBM Plex Sans |
| Mono Font | IBM Plex Mono |
| Voice | Plain, precise, first person |

---

## Brand Concept

**Copper Trace.** The site tells one story: an engineer who started on circuit boards
(FPGA, ASIC, IP-core verification) and now builds cloud and CI infrastructure.
The visual language borrows from that first world: copper traces, board green,
a faint pad grid, datasheet-style mono labels. It stays quiet so the work reads first.

Principles:

1. **Text first.** No hero images, no decoration that carries no meaning.
2. **Datasheet precision.** Mono labels, numbered sections, exact figures.
3. **Works when it fails.** No JavaScript needed to read the page; respects
   reduced motion, dark mode and keyboard use.

---

## 1. Color Palette

### Primary Colors

| Name | Hex | RGB | Usage |
|------|-----|-----|-------|
| Copper | #9C4A14 | rgb(156,74,20) | Links, stat figures, focus rings (light theme) |
| Copper Dark | #7A3A10 | rgb(122,58,16) | Hover on light theme |
| Copper Light | #E59155 | rgb(229,145,85) | Links, stat figures, focus rings (dark theme) |

### Secondary Colors

| Name | Hex | RGB | Usage |
|------|-----|-----|-------|
| Board Green | #2A6E4D | rgb(42,110,77) | "Now" status dot, success (light theme) |
| Board Green Dark | #1F5239 | rgb(31,82,57) | Emphasis |
| Board Green Light | #63C495 | rgb(99,196,149) | Status dot, success (dark theme) |

### Accent Colors

| Name | Hex | RGB | Usage |
|------|-----|-----|-------|
| Copper Glow | #E59155 | rgb(229,145,85) | Accent on dark surfaces |
| Copper Glow Dark | #C9733A | rgb(201,115,58) | Hover on dark theme |
| Copper Glow Light | #F2B98E | rgb(242,185,142) | Soft highlights |

### Neutral Palette

| Name | Light theme | Dark theme | Usage |
|------|-------------|------------|-------|
| Background | #F7F6F2 (paper) | #0C0F13 (ink) | Page background |
| Surface | #FFFFFF | #151A21 | Cards |
| Text Primary | #14171C | #ECEAE4 | Headings, body |
| Text Secondary | #555C69 | #9BA2AE | Captions, labels |
| Border | #E2DFD6 | #252B35 | Dividers, card borders |

### Accessibility

WCAG 2.1 contrast, measured on the page background and on cards:

| Pair | Light bg / card | Dark bg / card |
|------|-----------------|----------------|
| Text Primary | 16.6 / 18.0 | 16.0 / 14.5 |
| Text Secondary | 6.2 / 6.7 | 7.5 / 6.8 |
| Copper (link) | 5.7 / 6.2 | 7.8 / 7.1 |
| Board Green | 5.7 / 6.1 | 9.0 / 8.2 |

All pairs pass AA for body text. Never use Copper Light on the paper background,
or Copper on the ink background: those swaps fail contrast.

---

## 2. Typography

### Font Stack

```css
--font-heading: 'IBM Plex Sans', system-ui, -apple-system, sans-serif;
--font-body: 'IBM Plex Sans', system-ui, -apple-system, sans-serif;
--font-mono: 'IBM Plex Mono', ui-monospace, 'SFMono-Regular', monospace;
```

Mono is for labels only: section numbers, the location line, tags, repo names.
Body copy is always sans.

### Type Scale

| Element | Desktop | Mobile | Weight | Line Height |
|---------|---------|--------|--------|-------------|
| H1 (name) | 64px | 40px | 600 | 1.05 |
| H2 (section) | 24px | 22px | 600 | 1.25 |
| H3 (card) | 17px | 17px | 600 | 1.35 |
| Body | 17px | 16px | 400 | 1.65 |
| Label (mono) | 13px | 12px | 500 | 1.4 |
| Stat figure | 56px | 44px | 600 | 1 |

### Font Loading

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Mono:wght@400;500&family=IBM+Plex+Sans:wght@400;500;600&display=swap" rel="stylesheet">
```

---

## 3. Logo Usage

The mark is a monogram: **FL** set in IBM Plex Mono 600, copper on ink, inside a
rounded square (radius 22% of the side). It is used as the favicon and in the header.

| Variant | Use |
|---------|-----|
| Copper on ink | Favicon, dark theme |
| Ink on paper | Light theme, print |

Minimum size 16px. Do not add gradients, shadows or a second colour.

---

## 4. Voice & Tone

### Brand Personality

| Trait | Description |
|-------|-------------|
| **Plain** | Short sentences, everyday words |
| **Precise** | Real numbers, named tools, named projects |
| **Grounded** | Says what was built and what it does, not how great it is |
| **First person** | "I build", not "Fabrício is a passionate…" |

### Voice Chart

| Trait | We Are | We Are Not |
|-------|--------|------------|
| Plain | Direct, concise | Jargon-heavy, buzzwordy |
| Precise | "14 merged pull requests" | "many contributions" |
| Grounded | Describes outcomes | Self-praising |
| Personal | First person, calm | Third-person bio, salesy |

### Prohibited Terms

| Avoid | Reason |
|-------|--------|
| Passionate | Says nothing |
| Rockstar, ninja, guru | Cliché |
| Cutting-edge, revolutionary | Inflated |
| Leverage | Use "use" |
| Seamless | Overused |

---

## 5. Imagery Guidelines

- No stock photos. A portrait is optional; if used, plain background, no sunglasses,
  cropped square, shown at 96–128px.
- Decoration is limited to the pad grid (1px dots, 24px pitch, fading out) and the
  copper trace line beside section labels.
- Icons: brand marks (GitHub, LinkedIn) only, single colour, 18px.

---

## 6. Design Components

| Component | Spec |
|-----------|------|
| Section label | Mono, `01 / About`, copper number, muted text, trace line to the right |
| Card | Surface background, 1px border, radius 10px, padding 20–24px, border turns copper on hover |
| Tag | Mono 13px, 1px border, radius 6px, no fill |
| Button link | Min height 44px, 1px border, radius 8px, icon + label |
| Status dot | 8px Board Green circle, used once: the "Now" line |

---

## 7. AI Image Generation

**Base prompt:** minimal technical illustration, copper circuit traces on a dark ink
background, faint dot grid, flat, no text, lots of negative space.

**Keywords:** copper, PCB trace, datasheet, quiet, precise, engineering.

**Mood:** calm, competent, understated.
