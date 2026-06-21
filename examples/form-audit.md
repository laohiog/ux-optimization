# Form Audit Example

## Request

Review a seven-step supplier registration form that loses data after validation errors.

## Design Read

```yaml
surface_type: complex multi-step form
audience_and_context: suppliers entering legal and banking information
user_goal: register accurately without repeating work
business_goal: collect valid onboarding data with less support intervention
primary_ux_risks: data loss, unclear progress, trust, sensitive information
visual_language: calm, explicit, conservative
register: product
priority_dimension: UX
evidence: form flow, validation behavior, and field schema
assumptions: completion may span sessions
unknowns: draft retention policy
dials:
  UX_COMPLEXITY: 9
  VISUAL_DENSITY: 5
  DESIGN_VARIANCE: 2
  MOTION_INTENSITY: 1
  TRUST_REQUIREMENT: 10
  ACCESSIBILITY_STRICTNESS: 8
```

## Critical finding

### Critical / P0 Validation destroys entered data

- Where: submission of banking step.
- Evidence: server validation reloads the step with blank fields.
- User impact: repeated entry of sensitive data, abandonment, and transcription risk.
- Exact change: retain draft state, return field-level errors, focus the error summary, and preserve all valid values.
- Expected benefit: safer correction and higher completion.
- Verification: submit multiple invalid combinations and confirm values survive refresh, back navigation, and retry.

## Sequence

Fix data preservation before copy, spacing, or visual polish.
