#!/usr/bin/env python3
"""Randomize A/B order while keeping source identity in a separate mapping."""

from __future__ import annotations

import argparse
import json
import random
import secrets
import sys
from pathlib import Path


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("manifest", type=Path)
    parser.add_argument("--packet", type=Path, required=True)
    parser.add_argument("--mapping", type=Path, required=True)
    parser.add_argument("--seed", type=int)
    args = parser.parse_args()
    try:
        data = json.loads(args.manifest.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"BLIND_PREP_FAIL: {exc}")
        return 1
    if set(data) != {
        "schema_version", "product_type", "task", "protected_evidence",
        "hard_gate_summary", "candidates",
    }:
        print("BLIND_PREP_FAIL: invalid root keys")
        return 1
    candidates = data["candidates"]
    if not isinstance(candidates, list) or len(candidates) != 2:
        print("BLIND_PREP_FAIL: exactly two candidates required")
        return 1
    for item in candidates:
        if not isinstance(item, dict) or set(item) != {
            "source_id", "screenshots", "evidence_refs",
        }:
            print("BLIND_PREP_FAIL: invalid candidate")
            return 1
    rng = random.Random(args.seed) if args.seed is not None else secrets.SystemRandom()
    order = list(candidates)
    rng.shuffle(order)
    anonymous = {}
    mapping = {}
    for label, item in zip(("A", "B"), order):
        anonymous[label] = {
            "screenshots": item["screenshots"],
            "evidence_refs": item["evidence_refs"],
        }
        mapping[label] = item["source_id"]
    packet = {
        "schema_version": "1.0",
        "product_type": data["product_type"],
        "task": data["task"],
        "protected_evidence": data["protected_evidence"],
        "hard_gate_summary": data["hard_gate_summary"],
        "anonymous_candidates": anonymous,
    }
    args.packet.parent.mkdir(parents=True, exist_ok=True)
    args.mapping.parent.mkdir(parents=True, exist_ok=True)
    args.packet.write_text(
        json.dumps(packet, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    args.mapping.write_text(
        json.dumps(
            {"schema_version": "1.0", "mapping": mapping},
            ensure_ascii=False,
            indent=2,
        ) + "\n",
        encoding="utf-8",
    )
    print("BLIND_PREP_PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
