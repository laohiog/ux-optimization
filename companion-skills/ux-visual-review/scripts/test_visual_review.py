#!/usr/bin/env python3
"""Unit tests for adaptive calibrated review orchestration."""

from __future__ import annotations

import copy
import unittest

from validate_visual_review import validate


DIMENSIONS = {
    "scan_path", "trust", "danger_separation", "platform_fit", "density",
}


def metric(score: int, confidence: float = 0.9, reason: str = "The runtime evidence shows a clear task-related distinction.") -> dict:
    return {
        "score": score,
        "evidence_refs": ["A-default"],
        "evidence_type": "RUNTIME_OBSERVED",
        "confidence": confidence,
        "reason": reason,
    }


def valid_artifact() -> dict:
    dimensions = {
        name: {"A": metric(8), "B": {**metric(7), "evidence_refs": ["B-default"]}}
        for name in DIMENSIONS
    }
    return {
        "schema_version": "1.0",
        "product_type": "operational_tool",
        "task": "Replace one server credential without obscuring consequences.",
        "anonymous_candidates": {
            "A": {"evidence_refs": ["A-default"]},
            "B": {"evidence_refs": ["B-default"]},
        },
        "protected_evidence": ["automatic clearing remains enabled"],
        "hard_gate_summary": {
            "result": "RENDER_GATE_PASS",
            "evidence_refs": ["hard_gate"],
        },
        "dials": {
            "trust_requirement": 7,
            "accessibility_strictness": 7,
            "design_variance": 3,
        },
        "main_review": {
            "winner": "A",
            "dimensions": dimensions,
            "p0_p1": [],
            "hard_gate_conflict": False,
        },
        "adversarial_review": None,
        "arbitration": None,
        "final": None,
    }


def adversarial(winner: str = "A", issues: list | None = None, conflict: bool = False) -> dict:
    return {
        "winner_confirmation": winner,
        "p0_p1": issues or [],
        "evidence_validity_conflict": conflict,
        "findings": ["No hidden deterministic defect or evidence overreach was found."],
    }


class VisualReviewTests(unittest.TestCase):
    def test_single_main_review_completes(self) -> None:
        errors, escalation, derived = validate(valid_artifact())
        self.assertEqual(errors, [])
        self.assertEqual(escalation, [])
        self.assertEqual(derived["final"]["review_calls"], 1)

    def test_low_confidence_escalates(self) -> None:
        data = valid_artifact()
        for result in data["main_review"]["dimensions"].values():
            result["A"]["confidence"] = 0.7
            result["B"]["confidence"] = 0.7
        self.assertEqual(validate(data)[2]["next"], "adversarial")

    def test_small_gap_escalates(self) -> None:
        data = valid_artifact()
        for result in data["main_review"]["dimensions"].values():
            result["B"]["score"] = 8
        data["main_review"]["winner"] = "TIE"
        self.assertIn("small_score_gap", validate(data)[1])

    def test_high_trust_escalates(self) -> None:
        data = valid_artifact()
        data["dials"]["trust_requirement"] = 8
        self.assertIn("high_trust", validate(data)[1])

    def test_high_design_variance_escalates(self) -> None:
        data = valid_artifact()
        data["dials"]["design_variance"] = 4
        self.assertIn("high_design_variance", validate(data)[1])

    def test_adversarial_agreement_completes_with_two_calls(self) -> None:
        data = valid_artifact()
        data["dials"]["trust_requirement"] = 8
        data["adversarial_review"] = adversarial()
        errors, _, derived = validate(data)
        self.assertEqual(errors, [])
        self.assertEqual(derived["final"]["review_calls"], 2)

    def test_conflict_requires_arbitration(self) -> None:
        data = valid_artifact()
        data["dials"]["trust_requirement"] = 8
        data["adversarial_review"] = adversarial("B")
        self.assertEqual(validate(data)[2]["next"], "arbitration")

    def test_arbitration_completes(self) -> None:
        data = valid_artifact()
        data["dials"]["trust_requirement"] = 8
        data["adversarial_review"] = adversarial("B")
        data["arbitration"] = {
            "winner": "A",
            "p0_p1": [],
            "rationale": "Runtime evidence supports A after resolving the disputed hierarchy judgment.",
            "evidence_refs": ["A-default", "B-default", "hard_gate"],
        }
        errors, _, derived = validate(data)
        self.assertEqual(errors, [])
        self.assertEqual(derived["final"]["review_calls"], 3)

    def test_unknown_evidence_reference_fails(self) -> None:
        data = valid_artifact()
        next(iter(data["main_review"]["dimensions"].values()))["A"]["evidence_refs"] = ["invented"]
        self.assertTrue(validate(data)[0])

    def test_unsupported_aesthetic_shorthand_fails(self) -> None:
        data = valid_artifact()
        next(iter(data["main_review"]["dimensions"].values()))["A"]["reason"] = "This option looks more modern and therefore deserves the score."
        self.assertTrue(any("shorthand" in item for item in validate(data)[0]))

    def test_reviewer_cannot_override_failed_hard_gate(self) -> None:
        data = valid_artifact()
        data["hard_gate_summary"]["result"] = "RENDER_GATE_FAIL"
        self.assertTrue(validate(data)[0])


if __name__ == "__main__":
    unittest.main()
