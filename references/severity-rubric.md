# UX Severity Rubric

Severity describes user harm. Priority combines severity with frequency, reach, recoverability, confidence, and sequencing. Effort is separate.

## Critical / P0

Fix before release or immediately when an issue:

- blocks the primary task;
- creates material risk of data loss, financial loss, privacy exposure, legal failure, or physical harm;
- makes the core task inaccessible to a major assistive-technology or input group;
- uses deception, hidden cost, coercion, forced continuity, or obstructive cancellation;
- traps users without recovery;
- breaks the service chain required to deliver the promised outcome.

Examples: payment cannot complete; destructive action has no review or recovery; form errors erase all entered data; core action requires hover.

## High / P1

Prioritize in the next iteration when an issue:

- allows completion only through major confusion, repeated failure, or external help;
- adds substantial friction to frequent work;
- omits feedback for saving, loading, payment, syncing, permission, or destructive actions;
- uses labels or navigation that conflict with the user’s mental model;
- undermines a trust-critical decision;
- creates a broad accessibility barrier without fully blocking all users.

## Medium / P2

Fix after P0/P1 or alongside related work when:

- the flow works but requires extra reading, guessing, scrolling, clicks, or rework;
- hierarchy, grouping, density, or affordance slows scanning;
- an empty, loading, success, or partial state is weak but recoverable;
- inconsistent components or copy create friction;
- responsiveness or long content is awkward but usable.

## Low / P3

Schedule as polish when:

- impact on completion or trust is small;
- the issue is a minor spacing, icon, tonal, or motion inconsistency;
- the change adds delight after hygiene passes.

Do not fill a report with P3 observations while P0/P1 issues remain.

## Priority Adjustment

Adjust after assigning severity:

- Frequency: how often the issue appears.
- Reach: how many users or roles it affects.
- Recoverability: whether users can retry, undo, or use another path.
- Context risk: money, identity, privacy, legal, safety, work-critical data.
- Confidence: direct runtime evidence vs heuristic inference.
- Dependency: whether another fix must happen first.
- Effort: only as a tie-breaker among similar impact.

Optional score:

`Impact priority = severity × frequency × non-recoverability × confidence`

Do not present the number as objective truth.

## Finding Contract

Each finding includes:

- location and state;
- observable evidence;
- user impact;
- violated principle or unmet need;
- severity and priority;
- confidence;
- implementation effort separately;
- exact change;
- expected benefit;
- verification.

If a finding depends on unavailable interaction or user data, mark it as a hypothesis.
