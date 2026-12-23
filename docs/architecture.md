# Architecture

Status markers: **built** means implemented and tested. **planned** means
designed, with its milestone in the [roadmap](roadmap.md).

## Overview

```
<any folder>/
├── stacklab/               repository: engine, public packs, docs, tests
├── private/                private content packs, dev notes (not in git)
├── userdata/               learner data: one folder per profile (not in git)
└── config.local.toml       paths to the two folders above (not in git)
```

| Component | Location | Status |
| --- | --- | --- |
| CLI (`stacklab`) | `engine/stacklab/cli/` | built |
| Curriculum registry | `content/registry.yaml`, `engine/stacklab/registry.py` | built |
| Local config loader | `engine/stacklab/config.py` | built |
| Publish guard | `engine/stacklab/privacy/scan.py` | built |
| Visibility guard | `engine/stacklab/gh/repo_check.py` | built |
| Content parser, validator, chapter loader ([format](content-format.md)) | `engine/stacklab/core/` | built |
| no-stub gate | `engine/stacklab/qa/no_stub.py` | built |
| Local server and REST API (FastAPI, `127.0.0.1` only) | `engine/stacklab/server/` | built |
| Learner profiles, database (SQLite, plain SQL) and backups | `engine/stacklab/storage/` | built |
| Search in the chapters and notes (SQLite FTS5, in memory) | `engine/stacklab/server/search.py` | built (v0.4) |
| Verification pipeline (QA runs, claims, evidence, review sheets) | `engine/stacklab/qa/` | built |
| Exporters | `engine/stacklab/export/` | Word built, PDF through the browser; slides planned (v1.0) |
| Code runner, tracer, exercise checks, files next to a program | `engine/stacklab/lab/`, `core/files.py` | built |
| Comprehension measurement | `engine/stacklab/learning/assess.py` | built (v0.3) |
| Spaced review | `engine/stacklab/learning/recall.py` | built (v0.4) |
| New situations, next steps | `engine/stacklab/learning/situations.py`, `advice.py`, `server/coach.py` | built (v0.4) |
| Offline Python documentation | `engine/stacklab/storage/shelf.py` | built (v0.4) |
| Challenges: problems from several chapters | `engine/stacklab/learning/challenges.py` | built (v0.4) |
| Mistakes, reachable objectives | `engine/stacklab/learning/mistakes.py`, `qa/measurable.py` | built (v0.4) |
| Web UI (React, TypeScript, Vite, CodeMirror) | `web/` | built |
| Stable channel and practice copies (`stacklab learn`, `stable`, `lab`) | `engine/stacklab/storage/copies.py` | built (v0.3) |

Which package may use which is checked by `tests/test_architecture.py`: `core`,
`lab` and `viz` know nothing of the learner, `storage` and `learning` nothing of
the server.

## Principles

1. **Content is data.** A course pack holds chapters (`chapter.md`), exercises,
   quizzes, claims (`claims.yaml`), a glossary and data files. The engine has
   no topic-specific code ([ADR 0003](adr/0003-content-as-data.md)).
2. **One source, several outputs.** The backend parses chapters into an AST.
   The web reader, the Word, PDF and slide exporters and the search index all
   use that AST.
3. **Module boundary = API boundary.** Each module has its own router, its
   own table prefix, a frontend module, docs and tests. Modules talk only
   through shared contracts: the content AST, skill ids and events.
4. **Privacy by location.** Private packs and learner data live next to the
   repository, not inside it. The loader rejects any configured path inside
   the repository ([ADR 0004](adr/0004-privacy-zones.md)).
5. **Evidence model.** Claims and expected results record what kind of
   evidence supports them. "Verified" needs AI-independent evidence
   ([ADR 0006](adr/0006-evidence-model.md)).

## Curriculum registry

`content/registry.yaml` lists every planned chapter, with its pack, target
milestone, prerequisites and competencies, the stages with their outcomes and
the stations of the shorter route. It also defines the completion dimensions,
each with a `required_from` milestone.

A private pack brings its own `registry.yaml`
([ADR 0028](adr/0028-learning-path-of-small-steps.md)). `registry.load` adds its
chapters to the path without a number. The public registry is always checked on
its own as well, and no public chapter may depend on a private one.

`stacklab registry` validates the registry:

- unique ids and a known pack;
- valid milestones;
- no prerequisite cycles;
- no prerequisite planned later than the chapter that needs it;
- known competencies;
- twins for every private chapter.

It then computes each chapter's state per dimension:

| State | Meaning |
| --- | --- |
| `not_available` | the feature arrives in a later milestone |
| `planned` | no chapter folder yet |
| `in_progress` | the folder exists, with no QA result for this dimension |
| `done` / `failed` | a QA result recorded for the current content |
| `stale` | a QA result recorded for older content |

A QA result counts only while its `content_hash` matches the chapter's
current content.

`stacklab qa run <chapter>` (`engine/stacklab/qa/runner.py`) is the first part of
the verification pipeline (M11). It runs the examples and compares their
outputs, and it confirms the claims' evidence (ADR 0006):

- `run`: a passing example, optionally with its output hash;
- `code`: the referenced source still matches its hash;
- `external-data`: the copied file matches its hash;
- `external-doc`: the stored excerpt matches its hash;
- `hand`: who checked and when.

It checks chapter standard 1 and writes `qa/status.json` (one state per
dimension, with the content hash) and `qa/runs.json` (exit code, time and
output hash per example). Reviews, Word output and the practice ladder are
recorded by their own steps.

## Local server and code lab

`stacklab serve` starts the web reader at `http://127.0.0.1:8765/`. The server
(`engine/stacklab/server/`) is FastAPI, bound to the loopback address only.
`app.py` puts it together: `guard.py` decides who may talk to it, `context.py`
holds what the routes share, and `routes/` has one router per topic.

**Guards.** Other web pages must not reach the code runner through the
learner's browser:

- the `Host` header must be the loopback address and port (against DNS
  rebinding);
- every `/api/` call carries a token that the server creates at start and
  writes into the page it serves. A page from another site cannot read it.

**Code lab** (`engine/stacklab/lab/`):

- `sandbox`: one fresh `python -I` process per run, in an empty temporary
  folder, with a minimal environment, a timeout and capped output. This
  isolates runs from each other and from the repository. It is not a
  boundary against hostile code, which would run with the learner's
  permissions.
- `trace`: runs the code once under `sys.settrace` and records every line,
  call, return and exception, with the local variables and the call stack.
  Stepping back replays the recording.
- `checks`: runs the learner's code against a chapter's `checks/<id>.py`.
  Each `check_*` function gives a title and, when it fails, an explanation.
  QA requires that the reference solution passes and every known-wrong
  solution fails at least one check.
- `folder`: checks an exercise done in the learner's own folder, on a copy,
  with a Git configuration of its own ([ADR 0029](adr/0029-work-in-the-learners-own-folder.md)).
- `terminal`: types the commands of a `terminal` block into Windows
  PowerShell and compares the output. Only QA uses it.
- `errors`: Hungarian explanations of common exceptions.

**Visualisations** (`engine/stacklab/viz/`). The generators run on the server
and return data, and the web reader draws it. Figures whose data is complete in
the chapter are computed in the page; their programs are run by the tests
([ADR 0034](adr/0034-a-figure-made-for-its-topic.md)). Each result states whether it
is a real run, recorded data or a simulation.

**Learner data** (`engine/stacklab/storage/`) is a folder per
learner in the user-data folder, outside the repository
([ADR 0016](adr/0016-learner-profiles.md)). Every request names its learner
in the `X-StackLab-Profile` header. The learner's SQLite database holds the event log (answers,
checks, hints, "I don't understand" flags), saved code and reading
positions, written in plain SQL.

**Word export** (`engine/stacklab/export/docx.py`) is built from the same AST
as the web reader. A test checks that every piece of text appears in the
document, in order.

## StackLab as a case study (M14)

See [ADR 0007](adr/0007-tanoda-as-case-study.md).

- **`code-ref` directive.** Ties a passage to a file, commit and symbol, plus
  a content hash. When the code changes, the chapter becomes `stale`.
- **Casebook.** One record per real problem or decision, with the exact
  output, failed attempts, fix commit and regression test. Raw records stay
  in the private zone. Curated records go in `content/packs/T/cases/`.
- **`stacklab lab`.**
  - `lab create <name> [--at <ref>]` makes a local clone under
    `userdata/labs/<name>/repo`. Push is disabled. The clone has its own
    data folder (`userdata/labs/<name>/userdata`), virtual environment and
    port. `lab list`, `lab diff`, `lab reset` and `lab remove` manage it
    (`engine/stacklab/storage/copies.py`).
  - `lab check <task>` runs a task's acceptance tests. It comes with the
    first tasks (bug replays, v0.8).
  - The learning instance runs from a release tag and is not affected.
- **Bug replay.**
  - The copy is set to the parent of a `fix:` commit, so its regression
    test fails.
  - The learner works from the symptom, with hypotheses tracked by the
    troubleshooting engine (M07) and hints drawn from the casebook.
  - The real fix is the reference solution.

## Code runner (planned, v0.3 and v0.5)

Exercises run real CPython in one of two modes. The tracer and the checker
are the same in both.

| | Local mode (default, no Docker) | Container mode (Docker Desktop) |
| --- | --- | --- |
| Process | separate `python -I` subprocess | `docker run --rm` on a local runner image |
| Limits | Windows Job Object (memory, CPU time, kill on close), wall-clock timeout, output and step caps | `--memory`, `--cpus`, `--pids-limit`, timeout |
| Files | temporary work dir; an audit hook blocks writes outside it | read-only root, tmpfs work dir, non-root user |
| Network | audit hook blocks `socket.connect` | `--network none` |
| Protects against | infinite loops, memory blow-ups, accidental file writes, accidental network calls | the same, plus reading host files and deliberate bypasses |
| Does not protect against | deliberate bypass: an audit hook is not a security boundary | kernel-level container escapes |

The UI always shows which mode ran.

## Guards

- **Visibility guard** (`repo_check`). Before every push, it asks the GitHub
  API, with the user's own Git Credential Manager token, for proof that the
  repository is private. The push goes ahead only if all of these hold: HTTP
  200, the expected `full_name` and owner, `private: true`,
  `visibility: "private"`, and the repository id recorded in
  the local, untracked `.stacklab/local/repo.json` (format:
  `.stacklab/repo.example.json`). Any other result blocks the push.
- **Publish guard** (`privacy.scan`).
  - Generic rules: local paths, secrets, e-mail addresses, raw model-call
    records, databases, files outside the
    top-level allow-list.
  - Optional local rules, loaded from the private zone.
  - It runs in four modes: staged changes (pre-commit), the commit message
    (commit-msg), the full history (pre-push) and tracked files.
