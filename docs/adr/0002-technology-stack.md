# ADR 0002: Technology stack

- Status: Accepted. Not everything planned here came into use: there is no Radix, visx,
  Playwright, hypothesis or py-fsrs, and the TypeScript types are written by hand. What is
  used today is in the [architecture](../engineering/architecture.md); the web tools
  were decided in [ADR 0040](0040-quality-tools-for-the-web-part.md).
- Date: 2026-12-21

## Context

We need a local web application that runs on a Windows workstation without
internet access after installation. Its code should be readable by someone who
is learning programming: the code base is itself course material (M14). It
must run real Python for exercises, and it must export to Word.

## Decision

| Area | Choice |
| --- | --- |
| Backend | Python 3.12, FastAPI, Pydantic v2, Uvicorn. Bound to `127.0.0.1` only. |
| Storage | SQLite (with FTS5 for search), plain SQL with hand-written migrations. No ORM. |
| Content | Extended Markdown (markdown-it-py with directive plugins) + YAML, parsed into a JSON AST. |
| Exports | python-docx for Word. PDF via Word COM locally, LibreOffice if installed later. |
| Frontend | React + TypeScript + Vite, CodeMirror 6, Radix primitives, custom CSS design tokens, visx/d3 for visualizations. |
| Tooling | uv (locked dependencies), ruff, mypy (strict), pytest, hypothesis. Vitest and Playwright on the installed Edge channel. |
| Fonts | Bundled OFL fonts (Inter, Literata, JetBrains Mono) for offline use. |
| Spaced repetition | FSRS (py-fsrs). |

The guards (`tanoda.gh.repo_check`, `tanoda.privacy.scan`) use only the
standard library, so git hooks work without the virtual environment.

## Alternatives considered

- **Django.** It is heavier than needed for a single-user local API, and its
  ORM hides the SQL we want to teach.
- **SQLAlchemy / Alembic.** Same reason: we want visible SQL and visible
  migrations as course material.
- **MDX.** It is JavaScript-only, so the Python Word-export pipeline could not
  share the source.
- **Pyodide** (in-browser Python). The official documentation describes it as
  "a port of CPython to WebAssembly/Emscripten", so it *is* CPython. We still
  rejected it as the primary runner because of the constraints its docs list
  under *WebAssembly constraints* (pyodide.org, checked 2026-12-21):
  - `threading`, `multiprocessing` and `sockets` are included but do not work;
  - network calls go through the browser, with "very little or no control
    over certificates, timeouts, proxies";
  - `ssl` is a stub;
  - modules such as `venv`, `resource` and `fcntl` are removed.

  These are exactly the topics the course teaches: processes, threads,
  sockets, virtual environments, and real local files and logs. A possible
  later use is an optional in-browser quick-run for the simplest exercises.
  That is not planned.
- **Node-based Word export** (the earlier `md2docx` script). Replacing it
  gives one Python pipeline from one source. A parity test against chapter 1
  protects the features it had.

## Consequences

- One language on the backend, one on the frontend. The OpenAPI schema is the
  contract between them, and TypeScript types are generated from it.
- Writing SQL by hand costs more effort, but the learner can read and test it.
