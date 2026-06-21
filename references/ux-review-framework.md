# UX Review Framework

Use this reference for evidence gathering, critical-path analysis, conflict resolution, and prioritized recommendations. Read `ux-principles-from-books.md` first.

## 1. Define The Review

Identify:

- target surface, route, component, flow, or screenshot;
- command and whether the task is read-only or Implement;
- primary user and usage context;
- primary user job;
- business outcome;
- risk level and reversibility;
- evidence available and evidence missing.

Resolve a stable target where possible. A source path is more stable than a temporary localhost port.

## 2. Perform The Design Read

Follow `design-read-and-dials.md`. The Design Read determines register, priorities, references, and the weight given to visual taste.

## 3. Map The Critical Path

Trace:

1. Entry: how users arrive and understand where they are.
2. Orientation: what they must know before acting.
3. Decision: choices, comparisons, uncertainty, and consequences.
4. Action: the primary input or control.
5. Waiting: latency, progress, disabled behavior, and interruption.
6. Feedback: confirmation of system status and result.
7. Recovery: correction, retry, undo, restore, support, and re-entry.
8. Completion: outcome, record, and next useful action.

Mark dead ends, hidden requirements, duplicated effort, state loss, unexplained waits, and cross-channel gaps.

## 4. Inspect Evidence

### Content and information

- headings, labels, CTA copy, helper text, errors, confirmations;
- ordering, grouping, progressive disclosure, navigation, and search;
- definitions, freshness, units, constraints, availability, and consequences.

### Interaction

- default, hover, focus, active, selected, disabled, loading, success, error, empty, offline, permission, and partial states;
- keyboard, pointer, touch, screen-reader names, focus order, zoom, text scaling, and reduced motion;
- cancellation, undo, retry, autosave, drafts, and recovery.

### Layout and visual system

- hierarchy, scan path, alignment, spacing rhythm, density, line length, and large-space purpose;
- recognizability of controls before hover;
- responsive reflow, overflow, clipping, and long translations;
- theme and mode parity.

### Engineering reality

- current stack, component library, tokens, shared patterns, routing, persistence, and state model;
- build and runtime errors;
- implementation constraints that make a recommendation infeasible or risky.

## 5. Classify Findings

Use `severity-rubric.md`. For every finding record:

- where;
- evidence;
- violated principle or failed user need;
- user impact;
- severity and priority;
- confidence;
- effort separately;
- exact recommendation;
- expected benefit;
- validation method.

Do not inflate severity to make a recommendation feel important.

## 6. Resolve Conflicts

Apply the book-derived priority ladder. State the trade-off when two valid principles conflict.

Examples:

- Preserve a familiar dense table for expert work instead of turning each row into spacious cards.
- Add review friction to a destructive bulk action even when it adds a step.
- Break local component consistency when the existing component hides a material consequence.
- Preserve brand expression on a landing page but reduce it inside checkout.

## 7. Recommend The Smallest Complete Change

Recommendations should be:

- specific enough to implement;
- scoped to the evidence;
- complete across relevant states;
- compatible with the existing system;
- paired with a verification method.

Quick wins do not outrank severe issues. Longer-term directions must be clearly separated from current fixes.

## 8. Verify

For code changes, follow `implementation-rules.md` and `ux-detectors.md`.

A passing build proves syntax and integration, not usability or visual quality. A screenshot proves appearance in one state, not behavior. Match evidence to the claim.

## Common Review Failures

- Reviewing only the happy path.
- Treating visual novelty as improvement.
- Giving generic advice without location or implementation detail.
- Using a landing-page heuristic on operational UI.
- Reporting accessibility from color screenshots alone.
- Recommending fewer clicks without considering comprehension or risk.
- Assuming an existing design system is automatically usable or accessible.
- Confusing absence of detected problems with completion.
