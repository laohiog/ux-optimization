#!/usr/bin/env python3
"""Validate calibrated visual review and determine adaptive escalation."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


RUBRICS = {
    "operational_tool": {
        "scan_path", "trust", "danger_separation", "platform_fit", "density",
    },
    "editor_workspace": {
        "workspace_hierarchy", "edit_preview_relationship", "density",
        "system_coherence", "task_focus",
    },
    "data_product": {
        "information_density", "alert_priority", "bulk_action_visibility",
        "discoverability", "system_coherence",
    },
    "brand_surface": {
        "narrative", "distinctiveness", "proof_structure", "composition",
        "template_resistance",
    },
}
EVIDENCE_TYPES = {
    "RUNTIME_OBSERVED", "CONTEXTUAL_JUDGMENT",
    "AESTHETIC_PREFERENCE", "UNVERIFIED",
}
BANNED = {
    "more modern", "more premium", "more advanced",
    "更现代", "更高级", "更有质感",
}
ROOT_KEYS = {
    "schema_version", "product_type", "task", "anonymous_candidates",
    "protected_evidence", "hard_gate_summary", "dials", "main_review",
    "adversarial_review", "arbitration", "final",
}


def nonempty(value: object, minimum: int = 3) -> bool:
    return isinstance(value, str) and len(value.strip()) >= minimum


def validate_issue_list(value: object, label: str, refs: set[str], errors: list[str]) -> bool:
    if not isinstance(value, list):
        errors.append(f"{label} must be a list")
        return False
    for index, issue in enumerate(value):
        if not isinstance(issue, dict) or set(issue) != {
            "severity", "candidate", "evidence_refs", "reason",
        }:
            errors.append(f"{label}[{index}] invalid")
            continue
        if issue["severity"] not in {"P0", "P1"}:
            errors.append(f"{label}[{index}].severity invalid")
        if issue["candidate"] not in {"A", "B"}:
            errors.append(f"{label}[{index}].candidate invalid")
        if not isinstance(issue["evidence_refs"], list) or not issue["evidence_refs"]:
            errors.append(f"{label}[{index}] needs evidence_refs")
        elif not set(issue["evidence_refs"]) <= refs:
            errors.append(f"{label}[{index}] contains unknown evidence refs")
        if not nonempty(issue["reason"], 12):
            errors.append(f"{label}[{index}].reason too short")
    return True


def metric(value: object, label: str, refs: set[str], errors: list[str]) -> float | None:
    if not isinstance(value, dict) or set(value) != {
        "score", "evidence_refs", "evidence_type", "confidence", "reason",
    }:
        errors.append(f"{label} invalid")
        return None
    if not isinstance(value["score"], int) or not 1 <= value["score"] <= 10:
        errors.append(f"{label}.score must be 1-10")
    if (
        not isinstance(value["confidence"], (int, float))
        or isinstance(value["confidence"], bool)
        or not 0 <= value["confidence"] <= 1
    ):
        errors.append(f"{label}.confidence must be 0-1")
        return None
    if value["evidence_type"] not in EVIDENCE_TYPES:
        errors.append(f"{label}.evidence_type invalid")
    if not isinstance(value["evidence_refs"], list) or not value["evidence_refs"]:
        errors.append(f"{label} needs evidence_refs")
    elif not set(value["evidence_refs"]) <= refs:
        errors.append(f"{label} contains unknown evidence refs")
    if not nonempty(value["reason"], 12):
        errors.append(f"{label}.reason too short")
    if any(phrase in value["reason"].casefold() for phrase in BANNED):
        errors.append(f"{label}.reason uses unsupported aesthetic shorthand")
    return float(value["confidence"])


def validate(data: object) -> tuple[list[str], list[str], dict]:
    errors: list[str] = []
    escalation: list[str] = []
    derived: dict = {}
    if not isinstance(data, dict) or set(data) != ROOT_KEYS:
        return ["root keys are invalid"], escalation, derived
    if data["schema_version"] != "1.0":
        errors.append("schema_version must be 1.0")
    product_type = data["product_type"]
    if product_type not in RUBRICS:
        errors.append("unknown product_type")
        return errors, escalation, derived
    candidates = data["anonymous_candidates"]
    if not isinstance(candidates, dict) or set(candidates) != {"A", "B"}:
        errors.append("anonymous_candidates must contain A and B")
        return errors, escalation, derived
    refs = {"hard_gate"}
    for candidate_id, candidate in candidates.items():
        if not isinstance(candidate, dict) or set(candidate) != {"evidence_refs"}:
            errors.append(f"candidate {candidate_id} invalid")
            continue
        if not isinstance(candidate["evidence_refs"], list) or not candidate["evidence_refs"]:
            errors.append(f"candidate {candidate_id} needs evidence_refs")
        else:
            refs.update(candidate["evidence_refs"])
    hard_gate = data["hard_gate_summary"]
    if (
        not isinstance(hard_gate, dict)
        or set(hard_gate) != {"result", "evidence_refs"}
        or hard_gate.get("result") != "RENDER_GATE_PASS"
    ):
        errors.append("hard_gate_summary must record RENDER_GATE_PASS")
    dials = data["dials"]
    if not isinstance(dials, dict) or set(dials) != {
        "trust_requirement", "accessibility_strictness", "design_variance",
    }:
        errors.append("dials invalid")
        return errors, escalation, derived
    elif not all(isinstance(value, int) and 1 <= value <= 10 for value in dials.values()):
        errors.append("dial values must be integers 1-10")

    main = data["main_review"]
    if not isinstance(main, dict) or set(main) != {
        "winner", "dimensions", "p0_p1", "hard_gate_conflict",
    }:
        errors.append("main_review invalid")
        return errors, escalation, derived
    if main["winner"] not in {"A", "B", "TIE"}:
        errors.append("main_review.winner invalid")
    if not isinstance(main["hard_gate_conflict"], bool):
        errors.append("main_review.hard_gate_conflict must be boolean")
    validate_issue_list(main["p0_p1"], "main_review.p0_p1", refs, errors)
    dimensions = main["dimensions"]
    if not isinstance(dimensions, dict) or set(dimensions) != RUBRICS[product_type]:
        errors.append("main_review dimensions do not match product rubric")
        return errors, escalation, derived
    scores = {"A": [], "B": []}
    confidences: list[float] = []
    for dimension, result in dimensions.items():
        if not isinstance(result, dict) or set(result) != {"A", "B"}:
            errors.append(f"dimension {dimension} must contain A and B")
            continue
        for candidate_id in ("A", "B"):
            confidence = metric(
                result[candidate_id],
                f"dimensions.{dimension}.{candidate_id}",
                refs,
                errors,
            )
            if confidence is not None:
                confidences.append(confidence)
                scores[candidate_id].append(result[candidate_id]["score"])
    if errors:
        return errors, escalation, derived
    totals = {
        candidate: sum(values) / len(values)
        for candidate, values in scores.items()
    }
    average_confidence = sum(confidences) / len(confidences)
    gap = abs(totals["A"] - totals["B"])
    derived.update(
        totals=totals, average_confidence=average_confidence, score_gap=gap
    )
    computed_winner = (
        "TIE" if totals["A"] == totals["B"]
        else max(totals, key=totals.get)
    )
    if main["winner"] != computed_winner:
        errors.append("main_review.winner does not match rubric scores")
        return errors, escalation, derived
    if average_confidence < 0.78:
        escalation.append("low_confidence")
    if gap < 0.75:
        escalation.append("small_score_gap")
    if main["winner"] in {"A", "B"} and min(scores[main["winner"]]) <= 6:
        escalation.append("weak_core_dimension")
    if dials["trust_requirement"] >= 8:
        escalation.append("high_trust")
    if dials["accessibility_strictness"] >= 8:
        escalation.append("high_accessibility")
    if main["hard_gate_conflict"]:
        escalation.append("hard_gate_conflict")
    if dials["design_variance"] >= 4:
        escalation.append("high_design_variance")
    if main["p0_p1"]:
        escalation.append("main_p0_p1")
    escalation = list(dict.fromkeys(escalation))

    adversarial = data["adversarial_review"]
    arbitration = data["arbitration"]
    final = data["final"]
    if escalation and adversarial is None:
        derived["next"] = "adversarial"
        return errors, escalation, derived
    if not escalation and adversarial is not None:
        errors.append("adversarial_review supplied without deterministic escalation")
        return errors, escalation, derived
    conflict = False
    if adversarial is not None:
        if not isinstance(adversarial, dict) or set(adversarial) != {
            "winner_confirmation", "p0_p1", "evidence_validity_conflict",
            "findings",
        }:
            errors.append("adversarial_review invalid")
            return errors, escalation, derived
        if adversarial["winner_confirmation"] not in {"A", "B", "TIE"}:
            errors.append("adversarial winner invalid")
        validate_issue_list(
            adversarial["p0_p1"], "adversarial_review.p0_p1", refs, errors
        )
        if not isinstance(adversarial["evidence_validity_conflict"], bool):
            errors.append("evidence_validity_conflict must be boolean")
        if not isinstance(adversarial["findings"], list) or not all(
            nonempty(item, 12) for item in adversarial["findings"]
        ):
            errors.append("adversarial findings must be concise strings")
        conflict = (
            adversarial["winner_confirmation"] != main["winner"]
            or bool(adversarial["p0_p1"]) != bool(main["p0_p1"])
            or adversarial["evidence_validity_conflict"]
        )
    if conflict and arbitration is None:
        derived["next"] = "arbitration"
        return errors, escalation, derived
    if not conflict and arbitration is not None:
        errors.append("arbitration supplied without a documented conflict")
        return errors, escalation, derived
    winner = main["winner"]
    issues = main["p0_p1"]
    route = "main"
    if adversarial is not None:
        route = "main+adversarial"
    if arbitration is not None:
        if not isinstance(arbitration, dict) or set(arbitration) != {
            "winner", "p0_p1", "rationale", "evidence_refs",
        }:
            errors.append("arbitration invalid")
            return errors, escalation, derived
        if arbitration["winner"] not in {"A", "B", "TIE"}:
            errors.append("arbitration.winner invalid")
        validate_issue_list(arbitration["p0_p1"], "arbitration.p0_p1", refs, errors)
        if not nonempty(arbitration["rationale"], 20):
            errors.append("arbitration.rationale too short")
        if not isinstance(arbitration["evidence_refs"], list) or not set(
            arbitration["evidence_refs"]
        ) <= refs:
            errors.append("arbitration.evidence_refs invalid")
        winner = arbitration["winner"]
        issues = arbitration["p0_p1"]
        route = "main+adversarial+arbitration"
    expected_final = {
        "winner": winner,
        "verdict": "REQUEST_CHANGES" if issues else "PASS",
        "route": route,
        "review_calls": 1 + int(adversarial is not None) + int(arbitration is not None),
        "escalation_reasons": escalation,
    }
    if final is not None and final != expected_final:
        errors.append("final does not match deterministic orchestration")
    derived["final"] = expected_final
    derived["next"] = "complete"
    return errors, escalation, derived


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("artifact", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.artifact.read_text(encoding="utf-8-sig"))
    except (OSError, json.JSONDecodeError) as exc:
        print("VISUAL_REVIEW_FAIL")
        print(f"- cannot read valid JSON: {exc}")
        return 1
    errors, escalation, derived = validate(data)
    if errors:
        print("VISUAL_REVIEW_FAIL")
        for error in errors:
            print(f"- {error}")
        return 1
    if derived.get("next") == "adversarial":
        print("VISUAL_REVIEW_PASS")
        print("ESCALATE_ADVERSARIAL")
        print("reasons=" + ",".join(escalation))
        return 2
    if derived.get("next") == "arbitration":
        print("VISUAL_REVIEW_PASS")
        print("ESCALATE_ARBITRATION")
        return 3
    data["final"] = derived["final"]
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(
            json.dumps(data, ensure_ascii=False, indent=2) + "\n",
            encoding="utf-8",
        )
    print("VISUAL_REVIEW_PASS")
    print("REVIEW_COMPLETE")
    print(f"winner={data['final']['winner']}")
    print(f"calls={data['final']['review_calls']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
