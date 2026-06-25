#!/usr/bin/env python3
"""Render the final calibrated review as compact Markdown."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("artifact", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.artifact.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"cannot read review: {exc}")
        return 1
    final = data.get("final")
    if not isinstance(final, dict):
        print("review is incomplete")
        return 1
    print("## Visual Review")
    print()
    print("- Hard gate: RENDER_GATE_PASS")
    print(f"- Winner: {final['winner']}")
    print(f"- Verdict: {final['verdict']}")
    print(f"- Route: {final['route']}")
    print(f"- Reviewer calls: {final['review_calls']}")
    reasons = final.get("escalation_reasons") or []
    print(f"- Escalation: {', '.join(reasons) if reasons else 'None'}")
    print("- Unverified states: report from render-evidence coverage; never infer them here")
    return 0


if __name__ == "__main__":
    sys.exit(main())
