# Tanoda

*[Magyar változat](README.hu.md)*

Tanoda is a local, modular learning framework. It is built as a
professional reference project, which means three things:

- **Evidence-backed content.** Every technical claim carries a verifiable
  source, a run or a measurement. Claims without evidence are labelled and
  are never examinable.
- **Real practice.** Interactive code labs run real Python, with graded
  exercise ladders, step-by-step execution and visualizations.
- **Engineering practice.** Development happens in small commits with tests,
  CI and documented decisions.

The first course teaches programming, AI and platform-engineering
foundations through a real AI agent project. The engine is course-agnostic:
a new course is a new content pack, not an engine change.

> **Status: early development (v0.1 in progress).** Nothing described below
> as "planned" exists yet. The live status is in
> [`docs/dev/STATUS.md`](docs/dev/STATUS.md), and the curriculum status is in
> [`docs/curriculum/STATUS.md`](docs/curriculum/STATUS.md).

## Principles

- **Local first.** The server listens on `127.0.0.1` only. After a one-time
  install, normal learning needs no internet connection.
- **Content is data.** Chapters are extended Markdown + YAML. The same source
  produces the web reader, Word, PDF and slides.
- **Verification is a module, not an afterthought.** Expected outputs, model
  solutions and tests are themselves checked against AI-independent evidence
  ([ADR 0006](docs/adr/0006-evidence-model.md)).
- **Privacy zones.** The repository holds shareable material only. Private
  content packs and learner data live outside it, and automated guards
  enforce this ([ADR 0004](docs/adr/0004-privacy-zones.md)).
- **Honest status.** A module counts as done only when it works end to end,
  is tested, and its verification is documented. UI shells and placeholders
  do not count.

## Documentation

| Topic | Where |
| --- | --- |
| Vision | [docs/vision.md](docs/vision.md) |
| Original concept and full implementation plan (Hungarian) | [docs/concept/](docs/concept/) |
| Architecture decisions | [docs/adr/](docs/adr/) |
| Development workflow, Definition of Done | [docs/dev/WORKFLOW.md](docs/dev/WORKFLOW.md) |
| Current status and next steps | [docs/dev/STATUS.md](docs/dev/STATUS.md) |
| AI-assisted development | [docs/ai-assisted-development.md](docs/ai-assisted-development.md) |
| Changelog | [CHANGELOG.md](CHANGELOG.md) |

## Development quick start (Windows, PowerShell)

Requires Python 3.12, [uv](https://docs.astral.sh/uv/) and Git.

```powershell
uv sync
scripts\install-hooks.ps1
scripts\check.ps1
```

## License

No license has been chosen yet. Until one is added, all rights are reserved.
