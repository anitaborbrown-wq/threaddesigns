# Marketing Banners, Forum Signatures & 6 Animation Styles

Distilled from **118 animated GIFs** (including folder `2` and the main gallery) and **120+ marketing banners, ad strips, and animated thread slices**.

---

## 1. Marketing Banner & Forum Signature Dimensions

| Format | Dimensions | Best Use | Gallery Benchmark |
|---|---|---|---|
| **Forum Ad Slot (Compact)** | `250×90`, `300×100`, `350×150`, `400×100` | Forum sidebar/header ads & compact rotating promos | `MPGH-AD.gif`, `bannerrr.gif`, `bnr.gif`, `brr.gif` |
| **Classic Slim Signature** | `468×60` or `640×55` | Minimal single-line promo or contact strip | `standard-2.gif`, `Flyer-3.jpg` |
| **Standard Marketing Banner** | `568×119`, `650×200`, `728×90`, `728×120` | Default paired banner in the 2-Piece Brand Kit | `sig.gif`, `gmxnB9Y.gif`, `vMdEPKJ.gif` |
| **Wide Thread Contact / Promo Bar** | `1400×180` or `1500×125` | Clickable cross-promo links or footer CTAs inside threads | `Contact-Asthyx-Anim-Thread.gif`, `CANVA-PRO-BANNER.png` |
| **Animated Multi-Slice Section** | `1250×720` or `1400×780` | Individual animated Hero, Services, or Pricing slices | `Anim-Thread-Asthyx-1.gif`, `One.gif`, `Resi-R2.gif` |

---

## 2. The 6 Selectable Animation Styles (From Real Gallery Storyboards)

Choose **one** animation style per asset — never mix chaotic motions together.

### Style A: Multi-Slide Storyboard Ad (Best for `250×90`–`728×120` Banners)
- **Gallery Reference:** `MPGH-AD.gif` (3 slides, 9s loop, 34 KB!), `bannerrr.gif` (12.6s), `bn.gif` (10.8s), `sig.gif` (10.8s).
- **Choreography:** 3–4 clean full-frame scenes with **2.5–3.5s calm hold per slide** + crisp fade/slide cut:
  - Slide 1: Brand + Hook / Pain Point (*"Tired of high fees?"* / Logo + Tagline)
  - Slide 2: Core Features or Brand Logo Strip (*"27 Gateways · Instant Delivery"*)
  - Slide 3: Pricing / Payments (*"Starts at $0 · Stripe, PayPal, Crypto"*)
  - Slide 4: Direct CTA (*"Start Selling Free → sellize.io"*)
- **Why it wins:** Ultra-readable, tiny file size (even 3–4 frames @ 0.33fps or smooth 60-frame crossfade), zero visual fatigue.

### Style B: Card-Carousel / Sequential Spotlight (Best for Pricing & Feature Slices)
- **Gallery Reference:** `Resi-R2.gif` (1400×720, 6s) & `ultra-forum.gif` (800×3111, 8s).
- **Choreography:** Entire layout stays 100% still while **one pricing card or feature highlight smoothly scales up (`scale(1.035)`) and illuminates** for 2s before gliding smoothly to the next card. Or one sub-hero callout bar crossfades gently through 3 value props.

### Style C: Interactive Cursor & Micro-UI Click (Best for SaaS / Agency Heroes)
- **Gallery Reference:** `Anim-Thread-Asthyx-1.gif` (1400×600).
- **Choreography:** Typography and layout stay rock-solid. A crisp pointer cursor glides smoothly onto the primary CTA button (`"Start Free"` / `"Message via Telegram"`), triggers a subtle hover glow + click press, and rests. Optional slow underline draw on 1 hero keyword.

### Style D: 3D Emblem Turntable / Slow Ambient Rotation (Best for Luxury / Studio Heroes)
- **Gallery Reference:** `01C.gif` (1400×780, 10–30s) & `bnr.gif` (350×150, 7.2s).
- **Choreography:** Text and CTA remain completely still while **only the 3D brand logo / emblem / icon** performs a slow, hypnotic 3D rotation (`rotateY(0deg → 360deg)`) over 8–12 seconds with a soft breathing backlight.

### Style E: Logo Reveal + Long Calm Hold (Best for Gaming / Character / Illustrated Heroes)
- **Gallery Reference:** `Rouge-thread-banner-2-1.gif` (950×3430) & `One.gif` (1250×722, 10.8s).
- **Choreography:** Brand title and CTA ease smoothly into place during the first 15–20% of the loop, then **rest completely still for 75%+ of the loop** while subtle ambient background stars/particles drift gently.

### Style F: Subtle Ambient Light Drift & Single CTA Glaze (Best for Minimalist SaaS Banners)
- **Choreography:** 8–10 second loop (`80–100 frames @ 10fps`). Soft radial spotlight drifts gently across the background while a single diagonal light sheen glides across the CTA button **once** per loop, resting calmly for 6+ seconds between sweeps.

---

## 3. 4–5 Sectional Animated Thread Criteria (Mandatory When Animated Thread Is Requested)
Never render a 3000px thread as one massive 25 MB GIF, and never deliver only a single animated hero card when the user asks for an **animated thread design**. Instead, follow the **4–5 Section Animated Stack** (`1000px`–`1200px` wide):
- **Every Mandatory Pillar gets its own smooth animated slice** (`01_hero.gif`, `02_about.gif`, `03_features_or_catalog.gif`, `04_pricing_or_coupon.gif`, `05_contact.gif`) stacked seamlessly in BBCode (`bbcode-animated.txt`) + a live `forum-preview-animated.html`.
- **Smoothness Requirement:** Use `window.renderFrame(t)` (`t ∈ [0, 1)`) with real cubic-bezier & spring easing (`easeOutCubic`, `easeInOutCubic`, `easeOutBack`) at **15–20fps** (`90–120` frames for a 6.0s loop). Never choppy 1fps hard snaps!
- **Anti-Repetition Rule (10 Fresh Motion Ideas):** Never reuse the exact same animation recipe across different brands. Pick **3–5 distinct section motions** from this menu that match the brand's genre:
  1. **Magnetic Cursor & Click Ripple** *(SaaS / Shop Heroes)* — pointer arcs across cards, lifts them on proximity, clicks CTA with ripple + toast.
  2. **Glowing Progress Rail / Energy Beam** *(Process / About)* — smooth energy pulse travels along a 3-step track, lighting each milestone as it passes.
  3. **Diagonal Silk Wave Lift** *(Catalogs / Logo Walls)* — smooth diagonal shimmer & 5px lift sweeping gracefully across a multi-brand grid.
  4. **3D Perspective Card/Emblem Tilt** *(Luxury / Fintech / eSIM)* — hero card or 3D emblem gently orbits in 3D space with a slow metallic specular glint.
  5. **Kinetic Masked Headline Reveal** *(Editorial / Agency)* — crisp display lines slide smoothly out of overflow masks with staggered spring overshoot + long calm hold.
  6. **Live Telemetry / Ping / Counter Roll** *(VPS / Hosting / Game Servers)* — tabular monospace ping (`11ms → 12ms`), live uptime bar, or stock counter smoothly ticking.
  7. **Floating Bento Parallax** *(Creative Studios / AI Tools)* — asymmetric bento tiles drift gently at staggered sine phases (opposite subtle vertical offsets).
  8. **Card-Carousel Scale Spotlight** *(Pricing Tiers)* — all tiers stay legible while a smooth eased highlight glides across tiers (`scale(1.035)`).
  9. **Perforated Coupon Glaze & Pulse** *(Promos / Shops)* — soft diagonal glass glint sweeps across a discount ticket while the promo code breathes gently.
  10. **Sequential Payment-Chip / Badge Wave** *(Contact Footers)* — subtle sequential rim-glow across BTC/ETH/USDT/Card badges ending in a slow CTA button sheen.

## 4. Universal Motion Rules
- **Smooth Frame Rate:** Use `window.renderFrame(t)` with real cubic-bezier & spring easing (`easeOutCubic`, `easeInOutCubic`, `easeOutBack`) at **15–20fps** (`90–120` frames for a 6s loop) — never choppy 1fps hard snaps!
- **Pacing:** Target **6–10 seconds per full loop**.
- **Pro Scaling:** For ultra-complex After-Effects-grade video/GIF animations (kinetic typography, animated UI walkthroughs), pair this skill with **Remotion** (`remotion-dev/remotion`).
