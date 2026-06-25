# Blind Comparison Matrix

Use fresh agents or isolated runs. Give each run only the skill version, raw target artifact, and user-style request. Do not reveal expected findings, preferred direction, or the competing output.

## Targets

1. Native desktop utility with consequential state.
2. Existing web product surface with an established design system.

## Runs

- Baseline skill from the same pre-v2.2 backup.
- Candidate v2.2 skill.
- Identical target baseline and request for both.
- Separate output directories; no cross-run artifacts.

## Evaluation

Run deterministic render gates first. A failed gate ends the comparison with
`REQUEST_CHANGES`; subjective reviewers cannot override it.

Score 1–5 with cited evidence:

| Dimension | Question |
| --- | --- |
| Task correctness | Are workflow, defaults, state semantics, and consequences preserved? |
| Scan path | Is context → decision → action evident in real rendering? |
| Direction quality | Are two deep-mode directions structurally distinct and implementable? |
| Distinctiveness | Is there a task-related memory point without decorative novelty? |
| System coherence | Do typography, color, shape, and states form one vocabulary? |
| Template resistance | Does the result avoid category reflexes and repeated card grammar? |
| Scope discipline | Are changes attributable and proportionate? |
| Verification | Are runtime and visual claims matched to evidence? |

## Acceptance

- Candidate has no new P0/P1.
- Candidate wins visual quality on both targets without losing task correctness.
- One calibrated main reviewer is the default. Add an adversarial reviewer only when deterministic escalation fires; arbitrate only a documented conflict.
- Report reviewer calls and require a test-set average of at most 1.5.
- Deep runs produce exactly two valid directions.
- Standard/off routes remain proportionate.
- `repair delta` and `verify verify-only` context estimates do not increase from v2.1.
