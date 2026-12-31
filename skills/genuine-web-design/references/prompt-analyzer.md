# Prompt-to-Design-Brief Analyzer (Stage 0)

Run this analysis **before** writing a single line of HTML, CSS, JSX, or
component code—even when the user sends a short one-line prompt like
*"make a website for a coffee shop"* or *"build me a SaaS landing page"*.

Never jump straight into coding with statistical default colors, fonts, or
card layouts.

---

## 1. Extract What the User Actually Specified vs. Left Open

Read the prompt and separate every signal into two buckets:

### Bucket A — Explicit Constraints (Honor 100%, Never Override)
- **Topic / product / person:** exact name, brand, role, industry, offering.
- **Provided content:** copy, projects, prices, links, contact info, language (e.g., Hindi/English/bilingual). Never invent fake metrics, testimonials, emails, or client names to fill space.
- **Explicit color palette or theme:** hex codes, named colors (*"navy and gold"*, *"black and emerald"*, *"pastel cream"*, *"light mode"*, *"dark mode"*).
- **Explicit style references:** (*"editorial"*, *"minimal"*, *"brutalist"*, *"warm"*, *"like Stripe"*, *"printable CV"*).
- **Technical constraints:** single-file HTML, React/Next.js, Tailwind, responsive targets, interactive widgets, print stylesheet.

### Bucket B — Implicit Decisions (Infer From Domain & Intent)
When the user only gives a **topic** and leaves aesthetics open:
1. **Primary visitor job:** What is the #1 thing a real visitor came to do?
   - Evaluate & buy/book -> clarity, pricing/menu, real proof, calm decisive CTA.
   - Read / research / verify trust -> editorial hierarchy, readable measure (`60–72ch`), high contrast, restrained links.
   - Try / install / inspect tech -> real UI/CLI/API/diagram proof, version/release clarity, crisp navigation.
   - Hire / contact a person -> identity, real body of work with artifact previews, honest capabilities (no fake `%` bars).
2. **Trust model & polarity:** Choose Light Mode by default for food/hospitality, healthcare, retail, editorial, education, legal, real estate, finance trust, and printable CVs. Choose Dark Mode only when the domain genuinely thrives on it (precision dev tools, hardware/CAD, gaming/audio studios, dark research archives, cinema/photo showcases).
3. **Topic-specific design system:** Look up the closest match in [topic-presets.md](./topic-presets.md) and structural archetype in [archetypes.md](./archetypes.md).

---

## 2. Color Theme Resolution Rules

### Case 1: User Gave a Color Palette / Theme
**Lock the user's colors first.** Derive the supporting system mathematically around them so it looks cohesive, expensive, and accessible—never muddy or garish:
- **Canvas (`--bg`):** Neutral off-white (`#FAF9F5` / `#FFFFFF` / `#F6F6F4`) for light mode or deep matte neutral (`#0E1011` / `#111111`) for dark mode—tinted very subtly (`2–4%`) toward the user's hue. Never flood the whole page with raw saturated primary color (except deliberate flat color-block sections like `wise.com`).
- **Surface step (`--surface`):** `3–6%` darker (light mode) or `4–7%` lighter (dark mode) than `--bg`.
- **Hairline border (`--line`):** Low-alpha ink (`rgba(..., 0.12–0.16)`).
- **Primary & muted ink:** Verify WCAG AA contrast (`>= 4.5:1` for body copy, `>= 3:1` for large headings and UI controls).
- **User accent (`--accent`):** Reserved strictly for primary CTAs, active tabs, key links, and 1–2 small signature markers—not pasted onto every headline and card border.
- **Hover & tint:** Slightly deepened/brightened accent for hover; `6–10%` alpha tint for subtle active highlights.

### Case 2: User Gave Only a Topic (No Palette Specified)
Pull an authentic, domain-matched system from [topic-presets.md](./topic-presets.md) (and fine-tune surface/border ratios from [design-tokens.md](./design-tokens.md)). Ensure **two unrelated topics never produce the same palette, font pairing, or layout skeleton.**

---

## 3. Output the Compact Design Brief (Before Coding)

Keep this brief tight (**6–10 lines**, shown concisely or worked out before editing files):

```text
DESIGN BRIEF
- Topic & Goal    : <who/what + #1 visitor action>
- User Constraints: <explicit palette / theme / stack / language / content — or "none given">
- Archetype       : <1 primary archetype from archetypes.md>
- Palette & Mode  : <Light/Dark · bg / surface / line / ink / 1 accent (user-locked OR topic preset)>
- Typography      : <display voice + body voice + mono/tabular-nums>
- Geometry & Nav  : <radius personality (0px / 2-4px / 12px / pill) + nav height/pattern>
- Hero Proof      : <real artifact/utility shown above the fold — zero decorative blobs>
- Signature Motif : <1–2 unmistakable touches only>
- Red Lines       : <2–3 specific clichés banned for THIS exact domain>
- Companion Skills: <active installed skills being composed, or "standalone">
```

Only after this brief is locked should you write HTML, CSS, or components.
