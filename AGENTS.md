# Agent Guide For ux-optimization

This repository is an AI skill for UX optimization. It contains no executable application, no package manifest, and no build pipeline. All source material is Markdown. The Skill is consumed by AI coding agents that read the files here and apply the workflows to external projects.

## Project Overview

`ux-optimization` diagnoses, critiques, redesigns, clarifies, hardens, adapts, polishes, and implements UX improvements for websites, apps, SaaS products, dashboards, admin systems, data tables, forms, onboarding, settings, checkout flows, and mobile interfaces.

The Skill is currently at v2. Its intellectual core is the set of UX principles in `references/ux-principles-from-books.md`. Visual taste and upstream workflow patterns support those principles but never override safety, accessibility, trust, or task completion. See `docs/upstream-comparison.md` for the v2 design rationale and the adaptation matrix from upstream projects.

## Repository Structure

```
.
├── SKILL.md                       # Skill entry point and intent router
├── agents/openai.yaml             # OpenAI agent/skill metadata
├── docs/
│   └── upstream-comparison.md     # v2 rationale, gap analysis, migration map
├── references/                    # Authoritative guidance documents
│   ├── command-playbooks.md       # 12 intent-specific workflows
│   ├── design-read-and-dials.md   # Design Read template and six UX dials
│   ├── implementation-rules.md    # Safe code-change rules
│   ├── output-templates.md        # Seven response formats
│   ├── scenario-checklists.md     # Universal + 13 scenario checklists
│   ├── severity-rubric.md         # Severity/priority definitions
│   ├── ux-detectors.md            # Detector families and production gates
│   ├── ux-principles-from-books.md
│   └── visual-anti-slop.md        # Anti-template visual guidance
├── examples/                      # Annotated worked examples
│   ├── dashboard-audit.md
│   ├── ecommerce-product-page-audit.md
│   ├── form-audit.md
│   ├── landing-page-audit.md
│   └── redesign-existing-project.md
└── tests/                         # Behavioral fixtures and expected outputs
    ├── expected-behavior.md
    └── sample-briefs.md
```

## Technology Stack

- **Format**: Markdown only.
- **Skill definition**: Front-matter block in `SKILL.md` plus `agents/openai.yaml`.
- **No build tooling**: There is no `package.json`, `pyproject.toml`, `Cargo.toml`, `Makefile`, or equivalent.
- **No runtime**: This Skill is read by an agent and applied to a target codebase or interface.
- **No dependencies**: Do not install packages or run tests against this repository.

## How The Skill Is Used

1. Read `SKILL.md` first. It defines the 12 commands (`init`, `audit`, `critique`, `polish`, `redesign`, `clarify`, `layout`, `form`, `onboard`, `harden`, `adapt`, `taste`) and the required references for each.
2. Always read the core references named in `SKILL.md` before any substantive work:
   - `references/ux-principles-from-books.md`
   - `references/design-read-and-dials.md`
   - `references/severity-rubric.md`
   - Note: `SKILL.md` also references `references/ux-review-framework.md`, but that file is not present in this repository.
3. Read task-specific references next:
   - Scenario review: `references/scenario-checklists.md`
   - Visual or taste work: `references/visual-anti-slop.md`
   - Code changes: `references/implementation-rules.md`
   - Audit, harden, polish, or QA: `references/ux-detectors.md`
   - Final response formatting: `references/output-templates.md`
4. Route the user's intent with the table in `SKILL.md` and the playbooks in `references/command-playbooks.md`.
5. Begin substantive output with a Design Read block as defined in `references/design-read-and-dials.md`, unless the user explicitly asked for a terse result.
6. Ground every finding in evidence, classify severity with `references/severity-rubric.md`, and use the Finding Contract from `references/output-templates.md`.

## Conventions

- **Evidence before pattern**: Inspect available source, runtime states, screenshots, and existing design-system evidence before applying a generic UX pattern.
- **Priority ladder**: Safety, accessibility, trust, and task completion take precedence over aesthetics, efficiency, and novelty.
- **Register**: classify surfaces as `brand` (marketing/persuasion) or `product` (task/work). Mixed products may use different registers per surface.
- **Dials**: Use the six UX dials (`UX_COMPLEXITY`, `VISUAL_DENSITY`, `DESIGN_VARIANCE`, `MOTION_INTENSITY`, `TRUST_REQUIREMENT`, `ACCESSIBILITY_STRICTNESS`) as directional controls, not scores.
- **Preservation**: Do not rewrite existing projects, migrate frameworks, add dependencies, or change data contracts unless the task requires it.
- **No assumptions**: Mark unknowns explicitly. Do not present heuristic inferences as measured user behavior.
- **Ethical boundary**: Do not recommend dark patterns, fabricated social proof, hidden costs, obstructive cancellation, or inaccessible alternatives.

## Build And Test Commands

There are no build, test, lint, or deployment commands for this repository. Validation is manual and document-driven:

- Cross-check command playbooks against the intent table in `SKILL.md`.
- Verify that `references/output-templates.md` contains the seven formats referenced by `references/command-playbooks.md`.
- Verify that `references/scenario-checklists.md` contains the Universal checklist plus the 13 scenario sections named in `SKILL.md`.
- Verify that `tests/expected-behavior.md` assertions remain consistent with `SKILL.md`, the command playbooks, and the scenario checklists.

## Editing Guidelines

- Keep Markdown files in plain UTF-8 with LF or CRLF line endings as already used.
- Preserve front-matter in `SKILL.md` and `agents/openai.yaml`.
- Reference files are normative. If you change a rule, update every file that cites it and keep the examples and tests aligned.
- Add new scenarios or commands only after updating `SKILL.md`, `command-playbooks.md`, and the expected-behavior tests.
- Do not introduce code, scripts, CSV data, or third-party tooling unless the Skill architecture explicitly changes.

## Security Considerations

- This repository contains no credentials, keys, environment files, or network services.
- Do not use the Skill to recommend deceptive, coercive, or harmful UX patterns.
- When applying the Skill to an external project, do not fabricate customer data, reviews, metrics, screenshots, or certifications.
- Respect user privacy and accessibility requirements in every recommendation.
