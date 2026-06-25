# UX Severity Rubric

Severity describes user harm. Priority also considers frequency, reach, recoverability, confidence, dependency, and sequencing. Effort remains separate.

## Critical / P0

Fix before release or immediately when an issue blocks the primary task; risks material data, financial, privacy, legal, or physical harm; blocks a major accessibility group; uses deception or obstruction; traps users without recovery; or breaks the service chain required for the promised outcome.

## High / P1

Prioritize next when completion requires major confusion, repeated failure, or external help; frequent work has substantial friction; saving, syncing, payment, permission, or destructive feedback is absent; labels conflict with mental models; trust is undermined; or accessibility broadly limits use.

## Medium / P2

Fix after P0/P1 when the flow works but requires extra reading, guessing, scrolling, clicks, or rework; hierarchy or affordance slows scanning; an edge state is weak but recoverable; or responsiveness and long content are awkward but usable.

## Low / P3

Schedule as polish when impact on completion and trust is small: minor spacing, icon, tone, motion, or delight after hygiene passes.

## Adjustment

- Increase priority for high frequency, broad reach, low recoverability, consequential context, direct evidence, or dependency blocking.
- Reduce confidence when evidence is heuristic or the state was not run.
- Use effort only as a tie-breaker among similar impact.
- Do not fill a report with P3 while P0/P1 remains.

Every finding follows the Finding Contract in `ux-core.md` and labels unavailable interaction evidence as a hypothesis.
