# ThreadDesigner — AI Forum Thread & Marketing Banner Designer Skill

An open **Agent Skill** for designing and rendering high-converting **Forum Thread Designs**, **Matching Marketing Banners (Forum Signatures)**, and **zero-seam clickable BBCode/Markdown slices** — built from a curated analysis of **384+ real forum sales posters, 118 animated GIFs, and 120+ banners/signatures**.

It uses a **Hybrid Workflow**:
1. **AI Hero Artwork (No Text)** — Bespoke 3D / illustrated hero plates (e.g., Nano Banana / Imagen) for Cinema4D-grade depth and lighting.
2. **HTML/CSS + Playwright (`render_thread.py`)** — Razor-sharp typography, pricing cards, badges, zero-seam clickable slices, and deterministic 15–20fps animated GIFs via `window.renderFrame(t)`.
3. **URL-to-Thread Brand Extraction (`scrape_site.py`)** — Pulls real colors, font mood, features, pricing, and links directly from any website URL, then reimagines it as an original forum poster (never cloning literal web chrome).

---

## Showcase

### Hybrid Mode: Nano Banana 3D Artwork + HTML/CSS
| BlingSIM.com (Travel eSIM) | ObsidianVault (Luxury Gold Desk) |
| :---: | :---: |
| <img src="examples/hybrid-blingsim/hybrid-blingsim.jpg" alt="Hybrid BlingSIM Thread Design" width="420" /> | <img src="examples/hybrid-obsidian/hybrid-obsidian.jpg" alt="Hybrid ObsidianVault Thread Design" width="420" /> |
| **Matching Marketing Banner (`728×120`)**<br/><img src="examples/hybrid-blingsim/hybrid-blingsim-banner.png" alt="BlingSIM Marketing Banner" width="420" /> | `Cinzel` + `Plus Jakarta Sans` · Clickable 5-slice BBCode |

### URL-to-Thread: Sellize.io (Warm Light SaaS) & Animated Stack
| Sellize.io (`sellize.io`) | AgedAccounts.cc (Animated 5-Section Stack) |
| :---: | :---: |
| <img src="examples/sellize-io/sellize-thread.jpg" alt="Sellize.io Thread Design" width="420" /> | <img src="examples/agedaccounts-cc/agedaccounts-thread.jpg" alt="AgedAccounts.cc Thread Design" width="420" /> |
| <img src="examples/sellize-io/sellize-banner.gif" alt="Sellize.io Animated Banner" width="420" /> | <img src="examples/agedaccounts-cc/agedaccounts-banner.gif" alt="AgedAccounts.cc Storyboard Banner" width="420" /> |

### Why Skills + Anti-Slop Rules Matter
Side-by-side comparison generated for `BlingSIM.com` (**No Skill baseline** vs. **`thread-designer` only** vs. **AIO Anti-Slop Stack**):

<p align="center">
  <img src="examples/comparison-board.jpg" alt="Side-by-Side Comparison: No Skill vs Skill Only vs AIO Stack" width="900" />
</p>

### Smooth 20fps Animated Hero (`window.renderFrame(t)`)
<p align="center">
  <img src="examples/agedaccounts-cc/agedaccounts-hero-cinematic.gif" alt="AgedAccounts.cc 20fps Animated Hero" width="680" />
</p>

---

## Core Design System

### The 5 Mandatory Pillars
Every generated thread design is required to include all five conversion pillars:
1. **Product / Brand** — Logo/mark, brand name, hero hook, and immediate visual identity
2. **About / Info** — Positioning, what it does, how it works, credibility
3. **Features / What It Offers** — Scannable benefit cards, specs, or catalog wall
4. **Pricing** — Clear tiers, rates, or packages (plus payment methods & guarantees)
5. **Contact** — Clickable Telegram, Discord, website/shop, email, or QR code CTA

### 2-Piece Brand Kit (Default Deliverable)
Every brief delivers both:
- **Forum Thread Design** — Full `PNG` + forum-ready `JPG` + zero-seam clickable `bbcode.txt` & `markdown.md` slices
- **Matching Marketing Banner / Forum Signature** — `728×120` (or `728×90`) horizontal banner sharing identical branding and CTA (static `PNG` + optional smooth looping `GIF`)

### 3-Axis Creative Selector (No Repeated Templates)
Before writing HTML, the skill selects a distinct combo across:
- **14 Visual Genres** ([`archetypes.md`](skills/thread-designer/references/archetypes.md)) — *Dark Linear SaaS, Clean Light SaaS, Luxury Obsidian & Gold, Cyber/Terminal HUD, Creative Agency Bento, Minimalist Private Vault, Mascot Playful, Gaming/Esports Neon, Anime/Character Collage, Vibrant Pill-List Infographic, Brand-Block Upgrade Card, Data Spec Matrix, Multi-Brand Logo-Wall Shop, Media-Rich Entertainment Showcase*
- **6 Structural Layout Blueprints** ([`layout-blueprints.md`](skills/thread-designer/references/layout-blueprints.md)) — *Asymmetric Split, Bento Magazine, Curved-Wave Catalog, Alternating Color-Block, Swiss Manifesto, Stacked Infographic*
- **6 Animation Styles & 10 Motion Patterns** ([`signatures-and-motion.md`](skills/thread-designer/references/signatures-and-motion.md)) — *Multi-Slide Storyboard, Magnetic Cursor & Click Ripple, Glowing Progress Rail, Diagonal Silk Wave, 3D Emblem Tilt, Card-Carousel Spotlight, Coupon Glaze, and more*

---

## Repository Structure

```text
threaddesigns/
├── README.md
├── LICENSE
├── requirements.txt
├── skills/
│   └── thread-designer/
│       ├── SKILL.md                           # Main Agent Skill instructions & workflow
│       ├── references/
│       │   ├── ai-artwork-prompts.md          # No-text 3D/illustrated hero prompt templates
│       │   ├── anatomy-and-copy.md            # Conversion section flow & forum copy rules
│       │   ├── anti-slop-craft.md             # Anti-AI-slop rules (demolab / impeccable inspired)
│       │   ├── archetypes.md                  # 14 visual genres & niche-to-genre picker
│       │   ├── components-and-css.md          # Reusable CSS tokens, glows, pricing cards & bars
│       │   ├── layout-blueprints.md           # 6 structural layout blueprints + anti-cloning rule
│       │   ├── quality-criteria.md            # 5 pillars + 10-point pre-delivery QA rubric
│       │   └── signatures-and-motion.md       # Banner dimensions, 6 styles & 10 motion patterns
│       ├── scripts/
│       │   ├── render_thread.py               # Playwright + Pillow renderer (PNG/JPG/WebP/Slices/GIF)
│       │   └── scrape_site.py                 # URL-to-Brand-Brief extractor (colors, fonts, copy)
│       └── templates/
│           └── base_thread.html               # Starter HTML/CSS scaffold with [data-slice] hooks
└── examples/
    ├── hybrid-blingsim/                       # Hybrid 3D thread + banner + hero plate + BBCode
    ├── hybrid-obsidian/                       # Hybrid Luxury Gold thread + hero plate + BBCode
    ├── sellize-io/                            # URL-to-Thread SaaS poster + animated banner + BBCode
    ├── agedaccounts-cc/                       # Catalog thread + 20fps hero + banner + BBCode
    └── comparison-board.jpg                   # No Skill vs Skill Only vs AIO Stack comparison
```

---

## Installation

### 1. Install Dependencies (for local rendering & URL scraping)
```bash
pip install -r requirements.txt
playwright install chromium
```
*(If Google Chrome or Microsoft Edge is already installed, `render_thread.py` and `scrape_site.py` fall back to them automatically.)*

### 2. Install the Agent Skill

**With the Skills CLI (`npx skills`):**
```bash
npx skills add anitaborbrown-wq/threaddesigns --skill thread-designer
```

**Manual — Antigravity (global):**
```bash
git clone https://github.com/anitaborbrown-wq/threaddesigns.git
cp -r threaddesigns/skills/thread-designer ~/.gemini/config/skills/thread-designer
```

**Manual — Workspace-local (`.agents/skills/`):**
```bash
mkdir -p .agents/skills
cp -r threaddesigns/skills/thread-designer .agents/skills/thread-designer
```

---

## CLI Usage

### Extract a Brand Brief from a Website URL
```bash
python skills/thread-designer/scripts/scrape_site.py https://sellize.io --out ./site_brief
```
Outputs `brief.json` (title, colors, fonts, headings, copy, links) and `site_hero.png` for visual reference.

### Render a Full Thread Design + Clickable BBCode Slices
```bash
python skills/thread-designer/scripts/render_thread.py thread.html \
  --out ./output --width 1100 --dpr 1 --mode both --jpg
```
Any element marked with `data-slice="section-name"` and optional `data-url="https://..."` is cropped seamlessly with zero gaps, generating:
- `<stem>.png` & `<stem>.jpg` (full poster)
- `<stem>_slices/01_hero.png`, `02_about.png`, ...
- `<stem>_slices/bbcode.txt` & `<stem>_slices/markdown.md`

### Render a Smooth Looping GIF (Banner or Animated Thread Section)
```bash
# 20fps deterministic animation driven by window.renderFrame(t)
python skills/thread-designer/scripts/render_thread.py hero.html \
  --out ./output --width 1000 --dpr 1 --mode gif --frames 120 --fps 20

# Calm 8-second marketing banner (728x120)
python skills/thread-designer/scripts/render_thread.py banner.html \
  --out ./output --width 728 --dpr 1 --mode gif --frames 80 --fps 10
```

### Example Prompts
- *"Design a Hybrid Luxury Obsidian & Gold thread design + matching marketing banner for my private research desk."*
- *"Turn `sellize.io` into a forum sales thread with clickable BBCode slices and an animated 728×120 banner."*
- *"Build a 5-section smooth 20fps animated thread design for `agedaccounts.cc` with a crypto coupon ticket."*

---

## License
[MIT](LICENSE)
