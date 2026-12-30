---
name: ops-desk-testing
description: "Trigger: ops-desk implementation, commit, task close, test run. Enforce pytest, e2e, QA impact and visual checks."
license: Apache-2.0
metadata:
  author: "ispipa"
  version: "1.0"
---

## Activation Contract

Apply when implementing, reviewing, or closing a work-unit commit in ops-desk
(FASE 1+), or when running QA after any change.

## Hard Rules

- Backend change → run `pytest backend/tests` and, when DB/migrations/contracts changed, `qa/backend` against PostgreSQL (`docker compose up -d`).
- Frontend change → run `ng test` and `npm run test:e2e` (Playwright) in `frontend/`.
- Re-run every downstream flow the change touches before closing a commit (see `qa/README.md` impact map).
- A commit never closes with missing or failing suites.
- Never update visual baselines without explicit QA approval (`--update-snapshots` is explicit only).
- Report exact commands, exit codes and failing test names.

## Decision Gates

| Change type | Required suites |
|---|---|
| Backend model/migration/API | backend/tests + qa/backend + qa/e2e |
| Frontend UI/service | ng test + qa/e2e + qa/visual |
| Docs/scripts only | none (verify documented command runs) |

## Execution Steps

1. Identify touched files and downstream flows using the impact map.
2. Run the affected unit suites first.
3. Run `qa/` suites (backend PostgreSQL integration + Playwright e2e/visual).
4. If visual diff: inspect baseline/actual/diff; a bug returns to implementation, approved design updates the baseline.
5. Only close the task/commit after all required suites pass.

## Output Contract

Return: commands run, exit codes, test counts, impacted flows re-verified,
visual diff outcome, and any suite that could not run (with reason).

## References

- `qa/README.md` — impact rule and commands.
- `qa/e2e/incidents.spec.ts` — Playwright full-stack flows and visual.
