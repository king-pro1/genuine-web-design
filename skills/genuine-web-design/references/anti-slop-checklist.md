# Anti-Slop Detection & Fix Checklist

Use this checklist before shipping any webpage, landing page, or redesign.
Every "AI Slop" tell below was absent from the 17 flagship websites audited
in live browsers—replace each one with the domain-authentic fix.

---

## 1. Layout & Architecture Tells
- [ ] **No cookie-cutter "Centered Hero -> 3 Icon Cards -> 3 Pricing Tiers -> Testimonial Carousel -> Gradient CTA" flow.**
  - *Fix:* Pick an archetype from [archetypes.md](./archetypes.md) with real asymmetry (e.g., 2-col unequal split, 3-col newsroom wire + lead + stack, left vertical rail, bento grid with custom visual per tile, or sticky stacking drawers).
- [ ] **No identical Lucide/Feather icons trapped inside tinted rounded squares above 3 equal paragraphs.**
  - *Fix:* Use custom domain diagrams, real UI fragments, product screenshots, tabular comparisons, dot-matrix/pixel icons (`trailofbits.com`), or pure typographic pillars with hairlines (`zerodha.com`).
- [ ] **No single template forced across unrelated industries.**
  - *Fix:* Hospitals, newspapers, open-source engines, retail stores, and SaaS dashboards must have visibly different navbars, densities, heroes, and footers.

## 2. Color, Surface & Depth Tells
- [ ] **No unmotivated neon purple/indigo-to-pink gradients (`#7C3AED -> #EC4899` / `#6366F1 -> #A855F7`).**
  - *Fix:* Commit to **one** domain-specific primary accent on a restrained neutral canvas (warm paper, crisp white, matte obsidian, or signature flat color block).
- [ ] **No heavy glowing `box-shadow` stacks or nested glassmorphism (`backdrop-blur` cards on top of rainbow blobs).**
  - *Fix:* Separate layers with `1px` hairline structural borders, tonal surface steps (`#FAF9F5 -> #F0EEE6`), or flat color-blocking.
- [ ] **No dark mode autopilot.**
  - *Fix:* Default to light mode for editorial, healthcare, retail, institutional finance, education, and trust-first sites unless the product genuinely benefits from dark mode (CAD/hardware, dev console, precision studio, research archive).
- [ ] **No floating decorative blurred orbs (`filter: blur(120px)`) substituting for art direction.**
  - *Fix:* Use real photography, product UI, halftone dot matrices, subtle architectural grid lines, or clean negative space.

## 3. Hero & Visual Proof Tells
- [ ] **No generic abstract SVG swirl, 3D sphere, or stock-AI illustration as the hero visual.**
  - *Fix:* Show authentic product proof: interactive tabbed widget (`linear.app`), live FX/ROI calculator (`wise.com`), realistic OS preview (`flexport.com`), CLI+hardware trace (`oxide.computer`), fanned interactive puzzle cards (`brilliant.org`), CAD/wireframe bento (`supabase.com`), or direct version download split (`godotengine.org`).
- [ ] **No mandatory double-pill CTA clutter when the brand warrants calm authority.**
  - *Fix:* One decisive CTA (or quiet underlined links / zero hero CTAs for high-trust editorial labs like `anthropic.com`).
- [ ] **No eyebrow pill spam (`✨ Introducing AI-Powered v2.0` floating above every heading).**
  - *Fix:* Use a quiet `1px` hairline rule, a `32px × 4px` accent bar, a tiny `■` square marker, a live factual counter, or plain uppercase monospace metadata.

## 4. Typography Tells
- [ ] **No single default font at uniform weights across display, body, and metadata.**
  - *Fix:* Pair voices intentionally and contrast scale + tracking + weight (`tabular-nums` for numbers/prices/tables, tight negative tracking on large display headings, crisp metadata size/case contrast).
- [ ] **No walls of uniform 16px `#9CA3AF` low-contrast copy.**
  - *Fix:* Hit WCAG AA (`>= 4.5:1` body, `>= 3:1` large display). Use light/regular airy lead prose or high-contrast dark/off-white primary ink.
- [ ] **No awkward orphan words or stretched full-width lines.**
  - *Fix:* Cap reading paragraphs at `~60–72ch` (`max-w-prose`) and use `text-wrap: balance` on display headings.

## 5. Copy & Data Realism Tells
- [ ] **No AI marketing clichés:** ban `"Unlock the power of"`, `"Transform your workflow"`, `"Supercharge"`, `"Seamlessly"`, `"Next-generation"`, `"Elevate your"`, `"Cutting-edge"`, `"Revolutionize"`, `"In today's fast-paced world"`, `"Delve"`.
  - *Fix:* State plainly what the product does, who uses it, and concrete mechanics/specs (`"Online platform to invest in stocks, IPOs, derivatives, mutual funds, ETFs, bonds, and more."`).
- [ ] **No fake placeholder names or round vanity metrics:** ban `"Jane Doe"`, `"John Smith"`, `"Acme Corp"`, `"10,000+ Happy Users"`, `"99.9% Customer Satisfaction"`, `"Lorem ipsum"`.
  - *Fix:* Use realistic fractional numbers, plausible schema types (`created_at timestamptz`), concrete operational counts, dated changelogs/audits, and real-sounding edge details (clearly marked as sample/demo data if illustrative).
- [ ] **No fabricated testimonials or fake G2/trust badges.**
  - *Fix:* Omit testimonial sections completely if real quotes don't exist (`zerodha.com` style), or clearly anchor real disclosures (e.g., regulatory, license, accessibility, open-source status).

## 6. Motion, Accessibility & Footer Tells
- [ ] **No unpausable auto-playing ambient videos, canvas animations, or ticker marquees.**
  - *Fix:* Add a visible `||` pause toggle (`clevelandclinic.org`, `mercury.com`, `flexport.com`) and honor `prefers-reduced-motion: reduce`.
- [ ] **No throwaway 4-link generic footer.**
  - *Fix:* Match domain weight—statutory/regulatory disclosures and calculators for fintech, release/contributor/sponsor links for OSS, archive links/legal for research, multi-column directory + compliance seals for enterprise.
- [ ] **No missing mobile polish.**
  - *Fix:* Check `390×844` for horizontal overflow, nav collapse, readable H1 wrapping, touch target sizes (`>= 44×44px`), and hero proof stacking.
