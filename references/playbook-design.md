# Design Playbook

Use for `init`, `clarify`, `layout`, `form`, `onboard`, `adapt`, and `taste`. Begin with `ux-core.md` and only the relevant scenario or visual references.

## `init`

- Inspect existing product, design, architecture, tokens, routes, assets, and context files.
- Reuse `PRODUCT.md` and `DESIGN.md`; otherwise propose `UX_CONTEXT.md` and `DESIGN_CONTEXT.md`.
- Ask only for strategic facts that cannot be inferred.
- Never overwrite context silently.
- Record protected product evidence: defaults, workflows, field/state semantics, legal copy, analytics contracts, and brand identity.

## `clarify`

- Define audience, mental state, action, consequence, voice, space, and localization.
- Rewrite headings, labels, buttons, help, validation, errors, empty states, loading, permissions, confirmations, and success.
- Copy must say what happened, what it means, and what to do without blame or jargon.

## `layout`

- Inspect hierarchy, grouping, density, scan path, alignment, flex/grid behavior, content extremes, and supported sizes.
- Classify large space by purpose instead of automatically filling it.
- Preserve essential actions and recognizable controls without clipping or accidental voids.
- Use `deep` visual depth. Produce two compositionally distinct directions and select one before implementation.

## `form`

- Inspect field model, persistence, validation, submission consequence, errors, mobile input, and re-entry.
- Reduce and reorder fields, accept natural input, preserve values, prevent duplicates, and make review proportional to risk.
- Use `stateful-workflows.md` for drafts, autosave, submission, payment, or navigation protection.

## `onboard`

- Identify first meaningful value, prerequisites, permissions, empty states, interruption, and re-entry.
- Teach through doing, defer optional setup, allow skip/back where safe, and end in a real task.

## `adapt`

- Identify source context, target device or platform, essential tasks, input method, network, interruption, and convention.
- Rethink hierarchy, navigation, density, and disclosure; do not merely scale pixels or delete essential tasks.

## `taste`

- Identify generic category reflexes and context-inappropriate visual choices.
- Respect the established identity and distinguish defect from preference.
- Use `deep` visual depth. Compare conservative evolution with expressive elevation, then select one coherent direction.
- Never let visual variance or motion outrank task, trust, accessibility, or product efficiency.

## Visual Direction Gate

For `deep` work:

1. Stop local visual ideation after the Design Read.
2. Use `ux-visual-directions` to create and validate the temporary artifact.
3. Require `VISUAL_DIRECTIONS_PASS`; otherwise report `BLOCKED`.
4. Implement only the artifact's `selection.chosen` direction.
5. Preserve the validated artifact for final reporting and visual QA.

For `standard` work, state one bounded direction and its scan path and memory point; do not expand into concept exploration.

## Implementation Routing

If any design command includes code changes, switch to `playbook-engineering.md`, establish a recovery point, and apply implementation basics before editing.
