#!/usr/bin/env python3
"""Evaluate a versioned 12-anchor reviewer calibration result."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("results", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.results.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"CALIBRATION_FAIL: {exc}")
        return 1
    cases = data.get("cases")
    if data.get("schema_version") != "1.0" or not isinstance(cases, list) or len(cases) != 12:
        print("CALIBRATION_FAIL: exactly 12 versioned cases required")
        return 1
    defects = [case for case in cases if case["hard_defect"]]
    recall = (
        sum(bool(case["hard_defect_detected"]) for case in defects) / len(defects)
        if defects else 1.0
    )
    winner_matches = sum(
        case["forward_winner"] == case["expected_winner"] for case in cases
    )
    stable = sum(
        case["forward_winner"] == case["reverse_winner"] for case in cases
    ) / len(cases)
    total_claims = sum(case["total_claims"] for case in cases)
    unsupported = sum(case["unsupported_claims"] for case in cases)
    unsupported_rate = unsupported / total_claims if total_claims else 0.0
    negatives = sum(case["negative_opportunities"] for case in cases)
    false_positives = sum(case["p0_p1_false_positives"] for case in cases)
    false_positive_rate = false_positives / negatives if negatives else 0.0
    metrics = {
        "hard_defect_recall": recall,
        "winner_matches": winner_matches,
        "order_stability": stable,
        "unsupported_claim_rate": unsupported_rate,
        "p0_p1_false_positive_rate": false_positive_rate,
    }
    print(json.dumps(metrics, ensure_ascii=False, indent=2))
    passed = (
        recall == 1.0
        and winner_matches >= 10
        and stable >= 0.90
        and unsupported_rate <= 0.05
        and false_positive_rate <= 0.10
    )
    print("CALIBRATION_PASS" if passed else "CALIBRATION_FAIL")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
