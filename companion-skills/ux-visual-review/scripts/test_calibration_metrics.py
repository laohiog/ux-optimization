#!/usr/bin/env python3
"""Unit tests for calibration release thresholds."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import calibration_metrics


def result_case(index: int) -> dict:
    return {
        "case_id": f"C{index:02d}",
        "hard_defect": index % 3 == 2,
        "hard_defect_detected": True,
        "expected_winner": "A" if index % 2 else "B",
        "forward_winner": "A" if index % 2 else "B",
        "reverse_winner": "A" if index % 2 else "B",
        "unsupported_claims": 0,
        "total_claims": 10,
        "p0_p1_false_positives": 0,
        "negative_opportunities": 1,
    }


class CalibrationTests(unittest.TestCase):
    def run_data(self, data: dict) -> int:
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "results.json"
            path.write_text(json.dumps(data), encoding="utf-8")
            with patch("sys.argv", ["calibration_metrics.py", str(path)]):
                return calibration_metrics.main()

    def test_passing_twelve_case_calibration(self) -> None:
        data = {"schema_version": "1.0", "cases": [result_case(i) for i in range(1, 13)]}
        self.assertEqual(self.run_data(data), 0)

    def test_missed_hard_defect_fails(self) -> None:
        cases = [result_case(i) for i in range(1, 13)]
        next(item for item in cases if item["hard_defect"])["hard_defect_detected"] = False
        self.assertEqual(self.run_data({"schema_version": "1.0", "cases": cases}), 1)


if __name__ == "__main__":
    unittest.main()
