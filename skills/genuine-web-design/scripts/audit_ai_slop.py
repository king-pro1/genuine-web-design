#!/usr/bin/env python3
"""Static scanner for common AI-slop web design patterns.

Usage:
    python audit_ai_slop.py <path-to-project-or-file>
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

TARGET_EXTENSIONS = {
    ".html", ".htm", ".css", ".scss", ".js", ".jsx", ".ts", ".tsx",
    ".vue", ".svelte", ".astro",
}

SKIP_DIRS = {
    "node_modules", ".git", "dist", "build", ".next", ".nuxt", ".output",
    "coverage", "__pycache__", ".venv", "venv",
}

LINE_CHECKS: list[tuple[str, str, re.Pattern[str], str]] = [
    (
        "HIGH",
        "neon-purple-gradient",
        re.compile(
            r"(from-(?:purple|violet|fuchsia|indigo)-[4567]00.*via-(?:pink|purple|fuchsia)|"
            r"linear-gradient\([^)]*(?:#7c3aed|#8b5cf6|#a855f7|#6366f1)[^)]*(?:#ec4899|#f472b6|#d946ef|#a855f7))",
            re.IGNORECASE,
        ),
        "Replace cliché purple-to-pink gradient with one restrained domain-specific accent on a neutral canvas.",
    ),
    (
        "HIGH",
        "blurred-orb-blob",
        re.compile(r"blur-(?:3xl|\[(?:80|90|100|120|140|160)px\])|filter\s*:\s*blur\((?:[6-9]\d|\d{3,})px\)", re.IGNORECASE),
        "Remove floating decorative blur orbs; use real product proof, hairline grids, halftone dots, or clean negative space.",
    ),
    (
        "HIGH",
        "lorem-ipsum",
        re.compile(r"\blorem ipsum\b|\bdolor sit amet\b", re.IGNORECASE),
        "Replace placeholder Latin copy with concise, domain-specific text.",
    ),
    (
        "HIGH",
        "ai-copy-cliche",
        re.compile(
            r"\b(unlock the power of|transform your workflow|supercharge your|seamlessly integrate|"
            r"next[- ]generation platform|revolutionize the way|elevate your|in today'?s fast[- ]paced world|"
            r"all[- ]in[- ]one solution|cutting[- ]edge ai)\b",
            re.IGNORECASE,
        ),
        "Replace generic AI hype copy with concrete facts about what the product does and who it serves.",
    ),
    (
        "MEDIUM",
        "fake-placeholder-data",
        re.compile(r"\b(jane doe|john smith|acme corp|10,000\+?\s+happy\s+(?:users|customers)|99\.9%\s+customer\s+satisfaction)\b", re.IGNORECASE),
        "Replace fake vanity metrics or placeholder names with realistic domain data (or clearly label demo data).",
    ),
    (
        "MEDIUM",
        "glassmorphism-heavy",
        re.compile(r"backdrop-blur-(?:lg|xl|2xl|3xl)|backdrop-filter\s*:\s*blur\((?:1[6-9]|[2-9]\d)px\)", re.IGNORECASE),
        "Prefer crisp 1px hairline borders and tonal surface steps over heavy frosted glass cards.",
    ),
    (
        "LOW",
        "sparkle-emoji-ui",
        re.compile(r"✨\s*(?:Introducing|New|AI|Powered)", re.IGNORECASE),
        "Avoid sparkle-pill eyebrow spam; use a quiet hairline rule, square marker, or plain monospace metadata.",
    ),
]


def iter_files(root: Path) -> list[Path]:
    if root.is_file():
        return [root] if root.suffix.lower() in TARGET_EXTENSIONS else []
    files: list[Path] = []
    for path in root.rglob("*"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.is_file() and path.suffix.lower() in TARGET_EXTENSIONS:
            files.append(path)
    return sorted(files)


def scan_target(root: Path) -> tuple[list[dict[str, object]], list[str]]:
    findings: list[dict[str, object]] = []
    notes: list[str] = []
    files = iter_files(root)

    has_animation = False
    has_reduced_motion = False
    has_tabular_nums = False
    has_digits_ui = False

    for file_path in files:
        try:
            content = file_path.read_text(encoding="utf-8", errors="ignore")
        except OSError:
            continue

        if re.search(r"@keyframes|animation\s*:|animate-(?:pulse|bounce|spin|ping)", content):
            has_animation = True
        if "prefers-reduced-motion" in content or "motion-reduce:" in content:
            has_reduced_motion = True
        if "tabular-nums" in content:
            has_tabular_nums = True
        if re.search(r"(\$|₹|€|£)\d|\b\d{1,3}(?:,\d{3})+\b", content):
            has_digits_ui = True

        for line_no, line in enumerate(content.splitlines(), start=1):
            for severity, rule_id, pattern, advice in LINE_CHECKS:
                if pattern.search(line):
                    findings.append({
                        "severity": severity,
                        "rule": rule_id,
                        "file": str(file_path),
                        "line": line_no,
                        "snippet": line.strip()[:120],
                        "advice": advice,
                    })

    if has_animation and not has_reduced_motion:
        notes.append("PROJECT [MEDIUM] missing-reduced-motion: Animations detected without `prefers-reduced-motion` / `motion-reduce:` support.")
    if has_digits_ui and not has_tabular_nums:
        notes.append("PROJECT [LOW] missing-tabular-nums: Prices/large numbers detected without `tabular-nums` alignment.")

    return findings, notes


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print("Usage: python audit_ai_slop.py <path-to-project-or-file>", file=sys.stderr)
        return 2

    target = Path(argv[1]).expanduser().resolve()
    if not target.exists():
        print(f"Error: path does not exist: {target}", file=sys.stderr)
        return 2

    findings, notes = scan_target(target)
    if not findings and not notes:
        print(f"PASS: No common AI-slop tells detected in {target}")
        return 0

    for item in findings:
        print(
            f"[{item['severity']}] {item['rule']} — {item['file']}:{item['line']}\n"
            f"  Match : {item['snippet']}\n"
            f"  Fix   : {item['advice']}"
        )
    for note in notes:
        print(note)

    high_count = sum(1 for f in findings if f["severity"] == "HIGH")
    print(f"\nSummary: {len(findings)} line findings ({high_count} HIGH), {len(notes)} project notes.")
    return 1 if high_count > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
