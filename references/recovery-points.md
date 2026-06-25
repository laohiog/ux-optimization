# Recovery Points

Create a verifiable recovery point before changing source, configuration, database state, or user data. Audit, critique, and verify-only work do not create backups.

## Preflight

1. Inspect repository instructions and working-tree status.
2. Record the current commit when Git exists.
3. List dirty and untracked files; they belong to the user.
4. Identify target files, generated directories, data stores, and external state.
5. Select the risk level below.

Never use `reset`, `checkout`, `clean`, destructive migration rollback, or silent overwrite as a backup strategy.

## Risk Levels

### L1 — Small Reversible Edit

Use for copy, style, or a narrowly scoped component change with no persistence or data-contract effect.

- Record Git commit and dirty files.
- Copy every target file before editing.
- Record SHA-256 hashes.
- Store the backup outside the project tree.

### L2 — Multi-file Behavior Change

Use for forms, navigation, state management, save flows, permissions, or several coordinated files.

- Perform all L1 steps.
- Back up every planned target and directly coupled configuration file.
- Record a baseline diff or file manifest.
- Document exact restore steps.
- Stop if the backup or manifest cannot be verified.

### L3 — High-risk Or Broad Change

Use for file systems, databases, payments, authentication, migration, concurrency, cross-process state, user data, broad refactors, or projects without Git.

- Create a timestamped sibling backup: `project-name.backup_YYYYMMDD_HHMMSS`.
- Exclude reproducible directories such as `.git`, `node_modules`, `dist`, `build`, `target`, caches, and virtual environments.
- Back up databases, configuration, uploads, migration state, or other non-source assets separately.
- Generate a file manifest with hashes and verify that sampled files can be read.
- Do not proceed when any required backup fails.

## Required Record

Before editing, report:

```text
Recovery point
- Risk level:
- Git commit:
- Dirty files preserved:
- Backup path:
- Included:
- Excluded:
- Hash verification:
- Restore method:
```

## Rules

- A commit does not back up uncommitted work.
- Never place backups inside the source project.
- Never overwrite an existing backup.
- Do not copy generated dependency trees unless they contain irreplaceable local changes.
- Re-check the working tree immediately before editing.
- Keep recovery artifacts until final acceptance.
- Include the recovery path and restore method in the final handoff.
