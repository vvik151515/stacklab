# ADR 0021: Checks and measurement that can be trusted

[Magyarul](0021-checks-and-measurement-that-can-be-trusted.md)

- Status: Accepted
- Date: 2026-12-22

## Context

A review of chapters P1–P7 found mistakes that every existing check had let
through. Reproducing them showed that they were not single slips but classes
of mistakes:

- **Checks that were too loose.** With every comparison of the reference
  solutions changed (`>=` to `>`), 31 of 69 changes were noticed by no check.
  A learner with a mistake at the limit saw "every check passed".
- **Checks that were too strict.** Some replaced the text `200000` in the
  learner's program, so a right program with `200_000` was called wrong.
- **Exams without a check.** The hardest task of each chapter could only be
  compared with the solution by eye.
- **Questions that gave themselves away.** In 76 of 100 questions the second
  answer was the right one. Only the spaced review changed the order.
- **An estimate that rose from memory.** The post-test repeats questions
  whose explanation the learner has just read, and it counted as knowledge.

## Decision

1. **Changed comparisons.** `stacklab qa run` changes every `<`, `<=`, `>`
   and `>=` of a reference solution, one at a time, and requires that a check
   fails. A change that does not matter is listed in `checks/mutants.yaml`
   with the reason. An entry that is no longer needed is an error too.
2. **Right programs written another way.** `checks/<check>_ok_*.py` must
   pass. A check changes the starting data with `run_with`, which replaces
   the whole right side of the assignment, never the text of the program.
3. **Every exam has a check**, except those answered in words
   (`kind=design` or `kind=analysis`).
4. **Answers are shuffled** everywhere: while reading, in the tests and in
   the reviews. The recorded index is the original one, so earlier answers
   keep their meaning.
5. **The post-test only shows progress.** It is compared with the pre-test
   and no longer enters the estimates.
6. **An unseen situation decides.** An objective that has situations
   (ADR 0017) counts as mastered only when at least one was solved at first
   sight. Until then the reader says that this is what is missing.
7. **`isdecimal`, not `isdigit`.** `"²".isdigit()` is true and `int("²")`
   fails. The syllabus teaches only `isdecimal`, so the construct check
   refuses the other one in later chapters.

The rules are part of the [chapter standard](../authoring/chapter-standard.md) and of
the QA run, so they hold for every later chapter.

## Alternatives

- **A mutation testing tool** (mutmut, cosmic-ray) changes much more than
  comparisons. It would need the checks as a pytest suite, and it lists many
  changes that do not matter. Limits are what the chapters teach first and
  what the review found, so only comparisons are changed for now.
- **Rewriting the answers in a balanced order** would fix the present
  questions, but not the next ones.
- **A second set of questions for the post-test** would measure more, but it
  needs twice as many questions of equal difficulty. The situations already
  measure use in a new context.

## Consequences

- QA of a chapter takes a few seconds longer.
- Estimates drop where they came from a post-test. No answer is lost: the
  estimates are computed from the stored events.
- The checks still cannot prove that a text is right. A wrong sentence, such
  as "multiply" for "divide", needs a reader (ADR 0014).
