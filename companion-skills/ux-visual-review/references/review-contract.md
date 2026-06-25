# Calibrated Review Contract

The main reviewer receives only the anonymous packet, hard-gate summary, task, product type, and protected evidence.

Every dimension for A and B contains:

- `score`: integer 1–10
- `evidence_refs`: non-empty references from the packet
- `evidence_type`: `RUNTIME_OBSERVED`, `CONTEXTUAL_JUDGMENT`, `AESTHETIC_PREFERENCE`, or `UNVERIFIED`
- `confidence`: 0–1
- `reason`: one concise evidence-bound sentence

Do not accept unsupported praise such as “more modern”, “more premium”, “更现代”, or “更高级”.

Escalate to an adversarial reviewer when:

- average main confidence is below 0.78;
- weighted A/B gap is below 0.75;
- the chosen candidate has a core dimension at or below 6;
- trust or accessibility dial is at least 8;
- the main review conflicts with hard-gate evidence;
- design variance is at least 4.

The adversarial reviewer checks omissions, platform unfamiliarity, over-design, wrong emphasis, template reflexes, and evidence overreach. It does not repeat the full scorecard.

Arbitrate only if main and adversarial results conflict on winner, P0/P1, or evidence validity.
