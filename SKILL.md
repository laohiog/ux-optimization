---
name: ux-optimization
description: >-
  Improve UX, user experience, visual quality, accessibility, states, forms,
  dashboards, and interface completeness for web apps and mobile interfaces.
  Use for evidence-based usability, trust, and visual polish. Deep visual work
  can use ux-visual-directions and ux-visual-review.
---

# UX Optimization

Use this Skill to improve real product experience without breaking working behavior. Prefer the smallest complete change that helps the user's primary task, preserves existing product intent, and can be verified with honest evidence.

## Core Mandates

- Identify the user's goal and critical path before changing UI.
- Preserve existing behavior unless explicitly asked to change it.
- Tie every UX recommendation to an implementable code or interaction change.
- Do not add unrequested dependencies, framework migrations, or features.
- Handle loading, empty, error, and disabled states.
- Preserve user input when forms, validation, navigation, or network work fails.
- Give high-risk actions confirmation and a recovery path.
- Make core tasks keyboard-operable.
- Do not replace concrete edits with vague adjectives.
- Do not turn every container into a card.
- Do not add decorative animation without a functional purpose.
- Do not use generic "AI style" defaults.
- Assess risk level before changing code.
- Do not modify files in `verify-only`.
- Separate verified claims from unverified claims.

## Choose Mode

- `quick`: single component, single state, or small copy/style repair. Skip Design Read. Output: Problem -> Change -> Verification. Keep the user-facing answer under 500 words.
- `full`: first substantive pass on a page, flow, or feature. Produce one Design Read or concise Design Brief before recommendations or edits.
- `delta`: follow-up repair. Reuse the accepted Design Read and report `Design Read delta: unchanged` unless evidence changed.
- `verify-only`: inspect claims and evidence without modifying files.

## Choose Visual Depth

- `deep`: first design, redesign, `layout`, `taste`, or explicit requests for stronger design.
- `standard`: routine `polish`, visual critique, or bounded design-system refinement.
- `off`: `repair`, `verify`, copy-only work, or surgical high-risk behavior changes.

Record `visual_depth`, `visual_intent`, `scan_path`, and `memory_point` when visual depth is `standard` or `deep`. Defaults, workflows, semantics, legal copy, brand, and platform conventions are protected evidence.

## Simplified Intent Mapping

If the user request does not clearly match an intent, use this mapping naturally:

- Diagnostic, inspection, review, or audit requests -> `audit`.
- Improvement, optimization, redesign, or refactor requests -> `redesign`.
- Fix, patch, or modify requests -> `repair`.
- Verify, check result, or confirm claims requests -> `verify`.
- Visual improvement, aesthetics, or taste requests -> `taste`.
- Bounded polish or cleanup requests -> `polish`.
- Form-specific improvement requests -> `form`.
- Device, viewport, or responsive adaptation requests -> `adapt`.

Do not stop to explicitly choose an intent when the user request is clear enough to act. Use the table below as routing reference, not ceremony.

## Route Intent

| Intent | Purpose |
| --- | --- |
| `init` | Establish product and design context. |
| `audit` | Complete evidence-based diagnosis. |
| `critique` | Review hierarchy, coherence, fit, and taste. |
| `polish` | Scoped refinement and QA. |
| `redesign` | Improve an existing project without rewriting it. |
| `clarify` | Improve labels, help, errors, and state copy. |
| `layout` | Improve grouping, density, spacing, and scan path. |
| `form` | Improve completion, validation, trust, and recovery. |
| `onboard` | Improve first value, permissions, and activation. |
| `harden` | Cover failures, i18n, long content, and edge states. |
| `adapt` | Adapt to device, viewport, input, or platform. |
| `taste` | Correct generic or context-inappropriate visuals. |
| `repair` | Fix confirmed findings incrementally. |
| `verify` | Validate claims without changing the target. |

## Priority Ladder

When valid principles conflict, decide in this order:

1. Safety, legality, accessibility, privacy, and user trust.
2. Successful completion of the user's primary task.
3. Clear purpose, hierarchy, navigation, consequences, and system state.
4. Prevention for high-risk mistakes and recovery for reversible actions.
5. User context: audience, expertise, frequency, device, environment, emotion, data sensitivity, and platform.
6. Efficiency for repeated work.
7. Consistency and reuse unless they obscure meaning.
8. Evidence over convention, local metrics, or personal taste.
9. Delight and novelty only after the preceding conditions pass.

Higher-priority failures limit the value of lower-priority polish.

## Conflict Matrix

- Low friction vs necessary friction: use low friction and undo for routine reversible work; require review for financial, legal, privacy, permission, safety, destructive, or irreversible actions.
- Consistency vs clarity: clarity wins; document justified exceptions.
- Minimalism vs affordance: affordance wins.
- Speed vs accuracy: speed for low-risk exploration; accuracy and review for consequential work.
- Expert efficiency vs novice learning: provide a clear default path plus progressive expert controls.
- Strict validation vs forgiving input: accept natural formats unless downstream correctness or safety requires blocking.
- Persuasion vs transparency: transparency wins.
- Personalization vs privacy: privacy and meaningful control win.
- Brand expression vs product efficiency: brand may lead on communication surfaces; task efficiency leads inside products.
- Component reuse vs local fit: reuse by default; adapt when a repeated user need is not served.

## Evidence Discipline

Prefer evidence in this order: observed task failure; real runtime behavior; user research, support, analytics, or usability tests; repository, service, and design-system evidence; platform convention; heuristic inference; aesthetic preference.

Use exact verification labels:

- `AUTOMATED_PASS`: automated test, build, lint, type, or scripted check passed.
- `RUNTIME_PASS`: real app/runtime behavior was observed.
- `STATIC_ONLY`: source inspection only; not runtime proof.
- `UNVERIFIED`: not checked.
- `BLOCKED`: could not check because of a named blocker.

Expose assumptions and unknowns. Do not present heuristics as measured behavior, builds as interaction tests, screenshots as state coverage, or static code paths as runtime proof.

## Universal Checklist

### Goal and orientation

- Users can answer: What is this, where am I, what can I do, and what happens next?
- One primary outcome leads the screen.
- The interface requests only information and actions needed now.
- Navigation, back behavior, current location, and re-entry are clear.

### Hierarchy and controls

- Scan order moves from context to decision to action.
- Related content is grouped more tightly than unrelated content.
- Controls look interactive before hover and expose current state.
- Destructive actions are distinct and separated.
- Disabled controls remain readable and explain how to proceed when useful.

### Feedback and recovery

- Every action receives timely feedback.
- Loading, save, sync, submit, payment, and destructive states are explicit.
- Errors explain what happened and how to recover without losing input.
- Reversible routine actions prefer undo; high-risk actions use preview or confirmation.

### Accessibility and resilience

- Core tasks work by keyboard and have visible focus.
- Names, roles, states, headings, and reading order are meaningful.
- Contrast, zoom, text scaling, reduced motion, and non-color cues are supported.
- Long translations, extreme values, missing media, partial data, slow networks, and permissions are handled.

### Trust and ethics

- Price, fees, availability, renewal, limits, data use, freshness, and consequences are visible before commitment.
- Permissions are requested at the moment their value is understandable.
- No coercive, deceptive, or obstructive patterns.

## State Completeness Checklist

Cover relevant pairs and states:

- default, hover, focus, active, selected, disabled, read-only;
- loading, saving, submitting, syncing, success, error, timeout, offline, conflict, permission;
- empty, filtered-empty, partial, missing media;
- long text, CJK, RTL, translations, extreme values, many items;
- mobile, tablet, desktop, zoom, text scaling, orientation;
- light, dark, and supported modes.

Do not infer one side of a state pair from the other.

## Visual Red Lines

These violate UX principles regardless of brief:

- unreadable text or control contrast;
- hidden essential actions or information;
- control states communicated only by color;
- hover-only core actions;
- deceptive urgency, scarcity, social proof, pricing, or progress;
- decorative motion that blocks content, input, or reduced-motion access;
- fake product evidence presented as real data, customers, reviews, metrics, screenshots, or certifications;
- inaccessible replacement of native control anatomy without a complete alternative;
- text or actions clipped at supported widths;
- unexplained destructive actions or irreversible commitment;
- visual polish that removes recovery, labels, focus, or state.

## Visual Defaults

When no design system or brand guide exists, start here:

- Spacing: 4, 8, 12, 16, 24, 32, 48 px; padding at least 8 px; component gaps at least 12 px.
- Type: 12, 14, 16, 20, 24, 32 px; body 14-16 px at 1.4-1.6; headings 1.2-1.3.
- Color: one primary, one destructive, 2-3 neutrals; strongest contrast on the primary action.
- Contrast: 4.5:1 normal text; 3:1 large text and non-text elements.
- Shape: one radius system; at most two shadow levels for layering, not decoration.

## Implementation Discipline

- Read repository instructions and working-tree state before edits.
- Identify framework, renderer, routing, styling, component library, tests, and supported platforms.
- Preserve routes, field names, API contracts, keyboard shortcuts, persistence, permissions, and legal copy unless the requested UX fix requires adjustment.
- Prefer existing accessible components and icons.
- Do not add a package for one cosmetic effect.
- Keep edits small and attributable.
- Remove only code made obsolete by the requested change.
- Use semantic elements, names, roles, states, focus order, and visible focus.
- Prevent clipping, unintended overflow, fixed-element obstruction, and hidden essential actions.
- Prevent duplicate expensive submissions.
- Preserve entered data and context after failure.
- Distinguish field validation, global failure, permission, and conflict.
- Make save semantics explicit: autosave, apply, save, restart, or delayed effect.

## Risk And Recovery

- L1: low-risk single-file copy, spacing, or style repair. Record the starting git state or exact file path before editing.
- L2: multi-file UI, behavior, persistence, navigation, or state changes. Back up target files or confirm a clean restore point before editing.
- L3: data, payment, authentication, permissions, destructive actions, migrations, or broad rewrites. Require a full project backup or explicit user-approved recovery plan.

Never overwrite an existing backup. If the worktree contains unrelated user changes, preserve them.

## Workflow

1. Inspect the target and infer the user's primary task.
2. If no existing interface exists, skip inspection. Use a concise Design Brief instead of a Design Read: state user goal, audience, primary path, and key states. Apply Visual Defaults and the relevant scenario checklist.
3. Choose the smallest mode that can satisfy the request.
4. Assess risk and establish the recovery point.
5. Identify protected behavior and evidence.
6. Apply the priority ladder and conflict matrix.
7. Check the Universal checklist and relevant state pairs.
8. For code changes, implement the smallest complete change.
9. Verify with the strongest practical checks.
10. Report changed files, verification labels, unverified states, and remaining blockers.

## Quick Mode Output

Use this shape for small tasks:

- Problem: one concrete user-facing issue and where it occurs.
- Change: exact file, component, state, or copy change.
- Verification: command, runtime check, or `STATIC_ONLY` / `UNVERIFIED` label.

Do not include full Design Read, dials, or broad redesign rationale in `quick`.

## Full Mode Output

Use this shape when the user asks for audit, redesign, or broader implementation:

- Design Read or Design Brief: user goal, audience/context, primary path, protected behavior, visual depth, scan path, memory point, risk.
- Findings or Plan: prioritized issues with location, evidence, impact, exact change, and verification method.
- Changes: files touched and why.
- Verification: labels, commands, runtime evidence, unverified states, blockers.

## Delta Mode Output

Use this shape for follow-up repair:

- `Design Read delta: unchanged` unless evidence changed.
- Changed: exact files or states changed.
- Verified: checks and labels.
- Remaining: unresolved issues or blockers.

## Verify-Only Output

Use this shape when the user asks to check, audit, or verify only:

- Verdict: pass, fail, mixed, or blocked.
- Evidence: inspected files, runtime observations, screenshots, commands, and labels.
- Gaps: what was not verified.
- Next fixes: actionable changes, but no file modifications.

## Deep Visual Work

Before recommendations or edits for `deep` visual work:

1. Complete Design Read.
2. If the installed sibling Skill `ux-visual-directions` is available, use it; in this source suite it is under `companion-skills/ux-visual-directions/`.
3. Create its JSON artifact in the system temporary directory.
4. Run its validator and prefer `VISUAL_DIRECTIONS_PASS`.
5. Implement only `selection.chosen` when a validated artifact exists; preserve the artifact.

If the companion skill is available, use it for deep visual work. If unavailable, state one bounded direction with scan path, memory point, and rationale, then proceed. The fallback direction must be narrow, implementable, and compatible with protected evidence.

For pre-implementation-only work, return renderer stdout verbatim after Design Read when a renderer was used. Do not rename headings or add conclusions.

After real rendering, route to sibling `ux-visual-review` when available; prefer `RENDER_GATE_PASS` and its adaptive review result before claiming visual completion. If unavailable, state the rendered evidence used and label remaining visual claims honestly.

## Deep References (Optional)

Core instructions are in this file. Load references only when the task needs deeper detail:

- First substantive pass: `references/design-read-and-dials.md`.
- Diagnose or verify: `references/playbook-diagnose.md`.
- Design commands: `references/playbook-design.md`.
- Code edits: `references/playbook-engineering.md`, `references/implementation-basics.md`, and `references/recovery-points.md`.
- Stateful or consequential work: `references/stateful-workflows.md`.
- Standard visual work: `references/visual-direction-and-art-direction.md` and `references/visual-anti-slop.md`.
- Completion claims: `references/verification-evidence.md`.
- Final format: `references/output-contracts.md`.
- Principle deep dive: `references/ux-core.md`.
- Scenario deep dive: `references/scenario-checklists.md`.

Load only relevant scenario and severity references.

## Execution Contract

- Inspect evidence before recommendations or edits.
- Establish a risk-matched recovery point.
- Define invariants for high-risk work.
- Ground findings in locations or observed states.
- Separate severity, confidence, and effort.
- Use exact evidence labels; source inspection is never runtime proof.
- In `delta`, output `Design Read delta: unchanged` unless evidence changed.
- For rendered visual work, run separate confirmation and adversarial checks using real screenshots or the target runtime.
- Finish only when P0/P1 issues are resolved or blocked.

## Do Not

- Change protected evidence without authorization.
- Apply marketing composition to operational UI.
- Add dependencies, migrate frameworks, or rewrite working behavior without authority.
- Modify files in `verify-only`.
- Claim visual or runtime completion from static inspection.
