# Stateful Workflows

Use this low-freedom protocol for persistence, file operations, autosave, drafts, payments, permissions, account or settings changes, submissions, background jobs, concurrency, watchers, cross-process state, undo, recovery, and conflicts.

## Model Before Editing

Write the smallest useful model:

```text
State:
Event:
Guard:
Side effect:
Success:
Failure:
Cancel:
Concurrent event:
Invariant:
```

For multiple actors or versions, name each baseline: UI memory, saved snapshot, disk, server, external process, optimistic state, and last acknowledged version.

## Required Invariants

- A success indicator means the intended side effect actually completed.
- Failure or cancellation never advances the saved, paid, submitted, approved, or synchronized baseline.
- User input and recoverable context survive failure.
- A destructive or irreversible transition requires explicit informed intent.
- Repeated entry cannot create duplicate expensive operations or overwrite an existing decision resolver.
- Concurrent events have an explicit queue, merge, reject, or latest-wins policy.
- Self-generated events are distinguished from external events when feedback loops are possible.

## Async Snapshot Rule

Capture the operation input before awaiting:

```text
snapshot = current input
result = await persist(snapshot)
if result succeeds:
    saved baseline = snapshot
```

Do not mark the completion-time current value as saved when a different snapshot was written. If the user edits during persistence, the new content remains dirty.

## Result Semantics

Do not use one boolean when the workflow needs distinct outcomes. Model `success`, `failure`, and `cancel`; add `discard`, `conflict`, or `partial` when behavior differs.

- Save failure and Save As cancellation stop dependent navigation or closing.
- Discard requires an explicit user choice.
- Escape, close, or backdrop behavior must be defined.
- Partial success reports completed and failed scope separately.

## Re-entry And Concurrency

- Disable, deduplicate, or reuse an in-flight operation.
- Reuse one modal promise or reject duplicate requests; never overwrite a resolver.
- Define what happens when a second event arrives while a decision is open.
- Resolve or cancel every queued waiter.
- Re-read authoritative state after operations that may trigger watchers or server-side transformation.

## File And External Sync

- Separate local unsaved content, last saved snapshot, current disk content, and pending external content.
- Ignore or identify the application's own write notification.
- Never describe “save then load” without defining which version is written and which authoritative version is loaded afterward.
- Saving a local copy before reloading external content is safer than overwriting the authoritative file with a stale version.
- A watcher initialization failure is not the same as a file-write failure; report degraded monitoring separately.

## Forms, Payments, Permissions, And Settings

- Draft edits do not mutate committed configuration until Apply or Save.
- Cancel genuinely discards the draft.
- Preserve fields after validation or network errors.
- Prevent duplicate submission and preserve idempotency where consequences matter.
- State price, scope, permissions, renewal, and irreversible effects before commitment.
- Confirm final authoritative status instead of trusting optimistic UI alone.

## Test Matrix

For P0/P1 workflows, test at minimum:

- success;
- failure;
- cancellation;
- retry;
- repeated trigger;
- edit during async work;
- interruption or navigation;
- consecutive external events;
- partial result where applicable;
- recovery and baseline consistency.

Build success is insufficient. High-risk completion requires runtime evidence or an explicit `BLOCKED`/`UNVERIFIED` status.
