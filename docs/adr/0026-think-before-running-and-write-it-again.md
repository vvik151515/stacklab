# ADR 0026: Predict before running, write it again after a week

- Status: Accepted
- Date: 2026-12-22

## Context

Two gaps in how the material is used, not in what it says:

- A public chapter has 11 to 17 runnable examples, but at most two asked for
  a prediction. An example that is only run confirms nothing: the output looks
  right to anyone who sees it.
- A solved exercise never came back. The spaced review asks questions and
  gives new situations, so nothing showed whether the learner could still
  write a program they once wrote.

## Decision

1. **Every runnable example can be predicted first.** The button is optional
   and stands next to "Futtatás". The page then names the first line that
   differs and offers the step-by-step view. A difference in spaces only is
   named as such. An example that shows an error asks for the name of the error.
2. **An edited example can be predicted too.** Changing one line and saying
   what happens tests the understanding of that line.
3. **While predicting, the line-by-line explanation is hidden**, because it
   often tells the output.
4. **A solved exercise comes back after 7 days, a rewritten one after 30.**
   At most one a day, the one waiting longest first. A task to write a program
   starts from an empty editor, and the starter code can be asked for; a task
   to repair one starts from the faulty program. Hints and the old solution
   are not shown. Short tries and the growing programs are left out: the
   first are too small, the second change in every chapter anyway.
5. **The old solution stays.** The new one is saved under its own name. After
   it passes, both are shown side by side with one question: what would you do
   differently today? The answer goes to the notes.
6. **Neither is evidence.** The explanation is next to the example, and the
   exercise is a known task. Both would raise the estimates without showing
   that the knowledge works in a new situation (ADR 0021).

## Consequences

- The measured predictions remain the ones written into the chapters.
- The spaces and empty lines at the end of an output do not count in the
  comparison, because the learner cannot see them.
- How well predictions work, and whether 7 and 30 days are right, will show
  from use; both numbers are in `recall.py`.
