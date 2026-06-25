#!/usr/bin/env python3
"""Estimate selectively loaded ux-optimization context using standard library only."""

from __future__ import annotations

import math
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
COMMANDS = {
    "init": ("references/playbook-design.md",),
    "audit": (
        "references/design-read-and-dials.md",
        "references/severity-rubric.md",
        "references/playbook-diagnose.md",
        "references/scenario-checklists.md#selected",
    ),
    "critique": (
        "references/design-read-and-dials.md",
        "references/playbook-diagnose.md",
        "references/visual-anti-slop.md",
    ),
    "polish": (
        "references/playbook-engineering.md",
        "references/implementation-basics.md",
        "references/recovery-points.md",
    ),
    "redesign": (
        "references/playbook-engineering.md",
        "references/implementation-basics.md",
        "references/recovery-points.md",
    ),
    "clarify": ("references/playbook-design.md", "references/scenario-checklists.md#selected"),
    "layout": ("references/playbook-design.md", "references/visual-anti-slop.md"),
    "form": (
        "references/design-read-and-dials.md",
        "references/playbook-design.md",
        "references/scenario-checklists.md#selected",
    ),
    "onboard": (
        "references/design-read-and-dials.md",
        "references/playbook-design.md",
        "references/scenario-checklists.md#selected",
    ),
    "harden": (
        "references/design-read-and-dials.md",
        "references/playbook-diagnose.md",
        "references/verification-evidence.md",
        "references/scenario-checklists.md#selected",
    ),
    "adapt": (
        "references/design-read-and-dials.md",
        "references/playbook-design.md",
        "references/scenario-checklists.md#selected",
    ),
    "taste": (
        "references/design-read-and-dials.md",
        "references/playbook-design.md",
        "references/visual-anti-slop.md",
    ),
    "repair": (
        "references/playbook-engineering.md",
        "references/implementation-basics.md",
        "references/recovery-points.md",
        "references/verification-evidence.md",
    ),
    "verify": (
        "references/playbook-diagnose.md",
        "references/verification-evidence.md",
    ),
}
MODES = {"quick": 3000, "full": 4800, "delta": 2000, "verify-only": 2000}
VISUAL_DEPTHS = {"off", "standard", "deep"}
DEFAULT_VISUAL_DEPTH = {
    "init": "deep",
    "audit": "off",
    "critique": "standard",
    "polish": "standard",
    "redesign": "deep",
    "layout": "deep",
    "taste": "deep",
}
VISUAL_REFERENCE = "references/visual-direction-and-art-direction.md"
COMPANION_SKILL = "companion-skills/ux-visual-directions/SKILL.md"


def text(relative: str) -> str:
    return (ROOT / relative).read_text(encoding="utf-8-sig")


def word_count(value: str) -> int:
    return len(re.findall(r"\b[\w'-]+\b", value))


def selected_scenario_words() -> int:
    content = text("references/scenario-checklists.md")
    universal = re.search(
        r"^## Universal\s*$([\s\S]*?)(?=^## |\Z)", content, re.M
    )
    sections = re.findall(r"^## (?!Universal)(.+?)\s*$([\s\S]*?)(?=^## |\Z)", content, re.M)
    universal_words = word_count(universal.group(0)) if universal else 0
    largest = max((word_count(body) for _, body in sections), default=0)
    return universal_words + largest


def route(command: str, mode: str, visual_depth: str) -> list[str]:
    if mode == "quick":
        return ["SKILL.md"]
    if mode == "delta":
        if command == "verify":
            return list(COMMANDS["verify"])
        if command == "repair":
            return list(COMMANDS["repair"])
        playbook = (
            "references/playbook-engineering.md"
            if command in {"polish", "redesign"}
            else "references/playbook-diagnose.md"
            if command in {"audit", "critique", "harden"}
            else "references/playbook-design.md"
        )
        files = [playbook, "references/verification-evidence.md"]
        if visual_depth == "standard" and command not in {"repair", "verify"}:
            files.append(VISUAL_REFERENCE)
        if visual_depth == "deep" and command not in {"repair", "verify"}:
            files.append(COMPANION_SKILL)
        return files
    if mode == "verify-only":
        return list(COMMANDS["verify"])
    files = ["SKILL.md", *COMMANDS[command]]
    if visual_depth == "standard" and command not in {"repair", "verify"}:
        files.append(VISUAL_REFERENCE)
    if visual_depth == "deep" and command not in {"repair", "verify"}:
        files.append(COMPANION_SKILL)
    return list(dict.fromkeys(files))


def main() -> int:
    if len(sys.argv) not in {3, 4}:
        print("usage: estimate_context.py <command> <quick|full|delta|verify-only> [off|standard|deep]")
        return 2
    command, mode = sys.argv[1].lower(), sys.argv[2].lower()
    if command not in COMMANDS:
        print(f"unknown command: {command}")
        return 2
    if mode not in MODES:
        print(f"unknown mode: {mode}")
        return 2
    visual_depth = (
        sys.argv[3].lower()
        if len(sys.argv) == 4
        else DEFAULT_VISUAL_DEPTH.get(command, "off")
    )
    if visual_depth not in VISUAL_DEPTHS:
        print(f"unknown visual depth: {visual_depth}")
        return 2
    if command in {"repair", "verify"} or mode in {"quick", "verify-only"}:
        visual_depth = "off"

    files = route(command, mode, visual_depth)
    total_words = 0
    rows: list[tuple[str, int]] = []
    for item in files:
        if item.endswith("#selected"):
            count = selected_scenario_words()
        else:
            count = word_count(text(item))
        total_words += count
        rows.append((item, count))

    # Delta assumes SKILL.md remains in the same task context and reports
    # incremental reference load. Other modes include their baseline.
    estimated_tokens = math.ceil(total_words * 1.25)
    budget = MODES[mode]
    print(f"command={command} mode={mode} visual_depth={visual_depth}")
    for item, count in rows:
        print(f"{count:5d} words  {item}")
    print(f"estimated_tokens={estimated_tokens} budget={budget}")
    if estimated_tokens > budget:
        print("OVER_BUDGET")
        return 1
    print("WITHIN_BUDGET")
    return 0


if __name__ == "__main__":
    sys.exit(main())
