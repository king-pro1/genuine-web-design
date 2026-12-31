# Companion Skills & Ecosystem Composition Matrix

`genuine-web-design` works **100% standalone** with zero external installs.
When other complementary skills are already installed in the user's Antigravity
environment, compose them seamlessly instead of duplicating or ignoring them.

---

## 1. Local / Built-In Skills to Auto-Compose (Check Available Skills First)

| Trigger / Situation | Companion Skill (if installed) | How to Combine |
| :--- | :--- | :--- |
| React / Next.js web app | `vercel-react-best-practices` | Run `genuine-web-design` **first** for Design Brief & visual system, then follow React/Next.js rendering & bundle guidelines during implementation. |
| Accessibility matters (forms, modals, public portals, contrast, keyboard) | `accessibility` / `a11y-debugging` | Apply WCAG 2.2 checks (`>= 4.5:1` contrast, focus rings, ARIA, landmarks, `prefers-reduced-motion`, touch targets) after layout build. |
| General UI polish / UX review | `web-design-guidelines` | Run as a second review lens alongside [anti-slop-checklist.md](./anti-slop-checklist.md). |
| Public marketing site / load speed / LCP / CLS | `performance` / `core-web-vitals` | Keep hero images crisp & sized, prevent layout shift, load only the 2–3 Google Font weights actually used. |
| Search visibility, landing pages, business/local sites | `seo-audit` / `schema` / `programmatic-seo` | Add accurate `<title>`, meta description, semantic heading hierarchy (`h1 -> h2 -> h3`), and valid JSON-LD schema where relevant. |
| Rich bespoke motion choreography | `motion-design-craft` | Keep motion intentional, purposeful, pausable, and under `prefers-reduced-motion`—never decorative spinning orbits. |
| Live browser verification / LCP profiling | `chrome-devtools` / `debug-optimize-lcp` | Inspect computed styles, contrast, overflow, and console errors on real desktop (`1440×900`) and mobile (`390×844`) viewports. |

---

## 2. Optional Community / GitHub Skills (Inspiration & Optional Pairing)

These public GitHub `SKILL.md` skills complement `genuine-web-design` if a user
chooses to install them separately (never required at runtime and never fetch
untrusted code automatically):

- **`anthropics/skills` (`frontend-design`)** — Strong creative-direction framing that pushes agents to pick an unmistakable aesthetic personality before coding.
- **`pbakaus/impeccable`** — Production-grade UI/UX polish and accessibility refinement workflow.
- **`LeoStehlik/no-slop-ui`** — High-density rules specifically for operational dashboards, tables, and forms.
- **`samber/cc-skills` (`frontend-design-deslop`)** — Strategy-first deslop workflow emphasizing `OKLCH` palettes and explicit design tokens.
- **`github/awesome-copilot` (`anti-ui-slop`)** — Grounding UI layouts in real product screens rather than abstract placeholder boxes.

## Composition Rule (Strict Precedence)
1. **User's explicit prompt requirements** (palette, brand, copy, stack, language) always win.
2. **Stage 0 Prompt Analyzer (`genuine-web-design`)** locks the Design Brief, archetype, tokens, and hero proof *before* writing code.
3. **Companion engineering/QA skills** (`accessibility`, `performance`, `vercel-react-best-practices`, `seo-audit`, `web-design-guidelines`) refine implementation quality and verification **without overriding the chosen visual archetype**.
