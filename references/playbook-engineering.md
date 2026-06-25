# Engineering Playbook

Use for `redesign`, `polish`, `repair`, and every command that modifies code or configuration.

## Shared Preflight

1. Read `ux-core.md`, `implementation-basics.md`, and `recovery-points.md`.
2. Inspect repository instructions, stack, manifests, worktree, design system, tests, critical path, and target files.
3. Select L1/L2/L3 and verify the recovery point.
4. Read `stateful-workflows.md` when persistence, async work, files, payments, permissions, submission, concurrency, or external state is involved.
5. Define success evidence before editing.

## `redesign`

- Mode: `full` for a new project; `delta` for subsequent increments.
- Define Preserve / Evolve / Replace.
- Preserve framework, routes, navigation labels, field names, data contracts, legal copy, brand identity, and working behavior unless explicitly authorized.
- Implement small coherent increments and verify behavior and appearance after each increment.

## `polish`

- Use after the feature works.
- Check system drift, component anatomy, complete states, responsive behavior, accessibility, copy, themes, and visual consistency.
- Fix scoped defects only; do not reopen product architecture without evidence.
- Run confirmation and adversarial QA.

## `repair`

- Mode: always `delta` unless the target or goals materially changed.
- Treat supplied review findings as the bounded repair scope.
- Reproduce or verify each finding before changing it.
- Read only references relevant to the finding.
- Do not rewrite the Design Read; output `Design Read delta: unchanged` unless evidence changed.
- Do not regenerate a complete report after each repair.
- Complete only when the targeted findings are fixed, regression checks pass, and remaining issues are explicit.

## Implementation Loop

1. Record the state model and invariants where required.
2. Add or identify a failing test for fragile behavior.
3. Make the smallest complete change.
4. Run focused checks.
5. Inspect relevant runtime, responsive, accessibility, and visual states.
6. Repeat until completion gates pass.

## Stop Conditions

Stop and report rather than claiming completion when:

- a required recovery point failed;
- the same high-risk defect survives two repair passes;
- P0/P1 behavior cannot be exercised in the target runtime;
- new authority, destructive action, migration, or external coordination is required;
- evidence contradicts the requested design direction.

## Output

- Intermediate: Changed / Verified / Remaining / Blockers.
- Final: only after production gates pass, include recovery point, implementation, evidence labels, QA, unverified states, and restore method.
