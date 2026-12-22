# ADR 0024: Every objective can be reached, and mistakes come back

- Status: Accepted
- Date: 2026-12-22

## Context

ADR 0021 made an unseen situation the condition of mastery. Playing two
made-up learners through every chapter with the real measurement code showed
what that rule had caused, and what had been missing before it:

- **A failure was final.** Only the first variant of a situation counted as
  transfer. A learner who failed the only situations of an objective could
  never master it, however well they learned it later. In the public chapters
  this concerned every objective that had a situation.
- **Five public objectives had no situation** (P1.o1, P3.o1, P7.o1, F1.o5,
  F1.o6). Three of them could not be repaired either: once the solution of
  their exercises was shown, nothing could raise the practice estimate again.
- **Reading a program was measured only by the chapter's own questions.**
- **A mistake left no trace that could be used.** The event log said that a
  check failed, but not what failed. The review asked the question seen
  longest ago, not the one that had been missed.

## Decision

1. **A failed situation can be repaired.** At least three days after its
   solution was last shown, a new variant counts as transfer evidence again.
   Three days is the second wait of the spaced review, so the review leads
   there by itself. Earlier variants stay practice, and a situation is
   repaired once.
2. **Every objective has a situation.** Objectives about explaining and
   weighing up, which no program can judge, are listed with their reason in
   `engine/stacklab/measurable.py`.
3. **`stacklab content check` plays two learners** through each chapter: one
   gets everything right, the other gets everything wrong at first and learns
   it later. Both must be able to master every objective.
4. **Reading tasks** (`KIND = "read"`): the learner writes down what a program
   prints. Only the first answer counts, as with a check question, because the
   real output is shown next. A slip in spaces or letter case may be corrected.
5. **A list of mistakes**, computed from the event log: the wrong answer or
   the failed checks, and whether it has been put right. Reading the
   explanation does not put a mistake right. Solving the task without seeing
   the solution does; after that, a right answer or a solved task on a later
   day. Answers the learner had been sure of come first.
6. **The learner writes the cause down** in a sentence. The review shows it
   again when the same question is answered right.
7. **A missed question comes back first** among the questions of its
   objective.
8. **The reader says what is missing** from each objective, and leads there.

## Alternatives

- **Counting every variant as transfer** would be simpler, but a variant
  solved right after the solution was shown measures memory.
- **More situations for each objective** only moves the problem: the pool is
  finite, and all of them can be failed.
- **Letting the learner mark a mistake as understood** would measure an
  opinion. The list would empty itself without anything having been learned.

## Consequences

- No answer is lost: the estimates and the list are computed from the stored
  events. Failed checks recorded before this version have no description.
- A repaired situation is weaker evidence than an unseen one, because its
  kind is known. The reader offers an unseen one first while there is one.
- An objective with a single check question is reachable, but its reviews
  repeat that question. This holds for six objectives of P1, P2, P4 and P6;
  they get a second question when those chapters are next revised.
