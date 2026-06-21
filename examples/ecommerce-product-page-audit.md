# Industrial E-commerce Product Page Audit Example

## Request

Audit a product page for an industrial valve sold in multiple pressure classes and materials.

## Design Read

```yaml
surface_type: industrial e-commerce product page
audience_and_context: engineers and procurement buyers validating compatibility
user_goal: confirm specification, availability, total cost, and procurement path
business_goal: increase qualified purchases and quote requests
primary_ux_risks: incompatible variant, hidden lead time, ambiguous quote vs buy
visual_language: technical, tangible, trustworthy
register: brand
priority_dimension: trust
evidence: product page, variant model, and fulfillment rules
assumptions: buyers compare part numbers
unknowns: certification requirements by region
dials:
  UX_COMPLEXITY: 7
  VISUAL_DENSITY: 6
  DESIGN_VARIANCE: 4
  MOTION_INTENSITY: 2
  TRUST_REQUIREMENT: 9
  ACCESSIBILITY_STRICTNESS: 6
```

## Highest-priority finding

### Critical / P0 Variant selection can create an incompatible order

- Where: material and pressure-class selectors.
- Evidence: invalid combinations remain selectable and the warning appears only after Add to cart.
- User impact: incorrect purchase, delay, and safety risk.
- Exact change: constrain incompatible combinations before commitment, explain why unavailable, update part number, price, certification, stock, and lead time together.
- Expected benefit: fewer invalid orders and greater procurement confidence.
- Verification: exercise every variant combination and confirm URL/state persistence and cart accuracy.

## Visual direction

Use real product photography, dimensional diagrams, and scannable specification tables. Do not replace technical evidence with atmospheric industrial imagery.
