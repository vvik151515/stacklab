# ADR 0038: Introduced is not learned

Date: 2026-12-23. Status: accepted.

## Context

A chapter can teach a concept well, and the learner can still have lost it three
chapters later. The app asks old questions again (ADR 0019), offers old tasks to
be rewritten (ADR 0026), and has new situations and challenges (ADR 0017, ADR
0025). All of these live outside the chapters. Inside them nobody watched what
comes back. Counting it gave a clear answer: of 173 taught constructs, 33 were
in no later task at all, among them set union and intersection, `glob`,
`encode` and `most_common`.

Recalling something from memory teaches more than reading it again (the testing
effect; Roediger and Karpicke, 2006), and it works best when the learner does not
know in advance which knowledge is needed.

## Decision

- **`recalls="P7.o5"` marks a task that needs earlier knowledge.** The text of
  the task must not name the chapter, and a hint must. The page shows only that
  something earlier is needed. It names the chapter and the objective when the
  task is solved, when the solution was opened, or after three attempts.
- **`stacklab content returns` lists what has not come back.** It reads the sample
  solutions of the finished chapters. It is run before a chapter is planned, and
  what fits the topic is brought back.
- **Chapters that build on chapter 20 get an advice below two such tasks.**
  Earlier chapters get them at their second look.
- **The estimates do not change.** A failed task does not say whether the old or
  the new knowledge was missing, and a solved one may have used another way. The
  measurement stays with items that ask for one thing.

## Alternatives

- **Naming the method in the task.** Then the task practises using the tool, not
  recognising that it is needed.
- **Every construct must return within a number of chapters.** Some are shown once
  because they exist (`bi:oct`), and forcing them into tasks would teach the
  wrong habit.
- **Lowering the estimate of the earlier objective after a failure.** It would
  often blame the wrong chapter.

## Consequences

- The report counts constructs, not ideas. A way of thinking, such as looking for
  the smallest failing input, does not appear in it. The author has to notice
  those.
- The authors of later chapters have to know the earlier ones better.
