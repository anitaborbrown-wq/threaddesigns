# Forum Thread Design Quality Criteria (Distilled from 354+ Gallery Assets)

Every high-converting forum thread design in the gallery — regardless of genre (Dark SaaS, Light SaaS, Luxury Gold, Gaming/Esports, Cyber HUD, Anime Collage, Agency Bento, etc.) — fulfills **5 Mandatory Content Pillars** and **10 Structural & Visual Quality Rules**.

---

## The 5 Mandatory Content Pillars (Required in Every Thread)

| # | Pillar | What Must Be Present |
|---|---|---|
| 1 | **Product / Brand** | Logo or brand mark, clear brand name, punchy hero headline, and immediate visual identity. |
| 2 | **About / Info** | Clear positioning: what the product/service is, who it's for, how it works, or why it beats alternatives. |
| 3 | **Features / What It Offers** | Scannable benefits, capabilities, hardware/service specs, or supported platforms/items. |
| 4 | **Pricing** | Clear tiers, rates, packages, or starting price (with highlighted recommended tier + accepted payment methods). |
| 5 | **Contact** | Clickable Telegram, Discord, Website/Autobuy Shop, Email, or QR code CTA. |

---

## What All Great Thread Designs Have in Common

1. **Instant 2-Second Hero Clarity**
   - A reader scrolling a forum thread must understand *what is being sold*, *who it's for*, and *the core differentiator* in the top 600px without reading a paragraph.
   - **Rule:** 3–7 word H1 with 1–2 color-accented keywords + 1–2 line subhead + concrete visual proof (UI mockup, live order card, product showcase, or bespoke 3D centerpiece).

2. **Strong Visual Anchors & Vertical Rhythm**
   - Amateur threads are walls of text or uniform boxes. Top threads alternate visual density band-by-band: **Hero (split or centered)** → **Compact 4-stat or logo trust strip** → **Card grid (3×2 or 2×2)** → **Highlighted Pricing Tiers** → **FAQ / Guarantee** → **Bold CTA Footer**.
   - Every section gets generous vertical padding (`52px–72px`) and clear hairline dividers or subtle background shifts.

3. **SaaS-Grade Micro-Legitimacy**
   - Fake top navigation bars (`Brand | Features | Pricing | Docs | [CTA]`), live-looking status pills (`● Instant Delivery`, `Free plan, no card needed`), real UI order/dashboard cards, and tabular price numerals immediately separate trustworthy brands from low-effort scams.

4. **Disciplined Color Hierarchy (60 / 30 / 10)**
   - **60%** clean canvas (`#07080C` dark or `#F6F5F0` / `#FFFFFF` light) with subtle texture (fine grid, isometric mesh, or soft radial spotlight).
   - **30%** elevated card surfaces with crisp `1px` low-opacity borders.
   - **10%** brand accent color reserved strictly for the hero keyword, active/popular pricing tier, checkmarks, and primary CTA buttons.

5. **Scannable Card Micro-Copy**
   - Card titles: **2–4 words**. Card body: **1–2 lines (max ~18 words)**.
   - Bullets use crisp checkmarks (`✓`) and concrete nouns/numbers (*"27 payment gateways"*, *"1-click SellAuth migration"*, *"0% platform fee on Pro"*), never vague filler.

6. **Unambiguous Pricing & Anchor Highlight**
   - Prices are the largest typographic anchor in the pricing section (`38px–52px`, bold, tabular numerals).
   - When showing 3–4 tiers, **one target tier** is visually elevated with a `MOST POPULAR` pill, subtle accent tint, and stronger border/shadow.

7. **Forum-Specific Trust & Risk Reversal**
   - Forum buyers are skeptical by default. High-converting threads explicitly surface: **how money is handled** (*"We never hold your money"*, *"Escrow accepted"*), **delivery speed** (*"Instant auto-delivery"*), **payment methods** (Crypto + Stripe/PayPal/Cards), and **direct support/docs links**.

8. **Zero-Seam Clickable BBCode Architecture**
   - Every clickable CTA zone (Hero, Pricing, Shop/Register, Telegram/Discord) lives in its own clean horizontal `<section data-slice="..." data-url="...">` band so stacked forum images have zero 1px gaps or cut-off shadows.

9. **Cohesive 2-Piece Brand Kit (Thread Design + Marketing Banner)**
   - Every thread design is paired with a **matching Marketing Banner / Forum Signature** (`728×120`, `728×90`, or `568×119`) using the exact same logo mark, palette, font pairing, and core CTA so the vendor's forum posts and thread reinforce one unified brand.

10. **Calm, High-Craft Motion (When Animated)**
    - If a banner or hero slice is animated, it must feel like a refined product showcase — **8–10 second loop**, smooth **15–20fps**, subtle ambient light drift or one slow eased CTA sheen, with **70%+ calm reading hold**. Never fast, twitchy, or distracting.

---

## Pre-Delivery QA Checklist (Must Pass All 10)

- [ ] **Brand Match**: Matches user's real URL palette, fonts, copy, and pricing (zero generic placeholder text).
- [ ] **2-Second Hero**: Headline, subhead, CTA, and visual centerpiece are clear above the fold.
- [ ] **Typography Hierarchy**: Clear contrast between Display H1, Section H2, Card H3, and muted body text.
- [ ] **No Cramped Cards**: Equal card heights per row, no awkward 1-word orphan wraps, no clipped badges.
- [ ] **Readable at Forum Width**: All body text, prices, and badges remain legible when scaled down to `800px` wide.
- [ ] **Real Trust Signals**: Payment gateways, delivery speed, and guarantee/security points are visibly called out.
- [ ] **Clickable Slices**: `[data-slice]` boundaries cut cleanly with zero seams and valid `bbcode.txt` URLs.
- [ ] **Matching Marketing Banner**: Paired `728×120` (or `728×90`) banner shares identical branding and CTA.
- [ ] **Lightweight Files**: Full JPG `< 1 MB`, individual PNG slices `< 500 KB`, animated banner GIF `< 1.5 MB`.
- [ ] **Calm Motion** *(if animated)*: 8–10s loop with generous stillness; no frantic tickers or rapid flashing.
