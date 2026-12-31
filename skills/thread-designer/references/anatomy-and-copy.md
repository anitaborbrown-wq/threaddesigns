# Thread Design Anatomy & Copywriting Guide

A forum thread design is a **vertical landing page rendered as an image** (or a stack of clickable image slices). Unlike a website, there is no hover state or scrollable modal — **every objection must be answered visually in one effortless downward scan**.

---

## The 9-Section Forum Poster Flow

Use 5–9 of these sections depending on offer complexity (compact offers use 5; full SaaS/service threads use 7–9):

| # | Section | Purpose | Recommended `data-slice` |
|---|---------|---------|--------------------------|
| 1 | **Top Utility / Fake Navbar** | Instant legitimacy & SaaS polish. Brand logo left, 3–4 nav labels center (`Features · Pricing · FAQ`), small pill CTA right (`Get Started` / `@handle`). | Combine with Hero (`01-hero`) |
| 2 | **Hero Band** | Hook in 2 seconds. Eyebrow pill (`⚡ INSTANT DELIVERY`), 2-line H1 with 1–2 accent words, 1–2 line subhead, primary CTA pill + secondary badge, optional hero artwork/UI mockup. | `01-hero` (link to main site/shop) |
| 3 | **Trust / Metric Strip** | 3–4 punchy numbers (`99.9% Uptime`, `150+ GEOs`, `24/7 Support`, `5,000+ Orders`) or compatible platform logo strip. | `02-stats` |
| 4 | **Why Choose Us / Feature Grid** | 3, 4, or 6 glassmorphic cards (icon + 2–4 word title + 1–2 line benefit). Avoid walls of text. | `03-features` |
| 5 | **How It Works (Process)** | 3–4 numbered horizontal steps (`01 Contact → 02 Configure → 03 Instant Delivery`) for services requiring manual order flow. | `04-process` |
| 6 | **Pricing Tiers / Catalog** | 2–4 tier cards (highlight the middle/target tier with `MOST POPULAR` badge + accent border) OR clean spec table. Include clear price, billing period, 4–6 checkmarks, and a button graphic. | `05-pricing` (link to autobuy/checkout) |
| 7 | **Warranty / Proof / Comparison** | Risk reversal ("100% Warranty Included", "Us vs. Typical Providers" table, or client vouch quotes). | `06-warranty` |
| 8 | **FAQ (Questions, Answered)** | 3–5 concise Q&A cards answering the top forum objections: delivery time, refund/warranty policy, payment methods, bulk discounts. | `07-faq` |
| 9 | **Payment & Contact CTA Footer** | Accepted payment badges (BTC, ETH, LTC, USDT, Card, PayPal) + bold clickable Contact / Order strip (Telegram, Discord, Website, optional QR code). | `08-contact` (link to Telegram/Discord) |

---

## High-Converting Forum Copy Rules

1. **Headline Formula**: `[Outcome / Superlative] + [Specific Category]`
   - Good: *"Enterprise-Grade Proxy Infrastructure"*, *"Hosting so cool, it's sub-zero"*, *"Built for businesses that refuse to look average"*
   - Weak: *"Welcome to my service thread, I sell good things"*
2. **Card Micro-Copy**: Max **3–4 words** for card titles, max **14–18 words** for card descriptions. If a card wraps past 3 lines, trim it.
3. **Price Visibility**: Make prices huge (`36px`–`56px`, bold, tabular numerals `font-variant-numeric: tabular-nums`). Show anchor/strikethrough pricing when offering a launch discount (`$79.99` → `$29.99`).
4. **Trust Signals Forums Care About**:
   - Delivery speed (`Instant Auto-Delivery`, `Within 24 Hours`)
   - Replacement / Warranty (`Full Warranty`, `Free Replacement`, `Escrow / Middleman Accepted`)
   - Payment flexibility (Crypto icons + Card/PayPal)
   - Direct human contact (`@TelegramHandle`, `Discord`, `24/7 Support`)
5. **No Filler Phrases**: Cut "We are proud to announce", "Look no further", and generic corporate fluff. Every line should state a concrete capability, number, or guarantee.

---

## Clickable Multi-Slice BBCode Strategy

On forums (XenForo, MyBB, vBulletin, IPS), users cannot click individual buttons inside a single giant PNG. To make a thread interactive:
1. Group each clickable zone into a full-width `<section data-slice="..." data-url="...">` band.
2. Common slice breakdown:
   - `01-hero` → links to Website / Autobuy Shop
   - `02-features` → no link (or Shop)
   - `03-pricing` → links to Checkout / Order page
   - `04-telegram` → links to `https://t.me/username`
   - `05-discord` → links to `https://discord.gg/invite`
3. Render with `--mode sliced` (or `--mode both`). The script crops with zero vertical gaps and outputs `bbcode.txt` ready to paste directly into the forum editor.
4. Keep individual slice PNGs under **2–3 MB** (or use `--jpg` / `--dpr 1`) so forum image proxies (Imgur, Catbox, etc.) load instantly.
