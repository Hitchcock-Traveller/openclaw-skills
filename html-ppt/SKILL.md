---
name: html-ppt
description: HTML PPT Studio — author professional static HTML presentations in many styles, layouts, and animations. Use when user asks for presentation, PPT, slides, deck, slideshow, "幻灯片", "演讲稿", "做一份PPT", "小红书图文". Supports 36 themes, 14 full-deck templates, 31 layouts, 47 animations.
---

# html-ppt — HTML PPT Studio

Author professional HTML presentations as static files. One theme file = one look. One layout file = one page type. One animation class = one entry effect.

## Features

- **36 themes** — minimal-white, editorial-serif, soft-pastel, cyberpunk-neon, pitch-deck-vc, academic-paper, etc.
- **14 full-deck templates** — complete multi-slide decks (tech-sharing, product-launch, pitch-deck, weekly-report, xhs-post, etc.)
- **31 layouts** — cover, toc, bullets, code, chart, timeline, mindmap, comparison, etc.
- **47 animations** — 27 CSS + 20 canvas FX (particle-burst, confetti, knowledge-graph, etc.)
- **Keyboard runtime** — arrows, T (theme), F (fullscreen), S (notes), O (overview)

## Quick Start

Generate a complete deck with one prompt:

```
做一份8页的技术分享slides，用cyberpunk主题
做一份小红书9张图文，白底柔和风
把下面的大纲转成pitch deck
```

## Theme Selection Guide

| Scenario | Recommended Themes |
|----------|-------------------|
| Tech sharing | `tokyo-night`, `dracula`, `terminal-green`, `blueprint` |
| Business/Pitch | `pitch-deck-vc`, `corporate-clean`, `swiss-grid` |
| 小红书图文 | `xiaohongshu-white`, `soft-pastel`, `magazine-bold` |
| Academic | `academic-paper`, `editorial-serif`, `minimal-white` |
| Cyber/Edgy | `cyberpunk-neon`, `vaporwave`, `neo-brutalism` |

## Usage

1. **Generate deck**: AI creates complete HTML file from your prompt
2. **Save**: Save the generated HTML to a file
3. **Present**: Open in browser, use arrow keys to navigate
4. **Keyboard shortcuts**:
   - `←` `→` `Space` — navigate
   - `F` — fullscreen
   - `S` — speaker notes
   - `O` — slide overview
   - `T` — cycle themes

## Theme Catalog

Full theme list: `skill/html-ppt/references/themes.md`
Full layout list: `skill/html-ppt/references/layouts.md`
Full animation list: `skill/html-ppt/references/animations.md`

## File Structure

```
skill/html-ppt/
├── assets/
│   ├── base.css              # design tokens
│   ├── runtime.js             # keyboard navigation
│   ├── themes/*.css          # 36 themes
│   └── animations/           # 47 animations
├── templates/
│   ├── deck.html              # base template
│   ├── full-decks/           # 14 complete decks
│   └── single-page/          # 31 layouts
└── references/               # catalogs
```

## Export

Generate PNG from HTML:
```bash
./scripts/render.sh templates/theme-showcase.html
```

## License

MIT © 2026 lewis
