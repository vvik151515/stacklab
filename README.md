# Tanoda

[Magyar változat](README.hu.md)

Tanoda is a local learning environment for programming, AI and platform
engineering. Lessons are written as Markdown and YAML content packs and
include runnable exercises. Every technical claim in a lesson is tied to
evidence: an official source, a test run, or a measurement.

Tanoda is a general-purpose learning system that runs offline on an ordinary
computer and needs no AI model. The first course uses a real AI agent project
as its case study. The engine
itself does not depend on the course. A new course is a new content pack.

## Status

Early development. **v0.2.0** (vertical slice I) is released; the first stage of the learning
path (P1–P4) is written and machine-verified, and work continues on the **v0.3** features. See the
[roadmap](docs/roadmap.md) for the milestones.

What works today:

- `tanoda registry`: validates the curriculum registry (103 planned chapters),
  computes per-chapter completion and checks milestone gates.
- `tanoda privacy-scan` and `tanoda repo-check`: the guards that keep private
  material out of the repository and refuse to push unless the GitHub
  repository is verifiably private.
- `tanoda content`: parses chapters into a JSON AST and checks them against
  the [content format](docs/content-format.md), including code references
  that go stale when the referenced code changes.
- `tanoda qa run <chapter>`: runs a chapter's examples in isolation, checks
  their expected output and the evidence for each claim, and records the
  result per completion dimension.
- `tanoda serve`: the local learning app on `127.0.0.1` — a reader with
  editable, runnable examples, step-by-step tracing, interactive figures,
  exercises with automatic checks and explained feedback, a workspace, a
  step player and Word export. It runs offline and needs no AI model.
- `tanoda no-stub`: fails if engine code contains placeholders.
- Git hooks and a local quality gate. GitHub Actions is disabled
  ([ADR 0008](docs/adr/0008-local-gate-only.md)), so every check runs locally.

The first full chapter lives in a private pack; the public packs are written
in later milestones. The generated [curriculum status](docs/curriculum/STATUS.md) shows completion per
chapter.

## Requirements

- Windows 10/11 with PowerShell (Linux and macOS work for the CLI and tests)
- Python 3.12
- [uv](https://docs.astral.sh/uv/)
- Git
- Node.js 24 and npm, to build the web app once (not needed at run time)

## Installation

```powershell
git clone <repository-url> tanoda
cd tanoda
uv sync
scripts\install-hooks.ps1
```

`install-hooks.ps1` sets `core.hooksPath` for this repository only.

Build the web app once (and again after pulling changes to `web/`):

```powershell
npm --prefix web ci
npm --prefix web run build
```

## Usage

Validate the curriculum registry:

```console
> uv run tanoda registry check
registry: OK - 103 chapters in 14 stages, 22 dimensions (feature level v0.2)
```

Check whether a milestone's requirements are met. A gate only requires the
dimensions whose features exist by that milestone:

```console
> uv run tanoda registry gate --milestone v0.3 --limit 3
gate v0.3: FAIL (60 missing)
  - P1/theory: feature not implemented yet (needs v0.2)
  - P1/prerequisites: feature not implemented yet (needs v0.2)
  - P1/glossary: feature not implemented yet (needs v0.2)
  … and 57 more
```

Regenerate the curriculum status page:

```console
> uv run tanoda registry report
registry: wrote docs\curriculum\STATUS.md
```

Scan tracked files, staged changes (`--staged`) or the whole history
(`--history`) for private material:

```console
> uv run tanoda privacy-scan
privacy-scan (tracked files; 14 rules, 5 local): 0 finding(s), 0 suppressed
```

Verify that the GitHub repository is private. The check uses your Git
credentials and pins the repository id:

```console
> uv run tanoda repo-check
repo-check facts: {"http_status": 200, "full_name": "<owner>/<repo>", …, "private": true, "visibility": "private", …}
repo-check: OK - repository verified private
```

Check chapters against the content format, and print the hash that pins a
code reference:

```console
> uv run tanoda content check
content: 0 chapter(s) checked, 0 error(s), 0 warning(s)

> uv run tanoda content ref --path engine/tanoda/registry.py --symbol _find_cycle
path=engine/tanoda/registry.py lines=187-213 sha256=f9715237…
```

Start the learning app and open it in the browser. It listens on
`127.0.0.1` only; every API call carries a token that is new on each start:

```console
> uv run tanoda serve --open
Tanoda: http://127.0.0.1:8765/  (stop with Ctrl+C)
```

`uv run` finds the project only from inside the repository folder; elsewhere it
fails with `error: Failed to spawn: tanoda`. Two launchers work from any folder:
double-click `Tanoda.cmd` in the repository root to start the app, or run
`scripts\tanoda.ps1 <command>` (for example `scripts\tanoda.ps1 serve --open`).

`uv run tanoda status` prints the branch, the last commit, the next planned
step and a curriculum summary.

## Project layout

```
engine/tanoda/      Python package: CLI, registry, guards
content/            curriculum registry, competencies, public content packs
tests/              pytest suite
scripts/            local quality gate, git hooks
docs/               requirements, architecture, roadmap, ADRs
.github/            reference CI workflow (disabled), templates, Dependabot
```

Private content packs and learner data are kept outside the repository and
referenced from a local `config.local.toml`
([ADR 0004](docs/adr/0004-privacy-zones.md)).

## Development

```powershell
scripts\check.ps1
```

This runs ruff, mypy (strict), pytest, the privacy scan, the registry and
content checks, the no-stub gate and the web type check. The pre-push hook runs it before every
push, and it also scans the history and verifies that the repository is
private. See
[docs/development.md](docs/development.md) for the workflow, the commit
conventions and the definition of done.

## Documentation

- [Requirements](docs/requirements.md)
- [Architecture](docs/architecture.md)
- [Content format](docs/content-format.md) and [chapter standard](docs/chapter-standard.md)
- [Design system](docs/design-system.md)
- [Roadmap](docs/roadmap.md)
- [Architecture decision records](docs/adr/)
- [Changelog](CHANGELOG.md)

## How this project is built

The maintainer sets the requirements and the scope, approves the
architecture and every recorded decision, and reviews and tests the results.
Most of the implementation and the first drafts of the content are written
with an AI coding assistant. Tanoda itself never needs an AI model to run
([ADR 0010](docs/adr/0010-general-purpose-and-ai-free.md)).

Because of that, nothing counts as verified just because it looks right or
because the assistant agrees with itself. Content claims need independent
evidence ([ADR 0006](docs/adr/0006-evidence-model.md)), and the code is held
to the same tests and quality gate as any other change. Pull requests written
by hand are labelled `hand-written`.

## License

No license has been chosen yet. All rights reserved.
