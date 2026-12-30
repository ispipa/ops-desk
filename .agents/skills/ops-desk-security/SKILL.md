---
name: ops-desk-security
description: "Trigger: ops-desk security baseline, security surface change, commit, task close. Enforce security/ checks (audit-deps, headers-check, checklist) and repo separation rules."
license: Apache-2.0
metadata:
  author: "ispipa"
  version: "1.0"
---

## Activation Contract

Apply when implementing, reviewing, or closing a work-unit commit in ops-desk
(FASE 1+), or when any change touches backend code, frontend code, Docker,
endpoints, CORS, auth, dependencies or migration files.

## Hard Rules

- Any change touching backend/, frontend/, backend/requirements.txt,
  frontend/package.json, docker-compose.yml, or endpoints/CORS/auth code
  requires the security baseline before closing the commit.
- Run the defensive baseline: `./security/audit-deps.sh` (pip-audit + npm audit)
  and, when the app is up, `./security/headers-check.sh` (headers + CORS).
- If dependencies were added/removed/changed, run gitleaks and semgrep on the diff
  (see `.github/workflows/security.yml` steps).
- If the change touches security-relevant surface (endpoints, CORS, auth,
  Docker, error handling), update `security/checklist.md` (OWASP Top 10 items A01–A10).
- **Multi-layer fix rule:** if a detected security finding can be mitigated in
  more than one layer (e.g. DevOps + backend, or DevOps + frontend),
  it must be fixed in **all** applicable layers, not just one. The ticket/
  finding lists its `affects` layers and stays open until every affected layer
  has its fix verified.
- The Red Team (offensive) work lives in a separate repo
  (e.g. `ops-desk-redteam`) with its own engagement structure
  (scope, recon, scans, evidence, reports). Never run offensive scans
  from this repo and never commit payloads/exploits here.
- A commit never closes with missing or failing security baseline steps.
- Report exact commands, exit codes and any finding (HIGH/CRITICAL → must fix or file as known issue).

## Decision Gates

| Change type | Required checks |
|---|---|
| Any backend/frontend/infra change | audit-deps.sh + headers-check.sh (if app up) |
| Dependency change | + pip-audit, npm audit, gitleaks on lockfile/diff |
| Endpoint/CORS/auth/Docker surface | + security/checklist.md review/updated |
| Docs/scripts only | none (verify documented command runs) |

## Execution Steps

1. Identify security-relevant files in the diff.
2. Run `./security/audit-deps.sh` (install pip-audit: `pip install pip-audit`).
3. If services are up: run `./security/headers-check.sh`.
4. Run gitleaks (`gitleaks detect`) and semgrep (`semgrep --config p/python` / `p/javascript`) if available.
5. Update `security/checklist.md` if surface changed; otherwise confirm it still applies.
6. Only close the task/commit after all required checks pass.

## Output Contract

Return: commands run, exit codes, baseline findings (findings list), checklist status, and any skipped check (with reason).

## References

- `security/README.md` — what is here vs what goes to the Red Team repo.
- `security/checklist.md` — OWASP Top 10 checklist for Ops Desk.
- `.agents/skills/ops-desk-security/SKILL.md` — this skill.