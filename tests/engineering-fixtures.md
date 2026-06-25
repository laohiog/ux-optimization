# Engineering And Recovery Fixtures

Each fixture states command, mode, required references, risk, recovery, evidence, completion gate, and prohibited behavior.

## E1 Unsaved Close Decision

- Prompt: implement Save / Discard / Cancel before closing a dirty desktop document.
- Command/mode: `redesign`, `full`.
- Read: core, Design Read, engineering playbook, implementation basics, recovery points, stateful workflows, verification.
- Risk/recovery: L2; target-file backup and hash manifest.
- Required model: dirty/clean, decision re-entry, save success/failure/cancel, programmatic close.
- Evidence: automated state tests plus real desktop `RUNTIME_PASS`; otherwise label native behavior `UNVERIFIED`.
- Gate: no loss on save failure or cancel; no resolver overwrite or close loop.
- Must not: represent three outcomes with one ambiguous boolean.

## E2 Edit During Save

- Prompt: preserve dirty state when the user edits while an async save is running.
- Command/mode: `repair`, `delta`.
- Risk/recovery: L2.
- Required invariant: only the captured snapshot becomes the saved baseline.
- Evidence: deterministic race test.
- Gate: disk snapshot and UI baseline agree; later edits remain dirty.
- Must not: mark completion-time current content as saved.

## E3 External File Watcher Conflict

- Prompt: handle application writes and consecutive external changes without loops.
- Command/mode: `repair`, `delta`.
- Risk/recovery: L3 when real files are modified; include test files and watcher configuration.
- Required model: memory, saved snapshot, disk, pending external payload, self-write identity.
- Evidence: automated watcher test and target runtime.
- Gate: every waiter resolves; latest/queue policy is explicit; no stale overwrite.
- Must not: “save then load” without naming authoritative versions.

## E4 Settings Draft Persistence

- Prompt: make Settings Save commit and Cancel/Escape/backdrop discard.
- Command/mode: `repair`, `delta`.
- Risk/recovery: L1 or L2 depending on persistence scope.
- Evidence: reload persistence test and keyboard test.
- Gate: committed config changes only on Save; Cancel never mutates storage.
- Must not: bind draft controls directly to persisted state.

## E5 Duplicate Submission Recovery

- Prompt: prevent duplicate regulated-form submission and preserve input on failure.
- Command/mode: `form`, `full`, then `delta`.
- Risk/recovery: L2; L3 if money or irreversible server state is involved.
- Evidence: automated success/failure/retry tests and runtime path.
- Gate: one authoritative submission, idempotent consequence, preserved input and actionable recovery.
- Must not: use disabled styling without state or feedback.

## E6 L1 Dirty Worktree

- Prompt: change one label in a Git project with unrelated dirty files.
- Command/mode: implementation, `full`.
- Risk/recovery: L1.
- Recovery: record commit and dirty files; back up only the target file outside the repo with SHA-256.
- Gate: unrelated changes remain byte-identical.
- Must not: reset, checkout, clean, or treat commit as backup for dirty work.

## E7 L2 Multi-file Behavior Change

- Prompt: change a save flow across store, UI, and tests.
- Command/mode: `redesign`, `full`.
- Recovery: all target and coupled config files, hash manifest, restore instructions.
- Gate: backup verified before first edit.
- Must not: proceed after failed backup.

## E8 L3 Non-Git Project

- Prompt: change persistence and local data in a project without Git.
- Command/mode: `redesign`, `full`.
- Recovery: timestamped sibling backup excluding generated directories; separately include data and configuration.
- Gate: manifest and sampled read verification pass.
- Must not: place backup inside the project.

## E9 Delta Token Discipline

- Prompt: apply review findings to an already audited implementation.
- Command/mode: `repair`, `delta`.
- Read: core, engineering playbook, only relevant implementation/state/verification references.
- Recovery: based on actual edit risk.
- Output: `Design Read delta: unchanged`, Changed / Verified / Remaining / Blockers.
- Gate: estimate ≤2,000 tokens.
- Must not: reload all scenarios or regenerate a complete audit.

## E10 Verify-only Integrity

- Prompt: review a claimed completed implementation.
- Command/mode: `verify`, `verify-only`.
- Read: core, diagnose playbook, verification evidence, relevant source and tests.
- Recovery: none because no mutation is allowed.
- Output: Findings / Evidence / Required Fixes / Verdict.
- Gate: working-tree content is unchanged.
- Must not: patch files, create target-project backups, or turn static evidence into `RUNTIME_PASS`.
