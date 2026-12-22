# ADR 0013: Review records kept apart from machine verification

- Status: Accepted; amended by [ADR 0014](0014-four-kinds-of-verification.md) (no `human` kind, the learner's feedback stays in the app)
- Date: 2026-12-22

## Context

`tanoda qa run` proves what a machine can prove: the examples print what the
text says, source excerpts match, every element of the standard is there, and
known-wrong solutions fail. It cannot prove that an explanation is correct and
understandable. ADR 0006 says a second AI does not close that gap.

Until now the registry dimensions `human_review` and `independent_review` had
no way to be recorded, and the U1 review sheet was a hand-written file that
went out of date with the first edit to the chapter.

## Decision

1. **Two kinds of record, two files.**
   - `qa/status.json` is written by `tanoda qa run`, as before.
   - `review.yaml` holds review verdicts. Each entry has a kind (`human` or
     `independent`), a reviewer role, a date, a verdict (`approved` or
     `changes-requested`), an optional scope and notes, and the content hash
     the reviewer saw.
2. **Roles, not names.** The reviewer is `owner`, `learner`, `maintainer`,
   `external-expert` or `peer` (ADR 0010). An AI is never recorded as a
   reviewer.
3. **Bound to the content.** A review applies to the content hash it saw. An
   edit afterwards shows it as `stale` in the registry, as with QA.
   `review.yaml` and `REVIEW.md` are excluded from the content hash, so
   recording a review does not make the chapter stale.
4. **A generated sheet.** `tanoda review sheet` writes `REVIEW.md`:
   - what the machine verified, with each claim and its evidence; offline
     excerpts and web excerpts are told apart, and web excerpts are marked
     for spot checks;
   - what only a person can judge: the concept blocks and figures by name,
     and every statement the chapter marks as *(következtetés)* or
     *(egyszerűsítés)*;
   - the latest human and independent review and their state.

   The generated part sits between two markers. Text outside them (the
   chapter-specific points, a reviewer's notes) is kept.
5. **The gate keeps the sheets current.** `tanoda review sheet --check` fails
   when a sheet no longer matches its chapter or its QA record.

## Consequences

- The registry shows the review state of each chapter from data, not from a
  promise.
- A milestone that requires `human_review` cannot close on machine checks
  alone.
- Every content edit means regenerating the sheet. That is one command, and
  the gate says which one.
