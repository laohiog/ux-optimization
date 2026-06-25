# UX Core

This extends the inline core in `SKILL.md` with deeper principle application, worked conflict examples, and evidence collection guidance.

## Priority Ladder: Application

The ladder is defined inline in `SKILL.md`. When applying it:

- If a task-completion fix makes accessibility worse, pause: accessibility outranks task flow. Solve both or flag the conflict.
- If a visual improvement removes a recovery path, the improvement is a regression regardless of appearance.
- If a brand request violates trust or transparency, trust wins; propose a brand-safe alternative.
- If evidence conflicts with convention, report both and state which you followed and why.
- Efficiency gains that hide essential state or remove affordances are not gains.
- Delight features added before loading, error, and empty states are handled are premature.

## Operating Principles

- Users scan before they read. Put identity, context, decisions, consequences, and next actions in the scan path.
- Users seek outcomes, not interface work. Remove unnecessary choices, fields, waiting, repetition, context switching, and memory burden.
- Make the system perform mechanical work with useful defaults, tolerant input, formatting, autocomplete, saved preferences, and automation.
- Support the complete journey: entry, orientation, decision, action, waiting, feedback, recovery, completion, and re-entry.
- Design for imperfect reality: mistakes, interruptions, latency, offline states, permissions, partial data, long translations, extreme values, fatigue, stress, and assistive technology.
- Match controls to users' mental models. Preserve visible affordances, labels, current state, constraints, and recovery paths.
- Prefer recognition over recall and progressive disclosure over dumping complexity.
- Preserve user input and context when validation, navigation, connectivity, or backend operations fail.
- Give prompt, proportional feedback connected to the action. Saving, syncing, submitting, payment, permission, and destructive operations require honest status.
- Repeated expert work may be dense, but never ambiguous, inaccessible, or fragile.
- A design system supports consistent understanding; it does not justify a confusing pattern.
- Frontstage promises must be supported by backstage services, persistence, permissions, and recovery.

## Conflict Resolution: Worked Examples

The conflict matrix is defined inline in `SKILL.md`. Apply it concretely:

- A checkout form asks for more fields than needed now. Strict validation vs forgiving input: defer optional fields to post-purchase; accept phone with or without country code.
- A dashboard collapses a data table into cards for visual simplicity. Minimalism vs affordance: keep the table; add density controls instead.
- An admin tool hides batch actions behind a menu for clean appearance. Expert efficiency vs novice learning: expose batch actions in the toolbar; add a tooltip for first-time users.
- A landing page uses urgency language to improve conversion. Persuasion vs transparency: remove fake countdown; replace with honest availability or deadline.
- A settings page requires a page reload to apply changes. Speed vs accuracy: for safe settings, apply immediately; for destructive settings, preview before applying.

## Evidence Collection Guidance

The evidence hierarchy is defined inline in `SKILL.md`. Collect evidence practically:

- Task failure: attempt the primary task yourself or trace the code path. Report where it breaks, not just that it could break.
- Runtime behavior: run the app, resize the viewport, use keyboard navigation, trigger error states, test with slow network simulation. Label what you actually ran.
- Repository evidence: check existing tests, CI status, design tokens, component APIs, and route definitions before proposing changes.
- Platform convention: cite the specific guideline (e.g. WCAG 2.2 SC 1.4.3, Apple HIG navigation bars) rather than saying "follows conventions."
- Heuristic inference: state the assumption explicitly. "I infer this dropdown is filterable because the dataset exceeds 20 items" is useful; "the dropdown should be improved" is not.
- Never upgrade evidence level: if you only read the source code, the label is `STATIC_ONLY` even if the code looks correct.

## Journey And System Continuity

Review more than the visible happy path. Check how users enter, orient, decide, act, wait, receive feedback, recover, complete, and return later. Mark hidden prerequisites, unexplained delay, duplicated effort, state loss, dead ends, and handoffs between interface, service, people, and support.

The interface must distinguish loading, saving, syncing, success, error, empty, partial, offline, permission, and conflict states when they affect the task. Users should know what happened, whether their input is safe, what the system is doing, and what action remains available. Long flows need progress, saved state, exit, and re-entry. Errors should be local when the problem is local, preserve valid input, and offer retry, edit, undo, restore, export, or support according to consequence.

Do not optimize a frontstage metric while shifting cost or risk into support, operations, fulfillment, accessibility, privacy, or later stages of the journey. Judge the whole service outcome holistically.

## Accessibility, Trust, And Ethics

- Accessibility is a release requirement: semantics, keyboard, focus, contrast, zoom, text scaling, non-color cues, reduced motion, and relevant assistive technology.
- Explain pricing, fees, renewal, limitations, permissions, data use, freshness, uncertainty, and consequences before commitment.
- Minimize sensitive collection and preserve meaningful export, deletion, cancellation, and recovery paths.
- Dark patterns are defects even when they improve a local metric.
- Never recommend fake urgency, scarcity, social proof, progress, hidden costs, forced continuity, confirmation shaming, obstructive cancellation, trick wording, or inaccessible steering.

## Finding Contract

Every material finding includes:

- location and state;
- observable evidence and evidence level;
- user impact;
- violated principle or unmet need;
- severity, priority, confidence, and effort separately;
- exact change;
- expected benefit;
- verification method.

Recommend the smallest complete change compatible with the existing system. Quick wins never outrank severe issues.
