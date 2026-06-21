# Design Read And UX Dials

Perform this before every audit, critique, redesign, or implementation. The purpose is to read the room before applying patterns.

## Design Read

Output a compact block:

```yaml
surface_type:
audience_and_context:
user_goal:
business_goal:
primary_path:
primary_ux_risks:
visual_language:
register: brand | product
priority_dimension:
evidence:
assumptions:
unknowns:
dials:
  UX_COMPLEXITY:
  VISUAL_DENSITY:
  DESIGN_VARIANCE:
  MOTION_INTENSITY:
  TRUST_REQUIREMENT:
  ACCESSIBILITY_STRICTNESS:
```

### Register

Use `brand` when design communicates identity, value, story, or persuasion: marketing sites, landing pages, campaigns, portfolios, editorial presentations.

Use `product` when design serves a task: authenticated apps, dashboards, admin systems, settings, tables, forms, checkout, editors, and utilities.

For mixed products, classify the surface being changed. A marketing homepage and its account settings can use different registers.

### Priority Dimension

Choose the leading concern:

- `UX`: task logic, information architecture, decision cost, or recovery;
- `visual`: hierarchy, composition, typography, or coherence;
- `copy`: labels, instructions, errors, confirmations, or tone;
- `accessibility`: keyboard, assistive technology, contrast, motion, zoom, or inclusion;
- `conversion`: honest comprehension and commitment on acquisition or purchase surfaces;
- `efficiency`: repeated work, density, shortcuts, defaults, bulk actions, or context preservation;
- `engineering-completeness`: missing states, responsive behavior, integration, resilience, or verification.

Other dimensions remain constraints even when they are not primary.

## UX Dials

Use integers from 1–10 as directional controls, not scientific scores.

### UX_COMPLEXITY

How much domain or workflow complexity the interface must expose.

- 1–3: one action, few choices, novice or low-frequency use.
- 4–6: several related tasks with progressive disclosure.
- 7–10: expert workflows, multiple states, dependencies, permissions, or data operations.

Do not lower this dial by deleting required capability. Reduce accidental complexity first.

### VISUAL_DENSITY

How much useful information appears per viewport.

- 1–3: campaign, editorial, focused onboarding.
- 4–6: general product, form, commerce.
- 7–10: dashboards, tables, monitoring, expert admin.

High density still requires readable text, clear grouping, and usable targets.

### DESIGN_VARIANCE

How far composition may depart from familiar patterns.

- 1–3: regulated, high-risk, settings, checkout, public service.
- 4–6: mainstream products and restrained brand surfaces.
- 7–10: expressive campaigns, portfolios, or brand showcases.

Variance changes composition, not basic control semantics or accessibility.

### MOTION_INTENSITY

How much motion supports continuity, feedback, or expression.

- 1–3: state feedback only.
- 4–6: selective transitions and meaningful reveals.
- 7–10: choreographed brand experiences where performance and reduced-motion alternatives are verified.

Product surfaces normally stay at 1–4. Motion cannot delay routine work.

### TRUST_REQUIREMENT

How much transparency, assurance, review, and evidence the task requires.

- 1–3: low-consequence exploration.
- 4–6: saved work, account changes, normal commerce.
- 7–10: payment, health, identity, privacy, legal, permissions, destructive or bulk operations.

High trust increases clarity, provenance, consequence preview, recovery, and deliberate confirmation.

### ACCESSIBILITY_STRICTNESS

The rigor required beyond the universal accessibility baseline.

- 1–3: never below core keyboard, contrast, names, and zoom requirements.
- 4–6: WCAG AA-oriented product work and broad audiences.
- 7–10: public-sector, education, healthcare, known disabled audiences, or explicit AA/AAA procurement requirements.

This dial controls depth of validation, not whether accessibility applies.

## Presets

| Scenario | Complexity | Density | Variance | Motion | Trust | Accessibility |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| SaaS landing page | 3 | 3 | 7 | 5 | 5 | 5 |
| Industrial e-commerce product page | 6 | 6 | 4 | 2 | 8 | 6 |
| Operations dashboard | 8 | 8 | 3 | 2 | 7 | 6 |
| Complex application form | 8 | 5 | 2 | 2 | 8 | 7 |
| Mobile onboarding | 4 | 3 | 5 | 4 | 5 | 7 |
| Settings page | 6 | 6 | 2 | 1 | 8 | 7 |
| Checkout | 7 | 5 | 2 | 2 | 10 | 8 |
| Creative portfolio | 3 | 2 | 9 | 7 | 3 | 5 |

Adjust presets using actual audience, risk, frequency, platform, and established identity.

## Conflict Rules

- Trust and accessibility constrain variance and motion.
- Required workflow complexity constrains minimalism.
- Frequent product work may increase density and reduce variance.
- Brand expression may increase variance, but cannot obscure offer, proof, cost, action, or accessibility.
- Existing project identity constrains redesign values unless the identity is itself the documented problem.
- If evidence is insufficient and two dial settings imply materially different outcomes, ask one focused question.
