# Scenario Checklists

Apply the universal checks, then only the relevant scenario sections. Mixed flows may use several sections.

## Universal

### Goal and orientation

- Users can answer: What is this, where am I, what can I do, and what happens next?
- One primary outcome leads the screen.
- The interface requests only information and actions needed now.
- Navigation, back behavior, current location, and re-entry are clear.

### Hierarchy and controls

- Scan order moves from context to decision to action.
- Related content is grouped more tightly than unrelated content.
- Controls look interactive before hover and expose current state.
- Destructive actions are distinct and separated.
- Disabled controls remain readable and explain how to proceed when useful.

### Feedback and recovery

- Every action receives timely feedback.
- Loading, save, sync, submit, payment, and destructive states are explicit.
- Errors explain what happened and how to recover without losing input.
- Reversible routine actions prefer undo; high-risk actions use preview or confirmation.

### Accessibility and resilience

- Core tasks work by keyboard and have visible focus.
- Names, roles, states, headings, and reading order are meaningful.
- Contrast, zoom, text scaling, reduced motion, and non-color cues are supported.
- Long translations, extreme values, missing media, partial data, slow networks, and permissions are handled.

### Trust and ethics

- Price, fees, availability, renewal, limits, data use, freshness, and consequences are visible before commitment.
- Permissions are requested at the moment their value is understandable.
- No coercive, deceptive, or obstructive patterns.

## Landing Page

Primary job: help the right visitor understand the offer, trust it, and choose the next step.

- First viewport states what it is, who it serves, and the concrete outcome.
- One primary CTA matches user readiness; secondary paths remain subordinate.
- Proof, examples, pricing expectations, constraints, and risk reducers appear before anxiety peaks.
- Claims are specific and supportable.
- Section order follows user questions rather than a repeated template.
- Brand expression does not bury the offer or CTA.
- Mobile preserves proposition, proof, and action.

## E-commerce Product Page

Primary job: evaluate fit, compatibility, availability, total cost, and purchase confidence.

- Product identity, real media, price, availability, and primary action are immediately findable.
- Technical specifications use buyer language and support comparison.
- Compatibility, certification, lead time, minimum order, delivery, warranty, returns, and support are visible before purchase.
- Variant changes update price, stock, imagery, and consequences immediately.
- Images show the actual product and relevant scale or detail.
- Out-of-stock and restricted states offer useful next steps.
- Quantity, unit, tax, shipping, and quote-vs-buy distinctions are unambiguous.

## Dashboard

Primary job: understand current state, detect change or risk, and act.

- Answers what changed, what matters, and what needs action.
- Metrics include units, time range, definitions, freshness, and comparison basis.
- Exceptions and recommended actions outrank decorative charts.
- Charts use truthful scales and accessible labels or alternatives.
- Filters and drill-down preserve context.
- Delayed, partial, empty, and permission-limited data are distinct.
- Alerts are ranked to avoid fatigue.

## Admin System

Primary job: perform repeated operational work reliably.

- High-frequency actions are visible and keyboard-accessible.
- Context survives list, detail, edit, and related-record navigation.
- Permissions, ownership, status transitions, and audit history are visible.
- Bulk actions preview scope and consequences and report partial failures.
- Inline editing is used where safe and efficient.
- Expert shortcuts do not remove guidance for occasional users.
- Density supports work without shrinking labels or targets below usability.

## Data Table

Primary job: scan, compare, find, select, and act on records.

- Headers, units, row identity, and current sort are persistent and clear.
- Search, filters, sorting, pagination or virtualization match dataset size.
- Filtered-empty, no-data, loading, partial, error, and no-permission states differ.
- Selection count and bulk-action scope remain visible.
- Row actions are discoverable without hover-only dependence.
- Columns have rational widths; identifiers and numbers align appropriately.
- Horizontal overflow preserves row identity and key actions.
- Mobile adaptation protects essential tasks; do not blindly convert every row to a card.

## Form

Primary job: provide necessary information with low anxiety and failure.

- Fields follow user logic, not database order.
- Persistent labels, required/optional status, formats, and reasons are clear.
- Natural input formats, paste, autocomplete, and appropriate keyboards work.
- Validation is timely, specific, nearby, and preserves values.
- Long forms provide grouping, progress, draft/re-entry, and error summary where needed.
- Sensitive or irreversible submissions summarize consequences.
- Submit copy names the outcome and prevents duplicate submission.

## Onboarding

Primary job: reach first meaningful value with minimal forced education.

- Nonessential tours can be skipped and revisited.
- Setup asks only what is needed to deliver value now.
- Teaching happens in context through doing.
- Templates, imports, examples, or defaults reduce blank-page anxiety.
- Permission requests follow a demonstrated need.
- Progress uses outcome-based step names.
- Wrong setup choices are recoverable.
- Completion leads into a real task.

## Mobile Screen

Primary job: complete the essential action under constrained space and attention.

- Core state and action do not require hover or hidden gestures.
- Targets are at least approximately 44–48 logical pixels where platform guidance applies.
- Primary actions are reachable and avoid accidental adjacency.
- Dynamic text, zoom, keyboard appearance, safe areas, and orientation are supported.
- Interruptions, backgrounding, offline use, and slow networks preserve progress.
- Navigation depth has clear titles and back paths.
- Mobile adapts presentation without arbitrarily deleting essential tasks.

## Error State

Primary job: explain the failure and restore progress.

- Local errors appear near the problem; global failures appear at page level.
- Message states what happened, why it matters, and what to do.
- Input and context remain intact.
- Offline, timeout, permission, validation, conflict, rate-limit, not-found, and server failures are differentiated.
- Recovery action is visible: edit, retry, undo, restore, go back, export, or contact support.
- Technical diagnostics are secondary and safe to expose.
- The error does not loop or dead-end.

## Empty State

Primary job: explain absence and lead to the next useful action.

- Distinguishes first use, filtered no results, deleted content, no permission, delayed data, and failure.
- Explains what is absent and why when known.
- Provides a specific action: create, import, invite, clear filters, request access, or retry.
- Examples or templates appear only when they reduce uncertainty.
- Navigation and filters remain available.
- Copy does not blame the user.

## Settings Page

Primary job: understand and safely change persistent behavior.

- Settings are grouped by user concept, not internal service.
- Current values, defaults, scope, and consequences are visible.
- Save behavior is explicit: autosave, apply, save, restart, or delayed effect.
- Cancel truly discards edits; dirty state and unsaved navigation are handled.
- Dangerous settings are separated and use appropriate confirmation.
- Permissions, privacy, billing, export, deletion, and account ownership are discoverable.
- Search or anchors support large settings sets.

## Checkout / Purchase Flow

Primary job: purchase accurately, confidently, and recoverably.

- Product, quantity, price, discount, tax, shipping, total, currency, and renewal terms remain visible.
- Guest checkout or account requirements are clear before data entry.
- Address and payment inputs accept natural formats and preserve data.
- Stock, shipping method, delivery estimate, and payment errors are differentiated.
- Final action names the commitment; expensive actions prevent duplicate submission.
- High-risk consequences receive review without repetitive low-value confirmation.
- Success includes order identity, receipt, fulfillment expectation, and support path.
- Cancellation, return, refund, and subscription management are not obstructed.

## Adaptation Notes

- Brand surfaces may use more whitespace and composition variance when comprehension remains immediate.
- Product and admin surfaces prioritize stable locations, familiar patterns, density, and state completeness.
- Responsive adaptation rethinks hierarchy and interaction for the target context; it is not pixel scaling.
