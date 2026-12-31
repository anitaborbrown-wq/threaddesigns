# Reusable CSS Tokens & Thread Design Components

Use these battle-tested CSS patterns when building HTML thread designs. All patterns render cleanly in headless Chromium via `render_thread.py`.

---

## 1. Palette Presets (CSS Variables)

### Dark Linear SaaS (Indigo / Cyan)
```css
:root {
  --bg: #08090D;
  --surface: rgba(255, 255, 255, 0.035);
  --surface-elevated: rgba(255, 255, 255, 0.06);
  --border: rgba(255, 255, 255, 0.08);
  --border-accent: rgba(99, 102, 241, 0.45);
  --text: #F8FAFC;
  --muted: #94A3B8;
  --accent: #6366F1;
  --accent-2: #06B6D4;
  --glow: rgba(99, 102, 241, 0.28);
}
```

### Luxury Obsidian & Gold
```css
:root {
  --bg: #090806;
  --surface: rgba(255, 215, 128, 0.04);
  --surface-elevated: rgba(245, 158, 11, 0.08);
  --border: rgba(245, 158, 11, 0.2);
  --border-accent: rgba(251, 191, 36, 0.6);
  --text: #FFFBEB;
  --muted: #A8A29E;
  --accent: #F59E0B;
  --accent-2: #FDE68A;
  --glow: rgba(245, 158, 11, 0.25);
}
```

### Cyber Matrix / Terminal Green
```css
:root {
  --bg: #040806;
  --surface: rgba(0, 255, 102, 0.03);
  --surface-elevated: rgba(0, 255, 102, 0.07);
  --border: rgba(0, 255, 102, 0.18);
  --border-accent: rgba(0, 255, 102, 0.65);
  --text: #ECFDF5;
  --muted: #6EE7B7;
  --accent: #00FF66;
  --accent-2: #10B981;
  --glow: rgba(0, 255, 102, 0.22);
}
```

### Clean Light SaaS (Cobalt)
```css
:root {
  --bg: #FFFFFF;
  --surface: #F8FAFC;
  --surface-elevated: #FFFFFF;
  --border: #E2E8F0;
  --border-accent: #2563EB;
  --text: #0F172A;
  --muted: #475569;
  --accent: #2563EB;
  --accent-2: #3B82F6;
  --glow: rgba(37, 99, 235, 0.12);
}
```

---

## 2. Signature Visual Effects

### Radial Spotlight Aura + Subtle Dot/Line Grid
```css
.hero-aura {
  background:
    radial-gradient(65% 55% at 50% 0%, var(--glow) 0%, transparent 72%),
    linear-gradient(rgba(255,255,255,0.03) 1px, transparent 1px),
    linear-gradient(90deg, rgba(255,255,255,0.03) 1px, transparent 1px);
  background-size: 100% 100%, 40px 40px, 40px 40px;
}
```

### Seamless AI Hero Artwork Blend (Dark Themes)
```css
.hero-artwork {
  width: 100%;
  max-width: 520px;
  mix-blend-mode: lighten;
  -webkit-mask-image: radial-gradient(ellipse 75% 75% at 50% 50%, #000 55%, transparent 100%);
  mask-image: radial-gradient(ellipse 75% 75% at 50% 50%, #000 55%, transparent 100%);
}
```

### Diagonal Ticker / Marquee Ribbon
Great for high-energy offers (discounts, fees, guarantees):
```css
.ribbon {
  background: linear-gradient(90deg, var(--accent), var(--accent-2));
  color: #08090D;
  font-weight: 800;
  font-size: 14px;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  padding: 12px 0;
  text-align: center;
  white-space: nowrap;
  overflow: hidden;
}
```

### Highlighted "Popular" Pricing Card
```css
.plan-card.popular {
  background: linear-gradient(180deg, rgba(99,102,241,0.14) 0%, rgba(255,255,255,0.03) 100%);
  border: 1.5px solid var(--border-accent);
  box-shadow: 0 0 40px -10px var(--glow);
  position: relative;
}
.plan-badge {
  position: absolute;
  top: -13px;
  left: 50%;
  transform: translateX(-50%);
  background: linear-gradient(90deg, var(--accent), var(--accent-2));
  color: #fff;
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 0.08em;
  padding: 4px 14px;
  border-radius: 999px;
  text-transform: uppercase;
}
```

### Clickable Cross-Promo Link Bar (`1500x125`)
```css
.link-bar {
  width: 1500px;
  height: 125px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 36px;
  border-radius: 16px;
  background: linear-gradient(90deg, #0D1B2A 0%, #1B3A5C 55%, #0D1B2A 100%);
  border: 1px solid rgba(255,255,255,0.12);
}
```

---

## 3. Animated GIF Tips (`--mode gif`)
When rendering animated thread designs or banners with `render_thread.py --mode gif`:
- Drive subtle, calm motion (shimmering CTA button sheen, pulsing radial glow, gentle 2–3px hero float, slow scrolling ticker).
- **Pacing Rule:** Always target a **5–6 second full loop** (e.g., `--frames 48 --fps 8` = 6.0s, or `--frames 50 --fps 10` = 5.0s). Never use a 2-second loop for tickers or glowing UI — it reads as frantic rather than premium.
- Drive CSS deterministically from `var(--t)` (`0.0` to `1.0`) using `sin(calc(var(--t) * 360deg))` so loops have zero seam or timing drift.
- Keep canvas width `800px`–`1200px` (or `1400x180` for contact bars) so GIF file sizes stay compact for forum hosts.
