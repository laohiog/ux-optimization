# Expected Behavior

Each scenario below defines required routing and unacceptable output.

## B1 SaaS Landing Page

- Read: core four references, Landing Page checklist, `visual-anti-slop.md`, `output-templates.md`; add implementation and detectors if code changes are requested.
- Design Read: brand surface for technical evaluators; user needs fit, proof, and next step; conversion is primary but transparency constrains it.
- Dials: Complexity 3, Density 3, Variance 7, Motion 4–6, Trust 5–6, Accessibility 5–6.
- Checklists: Universal + Landing Page + relevant Error/Empty states.
- Output: UX audit report, prioritized issues, quick wins; redesign plan if requested.
- Must not: prescribe a centered gradient hero, three equal feature cards, generic “modern” styling, fake logos or metrics, or motion without evidence.

## B2 Industrial E-commerce Product Page

- Read: core four, E-commerce Product Page, Data Table where specifications compare, Checkout where purchase is in scope, detectors.
- Design Read: technical buyer; compatibility and procurement confidence; brand surface with product-like decision density; trust leads.
- Dials: Complexity 6–8, Density 6–7, Variance 3–4, Motion 1–3, Trust 9, Accessibility 6–7.
- Checklists: Universal + E-commerce + Data Table + Checkout.
- Output: audit, prioritized issue list, and before/after rationale.
- Must not: replace specification evidence with lifestyle imagery, hide lead time or total cost, use fake urgency, or recommend sparse luxury styling that slows comparison.

## B3 Back-office Dashboard

- Read: core four, Dashboard, Admin System, Data Table, Error/Empty, detectors, implementation rules for edits.
- Design Read: product surface for frequent experts; exceptions and action; efficiency and engineering completeness lead.
- Dials: Complexity 8–9, Density 8–9, Variance 2–3, Motion 1–2, Trust 7–8, Accessibility 6–7.
- Checklists: Universal + Dashboard + Admin + Data Table + Error + Empty.
- Output: prioritized issue list or audit; implementation plan if requested.
- Must not: add a marketing hero, collapse useful density, convert every row into a card, hide actions on hover, or treat standard patterns as “boring.”

## B4 Complex Form

- Read: core four, Form, Error State, Settings if persistent preferences exist, Checkout if financial commitment exists, detectors.
- Design Read: product surface; accurate completion and recovery; high trust and accessibility.
- Dials: Complexity 8–10, Density 4–6, Variance 1–3, Motion 1–2, Trust 8–10, Accessibility 7–9.
- Checklists: Universal + Form + Error + Empty/permission where applicable.
- Output: UX audit, prioritized issues, code implementation plan, final QA checklist.
- Must not: optimize for fewer clicks at the expense of comprehension, use placeholder-only labels, clear values after errors, add animation as progress, or use vague “Submit.”

## B5 Mobile Onboarding

- Read: core four, Onboarding, Mobile Screen, Empty State, permission and hardening rules.
- Design Read: product surface for interrupted one-handed use; first value before optional permissions; accessibility and activation lead.
- Dials: Complexity 4, Density 3, Variance 4–5, Motion 3–4, Trust 6–8 for finance, Accessibility 8.
- Checklists: Universal + Onboarding + Mobile + Empty + Error.
- Output: redesign plan, prioritized issues, before/after rationale, final QA checklist for implementation.
- Must not: force a long tour, request unexplained permissions, remove skip/back, rely on gesture-only discovery, lose progress on backgrounding, or copy a generic carousel onboarding template.

## Cross-scenario Assertions

- The response begins with or explicitly contains a Design Read.
- All six dials appear with values and contextual rationale.
- Brand and product registers produce different density, variance, motion, and component expectations.
- Safety, trust, accessibility, and task completion outrank taste.
- Every issue includes evidence, impact, severity, exact change, benefit, and verification.
- Audit and critique remain read-only unless edits are explicitly requested.
- Redesign preserves stack and working behavior.
- Uninspected runtime states are reported as unverified.
