#!/usr/bin/env python3
"""Render validated visual directions with a fixed response contract."""

from __future__ import annotations

import json
import sys
from pathlib import Path

from validate_visual_directions import WEIGHTS, validate


def weighted(values: dict[str, int]) -> float:
    return sum(values[key] * WEIGHTS[key] for key in WEIGHTS)


def render(data: dict, artifact: Path) -> str:
    directions = {item["id"]: item for item in data["directions"]}
    scores = data["selection"]["scores"]
    lines: list[str] = []
    for direction_id in ("A", "B"):
        direction = directions[direction_id]
        lines.extend([
            f"## Direction {direction_id}",
            "",
            f"- Composition: {direction['composition_model']}",
            f"- Scan path: {direction['scan_path']}",
            f"- Density: {direction['density_whitespace']}",
            f"- Typography: {direction['typography']}",
            f"- Color: {direction['color_strategy']}",
            f"- Components: {direction['component_language']}",
            f"- States: {direction['state_motion']}",
            f"- Memory point: {direction['memory_point']}",
            f"- Risks: {'; '.join(direction['risks'])}",
            f"- Effort: {direction['effort']}/5",
            "",
        ])
    selection = data["selection"]
    rejected = "; ".join(selection["rejected_constraints"]) or "None"
    lines.extend([
        "## Selection",
        "",
        f"- Chosen: Direction {selection['chosen']}",
        f"- Weighted scores: A={weighted(scores['A']):.2f}, B={weighted(scores['B']):.2f}",
        f"- Rejected constraints: {rejected}",
        f"- Rationale: {selection['rationale']}",
        f"- Artifact: {artifact}",
        "- Validation: VISUAL_DIRECTIONS_PASS",
    ])
    return "\n".join(lines) + "\n"


def main() -> int:
    if len(sys.argv) != 2:
        print("usage: render_visual_directions.py <validated.json>", file=sys.stderr)
        return 2
    artifact = Path(sys.argv[1]).resolve()
    try:
        data = json.loads(artifact.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"cannot read artifact: {exc}", file=sys.stderr)
        return 1
    errors = validate(data)
    if errors:
        for error in errors:
            print(error, file=sys.stderr)
        return 1
    sys.stdout.write(render(data, artifact))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
