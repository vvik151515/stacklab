# ADR 0037: Judging a program that works

Date: 2026-12-23. Status: accepted.

## Context

Until chapter 19 a program has one question to answer: is its result right? The
learner has seen second solutions and tables of trade-offs, but nobody asked
them to judge a program that already works. That is a skill of its own. Students
who write correct programs often leave them hard to change, and do not see it
(Keuning, Heeren and Jeuring). Comparing two solutions teaches more when both
are visible at the same time than when they come one after the other
(Rittle-Johnson and Star; the finding was repeated in a programming course).

A second problem showed at the same time. Chapters 20 and 21 taught nine
concepts in about as many words as chapter 7 uses for five. Each element of the
standard was present, so no check noticed that the explanations had become
thinner.

## Decision

- **`:::compare` shows two working examples side by side.** The learner judges
  them from five viewpoints: readable, maintainable, extensible, efficient,
  reliable. Only then do the author's verdict and reason appear. The validator
  requires that both programs work and print the same.
- **Nothing is scored or stored.** Which program is better depends on what will
  change, so the reason matters and not the letter. What can be checked is asked
  in tasks: how many lines a change takes, which input goes wrong silently.
- **Chapter 20 teaches the five questions.** Later chapters that contain at
  least five written programs get an advice if they have no comparison.
- **Quality comes first** is written into the chapter standard: depth does not
  shrink as the course goes on, and a new chapter is compared with the best
  earlier ones by reading, not by a word count.

## Alternatives

- **An automatic score for the learner's code.** Style checkers find long
  functions and repeated lines, but they cannot tell whether a repetition
  matters here. For a beginner, wrong or untimely remarks do more harm than
  missing ones. Feedback on the learner's own solution is planned for later:
  only after the task is solved, only with constructs already taught, only for
  patterns that can be recognised with near certainty, and put as a question.
- **Viewpoints from chapter 1.** Somebody who has just written their first loop
  has nothing to weigh yet. Chapters 1 to 19 compare from one viewpoint where
  the topic offers it.
- **A minimum number of words per concept.** It would be met by adding words.

## Consequences

- A comparison needs two complete examples with the same output, which takes
  space. It belongs where the choice really matters.
- The author's verdict is an opinion with reasons. A learner may disagree, and
  the element says so by never marking an answer as wrong.
