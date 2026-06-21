# Output Templates

Adapt headings to the task. Do not output empty sections.

## Finding Contract

```markdown
### [Severity / Priority] Issue

- Where:
- Evidence:
- User impact:
- Principle:
- Confidence:
- Effort:
- Exact change:
- Expected benefit:
- Verification:
```

## 1. UX Audit Report

```markdown
# UX Audit

## Design Read
[Design Read and dials]

## Executive Summary
- Overall:
- Highest risk:
- Best opportunity:

## Strengths To Preserve
- ...

## Findings
[Highest severity first, using Finding Contract]

## Systemic Patterns
- ...

## Validation Plan
- ...
```

## 2. Prioritized Issue List

```markdown
# Prioritized UX Issues

| Priority | Where | Evidence | User impact | Exact change | Effort | Verification |
| --- | --- | --- | --- | --- | --- | --- |

## Dependencies And Sequencing
- ...
```

## 3. Redesign Plan

```markdown
# Redesign Plan

## Design Read
[Design Read and dials]

## Preserve
- ...

## Evolve
- ...

## Replace
- ...

## Phases
1. [Change] -> success evidence

## Risks And Non-goals
- ...
```

## 4. Code Implementation Plan

```markdown
# UX Implementation Plan

## Goal And Constraints
- User goal:
- Existing stack:
- Behavior to preserve:

## Changes
1. [Component/file] - [exact behavior and UX purpose]

## State Coverage
- Default:
- Loading:
- Empty:
- Error:
- Responsive:
- Accessibility:

## Verification
- Automated:
- Runtime:
- Visual:
```

## 5. Quick Wins

Use only for high-impact, low-risk, low-effort changes. Quick wins do not replace severe fixes.

```markdown
# Quick Wins

| Change | Where | Why now | Expected benefit | Validation |
| --- | --- | --- | --- | --- |
```

## 6. Before / After Rationale

```markdown
# Before / After

## Before
- Observed behavior:
- User cost:

## After
- Exact change:
- Why it fits the Design Read:
- Preserved behavior:
- Expected benefit:

## Evidence
- ...
```

## 7. Final QA Checklist

```markdown
# Final UX QA

## Behavior
- [ ] Primary path
- [ ] Recovery path
- [ ] No data loss or duplicate action

## Components
- [ ] Default/focus/active/disabled
- [ ] Binary and disclosure pairs
- [ ] Loading/success/error

## Layout
- [ ] Supported sizes
- [ ] Long text and translations
- [ ] No clipping or accidental whitespace

## Accessibility
- [ ] Keyboard and focus
- [ ] Semantics and names
- [ ] Contrast and non-color cues
- [ ] Zoom/text scaling/reduced motion

## Resilience
- [ ] Empty/partial/offline/permission
- [ ] i18n/extreme data/missing media

## Engineering
- [ ] Tests/build
- [ ] Runtime console
- [ ] Existing behavior preserved

## Visual Passes
- Confirmation:
- Adversarial:

## Unverified
- ...
```

## Implemented Result

When code was changed, combine:

1. Design Read;
2. highest-impact findings;
3. implemented changes;
4. before/after rationale;
5. final QA checklist;
6. automated and runtime evidence;
7. unverified states and remaining debt;
8. backup path when applicable.

## Writing Rules

- Lead with the outcome or highest risk.
- Keep severity separate from effort.
- Use exact locations and specific verbs.
- Include strengths to preserve in audits and critiques.
- Do not recommend “modernize,” “improve hierarchy,” “add whitespace,” or “make it pop” without a concrete change.
- Do not describe uninspected states as passing.
