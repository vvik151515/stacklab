# ADR 0031: From following a program to planning one's own

- Status: Accepted
- Date: 2026-12-23

## Context

The first nineteen chapters are correct, and every objective is measured. Read
once more with one question in mind (can a beginner solve a new problem after
this?), they have the same gaps:

- In eight of the first ten chapters nothing has to be tried until the end:
  seven new concepts follow each other in chapter 3.
- Most tasks say which tool to use. Choosing it is the hard part of real work.
- A task is finished when it passes. Nobody meets a requirement that changes,
  or a second solution to weigh against the first.
- 73 of the 90 objectives have a single situation. Once it is solved, a second
  success may only show that the story is remembered.
- Nothing tells whether the knowledge is still there weeks later.

## Decision

Every chapter leads through the same steps: **understand** what a program
does, **change** it, **repair** it, **write** one, **choose** the tool without
being told, and **cope with a change**.

1. **Practice while reading.** At most two concepts in a row without a task
   (it was three). Tries go from predicting to changing to writing.
2. **A task to change a program, `kind=modify`.** The starting program works,
   but the need is different. QA runs it and requires that it ends without an
   error and does not pass yet.
3. **How to recognise it.** Every concept has a fifth part, **Miről ismered
   fel?**: what in the wording of a problem points to this tool, and how it
   differs from the neighbouring one.
4. **Choosing the tool, `:::check kind=choose`.** At least two per chapter
   describe a need without naming the tool. The wrong options are tools that
   would nearly work, and the answer says why they do not.
5. **A requirement that changes, `follows=<id>`.** The task starts from the
   learner's own solution of an earlier one. QA requires that the earlier
   reference no longer passes. A task in the learner's folder (`place=folder`)
   already works this way.
6. **Solutions side by side, `solves=<id> alt="<name>"`.** At least one task
   per chapter shows a second right solution, and its text says when which one
   is better. QA runs both. The learner sees them after solving the task.
7. **Two different stories per objective.** `content check` requires two
   situations for every objective that has any. The second one differs in the
   problem, not only in the numbers.
8. **Four kinds of evidence, shown apart.** *Understanding* (questions,
   predictions, choices), *known task* (it may be remembered), *new situation*
   (recognised and solved alone), *lasting* (a situation solved at least 14
   days after the first success, with another story if there is one). *Lasting*
   does not take part in *mastered*: time has to pass, nothing is wrong.
9. **The next situation comes from another chapter** than the previous one, so
   the last chapter read does not give the method away. A second story of an
   objective solved a few days ago waits until it can show lasting knowledge.
10. **A plan before a new kind of problem.** The three questions of ADR 0018
    also stand before exams and `ladder=transfer` tasks. They can be skipped.

`core/standard.py` lists the chapters that are not reworked yet
(`NOT_REWORKED`). They keep the earlier rules, and the list only shrinks. No
new chapter goes on it.

## What was not done, and why

- **No fixed number of examples or tasks per concept.** A simple idea with
  three tasks is boring and hides the hard one. The rule limits the distance
  between tasks, not their number.
- **Not simply longer text.** The chapters are 5 000–8 000 words already.
  A new explanation replaces a weaker one, or gets its own small section.
- **No verdict "memorised" or "understood".** A program sees only what was
  solved, and when. The panel says which kind of task the knowledge showed
  itself on, and leaves the rest to the learner.
- **No score from the plan or from the chosen solution.** Judging free text
  without a model would be a guess (ADR 0010).

## Alternatives

- **Situations with random stories.** Changing names and numbers is what the
  existing variants do already; it does not change the problem.
- **Lasting knowledge as a condition of "mastered".** Then nobody could finish
  an objective in the first two weeks, and the panel would look like a failure.
- **Asking for the tool before every task.** It would be a ritual after the
  third one. The choice questions and the situations ask it where it matters.

## Consequences

- All nineteen chapters are reworked before the twentieth is written.
- The checks prove that the steps are there. Whether a change is a real change
  and whether two stories really differ is judged by reading.
- The estimates do not start again: the old events stay valid. *Lasting* is
  counted from the situations already solved.
