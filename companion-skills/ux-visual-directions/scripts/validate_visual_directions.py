#!/usr/bin/env python3
"""Validate and canonicalize a UX visual-directions JSON artifact."""

from __future__ import annotations

import argparse
import json
import re
import sys
from difflib import SequenceMatcher
from pathlib import Path


ROOT_KEYS = {
    "schema_version", "visual_intent", "protected_evidence",
    "directions", "selection",
}
DIRECTION_KEYS = {
    "id", "composition_model", "scan_path", "density_whitespace",
    "typography", "color_strategy", "component_language",
    "state_motion", "memory_point", "risks", "effort",
}
SELECTION_KEYS = {
    "chosen", "rejected_constraints", "scores", "rationale",
}
SCORE_KEYS = {
    "audience_fit", "system_coherence", "distinctiveness",
    "implementation_cost",
}
PROTECTED_PREFIXES = {
    "default:", "workflow:", "semantics:", "legal:", "brand:", "platform:",
}
COMPOSITION_MODELS = {
    "linear-flow", "split-workbench", "command-center",
    "editorial-sequence", "spatial-canvas", "progressive-form",
    "platform-panel", "custom",
}
WEIGHTS = {
    "audience_fit": 0.30,
    "system_coherence": 0.30,
    "distinctiveness": 0.25,
    "implementation_cost": 0.15,
}
FORBIDDEN_PROTECTED_MUTATIONS = (
    "change default", "set default", "normalize", "migration", "migrate",
    "修改默认", "默认改", "统一默认", "配置迁移",
)


def nonempty(value: object, minimum: int = 12) -> bool:
    return isinstance(value, str) and len(value.strip()) >= minimum


def normalized(value: str) -> str:
    return re.sub(r"[\W_]+", "", value.casefold())


def similarity(left: str, right: str) -> float:
    return SequenceMatcher(None, normalized(left), normalized(right)).ratio()


def composition_prefix(value: str) -> str:
    return value.split(":", 1)[0].strip()


def weighted_score(values: dict[str, int]) -> float:
    return sum(values[key] * WEIGHTS[key] for key in SCORE_KEYS)


def validate(data: object) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["artifact root must be an object"]
    if set(data) != ROOT_KEYS:
        errors.append(f"root keys must be exactly {sorted(ROOT_KEYS)}")
    if data.get("schema_version") != "1.0":
        errors.append("schema_version must be 1.0")
    if not nonempty(data.get("visual_intent")):
        errors.append("visual_intent must be a specific non-empty string")

    protected = data.get("protected_evidence")
    if not isinstance(protected, list) or not all(nonempty(item, 8) for item in protected):
        errors.append("protected_evidence must be a non-empty string list")
    else:
        found = {
            prefix
            for prefix in PROTECTED_PREFIXES
            if any(item.strip().casefold().startswith(prefix) for item in protected)
        }
        missing = PROTECTED_PREFIXES - found
        if missing:
            errors.append(f"protected_evidence missing prefixes: {sorted(missing)}")

    directions = data.get("directions")
    by_id: dict[str, dict] = {}
    if not isinstance(directions, list) or len(directions) != 2:
        errors.append("directions must contain exactly two objects")
    else:
        for index, direction in enumerate(directions):
            if not isinstance(direction, dict):
                errors.append(f"direction {index} must be an object")
                continue
            if set(direction) != DIRECTION_KEYS:
                errors.append(
                    f"direction {index} keys must be exactly {sorted(DIRECTION_KEYS)}"
                )
            direction_id = direction.get("id")
            if direction_id not in {"A", "B"}:
                errors.append(f"direction {index} id must be A or B")
            elif direction_id in by_id:
                errors.append(f"duplicate direction id: {direction_id}")
            else:
                by_id[direction_id] = direction
            for key in DIRECTION_KEYS - {"id", "risks", "effort"}:
                if not nonempty(direction.get(key)):
                    errors.append(f"direction {direction_id or index} invalid {key}")
                elif any(
                    phrase in direction[key].casefold()
                    for phrase in FORBIDDEN_PROTECTED_MUTATIONS
                ):
                    errors.append(
                        f"direction {direction_id or index} proposes protected mutation in {key}"
                    )
            model = direction.get("composition_model")
            if isinstance(model, str) and composition_prefix(model) not in COMPOSITION_MODELS:
                errors.append(f"direction {direction_id or index} has unknown composition model")
            scan = direction.get("scan_path")
            if isinstance(scan, str) and len([part for part in scan.split(">") if part.strip()]) < 4:
                errors.append(f"direction {direction_id or index} scan_path needs four landmarks")
            risks = direction.get("risks")
            if not isinstance(risks, list) or not all(nonempty(item, 5) for item in risks):
                errors.append(f"direction {direction_id or index} risks must be strings")
            effort = direction.get("effort")
            if not isinstance(effort, int) or isinstance(effort, bool) or not 1 <= effort <= 5:
                errors.append(f"direction {direction_id or index} effort must be 1-5")

    if set(by_id) == {"A", "B"}:
        a, b = by_id["A"], by_id["B"]
        if composition_prefix(a["composition_model"]) == composition_prefix(b["composition_model"]):
            errors.append("A and B must use different composition models")
        for field in ("scan_path", "memory_point"):
            if similarity(a[field], b[field]) >= 0.78:
                errors.append(f"A and B {field} values are too similar")
        changed_fields = sum(
            similarity(a[field], b[field]) < 0.72
            for field in (
                "density_whitespace", "typography", "component_language",
                "state_motion",
            )
        )
        if changed_fields < 2:
            errors.append("A and B differ only superficially; vary at least two design fields")

    selection = data.get("selection")
    if not isinstance(selection, dict):
        errors.append("selection must be an object")
    else:
        if set(selection) != SELECTION_KEYS:
            errors.append(f"selection keys must be exactly {sorted(SELECTION_KEYS)}")
        chosen = selection.get("chosen")
        if chosen not in {"A", "B"}:
            errors.append("selection.chosen must be A or B")
        rejected = selection.get("rejected_constraints")
        if not isinstance(rejected, list) or not all(isinstance(item, str) for item in rejected):
            errors.append("selection.rejected_constraints must be a string list")
        if not nonempty(selection.get("rationale"), 40):
            errors.append("selection.rationale must explain the task-specific choice")
        elif any(
            phrase in selection["rationale"].casefold()
            for phrase in FORBIDDEN_PROTECTED_MUTATIONS
        ):
            errors.append("selection.rationale proposes a protected mutation")

        scores = selection.get("scores")
        valid_scores: dict[str, dict[str, int]] = {}
        if not isinstance(scores, dict) or set(scores) != {"A", "B"}:
            errors.append("selection.scores must contain exactly A and B")
        else:
            for direction_id in ("A", "B"):
                values = scores.get(direction_id)
                if not isinstance(values, dict) or set(values) != SCORE_KEYS:
                    errors.append(f"scores.{direction_id} must contain {sorted(SCORE_KEYS)}")
                    continue
                if not all(
                    isinstance(value, int)
                    and not isinstance(value, bool)
                    and 1 <= value <= 5
                    for value in values.values()
                ):
                    errors.append(f"scores.{direction_id} values must be integers 1-5")
                    continue
                valid_scores[direction_id] = values

        if chosen in by_id:
            blocked = [
                direction_id
                for direction_id, direction in by_id.items()
                if any(risk.strip().upper().startswith("BLOCK:") for risk in direction["risks"])
            ]
            if chosen in blocked:
                errors.append("a direction with a BLOCK risk cannot be selected")
            if isinstance(rejected, list):
                for direction_id in blocked:
                    if not any(item.strip().upper().startswith(f"{direction_id}:") for item in rejected):
                        errors.append(f"blocked direction {direction_id} needs a rejected constraint")

        if set(valid_scores) == {"A", "B"} and chosen in {"A", "B"}:
            totals = {key: weighted_score(value) for key, value in valid_scores.items()}
            other = "B" if chosen == "A" else "A"
            if totals[chosen] < totals[other]:
                errors.append("selection.chosen does not have the highest weighted score")
            elif totals[chosen] == totals[other]:
                tie_keys = ("audience_fit", "distinctiveness", "implementation_cost")
                chosen_tuple = tuple(valid_scores[chosen][key] for key in tie_keys)
                other_tuple = tuple(valid_scores[other][key] for key in tie_keys)
                if chosen_tuple < other_tuple:
                    errors.append("selection.chosen violates the tie-break order")
                elif chosen_tuple == other_tuple and "tie-break" not in selection["rationale"].casefold():
                    errors.append("exact score tie requires a task-specific tie-break rationale")

    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("artifact", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()

    try:
        data = json.loads(args.artifact.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        print("VISUAL_DIRECTIONS_FAIL")
        print(f"- cannot read valid JSON: {exc}")
        return 1

    errors = validate(data)
    if errors:
        print("VISUAL_DIRECTIONS_FAIL")
        for error in errors:
            print(f"- {error}")
        return 1

    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(data, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
    print("VISUAL_DIRECTIONS_PASS")
    chosen = data["selection"]["chosen"]
    print(f"chosen={chosen}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
