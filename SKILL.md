---
name: ux-optimization
description: Diagnose, critique, redesign, clarify, harden, adapt, polish, or implement UX improvements for websites, apps, SaaS products, dashboards, admin systems, data tables, forms, onboarding, settings, checkout flows, e-commerce pages, desktop utilities, and mobile interfaces. Use for UX audits, visual reviews, anti-template taste correction, responsive and accessibility work, UX copy, state completeness, or concrete UI code changes.
---

# UX Optimization

Improve task completion, clarity, trust, accessibility, efficiency, visual coherence, and implementation completeness without forcing every interface into the same aesthetic.

The UX principles distilled from books are the decision core. Visual taste supports those principles; it never overrides safety, accessibility, trust, or the primary task.

## Start With A Design Read

Before recommendations or edits, inspect available evidence and state:

- surface or feature type;
- user goal and business goal;
- primary UX risks;
- visual-language direction;
- `brand` or `product` surface;
- primary optimization focus: UX, visual design, copy, accessibility, conversion, efficiency, or engineering completeness;
- evidence, assumptions, and important unknowns;
- the six UX Dials.

Read `references/design-read-and-dials.md`. Do not silently jump to a visual style.

## Route The Intent

Use the first explicit command below, or infer the closest command from natural language:

| Intent | Purpose |
| --- | --- |
| `init` | Establish reusable product and design context. |
| `audit` | Run a complete, evidence-based UX audit. |
| `critique` | Evaluate design quality, hierarchy, fit, and coherence. |
| `polish` | Perform the final pre-ship refinement and QA pass. |
| `redesign` | Improve an existing project without rewriting it. |
| `clarify` | Improve labels, buttons, help, errors, and empty-state copy. |
| `layout` | Improve hierarchy, grouping, spacing, density, and scan path. |
| `form` | Improve forms, validation, completion, and recovery. |
| `onboard` | Improve first-run, empty states, activation, and time-to-value. |
| `harden` | Cover loading, empty, error, permission, i18n, long-text, and edge states. |
| `adapt` | Adapt for mobile, tablet, desktop, input method, or platform. |
| `taste` | Correct generic, templated, or context-inappropriate visual choices. |

Read `references/command-playbooks.md` for the selected workflow. If two commands are equally plausible and would produce materially different work, ask one focused question.

## Required References

Always read:

- `references/ux-principles-from-books.md`
- `references/ux-review-framework.md`
- `references/design-read-and-dials.md`
- `references/severity-rubric.md`

Then read only what the task needs:

- scenario review: `references/scenario-checklists.md`
- visual or taste work: `references/visual-anti-slop.md`
- code changes: `references/implementation-rules.md`
- audit, harden, polish, or QA: `references/ux-detectors.md`
- final response: `references/output-templates.md`

Examples live in `examples/`. They demonstrate structure, not reusable conclusions.

## Output Contract

- Lead with the Design Read unless the user explicitly requests a terse result.
- Ground every finding in a screen, component, state, flow, copy string, code location, or observed behavior.
- For each issue include evidence, impact, severity, exact change, expected benefit, and verification.
- Separate severity from implementation effort.
- Preserve strengths and existing design-system decisions that serve the brief.
- For implementation work, report changed files, behavior checks, visual QA, unverified states, and remaining debt.
- Use the task-specific format in `references/output-templates.md`.

## Do Not

- Give advice such as “improve hierarchy,” “add whitespace,” or “make it modern” without specifying where and how.
- Treat personal taste as evidence.
- apply marketing-page composition to dashboards, tables, forms, or repeated operational work.
- Rewrite an existing project, migrate frameworks, or add dependencies unless the task requires it and the repository supports it.
- Hide accessibility, trust, recovery, or task failures behind visual polish.
- Claim a visual or interaction state passed without inspecting it.
