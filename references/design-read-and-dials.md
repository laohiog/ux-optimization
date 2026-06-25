# Design Read And UX Dials

Use for a first substantive pass. In `delta`, reuse the accepted Design Read and state only changes.

## Design Read

```yaml
execution_mode: full | delta | verify-only
visual_depth: off | standard | deep
surface_type:
audience_and_context:
user_goal:
business_goal:
primary_path:
primary_ux_risks:
visual_language:
visual_intent:
scan_path:
memory_point:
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

Use `brand` for identity, value, story, or persuasion. Use `product` for authenticated tasks, dashboards, admin, settings, tables, forms, checkout, editors, and utilities. Classify mixed products per surface.

Choose one leading dimension: UX, visual, copy, accessibility, conversion, efficiency, or engineering-completeness. Other dimensions remain constraints.

## Dials

Use integers 1–10 as directional controls, not measurements.

- `UX_COMPLEXITY`: required domain and workflow complexity. Low means one focused action; high means expert states, dependencies, permissions, or data operations. Remove accidental, not required, complexity.
- `VISUAL_DENSITY`: useful information per viewport. Brand/editorial surfaces trend lower; dashboards and expert operations trend higher. Density never excuses illegibility.
- `DESIGN_VARIANCE`: departure from familiar composition. High-risk product work trends low; expressive brand work may trend high. Control semantics remain familiar.
- `MOTION_INTENSITY`: motion for feedback, continuity, or expression. Product work normally stays low. Motion cannot delay routine tasks and must respect reduced motion.
- `TRUST_REQUIREMENT`: transparency, review, provenance, and recovery required by consequence. Payments, privacy, permissions, destructive, and work-critical data trend high.
- `ACCESSIBILITY_STRICTNESS`: depth of validation beyond the universal baseline. Core keyboard, contrast, names, and zoom always apply.

Trust and accessibility constrain variance and motion. Required complexity constrains minimalism. Frequent product work may increase density and reduce variance.

## Presets

| Scenario | Complexity | Density | Variance | Motion | Trust | Accessibility |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| SaaS landing page | 3 | 3 | 7 | 5 | 5 | 5 |
| Industrial e-commerce | 7 | 6 | 4 | 2 | 9 | 6 |
| Operations dashboard | 8 | 8 | 3 | 2 | 8 | 6 |
| Complex form | 9 | 5 | 2 | 2 | 9 | 8 |
| Mobile onboarding | 4 | 3 | 5 | 4 | 6 | 8 |
| Settings | 6 | 6 | 2 | 1 | 8 | 7 |
| Checkout | 7 | 5 | 2 | 2 | 10 | 8 |

Adjust using actual audience, risk, frequency, platform, and established identity.

## Visual Depth Routing

- `deep`: first design, redesign, `layout`, `taste`, or explicit requests for a more designed, distinctive, or art-directed result.
- `standard`: `polish`, visual critique, and bounded changes within an established system.
- `off`: `repair`, `verify`, copy-only work, and high-risk behavior changes whose scope should remain surgical.

Trust, accessibility, required complexity, and platform convention constrain visual depth. They do not require blandness.

## Deep Artifact Contract

For `deep`, stop after the Design Read and route to the `ux-visual-directions` companion Skill. It owns direction generation, scoring, temporary JSON creation, and deterministic validation.

Do not write A/B directions in this Skill. Continue only after the companion validator emits `VISUAL_DIRECTIONS_PASS`. The validated artifact becomes implementation evidence and supplies:

- Direction A and Direction B;
- protected evidence;
- automatic selection scores and rationale;
- rejected constraints;
- the selected memory point.

Protected evidence includes defaults, workflows, field order and meaning, state semantics, legal or consent copy, analytics contracts, established brand identity, and platform conventions. Explicit requirements and effective runtime behavior outrank stale configuration seeds or migration leftovers. Report conflicting representations; do not normalize them without authority.
