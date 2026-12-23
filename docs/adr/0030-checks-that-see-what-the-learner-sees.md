# ADR 0030: Checks, mastery and explanations that serve the learner

- Status: Accepted
- Date: 2026-12-23

## Context

A second outside review tried v0.4.0 with programs of its own. We ran them on
our code: ten of twenty gave a result other than the right one. Then we looked
for the same kinds of mistakes in all 19 chapters:

- **A right program was refused** because a comment named the expected result.
  Two of 130 program tasks did this, among them the first one a beginner meets.
- **Wrong programs passed.** ADR 0021 changed only comparisons. With other
  mistakes of beginners (an early `round`, `-` for `+`, a missing `strip`, a
  wrong sign) about 240 changes were noticed by no check.
- **Requirements of a task had no wrong sample,** so nobody noticed that the
  check ignored them: units, labels, "every group".
- **Four objectives of a Git chapter were mastered** by a learner who had
  answered questions and written single functions, but never made a commit.
- **Sentences were cut into pieces** ("The other / lines / are unchanged"), and
  every fifth explanation only named its line ("The end."). They were written
  to satisfy the rule that every line has an explanation.

The common cause: each rule checked a form. When the form became the target,
the purpose got lost.

## Decision

1. **More ways to spoil the reference solution.** QA also swaps arithmetic
   operators and `and`/`or`, rounds early, leaves out `not`, `strip`, `lower`
   and `upper`, and turns the sign of printed values. A change that does not
   matter is listed with a reason, or a whole `part` of a program the task does
   not ask for.
2. **Harmless rewrites must pass.** QA adds comments with the expected output,
   changes spacing and quotes, and writes `1_000` for `1000`, in the reference
   and in every `_ok_` sample.
3. **Checks read a report as a person does.** `typed_in`, `numbers`,
   `rounds_to` and `shows` look at the value, its sign, its unit and its label.
   The layout stays free.
4. **A check may say what it saw,** also when it passes. Whether a failed test
   shows the bug or something else cannot always be decided by a program, so
   the learner sees how it failed.
5. **`own_work: true`** marks an objective that promises a way of working. It
   is mastered only with a task that passed in the learner's own folder and was
   not guided. After the solution was opened, the task counts again three days
   later (ADR 0024).
6. **Whole sentences.** An explanation item ends as a sentence and does more
   than name the line. Lines that belong together share one item (`L4-6:`).
   Chapters 1 to 10 keep their words until a learner has tried the first two.
7. **A check of the purpose.** Before a chapter is ready, the author writes a
   wrong sample for every requirement of a task, and reads the chapter with the
   questions in the [chapter standard](../authoring/chapter-standard.md).

## Alternatives

- **Changing constants too** gave 339 more findings, almost all of them
  starting data. The noise would hide the real ones.
- **Accepting only `AssertionError`** as proof that a test fails on the old
  program refuses good tests: the old program may stop with
  `ZeroDivisionError`. Only an import that fails because a name is missing is
  refused.
- **Requiring practice for every objective.** A situation solved at first sight
  is code the learner wrote without help. For most objectives that is enough.
- **A fixed number of examples before each task** would be one more form. The
  rhythm of chapters 3 to 10 is judged with a learner's feedback (ADR 0022).

## Consequences

- QA of all 19 chapters takes about two and a half minutes with four processes.
- Some objectives that showed as mastered open again until the work is done.
  No answer is lost.
- No tool can tell whether an explanation is good. The new rule refuses only
  the emptiest ones; the rest needs a reader.
- 73 of 90 objectives have a single situation. Its data changes, its story does
  not. More stories come when a chapter is reworked.
