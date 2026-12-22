# ADR 0025: Problems that do not name their method

- Status: Accepted
- Date: 2026-12-22

## Context

A right answer can come from understanding or from a remembered pattern. The
goal is that the learner can read an unknown problem, split it, choose the
tools, and build and test the solution. The tasks were counted from that
point of view:

- of the 40 situations of packs P and F, 2 combine objectives of several
  chapters;
- from P5 on all but one give the function's name and parameters, which is
  part of the design;
- a word search finds the name of a tool, such as a list or a function, in 27;
- a situation opens from a known chapter, so the learner can guess what it
  needs before reading it.

Three stage-closing programs (ADR 0018) ask for a design of the learner's
own, but each stands at the end of the chapter it practises.

## Decision

1. **Challenges.** A new kind of task in `<pack>/challenges/`. It combines
   objectives of at least three chapters, starts from an empty editor, and
   tells what is needed, not how. It opens when all its chapters have been
   practised, and the page does not say which chapters those are.
2. **Understanding before code.** The learner first writes at least two
   trials: an input, and the output they expect. The reference solution
   answers only whether the expectation is right. Then they write the steps
   and the tools with a reason. The program does not grade the plan. All of
   this can be skipped.
3. **What the trials are worth.** Each trial also runs on the known wrong
   programs. The learner sees how many it would catch, and after the solution
   which ones got through. This measures testing, a skill of its own.
4. **Help in three steps:** a question, the parts, the tools. Help is
   recorded, so "alone" and "with help" stay apart.
5. **A separate measure.** A challenge does not change the estimates of the
   objectives. When a problem with many parts fails, nothing tells which
   knowledge was missing. The page counts the first meetings: solved alone,
   with help, or solution shown.
6. **The same surface, another problem.** Two challenges get the same library
   log. One needs the set of readers for each book, the other the last reader.
   A test verifies that the solution of one fails on the other. Such pairs
   show best whether the learner reads the problem or recognises the story.
7. **After the solution** the tools of both programs are listed, read with
   `ast`, and the learner writes down how they would recognise such a problem
   next time.

`stacklab situations check` checks the challenges too: the rules above, words
that give the method away, and everything required of a situation.

## Consequences

- Cues disappear step by step: the exercise of a chapter, the situation, the
  challenge. The situations keep their function names, because calling a
  function is how they are checked.
- The word list cannot recognise every giveaway. A reader has to look too.
- No single task proves understanding. The evidence is a new problem, solved
  alone, days after learning, more than once.
- There are six challenges, and a first meeting happens once. The pool has to
  grow with the chapters.
- Still missing: a requirement that changes after the program works, and
  problems whose description is incomplete and needs questions. Both are on
  the roadmap.
