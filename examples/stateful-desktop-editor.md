# Stateful Desktop Editor Example

## Request

Add unsaved-change protection and external-file conflict handling to an existing desktop editor.

## Design Read

```yaml
execution_mode: full
surface_type: desktop product editor
user_goal: edit and save without losing work
business_goal: provide a trustworthy local-first workflow
primary_path: open -> edit -> save/sync -> close or switch
primary_ux_risks: data loss, stale overwrite, false saved status, modal re-entry
register: product
priority_dimension: engineering-completeness
dials:
  UX_COMPLEXITY: 8
  VISUAL_DENSITY: 6
  DESIGN_VARIANCE: 2
  MOTION_INTENSITY: 1
  TRUST_REQUIREMENT: 10
  ACCESSIBILITY_STRICTNESS: 7
```

## Recovery Point

```text
Risk level: L2
Git commit: recorded
Dirty files: preserved
Backup: sibling recovery directory containing target files and hashes
Restore: copy target files back without resetting unrelated work
```

## State Model

```text
State: clean | dirty | saving | conflict | closing
Event: edit | save | external-change | close | open-other
Guard: one decision dialog and one save operation at a time
Side effect: persist captured snapshot; watch disk; replace editor only after explicit decision
Success: saved baseline equals the written snapshot
Failure: content remains dirty and navigation stops
Cancel: content and current target remain unchanged
Concurrent event: merge pending external payload to the latest version and resolve every waiter
Invariant: SAVED never describes content that was not persisted
```

## Implementation Decisions

- Capture `saveSnapshot` before awaiting disk IO; mark that snapshot saved on success.
- Keep later edits dirty.
- Model Save, Discard, and Cancel as distinct outcomes.
- Ignore or tag watcher events caused by the application's own write.
- Offer Keep Local, Reload External, or Save Local Copy before re-reading authoritative disk content.
- Reuse one in-flight decision promise; never overwrite its resolver.

## Evidence

- `AUTOMATED_PASS`: state-transition and edit-during-save tests.
- `RUNTIME_PASS`: real desktop close, Save As cancel, watcher, keyboard, and focus paths.
- `STATIC_ONLY`: code inspection for unsupported platforms.
- `UNVERIFIED`: native behavior not exercised.

## Completion Gate

No unresolved P0/P1; recovery point verified; failure and cancel preserve content; runtime claims match real desktop evidence.
