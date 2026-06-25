# Diagnose Playbook

Use for `audit`, `critique`, `harden`, and `verify`. Read `ux-core.md`; add Design Read, severity, scenario, visual, and verification references only as routed by `SKILL.md`.

## Shared Rules

- Explicit intent wins; otherwise infer from the requested outcome.
- `audit`, `critique`, and `verify` are read-only unless the user separately authorizes fixes.
- Inspect the target, critical path, complete states, and available evidence.
- Distinguish deterministic defects, contextual judgments, runtime-only claims, and unknowns.
- Prefer a few high-impact findings over exhaustive cosmetic noise.

## `audit`

- Purpose: complete evidence-based UX diagnosis.
- Mode: normally `full`.
- Flow: Design Read; map entry, orientation, decision, action, waiting, feedback, recovery, completion; apply relevant scenario checks; classify findings; preserve strengths; prioritize.
- Output: full audit findings and validation plan.
- Complete when findings satisfy the Finding Contract and severity is calibrated.

## `critique`

- Purpose: assess hierarchy, coherence, emotional tone, visual fit, and context.
- Mode: `full` for a new target; `delta` for a repeated pass.
- Flow: assess whole composition first; separate taste from accessibility, state, and implementation evidence; apply visual rules only after the brief.
- Output: concise critique and before/after rationale.
- Complete when subjective judgments are tied to goals and technical claims have evidence.

## `harden`

- Purpose: make the interface survive imperfect data, systems, users, and environments.
- Flow: inspect state model and test loading, empty, filtered-empty, partial, timeout, offline, validation, permission, conflict, rate limit, server failure, long text, CJK, RTL, large values, missing media, interruption, and concurrency as relevant.
- For code edits, route to `playbook-engineering.md`, recovery points, and stateful workflows.
- Complete when important states are actionable, accessible, non-destructive, and evidence-labeled.

## `verify`

- Purpose: validate implementation claims and acceptance evidence without editing.
- Mode: always `verify-only`.
- Flow: inspect diff, source, tests, logs, screenshots, runtime evidence, and recovery record; re-run safe checks; label every claim; identify missing tests and overclaims.
- Output: Findings / Evidence / Required Fixes / Verdict.
- Complete with `PASS`, `REQUEST_CHANGES`, or `BLOCKED`.
