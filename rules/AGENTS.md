# Mandatory Web Design Gate (`genuine-web-design`)

Whenever the user asks to create, design, build, redesign, polish, critique, or
fix **any** website, landing page, portfolio, resume/CV, web app, dashboard,
storefront, blog, docs site, or HTML/CSS/JS/React/Next/Tailwind UI — even from
a short one-line topic prompt with no references or color palette:

1. **Activate `genuine-web-design` BEFORE writing any UI code.** Read its
   `SKILL.md` and run **Stage 0 Prompt Analysis** (`references/prompt-analyzer.md`)
   first so the design is tailored strictly to what the user asked for.
2. **Color & style resolution:**
   - If the user specified a color palette, theme, dark/light mode, or style
     reference, **lock and harmonize around their exact choices**.
   - If the user gave only a topic (no palette), select an authentic,
     topic-specific system from `references/topic-presets.md` and an archetype
     from `references/archetypes.md`. Never reuse a generic SaaS purple-gradient
     template across different industries.
3. **Compose installed companion skills cleanly** (`references/companion-skills.md`):
   if skills such as `accessibility`, `performance`, `web-design-guidelines`,
   `vercel-react-best-practices`, `seo-audit`, `schema`, or
   `motion-design-craft` are installed, layer them in without overriding the
   chosen visual brief.
4. **Never fabricate data** (no fake metrics, fake testimonials, `Lorem ipsum`,
   or arbitrary `%` skill bars) and **never default to AI slop** (neon
   purple-pink gradients, floating blur orbs, heavy nested glassmorphism,
   uniform default sans everywhere, sparkle-pill spam).
5. **Verify before finishing:** run `scripts/audit_ai_slop.py` on the generated
   files and visually verify desktop (`1440×900`) and mobile (`390×844`) when
   browser preview tools are available.
