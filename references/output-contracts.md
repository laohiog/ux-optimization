# Output Contracts

Do not output empty sections. Lead with the result or highest risk.

## Full Finding

```markdown
### [Severity / Priority] Issue
- Where:
- Evidence and label:
- User impact:
- Principle:
- Confidence:
- Effort:
- Exact change:
- Expected benefit:
- Verification:
```

## Full Mode

Use once at the start of a new audit, design, or implementation:

```markdown
## Design Read
[surface, goals, path, risks, register, priority, visual depth, intent, scan path, memory point, evidence, assumptions, unknowns, six dials]

## Visual Directions
[deep only: summarize Direction A, Direction B, scores, rejected constraints, chosen direction, rationale, validated artifact path]

## Outcome
[assessment or goal]

## Findings / Changes
[prioritized full findings or implementation plan]

## Verification Plan
[automated, runtime, visual, accessibility]
```

## Delta Mode

Use for follow-up repair:

```markdown
Design Read delta: unchanged

## Changed
## Verified
## Remaining
## Blockers
```

Keep routine intermediate updates near 300–500 words. Do not repeat the full audit, complete Design Read, or historical rationale.

## Verify-only

```markdown
## Findings
## Evidence
## Required Fixes
## Verdict
```

Verdict is `PASS`, `REQUEST_CHANGES`, or `BLOCKED`. Findings lead; do not edit files.

## Final Implemented Result

Generate only after completion gates pass:

1. Design Read or Design Read delta;
2. recovery point and restore method;
3. implemented changes;
4. selected visual direction and why the alternative was rejected, when visual depth is `deep`;
5. before/after rationale and whether the memory point held;
6. evidence labels and executed checks;
7. runtime, accessibility, responsive, confirmation visual QA, and adversarial visual QA;
8. render hard-gate result, subjective review route, agreement, and review-call cost;
9. unverified visual and behavioral states and remaining debt.

## Writing Rules

- Use exact locations and specific verbs.
- Separate severity, confidence, and effort.
- Preserve strengths and existing system decisions that serve the brief.
- Never say “modernize,” “improve hierarchy,” “add whitespace,” or “make it pop” without a concrete change.
- Never describe uninspected states as passing.
