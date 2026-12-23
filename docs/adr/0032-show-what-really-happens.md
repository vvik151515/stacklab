# ADR 0032: Show what really happens, plan before the code, and let the topic choose the method

- Status: Accepted
- Date: 2026-12-23

## Context

The owner tried the reworked chapter 3 and named what was still in the way:

- A dense line such as `port = int(port_sz) if port_sz.isdecimal() else -1`
  stayed one step, in the text and in the step view.
- The step view showed the variables **before** the marked line, while it said
  the line had run. A new value seemed to come from the next line.
- Internal ids were on the page, and `k-valaszt-in` told the answer.
- There was no figure to try things on, and nothing to plan with: a task began
  in the editor.
- The standard had rules that fit most topics and were required of all. Rules
  like that produced the sentence fragments of ADR 0030.

## Decision

**The step view shows the calculation that really took place.**

1. The program that runs is the learner's own, with one change: every part of
   an expression is wrapped in a call that hands its value on unchanged. So the
   order of the evaluation and the parts that are left out are the real ones,
   and not a second implementation of Python's rules. The inside of a lambda
   or a comprehension is not split.
2. A view shows the variables **after** the line. A changed value is shown with
   the old one. A line that calls a function of the program has two views: going
   in, and coming back.
3. A condition is **igaz**, **hamis**, or **nem vizsgálta**. The last one has
   its reason: an earlier branch was true, or the block around it was skipped.
   The same goes for the parts of `and`, `or` and `… if … else …`.
4. A test steps through every example of the chapters and compares the output
   and the error with those of a plain run. Watching must not change anything.

**Values can be changed on the spot.** `vary="szazalek:0:100:5"` on an example
gives a slider, `vary="nev:web01|db01"` a list. The program runs at once and
shows which lines ran and why. The written explanation belongs to the original
values, and says so while others are set. QA runs both ends and the middle of
each range, and refuses a value that changes nothing.

**A flowchart comes from the code or from a plan**, never from a drawing that
can go out of date. A plan is indented Hungarian text (`ha …:`, `különben:`,
`minden …:`, `amíg …:`). The same reader reads both, so a plan and its program
can be laid side by side, and the recorded run colours the way taken.

**Planning is a task of its own.** Before exams, projects and tasks of a new
kind the learner

1. says in their own words what is asked;
2. makes up test cases and says what must come out. The sample solution tells
   whether that is right, and the known wrong solutions tell what the case is
   worth. The right output is not told;
3. writes the steps, with the flowchart next to them, and takes them into the
   editor as comments.

"Nem tudom, hogyan kezdjem" gives the same five first moves everywhere. All of
it can be skipped.

**Names instead of ids.** Examples, questions and tasks are numbered in reading
order: "3. kérdés". Text links to them as `[4. példa](example:ex4)` and
`[2. feladat](task:gy-port)`; `content check` verifies the number.

**What the topic decides is advice, not a rule.** Required stays what helps with
every topic: examples that run, claims with sources, measured objectives,
constructs taught before use, something to do after two new concepts, and an
explanation at the first use of everything new. Advice, printed by `content
check` as a warning, is the rest: a table of alternatives, a second solution, a
task to modify, a follow-up task, two choice questions. The parts of a concept
are the problem and how it works, and of the others what the topic needs. This
replaces the full line coverage of ADR 0009 and points 2 and 4–6 of ADR 0031 as
requirements.

## What was not done, and why

- **Not every dense line is unfolded in the text.** The first use of a compact
  form is built up from its longer one. Later the step view does it on demand,
  also for the learner's own code and for the sample solutions.
- **No score for the plan.** Test cases can be judged by running them. The steps
  and the own words are compared by the learner.
- **No flowchart for a straight list of steps.** It would repeat the code in
  boxes. The button appears where a program decides or repeats, up to 45 lines.
- **No drawing of systems by the same tool.** Figures of a system keep their own
  form, chosen by topic.

## Alternatives

- **Evaluating the expressions a second time for the view.** A call with a side
  effect would run twice, and an `input()` would ask twice.
- **Bytecode tracing.** It follows the interpreter exactly, but its steps are
  not the ones a beginner sees in the line.
- **A graphical flowchart editor.** It takes longer to operate than to think,
  and its result cannot be taken into the program.

## Consequences

- The recorded run is longer, so it has its own size limit, and is not cut like
  a program's output (casebook C067).
- An example is written so that a value can be changed where that teaches
  something: near a limit, or where another branch follows.
- Later topics choose their own way of showing things: memory for references, a
  table for a loop, a request and its answer for a service.
