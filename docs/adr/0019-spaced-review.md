# ADR 0019: Spaced review of learned objectives

- Status: Accepted
- Date: 2026-12-22

## Context

ADR 0011 planned reviews with a Leitner-box or SM-2 schedule. Chapters build
on each other, so what was learned in chapter 2 must still be there in
chapter 12. Practice spread over time is remembered longer than the same
practice in one sitting (Cepeda et al., 2006, *Psychological Bulletin*
132(3)).

## Decision

1. **Leitner boxes, not SM-2.** SM-2 needs a self-rated ease from 0 to 5 and
   keeps a factor per card. Boxes have one rule the learner can check: right
   answer, longer wait; wrong answer, back to the first box. The waits are 1,
   3, 7, 16, 35 and 90 days. They are a starting point, not a measured
   optimum.
2. **The unit is the objective, not the question.** An objective has a box
   for theory and one for practice. For theory, the question not seen for the
   longest time is asked, with its options in a new order. For practice, the
   learner gets a situation (ADR 0017) that belongs to the objective: one not
   met yet, or a known one with new data. Remembering the position of the
   right answer therefore does not help.
3. **Only spaced success counts.** A right answer before the due day changes
   nothing. A right answer marked as a guess repeats the same wait. A wrong
   answer counts at any time.
4. **The schedule is computed from the event log.** Nothing new is stored but
   the answers (`review` events), so backups, profiles and resets need no
   change, and a corrected rule applies to old answers as well.
5. **A sitting is limited:** eight questions and one programming task.
   Chapters alternate. After a full sitting the dashboard stops recommending
   it for the day; the rest stays due.
6. **Only practised chapters take part,** as with the situations.
7. **Review answers are evidence** for the mastery estimate, once a day per
   question. Days have passed since the learner last saw the solution, which
   is what the "first answer only" rule of ADR 0011 protects.

## Consequences

- Every objective with a question or a situation takes part without extra
  authoring. A second question per objective makes its review stronger.
- After a break, much is due at once. The lowest boxes come first and the
  limit keeps the sitting short.
- Measuring reads the text of every chapter. It is parsed once and again only
  when the file changes.
