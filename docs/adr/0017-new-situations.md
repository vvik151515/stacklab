# ADR 0017: Measuring knowledge in new situations

- Status: Accepted
- Date: 2026-12-22

## Context

Until now, everything that measures the learner is part of a chapter. The
questions, the exercises and their context stand next to the explanation, so
a right answer can come from recognising the page. The goal is that the
learner can use the knowledge on a practical problem they have not seen.
The program runs without an AI model (ADR 0010), so it cannot invent tasks.

## Decision

1. **Situations are written tasks with drawn data.** A situation is one file
   in `<pack>/situations/`: a task text, a reference solution, typical
   mistakes, and two functions that draw the variable values and the test
   cases from a seed. The format is in
   [content-format.md](../authoring/content-format.md). This is template-based item
   generation, a known method in test theory.
2. **They stand outside the chapters.** The reader neither shows nor links
   them. They use another context than the chapter's exercises, and may
   combine objectives of several chapters. They open once the learner has
   solved an exercise of the chapter.
3. **The program is judged by what it does.** It runs on at least four
   inputs, of which the task shows one. Its output is compared with that of
   the reference solution, line by line; prompts of `input()` do not count.
4. **Known mistakes give the diagnosis.** If the output equals that of a
   known mistake in every case, the learner is told what that mistake is.
   Otherwise they see the first failing case.
5. **A third estimate, "new situation".** Theory and practice stay as they
   are (ADR 0011). Only the first variant of a situation counts as new. A
   later variant has other data but a known problem, so it is evidence for
   practice. The outcome counts like that of an exercise: right if the program
   passed before the solution was shown.
6. **Choice:** an unseen situation from the earliest practised chapter, then
   the one with the least certain objectives. When all have been seen, the
   one seen longest ago returns with new data.
7. **Next steps with reasons** (`engine/stacklab/advice.py`). The dashboard
   lists what is worth doing now: an unfinished situation, a weak objective
   (first the one the next chapter builds on), an unseen situation, the
   chapter to read. The rules are fixed, and each step says why it is there.

`stacklab situations check` is part of the gate. For several variants of
each situation it verifies that the solution runs and uses only what has been
taught, that every known mistake is caught, that the objectives exist and
belong to the chapter or its prerequisites, and that the seeds give different
tasks.

## Consequences

- Each chapter with programming exercises needs at least three situations.
- The pool is finite. The program says so when every situation has been seen,
  and does not present a variant as new.
- Whether a situation is really different from the chapter's exercises is an
  editorial decision; no check can prove it.
- An outcome on one task is weak evidence. The estimate moves with each
  situation, and later chapters use earlier objectives again.
