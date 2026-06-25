---
name: ux-visual-review
description: Validate real rendered UI evidence with deterministic clipping, overflow, scale, state, and key-control gates, then run token-bounded calibrated visual comparison with conditional adversarial review and arbitration. Use after visual implementation or for release-grade visual verification; do not use for static-only source review or before a target can be rendered.
---

# UX Visual Review

Keep facts and taste separate. A reviewer cannot override a failed hard gate.

## Inputs

Require real runtime evidence, supported sizes and scales, protected evidence, product type, user task, and anonymous candidate screenshots when comparing alternatives.

Read:

- `references/render-evidence-contract.md` before collecting geometry;
- `references/review-contract.md` before subjective review;
- one product rubric from `references/product-rubrics.md`.

## Workflow

1. Create `render-evidence.json` in the system temporary directory.
2. Run `validate_render_evidence.py`. Stop with `REQUEST_CHANGES` unless stdout contains `RENDER_GATE_PASS`.
3. For A/B comparison, run `prepare_blind_review.py`. Give the reviewer packet to one calibrated main reviewer; retain the mapping separately.
4. Require evidence-bound scores. Run `validate_visual_review.py`.
5. If stdout requests `ESCALATE_ADVERSARIAL`, obtain only the adversarial fields and validate again.
6. If stdout requests `ESCALATE_ARBITRATION`, obtain only the arbitration fields and validate again.
7. Run `render_review_summary.py`. Return hard-gate result, subjective result, escalation path, agreement, unverified states, and call count.

## Rules

- Use one main reviewer unless deterministic escalation rules fire.
- Never use simple majority voting.
- Never send source identities, expected winners, implementation history, or hidden anchor answers to reviewers.
- Keep main reviewer text input at most 1200 estimated tokens and output at most 350; adversarial 650/220; arbitration 450/180.
- Treat screenshot-only, browser-only, and native-runtime evidence as different evidence levels.
- If real runtime evidence is unavailable, return `BLOCKED`; do not downgrade to static visual approval.
