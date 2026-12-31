# Verified Design Tokens & Typography Reference

Real colors, surfaces, borders, radii, header heights, and font pairings observed
directly from live `1440×900` inspections (Dec 2026). Use these as **structural
starting ratios**, not blind copy-paste branding—always adapt the accent hue to
the user's brand while preserving contrast and restraint.

---

## 1. Verified Color Systems by Archetype

| Archetype (Ref) | Polarity | Canvas | Elevated Surface | Border / Rule | Primary Ink | Muted Ink | Primary Accent |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **Obsidian Studio** (`linear.app`) | Dark | `#08090A` | `#0F1012–#141517` | `rgba(255,255,255,0.08–0.12)` | `#F7F8F8` | `#8A8F98` | `#FFFFFF` pills (subtle indigo `#6366F1` status only) |
| **Blueprint Enterprise** (`stripe.com`) | Light + Navy band | `#FFFFFF` | `#F6F9FC` | `#E6EBF1` | `#0A2540` | `#425466` | `#635BFF` (dark band `#0A2540`) |
| **Friendly Security SaaS** (`wiz.io`) | Light | `#FFFFFF` | `#F5F7FF` / `#FDF2FA` | `#CBD5E1` / `#E5E7EB` | `#1E293B` | `#4B5563` | `#0057FF` |
| **Warm Literary** (`anthropic.com`) | Light | `#FAF9F5` | `#F0EEE6` / `#EBE8DF` | `rgba(20,20,19,0.12–0.18)` | `#141413` | `#5E5D59` | `#141413` (dark footer `#141413`) |
| **Technical Bento** (`supabase.com`) | Dark | `#121212` | `#171717–#1C1C1C` | `#2E2E2E` | `#EDEDED` | `#898989` | `#3ECF8E` (deep fill `#006239`) |
| **Swiss Research Archive** (`trailofbits.com`) | Dark | `#111111` | `#181818` | `#2A2A2A` | `#F2F2F2` | `#9CA3AF` | `#E11D48` / `#EF4444` (tiny markers only) |
| **Hardware CAD** (`oxide.computer`) | Dark | `#080E10` | `#111719` | `#242D30` | `#F0F4F4` | `#8E9BA0` | `#48D597` / `#28C780` |
| **Anti-Hype Utility** (`zerodha.com`) | Light | `#FFFFFF` | `#FAFAFB` / `#FBFBFB` | `#EEEEEE` | `#424242` | `#666666` / `#9B9B9B` | `#387ED1` |
| **Kinetic Color-Block** (`wise.com`) | Light + Block | `#9FE870` / `#FFFFFF` | `#F2F5F7` / `#EDEFEC` | `#E5E7EB` | `#163300` / `#0E0F0C` | `#454745` | `#163300` on `#9FE870` (+ `#BCEAE7` badges) |
| **Dark-Light Hybrid** (`mercury.com`) | Dark ↔ Light | `#0D0E15` / `#FFFFFF` | `#1A1B26` / `#F7F8FA` | `rgba(255,255,255,0.12)` | `#F4F5F7` / `#14151E` | `#8B8FA3` | `#5367FF` |
| **Founder SaaS** (`razorpay.com`) | Light | `#F4F8FF` | `#FFFFFF` | `#E2E8F0` | `#0D1B2A` | `#5E6C84` | `#3395FF` / `#2962FF` (+ `#22C55E` active tab) |
| **Enterprise OS** (`flexport.com`) | Dark → Light | `#000000` / `#FFFFFF` | `#F5F5F5` | `#E5E5E5` | `#000000` / `#FFFFFF` | `#525252` | `oklch(49.09% .2282 268.61)` (`~#3248F5`) |
| **Warm Tactile Edtech** (`brilliant.org`) | Light | `#F7F5F0` | `#FFFFFF` / `#F0EBE1` | `#E5E2DC` | `#171717` | `#666666` | `#22C55E` |
| **Digital Broadsheet** (`restofworld.org`) | Light | `#FFFFFF` | `#FFFFFF` | `#E5E5E5` | `#000000` | `#595959` | `#242EF7` |
| **Clinical Authority** (`clevelandclinic.org`) | Light | `#FFFFFF` | `#F5F5F5` | Borderless / `#E5E7EB` | `#262626` | `#595959` | `#0078BF` (+ `#00843D` secondary) |
| **Catalog Bento Retail** (`ikea.com`) | Light | `#FFFFFF` | `#F5F5F5` | `#111111` (active pill) | `#111111` | `#484848` / `#767676` | `#0058A3` / `#FFDB00` / `#CC0008` (sale) |
| **Open-Source Hub** (`godotengine.org`) | Dark Slate | `#25282C` | `#2F3338` / `#343B4E` | Low-contrast step | `#FFFFFF` | `#9CA3AF` | `#478CBF` (+ `#E85D75` Donate) |

### Key Palette Takeaways
- **11 of 17 flagship sites use Light Mode as primary canvas** (or alternate dark + light bands). Do not default to dark mode automatically just because a product involves software or AI.
- **Zero generic neon-purple gradients** (`#7C3AED -> #EC4899`) appeared as the primary system on any inspected flagship.
- **Use tonal paper steps or hairline rules** instead of tinted glow halos.

---

## 2. Typography Pairing Recipes

Never drop raw default `Inter` across headings, body, prices, and badges with no contrast in voice or scale.

| Mood / Archetype | Display / H1 Voice | Body Voice | Metadata / Numbers Voice |
| :--- | :--- | :--- | :--- |
| **Editorial / AI Lab** | Geometric Sans (bold, tight) inline with Literary Serif | Clean humanist sans / serif | Uppercase tracked sans (`0.06–0.1em`) |
| **Broadsheet / Media** | Tight neo-grotesk (`-0.025em`) | High-contrast editorial serif (decks) | Uppercase tracked micro-sans (`11px`, `5 MIN READ`) |
| **Enterprise OS / Logistics** | Tight architectural grotesk (e.g., `Zalando Sans`, `Inter Tight`) | Neutral clean sans | `Roboto Mono` uppercase eyebrows + `font-variant-numeric: tabular-nums` |
| **Hardware / Research Archive** | Tight geometric sans (`-0.03em`) | Crisp sans (`1.55` line-height) | Uppercase monospace (`2026-12`, `AUDIT`, `FIG. 1`, `⌘K`) |
| **Kinetic Consumer Fintech** | Ultra-bold condensed uppercase display | Clean neutral sans | `tabular-nums` on rates, fees, dates |
| **Warm Tactile Edtech** | Slab-serif / warm editorial display | Friendly humanist sans | Rounded tabular counters |
| **Clinical / Institutional** | Heavy tight sans (`700`) | Light-weight (`300–400`), airy lead copy | Crisp sans labels + phone/location clarity |
| **Founder / Expressive SaaS** | `Inter Tight` + `Instrument Serif` accent | Neutral sans | Dot-matrix / mono accent (`Doto`, monospace) for micro-tags |

---

## 3. Header Height, Radius & Border Vocabulary

Pick **one** coherent physical geometry for the whole page:

| Geometry System | Header Style | Buttons | Cards / Media | Dividers | Example |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Brutalist / Broadsheet** | `120–124px` dual-tier masthead | `0px` sharp | `0px` sharp | `1px` full-width hairlines | `restofworld.org`, `flexport.com` |
| **Precision Archive / CAD** | `60px` top mono bar OR `104px` left vertical rail | `2–4px` crisp | `2–4px` | `1px` structural grid | `trailofbits.com`, `oxide.computer` |
| **Quiet Utility** | `64.5px` single sticky bar | `3px` rectangular | `0–4px` flat | `1px` `#EEEEEE` | `zerodha.com` |
| **Technical Bento** | `57px` tight sticky bar | `6–8px` compact | `12px` bento tiles | `1px` subtle dark border | `supabase.com` |
| **Paper / Tactile Pill** | `55px` floating pill OR `84px` pill bar | `9999px` full pill | `16–24px` rounded | Tonal surface shift + soft border | `anthropic.com`, `brilliant.org`, `wise.com` |
| **Catalog Retail** | `138px` 3-band (ticker + search + chip strip) | `9999px` pills / circular cart | `0–8px` tight `12–16px` gutter | `#F5F5F5` pills + `1.5px` `#111111` active | `ikea.com` |

### Baseline Spacing & CSS Starter Pattern
```css
:root {
  /* Replace values with your chosen archetype row above */
  --bg: #FAF9F5;
  --surface: #F0EEE6;
  --border: rgba(20, 20, 19, 0.14);
  --ink: #141413;
  --ink-muted: #5E5D59;
  --accent: #141413;

  --radius-btn: 9999px;
  --radius-card: 16px;
  --font-display: "Fraunces", Georgia, serif;
  --font-body: "Plus Jakarta Sans", system-ui, sans-serif;
  --font-mono: "IBM Plex Mono", ui-monospace, monospace;
}

.tabular {
  font-variant-numeric: tabular-nums;
}

@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.01ms !important;
    transition-duration: 0.01ms !important;
    scroll-behavior: auto !important;
  }
}
```
