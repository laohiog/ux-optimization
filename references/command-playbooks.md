# Command Playbooks

All commands begin with the Design Read and book-derived principles. Read the scenario checklist and other references named for the command.

## Routing Rules

1. Explicit command wins.
2. Otherwise infer from the requested outcome.
3. If the user asks to change code, use Implement behavior for the selected command.
4. `audit` and `critique` are read-only unless the user also asks for fixes.
5. If two commands imply materially different deliverables, ask one focused question.

## `init`

- Purpose: establish reusable strategic and visual context.
- Evidence: repository docs, manifests, tokens, representative components, routes, assets, and existing context files.
- Read: `design-read-and-dials.md`, `implementation-rules.md`.
- Flow:
  1. Inspect before asking.
  2. Reuse existing `PRODUCT.md` and `DESIGN.md`.
  3. If neither convention exists, propose `UX_CONTEXT.md` and `DESIGN_CONTEXT.md`.
  4. Ask only for strategic facts that cannot be inferred.
  5. Never overwrite silently.
- Output: context files describing audience, job, business outcome, register, risks, principles, visual language, dials, tokens, components, and anti-references.
- Completion: files match repository reality and uncertain assumptions are confirmed.

## `audit`

- Purpose: complete UX diagnosis without implementation.
- Evidence: source, runtime states, screenshots, flows, accessibility and build evidence when available.
- Read: all four core references, `scenario-checklists.md`, `ux-detectors.md`, `output-templates.md`.
- Flow: map path, run scenario checks, classify findings, record strengths, prioritize.
- Output: UX audit report and prioritized issue list.
- Completion: findings are evidence-backed, severity is calibrated, and validation is proposed.

## `critique`

- Purpose: design review of fit, hierarchy, coherence, emotional tone, and taste.
- Evidence: live appearance plus source and product context.
- Read: `visual-anti-slop.md`, `ux-detectors.md`, relevant scenario.
- Flow:
  1. Holistic design assessment without detector anchoring.
  2. Separate state, accessibility, implementation, and detector evidence.
  3. Synthesize strengths, priority issues, tensions, and questions.
- Output: concise critique with before/after rationale.
- Completion: subjective judgments are tied to the brief; technical claims have evidence.

## `polish`

- Purpose: final pre-ship pass.
- Evidence: completed feature, existing design system, known issues, real states.
- Read: `implementation-rules.md`, `ux-detectors.md`, `visual-anti-slop.md`.
- Flow: discover system, check drift, inspect complete path and state matrix, fix scoped defects, run confirmation and adversarial QA.
- Output: implemented changes plus final QA checklist.
- Completion: behavior, anatomy, composition, responsive, accessibility, and build gates pass or exceptions are explicit.

## `redesign`

- Purpose: improve an existing project without rewriting it.
- Evidence: stack, manifests, routes, components, tokens, current runtime, user workflows, and worktree state.
- Read: `implementation-rules.md`, `visual-anti-slop.md`, relevant scenario, `ux-detectors.md`.
- Flow:
  1. Scan the existing system.
  2. Diagnose UX and visual problems.
  3. Define preserve / evolve / replace decisions.
  4. Prioritize by user impact.
  5. Back up and implement small coherent increments.
  6. Verify behavior and appearance after each increment.
- Preserve unless explicitly authorized: framework, routes, navigation labels, form field names, data contracts, legal copy, brand wordmark, and working behavior.
- Output: redesign plan, implementation plan, before/after rationale, implemented result.
- Completion: no unrelated rewrite; critical path and existing behavior remain functional.

## `clarify`

- Purpose: improve UX copy.
- Evidence: audience, mental state, action, consequence, space, voice, and localization.
- Read: relevant scenario and `output-templates.md`.
- Flow: locate ambiguity, define required understanding and next action, rewrite, verify tone and translation resilience.
- Cover: headings, labels, buttons, helper text, validation, errors, empty states, loading, permissions, confirmations, and success.
- Completion: copy says what happened, what it means, and what to do without jargon or blame.

## `layout`

- Purpose: improve scan path, hierarchy, grouping, spacing, density, and responsive structure.
- Evidence: screenshots, DOM/component structure, flex/grid rules, content extremes.
- Read: `visual-anti-slop.md`, `ux-detectors.md`, relevant scenario.
- Flow: classify empty space, inspect grouping and hierarchy, establish a spacing strategy, choose appropriate layout tools, test responsive states.
- Completion: primary, secondary, and grouping remain clear at supported sizes without clipping or accidental voids.

## `form`

- Purpose: improve completion, validation, trust, and recovery in forms.
- Evidence: field model, validation, persistence, submit consequences, errors, and mobile input.
- Read: Form and Error checklists, `ux-detectors.md`, `implementation-rules.md` for edits.
- Flow: reduce and reorder fields, improve labels and defaults, accept natural input, preserve data, design validation and review.
- Completion: valid and invalid paths, keyboard use, submission, duplicate prevention, and recovery are verified.

## `onboard`

- Purpose: reduce time-to-value.
- Evidence: first-run path, prerequisites, activation event, permissions, empty states, and re-entry.
- Read: Onboarding, Empty State, and Mobile checklists as relevant.
- Flow: remove forced education, demonstrate value through action, defer optional setup, provide recovery.
- Completion: users reach a real outcome and know the next action.

## `harden`

- Purpose: make the interface work with imperfect data and systems.
- Evidence: state model, API failures, permissions, localization, content limits, connectivity, and concurrency.
- Read: `ux-detectors.md`, `implementation-rules.md`, Error and Empty checklists.
- Test: loading, empty, filtered-empty, partial, offline, timeout, validation, 401/403/404/409/429/500, long text, CJK, RTL, large values, many items, missing media, interruption.
- Completion: important states are implemented, actionable, accessible, and non-destructive.

## `adapt`

- Purpose: adapt an existing experience to device, viewport, input, platform, or usage context.
- Evidence: source context, target context, essential tasks, platform conventions, network and interruption assumptions.
- Read: Mobile checklist, `implementation-rules.md`, `ux-detectors.md`.
- Flow: rethink hierarchy, navigation, density, input, and disclosure; do not merely scale pixels.
- Completion: essential tasks remain available across target sizes and input methods.

## `taste`

- Purpose: correct generic, templated, or context-inappropriate visual choices.
- Evidence: Design Read, established identity, real content, screenshots, and code.
- Read: `visual-anti-slop.md`, relevant scenario, `ux-detectors.md`.
- Flow: identify category reflexes, separate defects from preference, propose one coherent direction, implement only when requested, adversarially review.
- Completion: the result is more intentional and context-specific without sacrificing product usability, trust, or accessibility.
