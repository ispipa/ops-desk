---
name: ops-desk-docs
description: "Trigger: ops-desk behavior change, command, ADR, commit. Keep README, architecture, decisions, AGENTS and ODD docs current."
license: Apache-2.0
metadata:
  author: "ispipa"
  version: "1.0"
---

## Activation Contract

Apply when a change alters behavior, commands, options, architecture or
decisions in ops-desk.

## Hard Rules

- Update docs in the same commit as the change: `README.md`, `docs/architecture.md`, `docs/decisions.md` (ADR if relevant), `AGENTS.md` status table and `odd/tasks/<feature>.md`.
- Record the commit hash per task in the feature document.
- Any command documented in README must run exactly as written.
- Append user corrections verbatim to the feature doc's `## Log`.
- If no doc was touched while behavior changed, do not close the task.

## Decision Gates

| Change | Docs to update |
|---|---|
| New command/option | README (help text) + AGENTS.md if agent-facing |
| Schema/API/architecture | docs/architecture.md + docs/decisions.md ADR |
| Task progress | odd/tasks/<feature>.md task table + Log evidence |
| Docs only | spell-check and verify links/paths |

## Execution Steps

1. Identify changed behavior and its public surface.
2. Update the target docs first or alongside code; keep examples runnable.
3. Add/adjust ADR when a durable technical decision is made.
4. Update the ODD feature doc with task status and commit hash.
5. Confirm all paths and commands resolve.

## Output Contract

Return: docs touched (paths), what changed in each, any command verified,
and remaining doc debt.

## References

- `AGENTS.md` — agent responsibilities and Definition of Done.
- `.gentle-ai-instructions.md` — architecture, conventions, Git rules.
- `odd/tasks/` — feature task documents.
