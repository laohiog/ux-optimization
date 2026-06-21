# UX Detectors And Production Gates

Detectors organize evidence. They do not replace judgment or user research.

## Rule Types

### Deterministic

Can be established from source or runtime with low ambiguity:

- interactive element lacks an accessible name;
- form input lacks an associated label;
- focus is removed without replacement;
- content or controls overflow a supported viewport;
- duplicate IDs;
- invalid heading order or missing landmark where mechanically detectable;
- touch target below an explicit platform threshold;
- unsupported color contrast pair when exact colors are known;
- loading action can submit repeatedly;
- native indicator removed by styling without replacement;
- broken reference link or missing required Skill file.

### Heuristic

Requires context and must be explained:

- weak hierarchy;
- excessive cards or whitespace;
- generic visual language;
- poor density;
- confusing navigation label;
- inappropriate motion;
- unclear CTA;
- suspicious dark pattern;
- decorative chart or misleading emphasis.

Label heuristic findings as observed judgment, not deterministic failure.

### Runtime-only

Needs real interaction or rendered states:

- focus order and keyboard traps;
- clipped popovers and portals;
- async feedback and duplicate submission;
- scroll synchronization and sticky behavior;
- responsive reflow;
- actual font loading and layout shift;
- screen-reader announcement behavior;
- hover, pressed, selected, disabled, loading, error, and recovery paths;
- theme and reduced-motion parity.

## Detector Families

### Task and flow

- primary action works;
- path has no dead end;
- required information appears before decision;
- completion and next action are clear;
- cancellation and re-entry preserve context.

### Component anatomy

Every affected component exposes:

- boundary or recognizable form;
- label or accessible name;
- current value or state;
- functional indicator;
- interaction target;
- feedback or validation;
- disabled/unavailable treatment.

Check pairs: checked/unchecked, selected/unselected, open/closed, on/off, enabled/disabled.

### Static recognizability

From a screenshot without hover:

- buttons look actionable;
- inputs look editable;
- selects and disclosures show expansion cues;
- links differ from plain text;
- binary controls show both states;
- handles and row actions are discoverable;
- disabled controls remain legible.

### Composition and spatial efficiency

- primary, secondary, and group boundaries are visible under a squint test;
- density matches frequency and content;
- large empty regions support reading, touch, a dynamic state, a work canvas, or composition;
- flex, grid, fixed sizes, and hidden nodes do not create accidental voids;
- text and controls do not clip or collapse.

### Accessibility

- semantics, names, roles, states;
- keyboard and focus;
- contrast and non-color meaning;
- zoom, text scaling, dynamic type;
- reduced motion;
- target size;
- alt text and accessible alternatives;
- errors and status announcements.

### Trust and safety

- consequence, price, fees, renewal, data use, permissions, freshness, and uncertainty;
- deliberate review for irreversible actions;
- recovery for routine actions;
- no fabricated proof or deceptive copy.

### Hardening

- loading, empty, partial, error, offline, timeout, permission, conflict, rate limit;
- long/short text, CJK, RTL, large values, many items;
- missing media and unavailable products;
- interruptions and concurrent operations;
- responsive widths and input methods.

### Visual anti-slop

Apply `visual-anti-slop.md`. These are heuristic unless the rule is an accessibility or functional absolute.

## False-positive Control

- Read the Design Read before reporting a visual rule.
- Respect explicit brand systems and user-provided references.
- Do not penalize product UI for familiar patterns.
- Do not infer lack of accessibility solely from a screenshot.
- Do not report unavailable states as failures without code or runtime evidence.
- Suppress duplicate symptoms under one systemic finding.
- Prefer a few high-impact findings over exhaustive cosmetic noise.

## Production Gates

### Behavior gate

- primary and recovery paths work;
- state changes and persistence match expectations;
- no user data is lost;
- expensive actions prevent duplicates.

### Component anatomy gate

- every changed control is recognizable and exposes required state and feedback.

### Composition gate

- hierarchy, grouping, density, and empty space serve the task at supported sizes.

### Accessibility gate

- keyboard, focus, semantics, contrast, zoom/text scaling, reduced motion, and relevant announcements pass.

### Resilience gate

- relevant loading, empty, error, permission, long-content, i18n, responsive, and interruption states pass.

### Engineering gate

- applicable checks and build pass;
- no new console/runtime errors;
- dependencies and framework conventions are respected;
- unrelated work is preserved.

### Visual QA gate

1. Confirmation pass: verify intended behavior, hierarchy, states, themes, and responsive adaptation.
2. Adversarial pass: search for ambiguity, missing indicators, accidental whitespace, clipping, theme disappearances, misleading priority, and framework overrides.

A clean automated scan is not proof that a design is strong. A successful visual pass is not proof that behavior works.

## Evidence Record

Record:

- source files and runtime targets inspected;
- states and viewport/window sizes;
- component pairs;
- keyboard and accessibility checks;
- screenshots;
- automated commands;
- confirmation findings;
- adversarial findings;
- unverified states and blockers.
