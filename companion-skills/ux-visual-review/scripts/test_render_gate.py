#!/usr/bin/env python3
"""Unit tests for deterministic render evidence gates."""

from __future__ import annotations

import copy
import unittest

from validate_render_evidence import validate


def region(region_id: str, role: str, x: int, y: int, width: int, height: int) -> dict:
    return {
        "id": region_id,
        "role": role,
        "bounds": {"x": x, "y": y, "width": width, "height": height},
        "text_bounds": {
            "x": x + 8, "y": y + 8, "width": width - 16, "height": height - 16,
        },
        "edge_policy": "inset",
        "edge_policy_reason": "",
        "line_height": 20,
        "fully_visible": True,
        "text_clipped": False,
        "overlaps": [],
    }


def state(state_id: str, size_kind: str, scale: int) -> dict:
    regions = []
    if state_id == "default":
        regions = [
            region("save", "primary_action", 420, 420, 130, 48),
            region("clear", "destructive_action", 260, 420, 150, 48),
            region("status", "status_feedback", 16, 486, 548, 38),
        ]
    return {
        "id": state_id,
        "size_kind": size_kind,
        "scale_percent": scale,
        "evidence_label": "RUNTIME_PASS",
        "source": "native_runtime",
        "viewport": {"width": 580, "height": 540},
        "content": {"width": 580, "height": 540},
        "expected_scroll": {"horizontal": False, "vertical": False},
        "regions": regions,
    }


def valid_artifact() -> dict:
    cases = [
        {"state_id": "default", "size_kind": size, "scale_percent": scale}
        for size in ("default", "minimum")
        for scale in (100, 125, 150)
    ]
    cases.extend(
        {
            "state_id": state_id,
            "size_kind": "default",
            "scale_percent": 100,
        }
        for state_id in ("loading", "error", "disabled")
    )
    return {
        "schema_version": "1.0",
        "product_type": "operational_tool",
        "user_task": "Replace and clear one server credential safely.",
        "protected_evidence": ["automatic clearing remains enabled"],
        "requirements": {
            "high_risk": True,
            "runtime_kind": "native",
            "default_size": {"width": 620, "height": 560},
            "minimum_size": {"width": 580, "height": 540},
            "required_cases": cases,
        },
        "states": [
            state(item["state_id"], item["size_kind"], item["scale_percent"])
            for item in cases
        ],
    }


class RenderGateTests(unittest.TestCase):
    def test_valid_artifact(self) -> None:
        self.assertEqual(validate(valid_artifact()), [])

    def test_six_pixel_inset_fails(self) -> None:
        data = valid_artifact()
        target = data["states"][3]["regions"][2]
        target["bounds"]["y"] = 496
        target["text_bounds"]["y"] = 504
        self.assertTrue(any("inset margin 6.00px" in item for item in validate(data)))

    def test_true_docked_status_passes(self) -> None:
        data = valid_artifact()
        for item in data["states"]:
            if item["id"] != "default":
                continue
            target = item["regions"][2]
            target["bounds"]["y"] = 502
            target["text_bounds"]["y"] = 510
            target["edge_policy"] = "docked"
            target["edge_policy_reason"] = "Persistent status rail intentionally touches the window edge."
        self.assertEqual(validate(data), [])

    def test_claimed_docked_without_touching_fails(self) -> None:
        data = valid_artifact()
        target = data["states"][0]["regions"][2]
        target["edge_policy"] = "docked"
        target["edge_policy_reason"] = "Persistent status rail intentionally occupies the window edge."
        self.assertTrue(any("touches no edge" in item for item in validate(data)))

    def test_text_clipping_fails(self) -> None:
        data = valid_artifact()
        data["states"][0]["regions"][0]["text_clipped"] = True
        self.assertTrue(any("text is clipped" in item for item in validate(data)))

    def test_overlap_fails(self) -> None:
        data = valid_artifact()
        data["states"][0]["regions"][0]["overlaps"] = ["status"]
        self.assertTrue(any("overlaps" in item for item in validate(data)))

    def test_unexpected_overflow_fails(self) -> None:
        data = valid_artifact()
        data["states"][0]["content"]["width"] = 700
        self.assertTrue(any("horizontal overflow" in item for item in validate(data)))

    def test_missing_error_state_fails(self) -> None:
        data = valid_artifact()
        data["requirements"]["required_cases"] = [
            item for item in data["requirements"]["required_cases"]
            if item["state_id"] != "error"
        ]
        self.assertTrue(any("high-risk required state missing: error" in item for item in validate(data)))

    def test_missing_150_percent_case_fails(self) -> None:
        data = valid_artifact()
        data["requirements"]["required_cases"] = [
            item for item in data["requirements"]["required_cases"]
            if not (
                item["state_id"] == "default"
                and item["size_kind"] == "minimum"
                and item["scale_percent"] == 150
            )
        ]
        self.assertTrue(any("150" in item for item in validate(data)))

    def test_static_evidence_cannot_satisfy_required_case(self) -> None:
        data = valid_artifact()
        data["states"][0]["evidence_label"] = "STATIC_ONLY"
        self.assertTrue(any("not runtime evidence" in item for item in validate(data)))


if __name__ == "__main__":
    unittest.main()
