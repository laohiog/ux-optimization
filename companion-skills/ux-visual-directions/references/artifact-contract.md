# Visual Direction Artifact Contract

Write UTF-8 JSON with exactly this shape:

```json
{
  "schema_version": "1.0",
  "visual_intent": "Make the operational path legible and distinctive.",
  "protected_evidence": [
    "default: automatic clearing remains enabled",
    "workflow: preserve save and connection order",
    "semantics: preserve success, partial, and failure meanings",
    "legal: none observed",
    "brand: preserve established visual identity",
    "platform: preserve familiar Windows controls"
  ],
  "directions": [
    {
      "id": "A",
      "composition_model": "linear-flow: one vertical operational sequence",
      "scan_path": "target > credentials > consequence > action > status",
      "density_whitespace": "Compact fields with sectional breathing room.",
      "typography": "One restrained utility hierarchy.",
      "color_strategy": "Neutral surfaces with semantic action color.",
      "component_language": "Platform-native fields and bounded sections.",
      "state_motion": "Textual state feedback; no decorative motion.",
      "memory_point": "A persistent consequence strip above the action.",
      "risks": ["May feel conservative without precise spacing."],
      "effort": 2
    }
  ],
  "selection": {
    "chosen": "A",
    "rejected_constraints": [],
    "scores": {
      "A": {
        "audience_fit": 5,
        "system_coherence": 5,
        "distinctiveness": 3,
        "implementation_cost": 5
      },
      "B": {
        "audience_fit": 4,
        "system_coherence": 4,
        "distinctiveness": 5,
        "implementation_cost": 3
      }
    },
    "rationale": "Direction A has the strongest weighted fit for this task."
  }
}
```

## Controlled Composition Models

Start `composition_model` with exactly one of:

- `linear-flow`
- `split-workbench`
- `command-center`
- `editorial-sequence`
- `spatial-canvas`
- `progressive-form`
- `platform-panel`
- `custom`

A and B must use different models. After the prefix, describe the concrete layout.

## Protected Evidence

Include all six prefixes even when a category is absent:

- `default:`
- `workflow:`
- `semantics:`
- `legal:`
- `brand:`
- `platform:`

Explicit requirements and observed effective runtime behavior outrank stale seeds. Report conflicting representations; do not normalize them unless authorized.

## Difference And Safety

- `scan_path` is an ordered sequence with at least four landmarks separated by `>`.
- A and B need meaningfully different sequences, not synonyms.
- `memory_point` is one task-related signature, not decoration.
- Prefix an unacceptable risk with `BLOCK:`. A blocked direction cannot be selected.
- `effort` is an integer from 1 to 5; it is reported separately from the selection score.
