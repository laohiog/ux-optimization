---
name: ux-visual-directions
description: Generate, score, and validate exactly two implementable visual directions for first designs, redesigns, layout work, taste correction, or requests for a more distinctive or art-directed interface. Use as the deep visual exploration stage before ux-optimization implementation; do not use for repair, verify, copy-only work, or routine polish.
---

# UX Visual Directions

Create one validated temporary artifact. Do not edit the target project or implement UI.

## Inputs

Require:

- the Design Read and visual intent;
- inspected target evidence;
- protected defaults, workflows, field/state semantics, legal copy, brand, and platform conventions;
- target runtime and supported sizes.

Read `references/artifact-contract.md` and `references/art-direction.md`.

## Workflow

1. Create Direction A as conservative evolution and Direction B as expressive elevation. Both must be implementable.
2. Give A and B different controlled `composition_model` values, ordered `scan_path` sequences, and task-related `memory_point` values. Palette-only variation fails.
3. Mark any unsafe direction risk with `BLOCK:`. Never choose a blocked direction.
4. Score both directions from 1-5:
   - `audience_fit`
   - `system_coherence`
   - `distinctiveness`
   - `implementation_cost`, where 5 means lower cost
5. Choose automatically using weights 30%, 30%, 25%, and 15%. Break a weighted tie by audience fit, then distinctiveness, then implementation cost. If still tied, state a task-specific tie-break in the rationale.
6. Write JSON only under the system temporary directory, never inside the target project.
7. Run:

```powershell
python scripts/validate_visual_directions.py <artifact.json> --output <validated.json>
```

Revise until stdout contains `VISUAL_DIRECTIONS_PASS`. A failure or missing validated artifact stops the parent workflow.

## Response

After validation run:

```powershell
python scripts/render_visual_directions.py <validated.json>
```

Return that stdout verbatim. Do not add a Design Read, combined proposal, implementation steps, code, findings, or renamed headings.
