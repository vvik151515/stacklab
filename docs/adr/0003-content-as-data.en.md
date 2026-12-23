# ADR 0003: Content as data, generic engine

[Magyarul](0003-content-as-data.md)

- Status: Accepted
- Date: 2026-12-21

## Context

The framework must support further courses without engine changes. The same
chapter must appear in the web reader, in Word, as PDF and as slides. The
verification pipeline (M11) must be able to inspect claims, code examples and
exercises mechanically.

## Decision

- **Course packs.** A course is a *pack*: `course.yaml`, chapter folders
  (`chapter.md`, exercises, quizzes, `claims.yaml`, data, figures) and a
  glossary.
- **Locations.** Public packs live in `content/packs/<PACK>/<CHAPTER>/`.
  Private packs live outside the repository and are referenced from the local
  config ([ADR 0004](0004-privacy-zones.md)).
- **Directives.** Chapters are Markdown with directives: `:::exercise`,
  `:::prediction`, `:::claim`, `:::viz`, `:::walkthrough`, `:::scenario`, and
  `[[term]]` links. The backend parses them into a JSON AST. The frontend
  renders the AST, never raw HTML, and the exporters consume the same AST.
- **Topic-specific widgets.** These come from a pack's widget declarations
  and the shared widget registry, never from special cases in the engine.
- **Curriculum registry.** `content/registry.yaml` lists every planned chapter
  from day one. Completion is computed from content and QA results
  (`tanoda registry`), never edited by hand.

## Alternatives considered

- **Chapters as React components.** Rejected: they cannot be exported or
  verified mechanically, and content would be coupled to engine code.
- **One big document per course.** Rejected: it gives no per-chapter
  versioning, QA or prerequisites.

## Consequences

- The Markdown directive syntax is a contract. It needs a validator and tests.
- New interactive features need a widget plus a directive. That is a little
  more work than ad-hoc code, but it keeps the engine generic.
