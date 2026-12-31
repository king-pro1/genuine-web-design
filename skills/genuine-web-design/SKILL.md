---
name: genuine-web-design
description: >-
  ALWAYS use BEFORE designing, creating, building, redesigning, polishing,
  critiquing, or fixing ANY website, landing page, portfolio, resume/CV, web
  app, dashboard, storefront, clinic/restaurant/business site, blog, docs hub,
  or HTML/CSS/React/Next/Tailwind UI — even from a short one-line topic prompt.
  Analyzes what the user actually needs first, respects any requested color
  palette or auto-selects an authentic topic-specific design system, composes
  with installed companion skills, builds genuine non-AI-slop UI, and runs an
  automated anti-slop audit + visual check.
---

# Genuine Web Design (Prompt-First Anti-Slop System)

This skill is the **mandatory design gate** before building any web UI. It is
100% self-contained (zero external URLs needed when installed) and ensures
every website looks purposefully authored for its exact topic—never like a
generic purple-gradient, rounded-card, placeholder-data AI template.

Every layout archetype and token ratio is grounded in live desktop (`1440×900`)
inspections of 17 flagship sites spanning 13 categories from `urls_database.txt`
(verified Dec 2026), extended with 20+ topic-specific presets for everyday sites.

## Reference Map (Load On Demand)

- **Stage 0 Prompt Analysis:** [prompt-analyzer.md](./references/prompt-analyzer.md) — extract explicit constraints vs. open decisions, lock user palettes or derive harmonious tokens, output a tight Design Brief *before* coding.
- **Topic-Only Presets (22+ Industries):** [topic-presets.md](./references/topic-presets.md) — ready domain-authentic palettes, font pairings, hero proofs, and banned clichés when the user only gives a topic (coffee shop, gym, clinic, law firm, portfolio, CV, SaaS, fashion, etc.).
- **Layout Archetypes (12 Real Patterns):** [archetypes.md](./references/archetypes.md) — live-verified site architectures from Broadsheet Editorial to Hardware CAD to Catalog Retail.
- **Verified Tokens & Geometry:** [design-tokens.md](./references/design-tokens.md) — exact color ladders, typography pairings, header heights, borders, and radius rules.
- **Companion Skill Composition:** [companion-skills.md](./references/companion-skills.md) — auto-compose smoothly with installed skills (`accessibility`, `performance`, `vercel-react-best-practices`, `web-design-guidelines`, `seo-audit`, etc.) and optional GitHub skills.
- **Anti-Slop QA Checklist:** [anti-slop-checklist.md](./references/anti-slop-checklist.md) — concrete `slop -> genuine` audit rules.
- **Flagship Reference Index:** [curated-references.md](./references/curated-references.md) — clean Tier-1 sites across 13 categories.
- **Static Scanner:** [audit_ai_slop.py](./scripts/audit_ai_slop.py) — zero-dependency check for gradients, blur orbs, glassmorphism, AI clichés, placeholder data, reduced-motion, and `tabular-nums`.

## Core Doctrine

1. **Analyze the prompt before touching code.** Two different topics must never
   receive the same palette, font pairing, nav bar, or card skeleton.
2. **Honor explicit user palettes; invent smartly when omitted.** If the user
   specifies colors/theme/mood, build a WCAG-safe system *around* those exact
   choices. If only a topic is given, choose the closest domain system from
   [topic-presets.md](./references/topic-presets.md).
3. **Structure via hairlines, paper steps, or flat color blocks—not shadow
   soup.** Ban unmotivated neon purple/pink gradients, floating `blur(70px+)`
   orbs, and heavy nested glassmorphism.
4. **Typography carries identity.** Pair intentional voices (Editorial Serif +
   Clean Sans + Mono `tabular-nums`, Condensed Display + Neutral Body, or Tight
   Grotesk + Uppercase Mono). Never dump default single-weight sans everywhere.
5. **Lead with real, topic-specific proof.** Interactive tabs, live FX/pricing
   calculators, `FIG.` technical diagrams, clean menus/schedules, uncropped
   project plates, real printable CV layout, or direct download splits—never
   abstract blobs, spinning orbits, or fake `%` progress bars.
6. **Commit to 1–2 signature motifs, then stop.** Example: a `4px` cobalt top
   bar, `■` square section markers, `32px × 4px` heading rule, or `┌─` elbow
   figure labels.
7. **Zero invented fluff.** Never fabricate metrics, testimonials, emails, or
   client logos. Use concise, plain-English copy tailored to the real topic.

## Mandatory 6-Step Workflow

### Step 0: Analyze the Prompt & Write a Compact Design Brief
Read [prompt-analyzer.md](./references/prompt-analyzer.md). Identify:
- **Explicit constraints** (topic, user copy/data, color palette, dark/light, language, tech stack).
- **Implicit domain needs** (primary visitor action, trust model, polarity).
- **Color resolution:** Lock & harmonize user-given colors OR pick from [topic-presets.md](./references/topic-presets.md).
- **Archetype & proof:** Pick **one** primary archetype from [archetypes.md](./references/archetypes.md) and define the single strongest above-the-fold proof artifact.

### Step 1: Check & Compose Companion Skills
Glance at [companion-skills.md](./references/companion-skills.md). If relevant
skills are already installed in the current session (e.g.,
`vercel-react-best-practices`, `accessibility`, `performance`, `seo-audit`,
`schema`, `web-design-guidelines`, `motion-design-craft`), activate and apply
them **without overriding** Step 0's visual brief. If none are installed,
continue 100% standalone.

### Step 2: Lock Design Tokens & Geometry First
Read [design-tokens.md](./references/design-tokens.md) and define CSS custom
properties (or theme tokens) before building sections: `--bg`, `--surface`,
`--line`, `--ink`, `--ink-muted`, 1 `--accent` (+ hover/tint/ink contrast),
2–3 font families, `tabular-nums`, one coherent radius personality, and a
domain-fitting header height/structure.

### Step 3: Build Asymmetric, Topic-Native Sections
- Use crisp asymmetry (`2-col` split, left rail, broadsheet lead + wire, bento with custom visual per tile, sticky drawers, or ruled CV/menu tables).
- Include real, useful interactivity where appropriate (filter tabs, theme switch, calculator, `Print / Save PDF`, schedule switcher)—zero gimmicks.
- Add accessible focus rings (`:focus-visible`), `prefers-reduced-motion` handling, `||` pause controls on any looping ambient motion, and a domain-appropriate footer.

### Step 4: Static Anti-Slop Audit
Run the bundled scanner on every created or edited web file/folder:
```powershell
python "<skill-dir>/scripts/audit_ai_slop.py" <path-to-project-or-file>
```
Fix every genuine finding (and manually verify against [anti-slop-checklist.md](./references/anti-slop-checklist.md)).

### Step 5: Visual & Responsive Verification
Render and inspect both **desktop (`1440×900`)** and **mobile (`390×844`)**
when a browser/preview tool is available:
- Zero horizontal overflow, zero clipped SVGs or headings, zero console errors.
- WCAG contrast holds across light/dark modes and button states.
- Interactive controls work and touch targets are comfortable (`>= 40–44px` on mobile).
- Final gut check: *Does this look like a real, elegant, bespoke site built specifically for this topic—or could it be swapped for any random startup?* If it feels generic, sharpen the typography, proof artifact, or asymmetry before finishing.
