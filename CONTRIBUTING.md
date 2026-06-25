# Contributing

Thanks for considering a contribution to `ux-optimization`.

This repository contains the source suite for an AI Skill, not an application. Contributions should preserve the core goal: help coding agents make UX changes that are concrete, evidence-based, accessible, and safe for existing product behavior.

## Good First Contributions

- Improve examples without making them framework-specific.
- Add realistic UX fixtures to `tests/`.
- Tighten wording in `SKILL.md` without increasing context cost unnecessarily.
- Improve validation scripts while keeping them standard-library only.
- Fix broken links, typos, or translation drift in README files.

## Before Opening a Pull Request

Run:

```bash
python scripts/validate_skill.py
python scripts/estimate_context.py audit full
python scripts/estimate_context.py redesign full deep
python scripts/estimate_context.py polish full standard
python scripts/estimate_context.py repair delta
python scripts/estimate_context.py verify verify-only
python scripts/estimate_context.py audit quick
```

All routes should report `WITHIN_BUDGET`, and `validate_skill.py` should report `VALID`.

## Contribution Rules

- Do not reintroduce mandatory all-reference loading.
- Keep `SKILL.md` self-contained enough for normal use.
- Keep deep references selective and task-specific.
- Preserve evidence labels: `AUTOMATED_PASS`, `RUNTIME_PASS`, `STATIC_ONLY`, `UNVERIFIED`, and `BLOCKED`.
- Preserve L1/L2/L3 recovery guidance.
- Do not add third-party dependencies unless the change clearly cannot work without them.
- Do not include secrets, real customer data, private screenshots, or proprietary product details.

## Pull Request Checklist

- [ ] The change has a clear UX or maintenance purpose.
- [ ] Validation commands pass.
- [ ] Context-budget routes remain within budget.
- [ ] README translations are updated if public-facing behavior changed.
- [ ] Examples remain illustrative and runnable where applicable.
- [ ] No generated caches or local environment files are included.

## License

By contributing, you agree that your contributions are licensed under the Apache License 2.0.
