# Development workflow

## Branches and commits

- `main` is always green and changes only through pull requests (see
  [ADR 0005](../adr/0005-github-plan-and-free-workflow.md) for why this is
  enforced locally).
- Work branches are named `feat/<module>-<topic>`, `fix/<topic>`,
  `docs/<topic>`, `content/<chapter>` or `chore/<topic>`.
- Commits are small and logical. Messages follow
  [Conventional Commits](https://www.conventionalcommits.org/) in English,
  for example `feat(m02): add step tracer`, with a body that explains *why*.
- AI-written commits carry a `Co-Authored-By:` trailer. Commits authored by
  the learner carry a `Learner-Authored: yes` trailer, so their own
  contributions can be identified later.
- A failed approach is reverted with `git revert` and explained in an ADR or
  the PR. History is never rewritten after it has been pushed.

## Every unit of work

1. Make sure an Issue exists, with a goal and acceptance criteria.
2. Create a branch and make small commits. The pre-commit hook runs the
   privacy scan on staged content.
3. Run `scripts\check.ps1` (the local gate).
4. Push the branch. The pre-push hook runs, in this order:
   1. the `main` push block;
   2. the authenticated visibility check;
   3. the privacy scan over the full history;
   4. the local gate.
5. Open a PR from the template. An independent review is run and recorded in
   the PR.
6. Merge only when the CI checks are green, or when CI is unavailable and the
   local gate result is recorded.
7. Update `docs/dev/STATUS.md` (Következő lépés) and `CHANGELOG.md`.

## Definition of Done (module)

1. Every planned function works end to end.
2. Unit, integration and E2E tests are green in CI and in the local gate.
3. The module doc `docs/modules/Mxx.md` covers its features, dependencies,
   API, data model and limits.
4. The QA reports of the related content are clean, or every exception is
   justified.
5. A working demo exists in `docs/demo/` (screenshots, a short recording).
6. STATUS and CHANGELOG are updated, and the milestone has a tag and a
   release.

A UI shell, a placeholder or `NotImplementedError` is never "done". The
`no-stub` check enforces this for modules marked done.

## Milestone gates

`tanoda registry gate --milestone vX.Y` checks the curriculum registry. Only
dimensions whose feature exists by that milestone are required
(`required_from`). When a feature arrives, the chapters already finished must
be brought up to date in that dimension.

## Interruptions

- Work is pushed to the feature branch often, so an interrupted session loses
  at most one small step.
- `tanoda status` and `docs/dev/STATUS.md` tell the next session exactly where
  to continue.
