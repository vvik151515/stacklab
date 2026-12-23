# Development

## Setup

```powershell
uv sync
npm --prefix web ci
scripts\install-hooks.ps1
```

`scripts\check.ps1` runs every check side by side, in about three minutes. While
working on one part, its own checks are enough:

```powershell
uv run pytest tests/test_server.py
npm --prefix web run test
npm --prefix web run lint
npm --prefix web run build    # then reload the page; a running server sends the new one
```

The web tests read a chapter and a recording made by the engine. After a change of
the parser or the tracer, `uv run python tests/test_web_data.py` writes them again.

Optional local configuration lives next to the repository, in
`..\config.local.toml`:

```toml
[packs]
U = "private/agent-case/chapters"   # private pack, outside the repository

[paths]
userdata = "userdata"
devnotes = "private/dev"                # HANDOVER.md, shown by `stacklab status`
```

## Rules

- Private packs, learner data, local config, raw model calls and private
  source code never enter the repository. Do not weaken a guard to make a
  commit pass. Fix the content, or add a one-line
  `privacy-scan: allow <rule> -- <reason>` and mention it in the PR.
- The case-study project's source and evaluation data are read-only. Never
  start a model.
- The app server binds to `127.0.0.1` only. Core features must work offline
  and without Docker.
- Raise `stacklab.FEATURE_LEVEL` only when a milestone's features work end to
  end.

## Casebook

Record every real problem, failed attempt and significant decision when it
happens. A record has the following fields:

- symptom and exact output;
- hypotheses;
- what did not work;
- root cause;
- fix commit and regression test;
- who or what caught it;
- related topics.

Raw records are kept in the private zone. Curated records go in pack T.

## From a mistake to a guard

A mistake that was found once must not be found again by the learner. After
the fix:

1. **Name the class, not the case.** What else could be wrong in the same way?
   Look for it in every chapter before closing the case.
2. **Measure how common it is** with a script, and write the number down.
3. **Add a guard that would have caught it**, and see it fail on the state
   before the fix. If no program can check it, add a line to the reading list
   below.
4. **Record the guard in the case** (`guard:`), so it is visible which
   lessons still depend on attention.

What the mistakes found so far led to:

| Class of mistake | Guard |
| --- | --- |
| a check lets a wrong program pass, or refuses a right one | spoiled reference solutions, harmless rewrites, `_wrong_` and `_ok_` programs (`stacklab qa run`, ADR 0021, ADR 0030) |
| a question or a list gives the answer away | shuffled answers; `tests/test_web_labels.py` runs the page's label function on every chapter |
| a text shown to the learner keeps a placeholder of the template | `tests/test_situations.py`: the explanations hold the drawn values |
| a goal about a way of working that quizzes alone can master | `own_work: true` needs a passed task in the learner's own folder (ADR 0030) |
| a goal that promises a written program, mastered by reading one | `writes: true` or `writes: false` wherever a reading situation belongs to the objective (`stacklab content check`, ADR 0036) |
| a check that forgets one side of a decision (`max(a, b)`, `a and b`) | programs with a side left out in `stacklab qa run` |
| a tool that watches a program changes it, or misreads it | every example and a class that notices being asked, watched and run alone (`tests/test_lab.py`) |
| a heading left twice or without text by an edit | `stacklab content check` (names are unique, no section is empty) |
| two working programs called better or worse without a reason | `:::compare` needs the same output and a reason for each viewpoint (ADR 0037); whether the reason is good needs a reader |
| explanations that get thinner as the course goes on | needs a reader: the "Quality comes first" part of the [chapter standard](../authoring/chapter-standard.md) |
| an explanation written only to cover a line | whole sentences of at least three words in `stacklab content check` (ADR 0030); its quality needs a reader |
| a problem that tells which method it needs | word list and rules in `stacklab situations check` (ADR 0025) |
| an objective that nothing measures, or that cannot be reached after a failure | two made-up learners in `stacklab content check` (ADR 0024) |
| a task that uses what was not taught | constructs read with `ast` (`content/syllabus.yaml`) |
| a source that no longer says what is quoted | `stacklab sources check` |
| a file whose content the privacy scan cannot see | archives are refused in the repository |

What only a reader can find. Go through it for every new or changed chapter:

- Is each sentence true as it stands, without the example next to it?
- Does the text do the same calculation as the code (multiply or divide, the
  unit, the limit)?
- Can the task be understood without knowing the solution?
- Does the situation need the objective it names, in a context the chapter
  did not show?
- Does the title or the story of a challenge tell which tool it needs?
- Did a fixed number become a setting? Then try the calculation again with
  values that were not possible before (58% of 100).
- Try the page itself in a browser: the messages, the spaces, a wrong answer
  on purpose.

## Branches and pull requests

- `main` changes only through pull requests. GitHub's branch protection is
  not available on this plan
  ([ADR 0005](../adr/0005-github-plan-and-free-workflow.md)), so the pre-push
  hook blocks direct pushes to `main` locally.
- Branch names: `feat/<module>-<topic>`, `fix/<topic>`, `docs/<topic>`,
  `content/<chapter>`, `chore/<topic>`.
- GitHub Actions is disabled ([ADR 0008](../adr/0008-local-gate-only.md)).
  Merge after the local gate passes on the PR's head commit, and record the
  result of
  `scripts\check.ps1` in the PR.
- Pull requests that the maintainer writes by hand get the `hand-written`
  label.

## Commits

- Conventional Commits, in English, in the imperative mood, with a subject of
  at most 72 characters. Example: `fix(registry): reject prerequisites
  planned later`.
- Add a body only when the reason is not obvious, and keep it to one to three
  lines.
- A `fix:` commit includes a regression test that fails without the fix, so
  every bug can be replayed as an exercise ([ADR 0007](../adr/0007-tanoda-as-case-study.md)).
- StackLab is developed with an AI coding assistant, and the README says so.
  That holds for nearly every commit, so commits carry no separate mark; what
  is written by hand is marked instead (`hand-written`).
- Commit as the work progresses. A mistake is fixed with a new commit or a
  `git revert`. Pushed history is not rewritten. The one exception so far is
  noted in the changelog.

## Hooks

| Hook | Checks |
| --- | --- |
| `pre-commit` | privacy scan of staged content |
| `commit-msg` | privacy scan of the message |
| `pre-push` | blocks direct pushes to `main`; verifies the repository is private; scans the full history; runs `scripts\check.ps1` |

`pre-push` allows two explicit exceptions for `main`:

- the bootstrap push to an empty remote (`STACKLAB_BOOTSTRAP_PUSH=1`);
- a message-only history rewrite (`STACKLAB_HISTORY_REWRITE=1`), which needs an
  identical final tree and the same commit count.

## Definition of done (module)

1. Every planned function works end to end. A UI shell or a placeholder does
   not count.
2. The tests pass in the local gate, and the feature was tried in a browser.
3. [architecture.md](architecture.md) names the new parts, and a decision that
   was not obvious has an ADR.
4. The QA reports for the related content are clean, or each exception is
   justified.
5. The changelog and the roadmap are updated, and the milestone is tagged.
6. The [documentation](../README.md) describes the change. Screenshots come from
   the real app, and every command output shown was produced by running it.
   `README.md` and `README.hu.md` say the same thing. `tests/test_docs.py` checks
   the links, the indexes and the numbers that can go stale.

## Releases

1. `stacklab registry gate --milestone vX.Y` passes, and the changelog has a
   section for the version.
2. The version is raised in `pyproject.toml`, `engine/stacklab/__init__.py`,
   `web/package.json` and the two lock files. A test compares them.
3. After the merge: an annotated tag, and a GitHub release with the zip that
   `stacklab package` writes.

## Milestone gates

`stacklab registry gate --milestone vX.Y` requires a dimension only from its
`required_from` milestone. When a feature arrives, chapters that are
already finished must be brought up to date in that dimension.
