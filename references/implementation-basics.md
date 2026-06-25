# Implementation Basics

Read this for every code change. Read `recovery-points.md` before editing and add `stateful-workflows.md` when persistence, files, payments, permissions, submission, async work, concurrency, or cross-process state is involved.

## Inspect Before Editing

- Read repository instructions and working-tree state.
- Identify framework, language, renderer, state management, routing, styling, component library, manifests, tests, build commands, and supported platforms.
- Inspect representative tokens, shared components, persistence, permissions, and the target critical path.
- Preserve unrelated user changes.

Do not migrate frameworks, styling systems, routers, state models, build tooling, or data contracts unless explicitly required.

## Dependency And Stack Discipline

- Check manifests and lockfiles before assuming a dependency exists.
- Prefer existing accessible components and icons.
- Do not add a package for one cosmetic effect.
- Explain necessity and integration cost before adding a dependency.
- Distinguish Tailwind v3 configuration and directives from Tailwind v4 CSS-first configuration.
- Follow the repository's current CSS, native, component, and testing conventions.

## Preserve Behavior

- Record current critical paths and known working behavior.
- Keep routes, field names, API contracts, keyboard shortcuts, persistence, permissions, and legal copy stable unless the UX change requires adjustment.
- Use small, attributable edits and avoid unrelated refactors or formatting churn.
- Remove only code made obsolete by the requested change.

## Implement Complete States

Cover relevant pairs and states:

- default, hover, focus, active, selected, disabled, read-only;
- loading, saving, submitting, syncing, success, error, timeout, offline, conflict, permission;
- empty, filtered-empty, partial, missing media;
- long text, CJK, RTL, translations, extreme values, many items;
- mobile, tablet, desktop, zoom, text scaling, orientation;
- light, dark, and supported modes.

Do not infer one side of a state pair from the other.

## Accessibility And Layout

- Use semantic elements and correct names, roles, states, focus order, and visible focus.
- Ensure core tasks work without pointer-only interaction.
- Preserve contrast, non-color meaning, zoom, dynamic text, reduced motion, and platform-appropriate targets.
- Use fluid, content-driven layout; prevent clipping, unintended overflow, fixed-element obstruction, and hidden essential actions.

## Feedback And Recovery

- Prevent duplicate expensive actions.
- Preserve entered data and context after failure.
- Distinguish field validation, global failure, permission, and conflict.
- Provide retry, undo, restore, edit, cancel, or support appropriate to consequence.
- Make save semantics explicit: autosave, apply, save, restart, or delayed effect.

## Verification And Handoff

- Run the strongest relevant syntax, type, lint, unit, integration, native, build, runtime, responsive, keyboard, accessibility, and visual checks.
- Use evidence labels from `verification-evidence.md`.
- Report changed files, behavior purpose, recovery point, tests, runtime states, visual evidence, unverified states, and remaining debt.
