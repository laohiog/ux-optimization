#!/usr/bin/env python3
"""Integration test for deterministic blind packet separation."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import prepare_blind_review


class BlindPrepTests(unittest.TestCase):
    def test_source_identity_is_not_in_reviewer_packet(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            manifest = root / "manifest.json"
            packet = root / "packet.json"
            mapping = root / "mapping.json"
            manifest.write_text(json.dumps({
                "schema_version": "1.0",
                "product_type": "editor_workspace",
                "task": "Edit and preview one document.",
                "protected_evidence": ["preserve editing workflow"],
                "hard_gate_summary": {"result": "RENDER_GATE_PASS"},
                "candidates": [
                    {"source_id": "v2.3", "screenshots": ["one.png"], "evidence_refs": ["one"]},
                    {"source_id": "v2.4", "screenshots": ["two.png"], "evidence_refs": ["two"]},
                ],
            }), encoding="utf-8")
            argv = [
                "prepare_blind_review.py", str(manifest),
                "--packet", str(packet), "--mapping", str(mapping), "--seed", "7",
            ]
            with patch("sys.argv", argv):
                self.assertEqual(prepare_blind_review.main(), 0)
            packet_text = packet.read_text(encoding="utf-8")
            self.assertNotIn("v2.3", packet_text)
            self.assertNotIn("v2.4", packet_text)
            self.assertEqual(
                set(json.loads(mapping.read_text(encoding="utf-8"))["mapping"]),
                {"A", "B"},
            )


if __name__ == "__main__":
    unittest.main()
