# Existing Project Redesign Example

## Request

Redesign an existing Vue admin tool without changing its workflows.

## Design Read

```yaml
surface_type: authenticated admin application
audience_and_context: frequent operations staff using desktop and keyboard
user_goal: find, update, and bulk-process records reliably
business_goal: reduce handling time without increasing errors
primary_ux_risks: behavior regression, hidden states, accidental density loss
visual_language: restrained, operational, consistent
register: product
priority_dimension: efficiency
evidence: repository, routes, runtime states, and current design tokens
assumptions: existing workflows are intentional unless evidence contradicts them
unknowns: measured task bottlenecks
dials:
  UX_COMPLEXITY: 8
  VISUAL_DENSITY: 8
  DESIGN_VARIANCE: 3
  MOTION_INTENSITY: 2
  TRUST_REQUIREMENT: 7
  ACCESSIBILITY_STRICTNESS: 7
```

## Preserve / Evolve / Replace

### Preserve

- Vue version, router, data contracts, routes, field names, permissions, keyboard shortcuts, and working bulk operations.
- Existing token names and accessible shared controls that already pass.

### Evolve

- Navigation hierarchy and current-location cues.
- Table density, visible primary row action, filters, and selected-count feedback.
- Semantic colors and complete loading, empty, permission, and partial-failure states.

### Replace

- One-off controls that suppress native indicators.
- Repeated nested cards that obscure grouping.
- Decorative page transitions that delay work.

## Implementation sequence

1. Inspect manifests, tokens, shared components, target routes, and current runtime.
2. Record critical paths and baseline states.
3. Create a backup.
4. Fix P0/P1 task and state defects.
5. Align layout and components with the existing design system.
6. Run build and runtime checks.
7. Perform confirmation and adversarial visual QA at minimum, default, and enlarged sizes.

## Verification

- Run existing type, test, and build commands.
- Exercise navigation, edit, save, filtering, selection, and bulk-operation recovery.
- Inspect loading, empty, permission, partial-failure, and long-text states.
- Compare keyboard focus, component anatomy, density, and theme parity where supported.

## Non-goals

- No framework migration.
- No route or API redesign.
- No visual novelty that reduces operational density.
