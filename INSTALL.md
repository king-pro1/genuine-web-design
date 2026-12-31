# Installation Guide — `genuine-web-design`

You can install `genuine-web-design` as either a **Full Antigravity Plugin**
(recommended — includes the automatic pre-build gate rule `rules/AGENTS.md`) or
as a **Standalone Skill**.

---

## Option 1: Full Antigravity Plugin (Recommended)

Because this repository places `plugin.json`, `rules/AGENTS.md`, and
`skills/genuine-web-design/` directly at the root, **one `git clone` installs
everything cleanly**.

### Global Install (Active Across Every Project on Your Machine)

**macOS / Linux:**
```bash
git clone https://github.com/king-pro1/genuine-web-design.git ~/.gemini/config/plugins/genuine-web-design
```

**Windows (PowerShell):**
```powershell
git clone https://github.com/king-pro1/genuine-web-design.git "$env:USERPROFILE\.gemini\config\plugins\genuine-web-design"
```

### Per-Project Install (Share With Your Team via Git)

Run inside your project root:
```bash
git clone https://github.com/king-pro1/genuine-web-design.git .agents/plugins/genuine-web-design
```

> If your project already uses Git, copy the folder instead of leaving a nested `.git` directory, or add it as a git submodule.

---

## Option 2: Standalone Skill Only

If you only want the on-demand skill (without the always-on `rules/AGENTS.md`
gate), copy `skills/genuine-web-design/` into:

- **Global:** `~/.gemini/config/skills/genuine-web-design/` (Windows: `%USERPROFILE%\.gemini\config\skills\genuine-web-design\`)
- **Per-Project:** `<your-project>/.agents/skills/genuine-web-design/`

---

## Verify Installation

1. Start a new Antigravity conversation and send any web design prompt—even a one-liner like:
   - `"Make a landing page for a specialty coffee shop in Bengaluru"`
   - `"Build a minimal developer portfolio for a Rust engineer"`
   - `"Redesign this SaaS pricing page using navy and warm cream"`
2. Confirm the agent produces a compact **Design Brief** (archetype, palette, typography, hero proof, banned clichés) *before* writing HTML/CSS/React code.
3. Run the bundled static anti-slop scanner manually anytime:
   ```bash
   python skills/genuine-web-design/scripts/audit_ai_slop.py path/to/your/project
   ```

---

## Updating

```bash
cd ~/.gemini/config/plugins/genuine-web-design
git pull
```

## Troubleshooting

- **Skill not triggering automatically?** Verify you installed the **full plugin** (`plugin.json` + `rules/AGENTS.md` + `skills/genuine-web-design/`) rather than dropping a nested extra folder (e.g., avoid `plugins/genuine-web-design/genuine-web-design/plugin.json`).
- **Duplicate skill warning?** Remove any older standalone copy at `~/.gemini/config/skills/genuine-web-design/` once the full plugin is installed.
- **Python scanner:** Requires Python 3.8+. Zero third-party packages needed.
