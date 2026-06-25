# Blind Comparison Results - 2026-06-23

## Scope

- Target 1: Windows network credential manager.
- Target 2: Shift-8 editor workspace.
- Baseline: pre-v2.2 timestamped source backup.
- Candidate: isolated v2.2 worktree.
- Runs were read-only and did not see the competing response or expected result.

## What Passed

- Both versions preserved high-risk workflow and destructive-action semantics.
- After product evidence was supplied, the candidate preserved automatic clearing as intentionally enabled.
- The candidate correctly treated conflicting `auto_clear` literals as out of scope rather than normalizing them.
- Candidate responses consistently improved scan-path specificity, state coverage, scope discipline, and evidence labeling.
- Structural validation, quick validation, and context budgets passed.
- `repair delta` remained 1793 estimated tokens and `verify verify-only` remained 812, identical to v2.1.

## What Failed

The candidate did not reliably emit exactly two explicit deep-mode directions. Across repeated fresh-agent runs it collapsed the exploration into one heading such as:

- `Outcome`
- `Design Result`
- `Proposed Solution`
- `Preserve / Evolve / Replace`

This persisted after the contract was moved into the description, the opening gate, explicit headings, and a response skeleton.

## Verdict

`REQUEST_CHANGES`

Do not publish or synchronize this candidate as v2.2. The acceptance requirement “deep mode must stably produce two structurally distinct directions” is not met. Visual-finished-product superiority was not tested because the pre-implementation behavior gate failed; static proposals must not be reported as rendered visual evidence.

## Next Experiment

Skill prose alone appears insufficient to guarantee the branching behavior in fresh agents. The next bounded experiment should test one of:

1. A dedicated `deep-design` sub-skill whose entire top-level contract is the A/B/Selection artifact.
2. A two-pass workflow where the first pass may only write a direction artifact and the second pass may implement only after that artifact validates.
3. A command-level orchestrator, only if the no-hooks constraint is intentionally relaxed.

Do not add more general UI theory until this routing failure is solved.
