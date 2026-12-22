# ADR 0012: Pedagogical principles, the learning path and chapter standard 2

- Status: accepted
- Date: 2026-12-22

## Context

After trying the first complete chapter (U1), the owner set out principles
for the whole curriculum:

1. Numbering starts from the foundations and shows the recommended learning
   order, whatever order the chapters are written in.
2. The learner is a complete beginner in Python. No programming knowledge
   is assumed unless an earlier chapter taught it.
3. Each chapter builds on the previous ones. A prerequisite is learned before
   it is used.
4. Every new concept explains why it exists, how it works, what it is for
   and what problem it solves.
5. Examples and exercises are practical: log analysis, server monitoring,
   file processing, automation, API calls, resource monitoring.
6. Simple examples grow into real, usable programs, and programs written in
   one chapter are extended in later ones.
7. New knowledge comes first as explanation and demonstration, then as
   guided practice, then as independent work.
8. The goal is independent problem solving: understanding the thinking
   behind the code, and solving problems not seen before.

Accuracy, reliable sources and examples that were actually run remain
required (ADR 0006).

Measured against these, chapter standard 1 had gaps:

- Chapter ids (P1, U1, …) follow the packs, not the learning order. U1 was
  written first, but it uses functions, collections, files, exceptions, JSON
  and regular expressions, while its registry prerequisites were only P1
  and P2. Its "prerequisites taught in place" recaps covered a lot of this
  in a few paragraphs. That is not enough for a beginner.
- P1 ("values, types, operators") and P2 ("conditions and loops") were too
  big as first steps for someone who has never programmed.
- Nothing checked that a chapter's code uses only what was taught before.
- Concepts, the practice ladder and growing programs were not elements of
  the standard.

## Decision

**The learning path.** The registry gets `stages`: an ordered list of
stages, each an ordered list of chapters. Every chapter appears exactly
once. A chapter's number is its position in the path, and the reader, the
dashboard, the status page and the Word export show that number. The id
stays as a stable key. The validator rejects a prerequisite that comes
later in the path.

**Beginner-sized Python chapters.** The P pack is split into 19 chapters in
learning order: the first program; types, text and input; conditions;
loops; functions; lists and tuples; dictionaries and sets; files; exceptions;
JSON, CSV and configuration; regular expressions; modules and packages;
command-line programs and automation (new); object-oriented programming;
type hints; testing; SQL; HTTP and APIs; asyncio. No topic is removed. The
registry now has 103 chapters. U1 now depends on what it really uses (P10,
P11, F3), so it comes after them in the path, as the case study that closes
the stage on files, errors and data formats.

**The syllabus.** `content/syllabus.yaml` lists the Python constructs each
chapter introduces: syntax (`for`, `fstring`), built-ins (`bi:len`),
methods (`meth:split`) and modules (`mod:json`). `tanoda.core.constructs`
reads every Python block of a chapter with the standard `ast` module. Under
standard 2, a construct the code uses must be introduced by the chapter or
by one of its prerequisites, directly or indirectly. The check is
mechanical. It does not judge how well something is taught, only that it
is taught before it is used. Each construct is introduced once.

**Chapter standard 2.** Standard 1 plus:

- `:::concept covers="…"`: four labelled parts. **Milyen problémát old meg?**
  (why it exists), **Hogyan működik?**, **Mire használjuk?**, and **Mire
  figyelj?** (limits, common errors). Every construct the chapter introduces
  must be covered by a concept. A chapter has at least two.
- `:::worked`: a worked problem that shows the thinking. It has four parts:
  **A feladat** (understanding the problem), **Terv** (the plan in words),
  **Megvalósítás** (the code, step by step) and **Ellenőrzés** (testing and
  what was learned). It comes before the first exercise.
- The practice ladder. Every exercise has `ladder=guided|independent|transfer`.
  A chapter has at least one of each, in that order. A guided exercise
  gives numbered steps or starter code. A transfer exercise is a problem
  the chapter has not shown. The first example comes before the first
  exercise.
- Program threads. The registry's `threads` list programs that grow across
  chapters: `monitor`, a log analyser and resource watcher (P1–P16, then
  capstone X1), and `service`, a monitoring service (P17–P19, X2, X3). A
  chapter in a thread has a `:::project thread=<id>` that builds on the
  previous chapter in the thread. Its folder holds `projects/<id>.py`, the
  program as it stands at the end of the chapter. In the reader, the project
  editor starts from the learner's own program from the previous chapter. If
  the learner did not write one, it starts from the reference version.

QA requires standard 2 for every chapter. Standard 1 still parses, with a
warning, so existing content can be migrated.

## Consequences

- The development order stays free. For example, the U1 content exists
  before P5–P11 are written. The learner still sees chapter numbers in
  learning order, and a chapter opens when it is complete and verified.
- U1 must be revised. It gets recaps for its new prerequisites, concept
  blocks for what it introduces, a worked example and the ladder, and its
  type hints are removed (they are taught in P15).
- The syllabus is a plan. When a chapter is written, its list may be
  refined, but a construct can only move to a chapter where the path and the
  prerequisites still allow it.
- The ladder dimension now applies from v0.3, as the registry planned.
- Writing chapters takes longer. Each one is smaller, and the first stage
  (P1–P4) becomes the first learning release (v0.3).
