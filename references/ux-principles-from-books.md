# UX Principles From Books

These principles are the core authority for `ux-optimization`. Use them before visual taste rules or upstream-inspired workflows.

## Priority Ladder

When principles conflict, decide in this order:

1. Safety, legality, accessibility, privacy, and user trust.
2. Successful completion of the user’s primary task.
3. Clear purpose, hierarchy, navigation, consequences, and state.
4. Error prevention for high-risk actions and recovery for reversible actions.
5. Context: audience, frequency, environment, expertise, emotion, data sensitivity, and platform.
6. Efficiency for repeated work.
7. Consistency and reuse unless they obscure meaning.
8. Evidence over convention or personal taste.
9. Delight and novelty after the preceding conditions pass.

Higher-priority failures limit the value of lower-priority polish.

## Operating Principles

- Users scan before they read. Put context, decisions, and next actions in the scan path.
- Users seek outcomes, not interface work. Remove unnecessary choices, fields, steps, waiting, repetition, and memory burden.
- Make the system perform mechanical work through useful defaults, tolerant input, formatting, autocomplete, saved preferences, and automation.
- Support the complete journey: entry, orientation, decision, action, waiting, feedback, recovery, completion, and re-entry.
- Design for imperfect reality: mistakes, interruptions, permissions, slow connections, partial data, long translations, extreme values, fatigue, stress, and assistive technology.
- Match controls to users’ mental models and preserve visible affordances.
- Keep knowledge in the world. Labels, current state, consequences, constraints, and recovery paths should remain discoverable.
- Prefer recognition over recall and progressive disclosure over dumping complexity.
- Use prevention for irreversible or trust-critical mistakes. Use undo and forgiving recovery for routine reversible actions.
- Preserve user input and context when validation, navigation, connectivity, or backend operations fail.
- Feedback must be prompt, proportional, and connected to the action.
- Accessibility is a release requirement, not visual polish.
- Trust requires honest pricing, limitations, permissions, data use, freshness, uncertainty, and system status.
- Repeated expert work may be dense, but never ambiguous, inaccessible, or fragile.
- A design system is a means to consistent understanding, not a reason to preserve a confusing pattern.
- Service and backstage capabilities must support frontstage promises.
- Dark patterns are defects even when they improve a local metric.

## Conflict Rules

| Conflict | Default decision |
| --- | --- |
| Low friction vs necessary friction | Low friction for reversible routine work; deliberate review for irreversible, financial, legal, privacy, permission, or safety consequences |
| Consistency vs clarity | Clarity wins; document justified exceptions |
| Minimalism vs affordance | Affordance wins |
| Speed vs accuracy | Speed for low-risk exploration; accuracy and review for consequential work |
| Expert efficiency vs novice learnability | Clear default path plus progressive expert controls |
| Strict validation vs forgiving input | Accept natural formats unless downstream correctness or safety requires blocking |
| Persuasion vs transparency | Transparency wins |
| Personalization vs privacy | Privacy and meaningful control win |
| Aesthetic polish vs value validation | Validate task and value first |
| Component reuse vs local fit | Reuse by default; adapt when a repeated user need is not served |
| Brand expression vs product efficiency | Brand may lead on communication surfaces; task efficiency leads inside products |

## Evidence Discipline

Prefer, in order:

1. observed task failure, accessibility failure, data loss, or safety risk;
2. runtime behavior and real UI states;
3. user research, support issues, analytics, and usability tests;
4. repository and design-system evidence;
5. established platform convention;
6. heuristic inference;
7. aesthetic preference.

State when evidence is indirect. Do not present a heuristic as measured user behavior.

## Ethical Boundary

Do not recommend:

- fake urgency, scarcity, social proof, or progress;
- hidden fees, renewals, limits, or data use;
- forced continuity or obstructive cancellation;
- confirmation shaming or trick wording;
- inaccessible alternatives that steer users toward a preferred option;
- metrics optimization that harms the whole journey.
