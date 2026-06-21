# Upstream Comparison For ux-optimization v2

## Position

The core of `ux-optimization` remains the UX principles distilled from the local book corpus: task completion, cognitive load, affordance, error prevention and recovery, information architecture, accessibility, trust, service continuity, and evidence-based prioritization.

Impeccable and Taste-Skill are workflow and visual-correction references. They do not replace the book-derived principles and are not copied as source text.

## Current Skill Diagnosis

### Existing strengths

- Clear priority ladder: safety, trust, accessibility, and task completion precede aesthetics.
- Severity rubric with user impact and recoverability.
- Universal UX checks plus landing, product, form, dashboard, admin, mobile, onboarding, empty, and error scenarios.
- Platform guidance, component anatomy, state completeness, two-pass visual QA, and safe implementation rules.

### Gaps

- No intent-based command router or reusable project context workflow.
- Visual Brief is narrower than a full Design Read.
- No explicit six-dimensional dial model.
- Missing dedicated data-table, settings, and checkout checklists.
- Anti-template guidance is scattered and not classified by override policy or surface type.
- Implementation guidance does not explicitly cover stack discovery, dependency checks, or Tailwind v3/v4.
- No examples or behavioral tests.

### Duplication

- Component anatomy, state matrices, spatial efficiency, theme checks, and visual QA repeat across Markdown and CSV data.
- Visual routing, product profiles, and visual-system guidance describe overlapping decisions.
- The design recommendation script reproduces static Markdown guidance but cannot express the v2 Design Read or six dials.

## Sources Reviewed

Accessed from the official GitHub repositories on 2026-06-21, branch `main`:

- Impeccable: `README.md`, `skill/SKILL.src.md`, and `skill/reference/{init,critique,audit,polish,layout,typeset,clarify,harden,adapt}.md`.
- Taste-Skill: `README.md`, `skills/taste-skill/SKILL.md`, `skills/redesign-skill/SKILL.md`, `skills/gpt-tasteskill/SKILL.md`, and `CHANGELOG.md`.

Repositories:

- https://github.com/pbakaus/impeccable
- https://github.com/leonxlnx/taste-skill

## Adaptation Matrix

| Upstream idea | Source project | Why useful | Adaptation for ux-optimization | Target file | Risk |
| --- | --- | --- | --- | --- | --- |
| Persistent product and design context | Impeccable | Prevents repeated guessing and aesthetic drift | `init` reuses existing `PRODUCT.md` / `DESIGN.md`; otherwise creates compact `UX_CONTEXT.md` / `DESIGN_CONTEXT.md` after repository inspection and user confirmation | `references/command-playbooks.md` | Context files can become stale; treat repository state as authoritative |
| Intent command vocabulary | Impeccable | Makes broad UX requests predictable and repeatable | Route 12 UX-focused intents through one concise table and task-specific playbooks | `SKILL.md`, `references/command-playbooks.md` | Too many commands can overlap; routing rules must be explicit |
| Brand vs product register | Impeccable | Stops marketing aesthetics from contaminating operational UI | Use `brand` when design communicates the offer; use `product` when design serves an in-product task; permit per-surface override | `references/design-read-and-dials.md` | Mixed surfaces need a stated primary surface |
| Independent design and technical evidence | Impeccable | Reduces anchoring and separates taste from verifiable defects | Critique separates holistic judgment from detector/state evidence, then synthesizes; independence is preferred but not mandatory | `references/command-playbooks.md`, `references/ux-detectors.md` | Parallel agents may be unavailable; sequential fallback must be disclosed |
| Audit / polish / harden separation | Impeccable | Avoids mixing diagnosis, refinement, and resilience | Audit reports; polish aligns and refines; harden tests imperfect data and failure states | `references/command-playbooks.md` | Users may say “audit” while expecting edits; infer from explicit mutation request |
| Deterministic detector organization | Impeccable | Makes common defects repeatable and CI-friendly | Split deterministic, heuristic, and runtime-only checks; attach evidence and false-positive rules | `references/ux-detectors.md` | Heuristics must never be presented as deterministic facts |
| Brief inference before styling | Taste-Skill | Prevents default aesthetics and mismatched visual language | Expand to Design Read including goals, risk, register, priority dimension, evidence, and unknowns | `references/design-read-and-dials.md` | Over-inference; uncertain high-impact assumptions must be exposed |
| Design dials | Taste-Skill | Makes visual and interaction decisions explicit | Expand three visual dials into six UX dials covering complexity, density, variance, motion, trust, and accessibility | `references/design-read-and-dials.md` | Numbers can imply false precision; they are directional controls, not scores |
| Anti-slop rules | Both | Corrects recurring AI template patterns | Reframe as absolute bans, brief-overridable defaults, contextual judgments, brand-only patterns, and product-only patterns | `references/visual-anti-slop.md` | Absolute aesthetic bans can erase legitimate brand intent |
| Existing-project redesign protocol | Taste-Skill | Encourages audit-first incremental improvement | Inspect stack, preserve flows and identifiers, diagnose, prioritize, back up, change incrementally, verify behavior and appearance | `references/command-playbooks.md`, `references/implementation-rules.md` | “Premium” redesign can become needless rewrite |
| Production pre-flight | Both | Converts taste advice into shippable work | Require behavior, anatomy, composition, responsive, accessibility, edge-state, build, and adversarial visual gates | `references/ux-detectors.md`, `references/output-templates.md` | Automated checks cannot prove visual quality |
| Design-system mapping | Taste-Skill | Encourages using established accessible systems | Reuse the project’s existing system first; mention official systems only when already used or explicitly requested | `references/implementation-rules.md` | Installing a new system may cause migration and bundle cost |
| Strong typography and layout heuristics | Both | Helps diagnose visual flatness and repetition | Keep contextual rules for line length, hierarchy, spacing rhythm, density, and card use; never force named fonts or asymmetry | `references/visual-anti-slop.md` | Brand rules can harm dense product UI |
| Framework-specific defaults | Taste-Skill | Offers implementation shortcuts | Do not absorb as defaults; inspect the actual stack and preserve it | `references/implementation-rules.md` | React/Next/Tailwind bias would reduce portability |
| Randomized layout selection | GPT Taste | Attempts to avoid repeated output | Reject; use brief, content, platform, and user task as design evidence | Not adopted | Random novelty is not user-centered design |
| Universal AIDA page structure | GPT Taste | Useful for some acquisition pages | Do not adopt globally; conversion structure remains one optional landing-page tool | `references/scenario-checklists.md` | Inappropriate for product UI and non-linear journeys |
| Marketing-first scope | Taste-Skill | Strong for landing pages and portfolios | Absorb visual correction only; retain first-class dashboard, table, form, checkout, settings, and mobile-product UX | All core references | Could turn the Skill into a visual-only landing-page tool |
| Absolute stylistic punctuation and font bans | Taste-Skill | Attempts to suppress recognizable model habits | Reject universal bans; evaluate voice, locale, readability, licensing, performance, and established brand system | `references/visual-anti-slop.md` | Hard bans substitute fashion for UX evidence |

## Migration Map

| Existing file or data | v2 destination | Decision |
| --- | --- | --- |
| `ux-review-framework.md` | `ux-review-framework.md`, `ux-principles-from-books.md` | Split workflow from book-derived principles |
| `ux-checklists.md` + `scenario-specific-guides.md` | `scenario-checklists.md` | Merge and add missing scenarios |
| `visual-design-routing.md` + product/visual CSVs | `design-read-and-dials.md` | Replace static Visual Brief with Design Read and six dials |
| `visual-system-guide.md` | `visual-anti-slop.md`, `implementation-rules.md` | Preserve tokens, hierarchy, states, and contextual visual rules |
| `platform-design-guides.md` | `implementation-rules.md`, `scenario-checklists.md` | Merge platform constraints into implementation and adaptation |
| `component-anatomy-and-spatial-efficiency.md` | `ux-detectors.md` | Preserve anatomy, recognizability, and spatial checks |
| `visual-qa-checklist.md` | `ux-detectors.md`, `output-templates.md` | Preserve confirmation and adversarial QA |
| `implementation-safety.md` | `implementation-rules.md` | Expand to stack and dependency-aware implementation |
| `output-templates.md` | `output-templates.md` | Replace with seven routed formats |
| `recommend_design.py` + `data/*.csv` | References and tests | Remove after migration because they duplicate static guidance and do not support v2 routing |

## Copyright And Adaptation Note

This document records concepts and workflow patterns, not copied prose. The v2 Skill uses original organization and language, keeps quotations out of runtime references, and does not vendor upstream files, code, detectors, or command implementations.
