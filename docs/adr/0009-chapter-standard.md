# ADR 0009: A verifiable chapter standard

- Status: Accepted
- Date: 2026-12-21

## Context

The first chapter of the first course was written as a Word document. The
owner treats it only as a starting point. The goal is a complete,
self-contained teaching system. Every one of the 78 units must be fully
written. A beginner must be able to learn from it without an AI assistant,
and come away able to design, build, test, operate and extend similar
systems.

The owner listed what each topic needs:

- textbook-level theory from the basics;
- the prerequisites taught;
- terms in Hungarian and English;
- figures and animations;
- graded runnable examples with line-by-line explanations;
- programming and debugging exercises;
- real sysadmin and enterprise examples;
- analysis of the two case-study systems;
- alternatives with trade-offs;
- typical errors and misconceptions;
- self-checks, practice and exam tasks with detailed solutions;
- projects that build on earlier chapters.

The claims must be verifiable from primary sources or reproducible
experiments.

The registry had 12 completion dimensions. Most of the list above was not
yet a requirement that a chapter must meet and that can be checked.

## Decision

1. **Chapter standard 1** ([chapter-standard.md](../authoring/chapter-standard.md))
   defines 18 elements. For each one it fixes how it is written and what the
   validator checks. A chapter declares `standard: 1` in its front matter.
   For chapters that declare it, `tanoda content check` enforces the
   standard.
2. **No length limit.** Size follows what a beginner needs. Completeness is
   checked by the machine. Understandability is checked by review and by
   learner results.
3. **Eleven new registry dimensions.** All are required from v0.2, except
   `projects`, so the first learning release (v0.3) already meets the full
   standard:
   - `prerequisites`
   - `glossary`
   - `figures`
   - `line_explanations`
   - `practice_examples`
   - `case_analysis`
   - `alternatives`
   - `misconceptions`
   - `solutions`
   - `self_study`
   - `projects`

   `projects` is required from v0.10, when the project module (M09) exists.
4. **Offline sources.** `external-doc` evidence stores the exact excerpt and
   its hash, so the material can be checked without a network or an AI.
5. **Exemptions** need a written reason in the front matter. They are
   reported, and judged in the independent review.

## Alternatives considered

- **A style guide without machine checks.** Rejected. Missing elements
  would only be found by reading, and in 78 chapters that will not happen
  reliably.
- **Word or page counts as a quality bar.** Rejected. Length does not show
  whether a beginner understands, and the owner asked for no artificial
  limit in either direction.

## Consequences

- Each chapter is several times larger than the first Word chapter. The
  content work dominates the schedule.
- The v0.3 gate becomes stricter: U1, P1 and P2 must meet the standard.
- Chapter 1 is rewritten against the standard. The Word edition is a source,
  not the result.
