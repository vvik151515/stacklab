# ADR 0005: GitHub plan capabilities and a workflow that needs no paid features

- Status: Accepted; decisions 2–5 and 7 and the open item are superseded by
  [ADR 0008](0008-local-gate-only.md) (Actions disabled, local gate only)
- Date: 2026-12-21

## Context

The repository is private and owned by a personal account. We need branches,
pull requests, review, automated checks and releases, and nothing may require
a paid service. We measured what the account actually supports instead of
assuming.

## Evidence (2026-12-21, authenticated REST API, token from Git Credential Manager)

| Request | Result |
| --- | --- |
| `GET /repos/vvik151515/python_training` | 200; `private: true`, `visibility: "private"`, `id: 1506133823` |
| `GET /repos/…/branches/main/protection` | 403: "Upgrade to GitHub Pro or make this repository public to enable this feature." |
| `GET /repos/…/rulesets` | 403: same message |
| `GET /repos/…/actions/permissions` | 200; `enabled: true`, `allowed_actions: all` |
| `GET /repos/…/milestones` | 200 (available) |
| `GET /user` | 200; `plan` not included for this token; token scopes `gist, repo, workflow` |

GitHub documentation (docs.github.com, *About billing for GitHub Actions*,
read 2026-12-21):

- Standard GitHub-hosted runners are free in public repositories.
- GitHub Free includes compute expressed as a monetary amount ($12 USD per
  month), plus 500 MB artifact and 10 GB cache storage.
- "If your account does not have a valid payment method on file, usage is
  blocked once you consume the included compute usage."
- Per-minute rates: Linux 2-core $0.006, Windows $0.010, macOS $0.062.

## Decision

1. **The local gate is primary.**
   - `scripts/check.ps1` runs the same checks as CI. The pre-push hook runs
     it, and a red result blocks the push.
   - The hook also blocks direct pushes to `main`.
   - **Bootstrap exception.** The very first push that creates `main` on the
     empty remote is allowed once. It requires the authenticated visibility
     check to pass, the remote `main` to be absent, and
     `TANODA_BOOTSTRAP_PUSH=1` to be set explicitly. The push is logged.
2. **Merge discipline replaces server-side branch protection.**
   - `main` changes only through pull requests.
   - Before merging, the PR's check runs are read from the API. The merge
     happens only after green checks and a documented review.
   - This is a process rule, not a server-enforced one, and the docs say so.
3. **Economical CI.**
   - Ubuntu runners only, `concurrency` with `cancel-in-progress`, path
     filters, dependency caching.
   - The heavier jobs (E2E, Docker build) run on pull requests and `main`
     only. Long content QA runs on a weekly schedule.
4. **Budget visibility.** `tanoda ci-usage` (planned for v0.2) estimates the
   month's usage from run durations and the published rates, and warns at
   70 %. The result is an estimate, and the exact figure is on GitHub's
   billing page.
5. **If Actions is unavailable or exhausted,** development continues. The
   local gate's result is recorded in the PR description.
6. **Security checks without paid features.** Code scanning and secret
   scanning for private repositories belong to a paid product, so we use
   local tools instead: ruff security rules, pip-audit, npm audit, the
   privacy scanner and full-history scans.

7. **Dependabot.**
   - Version updates run monthly, grouped into one pull request per
     ecosystem.
   - Vulnerability alerts are on (enabled 2026-12-21).
   - Automatic security-update pull requests stay off until the billing check.
   - Update jobs on standard GitHub-hosted runners are free. The billing page
     lists "For Dependabot" among the free uses
     (docs.github.com/en/billing/concepts/product-billing/github-actions).
   - The CI that a Dependabot pull request triggers runs as a normal workflow
     in a private repository. It uses the included minutes.

## Open item

The owner checks the billing page (payment method, budget) before the first
CI run. Without a payment method, usage stops at the included amount and no
charge can occur.

## Consequences

- Dependabot opens pull requests on its own, and these run CI. The first two
  ran before the billing check, about 20 seconds each.
- Without server-side protection, a mistaken direct push from another machine
  is possible. The local hook, the merge discipline and the visibility check
  in CI reduce this risk, but do not eliminate it.
- If the repository becomes public or the plan changes, we will add branch
  protection and revisit this ADR.
