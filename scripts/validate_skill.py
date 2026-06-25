#!/usr/bin/env python3
"""Deterministic structural validation for ux-optimization v2.4."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]

COMMANDS = [
    "init", "audit", "critique", "polish", "redesign", "clarify", "layout",
    "form", "onboard", "harden", "adapt", "taste", "repair", "verify",
]
MODES = ["quick", "full", "delta", "verify-only"]
DIALS = [
    "UX_COMPLEXITY", "VISUAL_DENSITY", "DESIGN_VARIANCE",
    "MOTION_INTENSITY", "TRUST_REQUIREMENT", "ACCESSIBILITY_STRICTNESS",
]
LABELS = [
    "AUTOMATED_PASS", "RUNTIME_PASS", "STATIC_ONLY", "UNVERIFIED", "BLOCKED",
]
SCENARIOS = [
    "Landing Page", "E-commerce Product Page", "Dashboard", "Admin System",
    "Data Table", "Form", "Onboarding", "Mobile Screen", "Error State",
    "Empty State", "Settings Page", "Checkout / Purchase Flow",
]
REQUIRED = [
    "SKILL.md",
    "agents/openai.yaml",
    "references/ux-core.md",
    "references/design-read-and-dials.md",
    "references/visual-direction-and-art-direction.md",
    "references/severity-rubric.md",
    "references/scenario-checklists.md",
    "references/visual-anti-slop.md",
    "references/implementation-basics.md",
    "references/recovery-points.md",
    "references/stateful-workflows.md",
    "references/verification-evidence.md",
    "references/playbook-diagnose.md",
    "references/playbook-design.md",
    "references/playbook-engineering.md",
    "references/output-contracts.md",
    "examples/stateful-desktop-editor.md",
    "examples/visual-quality-pairs.md",
    "examples/before-after-form-validation.md",
    "examples/before-after-loading-states.md",
    "examples/before-after-accessibility.md",
    "tests/sample-briefs.md",
    "tests/expected-behavior.md",
    "tests/engineering-fixtures.md",
    "tests/framework-traceability.md",
    "tests/visual-depth-fixtures.md",
    "tests/blind-comparison-matrix.md",
    "tests/blind-comparison-results-2026-06-23.md",
    "tests/v2.3-release-gates.md",
    "tests/v2.4-release-gates.md",
    "tests/calibration-anchors.json",
    "scripts/estimate_context.py",
    "companion-skills/ux-visual-directions/SKILL.md",
    "companion-skills/ux-visual-directions/agents/openai.yaml",
    "companion-skills/ux-visual-directions/references/artifact-contract.md",
    "companion-skills/ux-visual-directions/references/art-direction.md",
    "companion-skills/ux-visual-directions/scripts/validate_visual_directions.py",
    "companion-skills/ux-visual-directions/scripts/test_validator.py",
    "companion-skills/ux-visual-directions/scripts/render_visual_directions.py",
    "companion-skills/ux-visual-directions/scripts/test_renderer.py",
    "companion-skills/ux-visual-review/SKILL.md",
    "companion-skills/ux-visual-review/agents/openai.yaml",
    "companion-skills/ux-visual-review/references/render-evidence-contract.md",
    "companion-skills/ux-visual-review/references/review-contract.md",
    "companion-skills/ux-visual-review/references/product-rubrics.md",
    "companion-skills/ux-visual-review/references/reviewer-prompts.md",
    "companion-skills/ux-visual-review/scripts/validate_render_evidence.py",
    "companion-skills/ux-visual-review/scripts/prepare_blind_review.py",
    "companion-skills/ux-visual-review/scripts/validate_visual_review.py",
    "companion-skills/ux-visual-review/scripts/render_review_summary.py",
    "companion-skills/ux-visual-review/scripts/estimate_review_budget.py",
    "companion-skills/ux-visual-review/scripts/calibration_metrics.py",
    "companion-skills/ux-visual-review/scripts/prepare_calibration_cases.py",
    "companion-skills/ux-visual-review/scripts/test_render_gate.py",
    "companion-skills/ux-visual-review/scripts/test_visual_review.py",
    "companion-skills/ux-visual-review/scripts/test_blind_prep.py",
    "companion-skills/ux-visual-review/scripts/test_calibration_metrics.py",
]
FORBIDDEN = [
    "references/command-playbooks.md",
    "references/implementation-rules.md",
    "references/output-templates.md",
    "references/ux-detectors.md",
    "references/ux-principles-from-books.md",
    "references/ux-review-framework.md",
    "docs/upstream-comparison.md",
]


def read(relative: str) -> str:
    return (ROOT / relative).read_text(encoding="utf-8-sig")


def words(text: str) -> int:
    return len(re.findall(r"\b[\w'-]+\b", text))


def main() -> int:
    errors: list[str] = []
    notes: list[str] = []

    for relative in REQUIRED:
        if not (ROOT / relative).is_file():
            errors.append(f"missing required file: {relative}")
    for relative in FORBIDDEN:
        if (ROOT / relative).exists():
            errors.append(f"obsolete file still exists: {relative}")

    if errors:
        for error in errors:
            print(f"ERROR: {error}")
        return 1

    skill = read("SKILL.md")
    frontmatter = re.match(r"\A---\s*\n(.*?)\n---\s*\n", skill, re.S)
    if not frontmatter:
        errors.append("SKILL.md frontmatter is missing or malformed")
    else:
        yaml = frontmatter.group(1)
        keys = re.findall(r"^([a-zA-Z0-9_-]+):", yaml, re.M)
        if keys != ["name", "description"]:
            errors.append(f"frontmatter keys must be name, description; got {keys}")
        if not re.search(r"^name:\s*ux-optimization\s*$", yaml, re.M):
            errors.append("frontmatter name must be ux-optimization")

    skill_words = words(skill)
    skill_lines = len(skill.splitlines())
    core_words = words(read("references/ux-core.md"))
    if not 300 <= skill_lines <= 500:
        errors.append(f"SKILL.md must be 300-500 lines: {skill_lines}")
    if skill_words > 2600:
        errors.append(f"SKILL.md exceeds 2600 words: {skill_words}")
    if not 800 <= core_words <= 1200:
        errors.append(f"ux-core.md must be 800-1200 words: {core_words}")

    all_markdown = "\n".join(
        path.read_text(encoding="utf-8-sig")
        for path in ROOT.rglob("*.md")
    )
    for command in COMMANDS:
        if f"`{command}`" not in skill:
            errors.append(f"command missing from SKILL.md: {command}")
    for mode in MODES:
        if f"`{mode}`" not in skill:
            errors.append(f"mode missing from SKILL.md: {mode}")
    design = read("references/design-read-and-dials.md")
    for dial in DIALS:
        if dial not in design:
            errors.append(f"dial missing: {dial}")
    for field in ["visual_depth", "visual_intent", "scan_path", "memory_point"]:
        if field not in design:
            errors.append(f"visual Design Read field missing: {field}")
    for phrase in [
        "ux-visual-directions", "VISUAL_DIRECTIONS_PASS",
        "system temporary directory", "selection.chosen",
    ]:
        if phrase not in skill:
            errors.append(f"main deep workflow contract missing: {phrase}")
    for phrase in ["Deep Artifact Contract", "VISUAL_DIRECTIONS_PASS", "protected evidence"]:
        if phrase not in design:
            errors.append(f"deep artifact contract missing: {phrase}")
    companion = read("companion-skills/ux-visual-directions/SKILL.md")
    for phrase in [
        "Direction A", "Direction B", "render_visual_directions.py",
        "VISUAL_DIRECTIONS_PASS", "system temporary directory",
    ]:
        if phrase not in companion:
            errors.append(f"companion workflow missing: {phrase}")
    review_companion = read("companion-skills/ux-visual-review/SKILL.md")
    for phrase in [
        "RENDER_GATE_PASS", "prepare_blind_review.py",
        "ESCALATE_ADVERSARIAL", "ESCALATE_ARBITRATION",
    ]:
        if phrase not in review_companion:
            errors.append(f"visual-review workflow missing: {phrase}")
    for phrase in ["ux-visual-review", "RENDER_GATE_PASS"]:
        if phrase not in skill:
            errors.append(f"main visual-review contract missing: {phrase}")
    renderer = read(
        "companion-skills/ux-visual-directions/scripts/render_visual_directions.py"
    )
    for phrase in ['f"## Direction {direction_id}"', '"## Selection"']:
        if phrase not in renderer:
            errors.append(f"renderer heading contract missing: {phrase}")
    verification = read("references/verification-evidence.md")
    for label in LABELS:
        if label not in verification:
            errors.append(f"evidence label missing: {label}")

    scenarios = read("references/scenario-checklists.md")
    if not re.search(r"^## Universal\s*$", scenarios, re.M):
        errors.append("Universal checklist missing")
    for scenario in SCENARIOS:
        if not re.search(rf"^## {re.escape(scenario)}\s*$", scenarios, re.M):
            errors.append(f"scenario missing: {scenario}")

    fixtures = read("tests/engineering-fixtures.md")
    for index in range(1, 11):
        if not re.search(rf"^## E{index}\b", fixtures, re.M):
            errors.append(f"engineering fixture E{index} missing")
    visual_fixtures = read("tests/visual-depth-fixtures.md")
    for index in range(1, 8):
        if not re.search(rf"^## V{index}\b", visual_fixtures, re.M):
            errors.append(f"visual fixture V{index} missing")

    trace = read("tests/framework-traceability.md")
    for phrase in [
        "Priority ladder", "Principle conflict", "Complete journey",
        "Accessibility", "Frontstage/backstage", "Evidence over taste",
    ]:
        if phrase.lower() not in trace.lower():
            errors.append(f"traceability capability missing: {phrase}")

    path_pattern = re.compile(
        r"`((?:references|examples|tests|scripts)/[^`\s]+?\.(?:md|py|yaml))`"
    )
    for source in ROOT.rglob("*.md"):
        text = source.read_text(encoding="utf-8-sig")
        for relative in path_pattern.findall(text):
            base = source.parent if source.name == "SKILL.md" else ROOT
            if not (base / relative).is_file():
                errors.append(
                    f"broken referenced path in {source.relative_to(ROOT)}: {relative}"
                )

    for obsolete in FORBIDDEN:
        if obsolete in all_markdown:
            errors.append(f"obsolete path still referenced: {obsolete}")

    notes.append(f"SKILL.md words: {skill_words}")
    notes.append(f"SKILL.md lines: {skill_lines}")
    notes.append(f"ux-core.md words: {core_words}")
    notes.append(f"commands: {len(COMMANDS)}")
    notes.append(f"modes: {len(MODES)}")
    notes.append(f"scenarios: {len(SCENARIOS)} + Universal")
    notes.append("engineering fixtures: 10")
    anchors = json.loads(read("tests/calibration-anchors.json"))
    if len(anchors.get("cases", [])) != 12:
        errors.append("calibration anchors must contain exactly 12 cases")
    elif {
        case.get("product_type") for case in anchors["cases"]
    } != {
        "operational_tool", "editor_workspace", "data_product", "brand_surface",
    }:
        errors.append("calibration anchors must cover all four product types")

    notes.append("visual fixtures: 7")
    notes.append("calibration anchors: 12")

    for note in notes:
        print(f"OK: {note}")
    if errors:
        for error in sorted(set(errors)):
            print(f"ERROR: {error}")
        return 1
    print("VALID: ux-optimization v2.4 suite structure and contracts pass")
    return 0


if __name__ == "__main__":
    sys.exit(main())
