# genuine-web-design

A self-contained **Google Antigravity Plugin & Skill** that forces every website,
landing page, portfolio, CV/resume, dashboard, storefront, and web app prompt to
pass through a **prompt-first design gate** before any UI code is written—so the
result looks genuinely authored for its specific topic instead of generic AI slop.

---

## Why This Exists

Without structured design guidance, AI coding agents default to the same
predictable median across completely unrelated industries: purple-to-pink
gradients, floating `blur(70px)` orbs, nested frosted glass cards, default `Inter`
everywhere, Lucide icons inside rounded squares, `"Unlock the power of..."` copy,
and arbitrary `%` skill bars.

`genuine-web-design` fixes that at the source:

- **Live-grounded architecture:** 12 real-world visual archetypes and exact token
  ladders distilled from live `1440×900` inspections of 17 flagship websites
  across 13 categories (`linear.app`, `stripe.com`, `anthropic.com`,
  `supabase.com`, `zerodha.com`, `razorpay.com`, `mercury.com`, `wise.com`,
  `restofworld.org`, `oxide.computer`, `brilliant.org`, `godotengine.org`,
  `flexport.com`, `my.clevelandclinic.org`, `ikea.com`, `wiz.io`, and
  `trailofbits.com`).
- **Prompt-first analysis (Stage 0):** Reads what the user explicitly asked for
  vs. left open. Locks and harmonizes any user-specified color palette/theme;
  otherwise selects from **23+ topic-specific presets**.
- **Always-on pre-build gate (`rules/AGENTS.md`):** Works automatically even on
  short one-line prompts like *"build a bakery website"*—no reference URLs
  required.
- **Companion-skill aware:** Composes cleanly with installed skills
  (`accessibility`, `performance`, `web-design-guidelines`,
  `vercel-react-best-practices`, `seo-audit`, `schema`, `motion-design-craft`)
  while remaining **100% standalone**.
- **Zero-dependency anti-slop scanner:** Includes `audit_ai_slop.py` to catch
  common AI-slop tells automatically before shipping.

---

## Quick Install

### Global Antigravity Plugin (Recommended)

**macOS / Linux:**
```bash
git clone https://github.com/king-pro1/genuine-web-design.git ~/.gemini/config/plugins/genuine-web-design
```

**Windows (PowerShell):**
```powershell
git clone https://github.com/king-pro1/genuine-web-design.git "$env:USERPROFILE\.gemini\config\plugins\genuine-web-design"
```

See [INSTALL.md](./INSTALL.md) for per-project installs, standalone skill-only
setup, updates, and troubleshooting.

---

## How It Works (Mandatory 6-Step Gate)

```text
Any web/UI prompt
   │
   ▼
rules/AGENTS.md  (always-on pre-build gate, 1.8 KB)
   │
   ▼
Stage 0: Prompt Analyzer  (references/prompt-analyzer.md)
   ├── User gave a palette/theme?  → Lock & harmonize around user colors (WCAG AA)
   └── Only a topic given?         → Auto-select from 23+ presets (topic-presets.md)
   │
   ▼
Pick 1 Archetype (archetypes.md) + Tokens & Geometry (design-tokens.md)
   │
   ▼
Compose Installed Companion Skills (companion-skills.md) — or run standalone
   │
   ▼
Build Asymmetric, Topic-Native UI (real product proof, zero fabricated data)
   │
   ▼
Audit (audit_ai_slop.py + anti-slop-checklist.md) + Visual QA (1440×900 & 390×844)
```

---

## Repository Structure

```text
genuine-web-design/
├── plugin.json                                     # Antigravity plugin manifest
├── rules/
│   └── AGENTS.md                                   # Always-on pre-build gate rule
├── skills/
│   └── genuine-web-design/
│       ├── SKILL.md                                # Core 6-step instruction set
│       ├── references/
│       │   ├── prompt-analyzer.md                  # Stage 0 Prompt-to-Design-Brief engine
│       │   ├── topic-presets.md                    # 23+ industry palettes, fonts & banned clichés
│       │   ├── archetypes.md                       # 12 live-verified layout archetypes
│       │   ├── design-tokens.md                    # Verified colors, typography & radius specs
│       │   ├── companion-skills.md                 # Ecosystem & optional GitHub skill matrix
│       │   ├── anti-slop-checklist.md              # Detection & fix checklist
│       │   └── curated-references.md               # Tier-1 benchmark index (13 categories)
│       └── scripts/
│           └── audit_ai_slop.py                    # Zero-dependency static slop scanner
├── INSTALL.md                                      # Detailed install & update instructions
├── LICENSE                                         # MIT License
└── README.md
```

---

## Usage Examples

Just prompt Antigravity naturally—the plugin handles routing automatically:

- **Topic only (auto-palette):** `"Create a website for a specialty coffee roastery with menu and hours"`
- **User-locked palette:** `"Build a fintech landing page using deep navy #0F2137 and warm gold #C89B3C"`
- **De-slop an existing site:** `"Fix this HTML resume so it looks like a genuine printable CV instead of AI slop"`
- **Run the static scanner directly:**
  ```bash
  python skills/genuine-web-design/scripts/audit_ai_slop.py path/to/site
  ```
  Flags neon purple-pink gradients, floating blurred orbs, heavy glassmorphism,
  `Lorem ipsum`, AI marketing clichés, fake placeholder data, sparkle-pill spam,
  missing `prefers-reduced-motion`, and missing `tabular-nums`.

---

## Optional Companion Skills

Works 100% standalone. Pairs smoothly with:
- Local/official Antigravity skills: `accessibility`, `performance`, `web-design-guidelines`, `vercel-react-best-practices`, `seo-audit`, `schema`, `motion-design-craft`, `chrome-devtools`
- Community GitHub `SKILL.md` skills: `anthropics/skills` (`frontend-design`), `pbakaus/impeccable`, `LeoStehlik/no-slop-ui`, `samber/cc-skills` (`frontend-design-deslop`), `github/awesome-copilot` (`anti-ui-slop`)

---

## License

MIT © 2026 [Abhinav Hemram / AppIconics](https://github.com/king-pro1)
