#!/usr/bin/env python3
"""Validate deterministic rendered-UI evidence without model judgment."""

from __future__ import annotations

import argparse
import json
import math
import sys
from pathlib import Path


ROOT_KEYS = {
    "schema_version", "product_type", "user_task", "protected_evidence",
    "requirements", "states",
}
REQUIREMENT_KEYS = {
    "high_risk", "runtime_kind", "default_size", "minimum_size",
    "required_cases",
}
STATE_KEYS = {
    "id", "size_kind", "scale_percent", "evidence_label", "source",
    "viewport", "content", "expected_scroll", "regions",
}
REGION_KEYS = {
    "id", "role", "bounds", "text_bounds", "edge_policy",
    "edge_policy_reason", "line_height", "fully_visible", "text_clipped",
    "overlaps",
}
RECT_KEYS = {"x", "y", "width", "height"}
SIZE_KEYS = {"width", "height"}
CASE_KEYS = {"state_id", "size_kind", "scale_percent"}
PRODUCT_TYPES = {
    "operational_tool", "editor_workspace", "data_product", "brand_surface",
}
EVIDENCE_LABELS = {"RUNTIME_PASS", "STATIC_ONLY", "UNVERIFIED", "BLOCKED"}
SOURCES = {"native_runtime", "browser_runtime", "screenshot_only", "static_only"}
ROLES = {"primary_action", "destructive_action", "status_feedback"}


def nonempty(value: object, minimum: int = 3) -> bool:
    return isinstance(value, str) and len(value.strip()) >= minimum


def exact_keys(value: object, keys: set[str], label: str, errors: list[str]) -> bool:
    if not isinstance(value, dict):
        errors.append(f"{label} must be an object")
        return False
    if set(value) != keys:
        errors.append(f"{label} keys must be exactly {sorted(keys)}")
        return False
    return True


def positive_number(value: object) -> bool:
    return (
        isinstance(value, (int, float))
        and not isinstance(value, bool)
        and math.isfinite(value)
        and value > 0
    )


def valid_size(value: object, label: str, errors: list[str]) -> bool:
    if not exact_keys(value, SIZE_KEYS, label, errors):
        return False
    good = all(positive_number(value[key]) for key in SIZE_KEYS)
    if not good:
        errors.append(f"{label} values must be positive numbers")
    return good


def valid_rect(value: object, label: str, errors: list[str]) -> bool:
    if not exact_keys(value, RECT_KEYS, label, errors):
        return False
    good = (
        all(
            isinstance(value[key], (int, float))
            and not isinstance(value[key], bool)
            and math.isfinite(value[key])
            for key in RECT_KEYS
        )
        and value["width"] > 0
        and value["height"] > 0
    )
    if not good:
        errors.append(f"{label} must contain finite coordinates and positive size")
    return good


def inside(inner: dict, outer: dict) -> bool:
    return (
        inner["x"] >= outer["x"]
        and inner["y"] >= outer["y"]
        and inner["x"] + inner["width"] <= outer["x"] + outer["width"]
        and inner["y"] + inner["height"] <= outer["y"] + outer["height"]
    )


def required_matrix(requirements: dict) -> set[tuple[str, str, int]]:
    return {
        (item["state_id"], item["size_kind"], item["scale_percent"])
        for item in requirements["required_cases"]
        if isinstance(item, dict) and set(item) == CASE_KEYS
    }


def validate(data: object) -> list[str]:
    errors: list[str] = []
    if not exact_keys(data, ROOT_KEYS, "root", errors):
        return errors
    if data["schema_version"] != "1.0":
        errors.append("schema_version must be 1.0")
    if data["product_type"] not in PRODUCT_TYPES:
        errors.append("unknown product_type")
    if not nonempty(data["user_task"], 12):
        errors.append("user_task must be specific")
    if not isinstance(data["protected_evidence"], list) or not all(
        nonempty(item, 5) for item in data["protected_evidence"]
    ):
        errors.append("protected_evidence must be a non-empty string list")

    requirements = data["requirements"]
    if not exact_keys(requirements, REQUIREMENT_KEYS, "requirements", errors):
        return errors
    if not isinstance(requirements["high_risk"], bool):
        errors.append("requirements.high_risk must be boolean")
    if requirements["runtime_kind"] not in {"native", "web"}:
        errors.append("requirements.runtime_kind must be native or web")
    valid_size(requirements["default_size"], "requirements.default_size", errors)
    valid_size(requirements["minimum_size"], "requirements.minimum_size", errors)
    cases = requirements["required_cases"]
    if not isinstance(cases, list) or not cases:
        errors.append("requirements.required_cases must be non-empty")
        cases = []
    for index, case in enumerate(cases):
        if not exact_keys(case, CASE_KEYS, f"required_cases[{index}]", errors):
            continue
        if not nonempty(case["state_id"]):
            errors.append(f"required_cases[{index}].state_id invalid")
        if case["size_kind"] not in {"default", "minimum", "custom"}:
            errors.append(f"required_cases[{index}].size_kind invalid")
        if not isinstance(case["scale_percent"], int) or case["scale_percent"] <= 0:
            errors.append(f"required_cases[{index}].scale_percent invalid")

    matrix = required_matrix(requirements)
    if requirements["high_risk"]:
        state_ids = {item[0] for item in matrix}
        for required in {"default", "loading", "error", "disabled"} - state_ids:
            errors.append(f"high-risk required state missing: {required}")
    if requirements["runtime_kind"] == "native":
        expected = {
            ("default", size, scale)
            for size in ("default", "minimum")
            for scale in (100, 125, 150)
        }
    else:
        expected = {
            ("default", "default", 100),
            ("default", "minimum", 100),
            ("default", "default", 125),
        }
    for missing in expected - matrix:
        errors.append(f"required scale/size case missing: {missing}")

    states = data["states"]
    if not isinstance(states, list) or not states:
        errors.append("states must be a non-empty list")
        return errors

    observed: dict[tuple[str, str, int], dict] = {}
    for index, state in enumerate(states):
        label = f"states[{index}]"
        if not exact_keys(state, STATE_KEYS, label, errors):
            continue
        key = (state["id"], state["size_kind"], state["scale_percent"])
        if key in observed:
            errors.append(f"duplicate state case: {key}")
        observed[key] = state
        if state["evidence_label"] not in EVIDENCE_LABELS:
            errors.append(f"{label}.evidence_label invalid")
        if state["source"] not in SOURCES:
            errors.append(f"{label}.source invalid")
        viewport_ok = valid_size(state["viewport"], f"{label}.viewport", errors)
        content_ok = valid_size(state["content"], f"{label}.content", errors)
        scroll = state["expected_scroll"]
        if not exact_keys(scroll, {"horizontal", "vertical"}, f"{label}.expected_scroll", errors):
            scroll = {"horizontal": False, "vertical": False}
        elif not all(isinstance(scroll[key], bool) for key in scroll):
            errors.append(f"{label}.expected_scroll values must be boolean")
        if viewport_ok and content_ok:
            if not scroll["horizontal"] and state["content"]["width"] > state["viewport"]["width"] + 1:
                errors.append(f"{label} has unexpected horizontal overflow")
            if not scroll["vertical"] and state["content"]["height"] > state["viewport"]["height"] + 1:
                errors.append(f"{label} has unexpected vertical overflow")

        viewport_rect = {
            "x": 0, "y": 0,
            "width": state["viewport"].get("width", 0),
            "height": state["viewport"].get("height", 0),
        }
        regions = state["regions"]
        if not isinstance(regions, list):
            errors.append(f"{label}.regions must be a list")
            continue
        seen_roles: set[str] = set()
        for region_index, region in enumerate(regions):
            region_label = f"{label}.regions[{region_index}]"
            if not exact_keys(region, REGION_KEYS, region_label, errors):
                continue
            if not nonempty(region["id"]):
                errors.append(f"{region_label}.id invalid")
            if region["role"] in ROLES:
                seen_roles.add(region["role"])
            bounds_ok = valid_rect(region["bounds"], f"{region_label}.bounds", errors)
            text_bounds = region["text_bounds"]
            text_ok = text_bounds is None or valid_rect(
                text_bounds, f"{region_label}.text_bounds", errors
            )
            if not positive_number(region["line_height"]):
                errors.append(f"{region_label}.line_height invalid")
            if not isinstance(region["fully_visible"], bool):
                errors.append(f"{region_label}.fully_visible must be boolean")
            elif not region["fully_visible"]:
                errors.append(f"{region_label} is not fully visible")
            if not isinstance(region["text_clipped"], bool):
                errors.append(f"{region_label}.text_clipped must be boolean")
            elif region["text_clipped"]:
                errors.append(f"{region_label} text is clipped")
            if not isinstance(region["overlaps"], list) or not all(
                isinstance(item, str) for item in region["overlaps"]
            ):
                errors.append(f"{region_label}.overlaps must be a string list")
            elif region["overlaps"]:
                errors.append(f"{region_label} overlaps {region['overlaps']}")
            if bounds_ok and viewport_ok and not inside(region["bounds"], viewport_rect):
                errors.append(f"{region_label} is outside the viewport")
            if text_bounds is not None and bounds_ok and text_ok and not inside(
                text_bounds, region["bounds"]
            ):
                errors.append(f"{region_label}.text_bounds exceed region bounds")

            policy = region["edge_policy"]
            if policy not in {"inset", "docked"}:
                errors.append(f"{region_label}.edge_policy invalid")
            elif bounds_ok and viewport_ok and positive_number(region["line_height"]):
                left = region["bounds"]["x"]
                top = region["bounds"]["y"]
                right = state["viewport"]["width"] - (
                    region["bounds"]["x"] + region["bounds"]["width"]
                )
                bottom = state["viewport"]["height"] - (
                    region["bounds"]["y"] + region["bounds"]["height"]
                )
                margins = (left, top, right, bottom)
                if policy == "inset":
                    minimum = max(8.0, 0.35 * region["line_height"])
                    if min(margins) + 1e-6 < minimum:
                        errors.append(
                            f"{region_label} inset margin {min(margins):.2f}px "
                            f"is below {minimum:.2f}px"
                        )
                else:
                    if not nonempty(region["edge_policy_reason"], 12):
                        errors.append(f"{region_label} docked policy needs a reason")
                    if min(abs(value) for value in margins) > 1:
                        errors.append(f"{region_label} claims docked but touches no edge")

        if state["id"] == "default":
            for role in {"primary_action", "status_feedback"} - seen_roles:
                errors.append(f"{label} missing key region role: {role}")
            if requirements["high_risk"] and "destructive_action" not in seen_roles:
                errors.append(f"{label} missing key region role: destructive_action")

    for case in matrix:
        state = observed.get(case)
        if state is None:
            errors.append(f"required case has no evidence: {case}")
            continue
        if state["evidence_label"] != "RUNTIME_PASS":
            errors.append(f"required case is not runtime evidence: {case}")
        expected_source = (
            "native_runtime"
            if requirements["runtime_kind"] == "native"
            else "browser_runtime"
        )
        if state["source"] != expected_source:
            errors.append(f"required case has wrong runtime source: {case}")
    return errors


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("artifact", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.artifact.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        print("RENDER_GATE_FAIL")
        print(f"- cannot read valid JSON: {exc}")
        return 1
    errors = validate(data)
    if errors:
        print("RENDER_GATE_FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(data, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
    print("RENDER_GATE_PASS")
    print(f"cases={len(data['requirements']['required_cases'])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
