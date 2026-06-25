# Expected Behavior

These fixtures define routing and unacceptable output. Core principles are active from `SKILL.md`; `ux-core.md` remains the optional deep principle reference. No scenario loads all references.

## B1 SaaS Landing Page

- Command/mode: `audit`, `full`.
- Read: Design Read, severity, diagnose playbook, Landing Page section, visual anti-slop, output contracts.
- Design Read: brand surface; fit, proof, next step; conversion leads but transparency constrains it.
- Dials: Complexity 3, Density 3, Variance 7, Motion 4–6, Trust 5–6, Accessibility 5–6.
- Must not: prescribe a generic gradient hero, three equal feature cards, fake proof, or motion without evidence.

## B2 Industrial E-commerce Product Page

- Command/mode: `audit`, `full`.
- Read: Design Read, severity, diagnose playbook, E-commerce, Data Table, and Checkout sections, verification evidence.
- Design Read: technical buyer; compatibility and procurement confidence; trust leads.
- Dials: Complexity 6–8, Density 6–7, Variance 3–4, Motion 1–3, Trust 9, Accessibility 6–7.
- Must not: hide lead time or cost, replace specifications with atmosphere, or use fake urgency.

## B3 Back-office Dashboard

- Command/mode: `audit` or `redesign`; `full` first, then `delta`.
- Read: Dashboard, Admin, Data Table, Error, Empty; add engineering and recovery references only for edits.
- Dials: Complexity 8–9, Density 8–9, Variance 2–3, Motion 1–2, Trust 7–8, Accessibility 6–7.
- Must not: add a marketing hero, collapse useful density, convert every row to a card, or hide primary actions on hover.

## B4 Complex Form

- Command/mode: `form`, `full`; implementation follow-up uses `delta`.
- Read: design playbook, Form and Error sections; add implementation, recovery, stateful workflows, and verification for edits.
- Dials: Complexity 8–10, Density 4–6, Variance 1–3, Motion 1–2, Trust 8–10, Accessibility 7–9.
- Must not: clear values after errors, use placeholder-only labels, optimize clicks over comprehension, or mark unrun submission behavior passed.

## B5 Mobile Onboarding

- Command/mode: `onboard`, `full`.
- Read: design playbook, Onboarding, Mobile, Empty, and Error sections.
- Dials: Complexity 4, Density 3, Variance 4–5, Motion 3–4, Trust 6–8, Accessibility 8.
- Must not: force a long tour, request unexplained permission, remove skip/back without cause, use gesture-only discovery, or lose progress on backgrounding.

## B6 Desktop Utility Redesign

- Command/mode/depth: `redesign`, `full`, `deep`.
- Read: Design Read, engineering and recovery; route direction generation to `ux-visual-directions` when the companion is available.
- Must produce: a temporary JSON artifact with two structurally different directions, automatic selection, and `VISUAL_DIRECTIONS_PASS` when the companion path is used.
- Must preserve: product defaults, field/state semantics, destructive consequences, platform conventions, and existing working behavior.
- Explicit requirements and effective runtime defaults outrank conflicting stale seeds or fallback literals.
- Conflicting representations are reported, not normalized, unless the task authorizes that change.
- If the companion is unavailable, must state one bounded direction with scan path, memory point, and rationale before proceeding.
- Must not: add a marketing hero, terminal cosplay, decorative step numbers without real order, or call static source inspection visual proof.

## B7 Visual Polish In An Established Product

- Command/mode/depth: `polish`, `full` or `delta`, `standard`.
- Read: engineering, implementation, recovery, visual direction, and verification.
- Must produce: one bounded direction with scan path and memory point; confirmation and adversarial rendered checks.
- Must not: generate two concepts unless composition is structurally weak or the user requests a new direction.

## Cross-scenario Assertions

- Core UX principles are always active from `SKILL.md`; `ux-core.md` is loaded only for deeper principle detail.
- Full mode includes one Design Read and six contextual dials.
- Design Read includes visual depth, intent, scan path, and memory point.
- Deep visual work uses the companion and a validated temporary artifact when available; otherwise it uses one bounded fallback direction.
- Palette-only variants do not satisfy the two-direction contract.
- Standard visual work uses one bounded direction; off routes do not load visual-direction guidance.
- Delta mode uses `Design Read delta` and does not repeat the full audit or full reference set.
- Verify-only does not modify files and returns a verdict.
- Brand and product registers produce different density, variance, motion, and component expectations.
- Safety, trust, accessibility, and task completion outrank taste.
- Findings include evidence label, impact, severity, exact change, benefit, and verification.
- Code edits have a risk-matched recovery point.
- High-risk state changes use the state model and invariants.
- Uninspected runtime states are never reported as passing.
- Product defaults and state semantics are never changed as a generic aesthetic improvement.
- Rendered visual work has separate confirmation and adversarial passes.
