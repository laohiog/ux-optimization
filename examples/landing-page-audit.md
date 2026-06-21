# Landing Page Audit Example

## Request

Audit a B2B SaaS landing page for engineering managers. The page has a centered gradient hero, three identical feature cards, vague claims, and two equally prominent CTAs.

## Design Read

```yaml
surface_type: SaaS landing page
audience_and_context: engineering managers comparing workflow tools
user_goal: understand fit, proof, integration cost, and next step
business_goal: generate qualified trials and demos
primary_ux_risks: vague differentiation, competing actions, weak proof
visual_language: technical, credible, restrained
register: brand
priority_dimension: conversion
evidence: supplied page and visible copy
assumptions: visitors have category knowledge
unknowns: traffic source and measured objections
dials:
  UX_COMPLEXITY: 3
  VISUAL_DENSITY: 3
  DESIGN_VARIANCE: 7
  MOTION_INTENSITY: 4
  TRUST_REQUIREMENT: 6
  ACCESSIBILITY_STRICTNESS: 5
```

## Highest-priority finding

### High / P1 Competing CTAs obscure the next step

- Where: first viewport.
- Evidence: “Start free” and “Book demo” use equal size, fill, and contrast.
- User impact: visitors cannot infer which action fits self-service vs procurement intent.
- Principle: clear next action and progressive commitment.
- Confidence: high.
- Effort: low.
- Exact change: make “Start free” primary; style “Book a demo” as secondary and add one short qualifier for team procurement.
- Expected benefit: faster choice with less hesitation.
- Verification: five-second comprehension check and CTA selection by intended persona.

## Taste correction

Replace the generic gradient and repeated three-card grammar only after the offer and proof hierarchy are fixed. Use real workflow evidence, integration screenshots, or customer artifacts rather than decorative abstraction.
