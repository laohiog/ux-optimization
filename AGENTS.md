# Agent Guide For ux-optimization

This repository contains the Markdown-and-Python source for the `ux-optimization` AI Skill. It is not an application. Python scripts use only the standard library and validate the Skill itself.

## Authority And Version

- Version: v2.4 candidate.
- Intellectual core: inlined in `SKILL.md`; `references/ux-core.md` provides deep principle detail beyond the inline core.
- Workflow and visual references support the core; they never override safety, accessibility, trust, task completion, or evidence.
- Runtime installation targets are outside this repository and must be backed up before synchronization.

## Structure

```text
SKILL.md
agents/openai.yaml
references/
  ux-core.md
  design-read-and-dials.md
  visual-direction-and-art-direction.md
  severity-rubric.md
  scenario-checklists.md
  visual-anti-slop.md
  implementation-basics.md
  recovery-points.md
  stateful-workflows.md
  verification-evidence.md
  playbook-diagnose.md
  playbook-design.md
  playbook-engineering.md
  output-contracts.md
examples/
scripts/
tests/
companion-skills/
  ux-visual-directions/
  ux-visual-review/
```

There are 14 intents: `init`, `audit`, `critique`, `polish`, `redesign`, `clarify`, `layout`, `form`, `onboard`, `harden`, `adapt`, `taste`, `repair`, and `verify`.

Modes are `quick`, `full`, `delta`, and `verify-only`.

Scenario coverage is Universal plus 12 explicit scenarios: Landing Page, E-commerce Product Page, Dashboard, Admin System, Data Table, Form, Onboarding, Mobile Screen, Error State, Empty State, Settings Page, and Checkout / Purchase Flow.

## Editing Rules

- Read `SKILL.md` and follow its selective reference routing.
- Do not reintroduce mandatory all-reference loading.
- Preserve the inlined core principles in `SKILL.md` as the primary authority; `ux-core.md` extends but does not replace them.
- Use `apply_patch` for edits.
- Keep examples illustrative, not normative conclusions.
- Update tests and scripts when commands, modes, evidence labels, scenarios, or file names change.
- Keep visual-depth routing selective: `repair` and `verify` must not load visual-direction references.
- Deep work must use the companion's validated temporary artifact; do not restore prose-only A/B generation in the main Skill.
- Rendered visual completion must pass `ux-visual-review` hard gates before subjective review. Never let reviewer preference override deterministic failure.
- Do not add README, CHANGELOG, package manifests, or third-party dependencies.
- Do not commit or push unless explicitly requested.

## Validation

Run:

```powershell
python scripts/validate_skill.py
python scripts/estimate_context.py audit full
python scripts/estimate_context.py redesign full deep
python scripts/estimate_context.py polish full standard
python scripts/estimate_context.py repair delta
python scripts/estimate_context.py verify verify-only
```

`validate_skill.py` must report zero errors. Every command/mode estimate must remain within its configured budget. If the Codex `skill-creator` validation script is available in your local environment, also run its `quick_validate.py` against this repository. Manual behavioral fixtures in `tests/` must remain aligned with `SKILL.md` and the playbooks.

## Installation Boundary

Repository-only `AGENTS.md` is not installed into runtime Skill directories. Install only:

- `SKILL.md`
- `agents/`
- `references/`
- `examples/`
- `scripts/`
- `tests/`

Before replacing an installed copy, create a timestamped sibling backup and verify source/destination hashes after synchronization.
