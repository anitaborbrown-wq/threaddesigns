---
name: thread-designer
description: >-
  AI Forum Thread & Marketing Banner Designer (ThreadDesigner.AI) built from a
  full gallery of 384+ forum sales posters, 118 animated GIFs, clickable BBCode
  slices, and marketing banners/signatures. Supports 14 distinct genres/niches,
  6 layout blueprints, 10 motion patterns, Hybrid AI artwork + HTML/CSS
  rendering, URL-to-Thread generation (e.g., sellize.io), and enforces the 5
  core pillars (Product/Brand, About/Info, Features, Pricing, Contact). Use
  whenever the user wants to design, write copy for, or render a forum thread
  design, marketing banner/signature (static or animated), or clickable BBCode
  slices.
---

# Forum Thread & Marketing Banner Designer (ThreadDesigner.AI)

Design and render high-converting **Forum Thread Designs** and **Matching Marketing Banners (Forum Signatures)** from either a **website URL** or a **chat brief**, across **14 distinct visual genres/niches** and **6 structural layout blueprints**.

## The 5 Mandatory Pillars (Required in Every Thread Design)
No matter which visual genre or niche the user chooses, every thread design MUST clearly include all 5 pillars:
1. **Product / Brand** — Brand mark/name, punchy hero headline, and immediate visual identity.
2. **About / Info** — Concise positioning: who you are, what it does, how it works, or why it's different.
3. **Features / What It Offers** — Scannable benefit cards, capabilities, supported items/platforms, or specs.
4. **Pricing** — Clear tiers, rates, packages, or starting price (plus payment methods & guarantees).
5. **Contact** — Clickable Telegram, Discord, Website/Shop, Email, or QR code CTA.

## Default Deliverable: 2-Piece Brand Kit
Unless the user asks for only one asset, deliver **both**:
1. **Forum Thread Design** — Full vertical poster (`PNG` + forum-ready `JPG`) + zero-seam clickable `BBCode` & `Markdown` slices.
2. **Matching Marketing Banner / Forum Signature** — `728×120` (or `728×90`) horizontal banner sharing the exact same logo mark, palette, typography, and CTA (static PNG + optional calm 8–10s looping GIF).

Always enforce [references/anti-slop-craft.md](./references/anti-slop-craft.md) (no generic purple-blue defaults, no cookie-cutter card grids, no filler copy) and validate against [references/quality-criteria.md](./references/quality-criteria.md) before delivering.

## Step-by-Step Workflow

### Step 1: Intake (URL or Chat Brief) + Genre Selection
- **If the user gives a URL** (e.g., `sellize.io`): run [scripts/scrape_site.py](./scripts/scrape_site.py) on the homepage (and `/pricing` if linked) to extract real colors, fonts, copy, features, pricing, contact links, and a hero screenshot:
  ```bash
  python "<skill_dir>/scripts/scrape_site.py" https://example.com --out ./site_brief
  ```
- **If the user gives a text brief**: map their input onto the **5 Mandatory Pillars** (Product/Brand, About/Info, Features, Pricing, Contact).
- **Choose a 3-Axis Creative Combo** (never repeat the same default template!):
  1. **Visual Genre** (1 of 14 in [references/archetypes.md](./references/archetypes.md))
  2. **Structural Layout Blueprint** (1 of 6 in [references/layout-blueprints.md](./references/layout-blueprints.md) — e.g., *Asymmetric Split*, *Bento Magazine*, *Curved-Wave Catalog*, *Alternating Color-Block*, *Swiss Manifesto*, or *Stacked Infographic*)
  3. **Animation Style** *(if animated)* (1 of 6 in [references/signatures-and-motion.md](./references/signatures-and-motion.md))
- **Brand DNA, Never Clone the Website**: When given a URL, extract its real colors, typography mood, facts, and pricing — then **reimagine** it as a purpose-built forum poster (never copy literal website search bars or web app chrome).

### Step 2: Structure Copy & Sections
Consult [references/anatomy-and-copy.md](./references/anatomy-and-copy.md) to organize the 5 Mandatory Pillars into a scannable vertical flow with punchy micro-copy, trust signals, and clickable `[data-slice]` boundaries.

### Step 3: Generate Bespoke AI Hero Artwork (Hybrid Default — Mandatory)
**Always default to Hybrid Mode** so thread designs have genuine Cinema4D/Photoshop visual depth instead of flat wireframe CSS:
1. Consult [references/ai-artwork-prompts.md](./references/ai-artwork-prompts.md) and call `image-generator` (Nano Banana) to generate a **16:9 widescreen hero plate** (with clean dark/matching negative space on the left for typography and **STRICTLY NO TEXT, NO LETTERS, NO NUMBERS, NO LOGOS**).
2. Composite the artwork seamlessly into the hero using CSS vignette gradients and bottom-edge fade masks (`mask-image: linear-gradient(180deg, #000 72%, transparent 100%)`).
3. Only fall back to pure HTML/SVG hero mockups if `image-generator` is unavailable or the user explicitly asks for pure code-only rendering.

### Step 4: Build & Render Both Deliverables
Start from [templates/base_thread.html](./templates/base_thread.html), [references/components-and-css.md](./references/components-and-css.md), and [references/signatures-and-motion.md](./references/signatures-and-motion.md), then render with [scripts/render_thread.py](./scripts/render_thread.py):

```bash
# 1. Full Thread Design + zero-seam clickable BBCode slices + optimized JPG
python "<skill_dir>/scripts/render_thread.py" thread.html --out ./out --width 1200 --dpr 1 --mode both --jpg

# 2. Matching Marketing Banner (static PNG + calm 8-second looping GIF)
python "<skill_dir>/scripts/render_thread.py" banner.html --out ./out --width 728 --dpr 1 --mode full
python "<skill_dir>/scripts/render_thread.py" banner.html --out ./out --width 728 --dpr 1 --mode gif --frames 80 --fps 10

# 3. 4–5 Section Smooth Animated Thread (15–20fps via window.renderFrame(t))
python "<skill_dir>/scripts/render_thread.py" sec01_hero.html --out ./out --width 1000 --dpr 1 --mode gif --frames 120 --fps 20
```

### Step 5: Mandatory Visual QA Pass
Open every rendered PNG/GIF with `read_file` and verify all 5 Mandatory Pillars + the 10-point checklist in [references/quality-criteria.md](./references/quality-criteria.md) before delivering.
