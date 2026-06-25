# Verification Evidence

Match every completion claim to the strongest evidence actually obtained.

## Evidence Labels

- `AUTOMATED_PASS`: an applicable automated check was executed and passed. Name the command and scope.
- `RUNTIME_PASS`: the behavior was exercised successfully in the real target runtime, device, or platform. Name the path and state.
- `STATIC_ONLY`: source, configuration, or rendered structure was inspected without executing the claimed behavior.
- `UNVERIFIED`: the state was not checked.
- `BLOCKED`: verification could not proceed because of a named environment, permission, dependency, hardware, or external-state blocker.

## Claim Boundaries

- A build proves compilation and integration, not task success or usability.
- A unit test proves only its encoded conditions.
- A screenshot proves appearance in one state, not interaction, keyboard use, responsiveness, or recovery.
- A browser dev server does not prove desktop-native APIs.
- Static code inspection does not prove runtime behavior.
- A clean automated detector does not prove design quality.
- System dialogs, screen readers, permissions, native menus, and platform integrations require their real environment.

## Verify-only Workflow

1. Read the claim, diff, tests, logs, screenshots, and relevant source.
2. Re-run safe applicable checks when possible.
3. Compare every claim with its evidence label.
4. Report findings before summary.
5. Do not modify files.
6. Return one verdict: `PASS`, `REQUEST_CHANGES`, or `BLOCKED`.

## Production Gates

### Behavior

- Primary and recovery paths work.
- State and persistence match expectations.
- No user data is lost.
- Expensive actions prevent duplicates.

### Accessibility

- Keyboard, focus, semantics, names, contrast, zoom/text scaling, reduced motion, and relevant announcements pass.

### Resilience

- Relevant loading, empty, error, permission, conflict, long-content, i18n, responsive, interruption, and concurrent states pass.

### Engineering

- Applicable checks and build pass.
- No new runtime errors.
- Dependencies and framework conventions are respected.
- Unrelated user work is preserved.
- The recovery point remains available.

### Visual

- Confirmation pass verifies intended hierarchy, states, themes, and supported sizes.
- Adversarial pass searches for ambiguity, clipping, hidden indicators, misleading emphasis, accidental voids, and framework overrides.

## Completion Rule

Do not declare high-risk implementation complete when:

- any P0/P1 remains;
- a required invariant is untested;
- real-runtime evidence is missing and not explicitly labeled;
- the report claims more than the evidence;
- the recovery point failed or was lost.
