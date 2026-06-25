#!/usr/bin/env python3
"""Estimate text-token budgets for adaptive review stages."""

from __future__ import annotations

import argparse
import json
import math
import re
import sys
from pathlib import Path


BUDGETS = {
    "main-input": 1200,
    "main-output": 350,
    "adversarial-input": 650,
    "adversarial-output": 220,
    "arbitration-input": 450,
    "arbitration-output": 180,
}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("stage", choices=sorted(BUDGETS))
    parser.add_argument("artifact", type=Path)
    args = parser.parse_args()
    try:
        value = json.loads(args.artifact.read_text(encoding="utf-8-sig"))
        text = json.dumps(value, ensure_ascii=False)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"BUDGET_FAIL: {exc}")
        return 1
    words = len(re.findall(r"\b[\w'-]+\b", text))
    estimated = math.ceil(words * 1.25)
    budget = BUDGETS[args.stage]
    print(f"stage={args.stage} estimated_tokens={estimated} budget={budget}")
    if estimated > budget:
        print("OVER_BUDGET")
        return 1
    print("WITHIN_BUDGET")
    return 0


if __name__ == "__main__":
    sys.exit(main())
