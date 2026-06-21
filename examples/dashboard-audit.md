# Dashboard Audit Example

## Request

Audit an operations dashboard with twelve KPI cards, four charts, delayed data, and hidden row actions.

## Design Read

```yaml
surface_type: operations dashboard
audience_and_context: frequent expert users monitoring fulfillment
user_goal: detect exceptions and resolve them quickly
business_goal: reduce late orders and handling time
primary_ux_risks: alert dilution, unclear freshness, hidden actions
visual_language: dense, factual, exception-led
register: product
priority_dimension: efficiency
evidence: screenshot, source, and metric definitions
assumptions: desktop is primary
unknowns: role-specific thresholds
dials:
  UX_COMPLEXITY: 8
  VISUAL_DENSITY: 8
  DESIGN_VARIANCE: 3
  MOTION_INTENSITY: 2
  TRUST_REQUIREMENT: 8
  ACCESSIBILITY_STRICTNESS: 6
```

## Priority issues

1. P1: Data freshness is absent from metrics and charts. Add a shared timestamp plus delayed-data state.
2. P1: Twelve equal KPI cards flatten priority. Promote exceptions and group supporting measures without wrapping every value in a card.
3. P1: Row actions are hover-only. Keep the primary row action visible and provide keyboard-accessible overflow for secondary actions.
4. P2: Chart colors carry series meaning alone. Add direct labels or a persistent legend and accessible alternative.

## Verification

- Inspect populated, delayed, partial, filtered-empty, error, and permission-limited states.
- Verify visible and keyboard-accessible row actions.
- Check metric definitions, units, freshness, and chart alternatives.
- Test default and narrow desktop widths without removing required density.

## Explicit non-recommendations

- Do not reduce density merely to make the dashboard spacious.
- Do not add a marketing hero, display font, or decorative motion.
- Do not convert the table to cards on desktop.
