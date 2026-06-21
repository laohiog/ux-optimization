# Implementation Rules

Use these rules whenever the user asks to modify source code.

## 1. Inspect Before Editing

- Read repository instructions and current working-tree state.
- Identify framework, language, renderer, routing, styling method, component library, state management, tests, build commands, and supported platforms.
- Inspect manifests before assuming a dependency exists.
- Read representative tokens, global styles, components, and the target flow.
- Locate existing UX or design context.
- Preserve unrelated user changes.

Do not migrate framework, styling system, component library, router, state model, or build tooling unless explicitly requested.

## 2. Determine The Styling Stack

Examples:

- Tailwind v3: `tailwind.config.*`, `@tailwind` directives, `tailwindcss` PostCSS plugin.
- Tailwind v4: CSS-first configuration, `@import "tailwindcss"`, `@theme`, `@tailwindcss/postcss`, or Vite integration.
- CSS Modules, Sass, styled-components, Emotion, vanilla-extract, design tokens, or native styles: follow existing conventions.

Do not emit Tailwind v4 syntax into v3 projects or vice versa.

## 3. Dependency Discipline

Before introducing a package:

1. Check `package.json`, lockfile, Python/Rust/native manifest, and existing imports.
2. Prefer the existing accessible component or icon system.
3. Do not add a dependency for one cosmetic effect.
4. Explain why the dependency is needed and its integration cost.
5. Install only when authorized by the task and environment.

Use real product and brand assets when identity or object fidelity matters. Do not fabricate evidence or customers.

## 4. Preserve Behavior

- Record the current critical path and known working behavior.
- Keep routes, field names, API contracts, keyboard shortcuts, data persistence, permissions, and legal copy stable unless the requested UX change requires adjustment.
- Prefer reversible, small, attributable edits.
- Avoid unrelated refactors and formatting churn.
- Remove only code made obsolete by the current change.
- Back up affected source before broad UX edits when the environment or Skill workflow requires it.

## 5. Implement The Complete State

Consider relevant states:

- default, hover, focus, active, pressed;
- selected/unselected, checked/unchecked, open/closed;
- disabled and read-only;
- loading, saving, submitting, syncing;
- success, error, offline, timeout, conflict, permission;
- empty, filtered-empty, partial, missing media;
- long text, translated text, RTL, CJK, extreme values;
- mobile, tablet, desktop, zoom, text scaling, orientation;
- light/dark or other supported modes.

Do not infer one side of a binary state from the other.

## 6. Accessibility

- Use semantic elements and correct names, roles, and states.
- Preserve or implement visible keyboard focus and logical order.
- Ensure core tasks work without pointer-only interaction.
- Aim for WCAG AA contrast unless the context requires stricter validation.
- Do not convey information by color alone.
- Preserve zoom and dynamic text.
- Respect reduced motion.
- Keep touch targets appropriate to platform.
- Validate custom controls as complete components, not styled boxes.

## 7. Responsive And Spatial Rules

- Use fluid layout and content-driven breakpoints.
- Prevent unintended horizontal scrolling and fixed-element obstruction.
- Audit flex growth, grid tracks, min sizes, hidden reservations, nested padding, and fixed heights.
- Classify large empty regions by purpose.
- Preserve essential tasks across sizes; adapt hierarchy rather than hiding functionality.
- Use container queries for reusable components when supported and useful.

## 8. Feedback And Recovery

- Prevent duplicate expensive submissions.
- Preserve entered data after errors.
- Distinguish local validation from global failures.
- Provide retry, undo, restore, edit, or support paths appropriate to consequence.
- Reserve layout space for dynamic feedback where possible.
- Use explicit save semantics: autosave, apply, save, restart, or delayed effect.

## 9. Verification

Run the strongest relevant checks:

1. syntax, type, lint, unit, integration, or native checks;
2. build;
3. real runtime path;
4. responsive and keyboard checks;
5. component state pairs;
6. accessibility checks;
7. confirmation visual pass;
8. adversarial visual pass.

Use `ux-detectors.md` as the gate list.

If the interface cannot run, report the blocker and perform the strongest static checks. Never claim uninspected states pass.

## 10. Handoff

Report:

- Design Read and preserved constraints;
- exact files changed;
- behavior and UX purpose of each change;
- tests and runtime states inspected;
- screenshots or visual evidence when applicable;
- unverified states and why;
- remaining debt;
- backup path when one was created.
