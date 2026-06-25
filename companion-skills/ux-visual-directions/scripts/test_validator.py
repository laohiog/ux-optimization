#!/usr/bin/env python3
"""Unit tests for validate_visual_directions.py."""

from __future__ import annotations

import copy
import unittest

from validate_visual_directions import validate


def valid_artifact() -> dict:
    return {
        "schema_version": "1.0",
        "visual_intent": "Create a trustworthy operational scan path.",
        "protected_evidence": [
            "default: automatic clearing remains enabled",
            "workflow: preserve credential operation order",
            "semantics: preserve partial success meaning",
            "legal: none observed",
            "brand: preserve existing blue neutral language",
            "platform: retain familiar Windows control semantics",
        ],
        "directions": [
            {
                "id": "A",
                "composition_model": "linear-flow: one vertical operational sequence",
                "scan_path": "target > credentials > consequence > action > status",
                "density_whitespace": "Compact controls with sectional spacing.",
                "typography": "Restrained utility hierarchy with persistent labels.",
                "color_strategy": "Neutral surfaces and semantic blue action color.",
                "component_language": "Native fields with simple section dividers.",
                "state_motion": "Text stages and static progress with no decoration.",
                "memory_point": "A consequence strip directly above the primary action.",
                "risks": ["May feel conservative if spacing is imprecise."],
                "effort": 2,
            },
            {
                "id": "B",
                "composition_model": "split-workbench: form rail beside live operation summary",
                "scan_path": "server context > impact summary > credentials > commit > recovery",
                "density_whitespace": "Dense form rail balanced by a quieter summary plane.",
                "typography": "Compact labels plus a stronger operational summary.",
                "color_strategy": "Neutral chassis with contextual selected-state color.",
                "component_language": "Two coordinated planes with a hard working seam.",
                "state_motion": "Stage changes update the summary without entrance motion.",
                "memory_point": "A live operation ledger that becomes the result surface.",
                "risks": ["Needs careful minimum-width behavior."],
                "effort": 4,
            },
        ],
        "selection": {
            "chosen": "A",
            "rejected_constraints": [],
            "scores": {
                "A": {
                    "audience_fit": 5,
                    "system_coherence": 5,
                    "distinctiveness": 3,
                    "implementation_cost": 5,
                },
                "B": {
                    "audience_fit": 4,
                    "system_coherence": 4,
                    "distinctiveness": 5,
                    "implementation_cost": 3,
                },
            },
            "rationale": "Direction A has the highest weighted fit for a frequent Windows utility.",
        },
    }


class ValidatorTests(unittest.TestCase):
    def test_valid_artifact(self) -> None:
        self.assertEqual(validate(valid_artifact()), [])

    def test_missing_direction_fails(self) -> None:
        data = valid_artifact()
        data["directions"].pop()
        self.assertTrue(validate(data))

    def test_same_composition_fails(self) -> None:
        data = valid_artifact()
        data["directions"][1]["composition_model"] = (
            "linear-flow: another vertical sequence"
        )
        self.assertTrue(any("composition models" in item for item in validate(data)))

    def test_same_scan_path_fails(self) -> None:
        data = valid_artifact()
        data["directions"][1]["scan_path"] = data["directions"][0]["scan_path"]
        self.assertTrue(any("scan_path" in item for item in validate(data)))

    def test_palette_only_fails(self) -> None:
        data = valid_artifact()
        for field in (
            "density_whitespace", "typography", "component_language",
            "state_motion",
        ):
            data["directions"][1][field] = data["directions"][0][field]
        self.assertTrue(any("superficially" in item for item in validate(data)))

    def test_blocked_choice_fails(self) -> None:
        data = valid_artifact()
        data["directions"][0]["risks"] = ["BLOCK: violates platform convention"]
        data["selection"]["rejected_constraints"] = [
            "A: platform convention violation"
        ]
        self.assertTrue(any("BLOCK risk" in item for item in validate(data)))

    def test_lower_score_choice_fails(self) -> None:
        data = valid_artifact()
        data["selection"]["chosen"] = "B"
        self.assertTrue(any("highest weighted" in item for item in validate(data)))

    def test_protected_mutation_fails(self) -> None:
        data = valid_artifact()
        data["directions"][1]["component_language"] = (
            "Normalize the default and then restyle the controls."
        )
        self.assertTrue(any("protected mutation" in item for item in validate(data)))


if __name__ == "__main__":
    unittest.main()
