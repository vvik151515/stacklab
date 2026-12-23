# ADR 0008: Local quality gate only; GitHub Actions disabled

- Status: Accepted
- Date: 2026-12-21
- Supersedes: parts of [ADR 0005](0005-github-plan-and-free-workflow.md)
  (decisions 2–5 and 7, the open billing item)

## Context

GitHub is used here for version control, the development history, branches
and pull requests, and as a professional reference. The owner wants no paid
GitHub services and no payment method on the account. Under ADR 0005 every
pull request, including Dependabot's, would run CI and use the included
Actions allowance. Whether that stays free depended on a billing check that
was blocking the merges.

The local gate already runs every check that CI runs. The pre-push hook
runs it on every push.

## Decision

1. **Actions is disabled for the repository.** It was disabled through
   `PUT /repos/…/actions/permissions` with `enabled: false`, and the setting
   was read back as `enabled: false` on 2026-12-21. No workflow runs.
2. **The local gate is the only gate.**
   - `scripts/check.ps1` runs: ruff, mypy, pytest, the privacy scan, the
     registry and content checks, and no-stub.
   - The pre-push hook runs it together with the history privacy scan and
     the authenticated visibility check. A failure blocks the push.
3. **Merge rule.**
   - `main` changes only through pull requests. The direct-push block in the
     pre-push hook stays.
   - Before merging, the PR description records the local gate result for
     the PR's head commit.
   - The merge is a merge commit, so the branch's commits stay in the
     history.
4. **`.github/workflows/ci.yml` stays** as the reference workflow. It is
   course material (CI/CD, O9 and T9) and can be turned back on with a
   single setting. It is kept in step with `check.ps1`.
5. **Free GitHub features stay in use:**
   - branches, pull requests, tags;
   - Dependabot version updates (monthly, grouped) and vulnerability alerts.

   Dependabot pull requests are checked locally before merging, like any
   other pull request.
6. **Dropped from the plan:** `tanoda ci-usage`. With no CI runs, there is
   nothing to measure.

## Alternatives considered

- **Keep CI within the free allowance.** Rejected for now: it depends on
  billing settings the owner does not want to manage. The checks would be
  duplicates of the local gate.
- **Run the workflow locally with a GitHub Actions emulator.** Possible later
  as an exercise in the CI chapters. It is not needed as a gate.

## Consequences

- No check runs on GitHub's side. A push from a machine without the hooks
  would not be checked. The hooks are installed by `scripts/install-hooks.ps1`,
  and that step is part of the setup.
- The CI workflow file can drift from what actually runs. A test keeps the
  workflow's steps and `check.ps1` aligned.
- To re-enable Actions later, set `enabled: true`. This ADR then needs a
  follow-up.

## Update (2026-12-22)

Turning Actions off does not stop GitHub's own jobs. The API shows Dependabot
version checks and dependency graph updates still running on GitHub-hosted
runners, each with 0 billable minutes. GitHub documents that
[Dependabot on standard runners does not use the included minutes](https://docs.github.com/en/code-security/concepts/supply-chain-security/dependabot-on-actions).
They stay on; [network.md](../guide/network.md) lists what runs and when.
