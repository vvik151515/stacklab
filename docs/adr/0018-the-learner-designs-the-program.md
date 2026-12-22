# ADR 0018: The learner designs the program

- Status: Accepted
- Date: 2026-12-22

## Context

The program threads (ADR 0012) are where the learner writes something larger
than an exercise. Three things worked against that:

- The project texts named the functions, their parameters and the order of
  the work. The learner typed in a design instead of making one.
- A project had no check, and the reference version was not shown in the
  application. The learner could not tell whether the program was right.
- The editor started from the learner's program only if it came from the
  chapter directly before. After a skipped chapter it offered the reference
  version, and the learner's own program seemed lost.

## Decision

1. **The project text states requirements, not a design.** It says what the
   program must do and which decisions are the learner's. A possible split
   into functions is in the hints and the solution. Some requirements may be
   about structure, when that is the topic of the chapter (P5: the input code
   appears once), but they never name the parts.
2. **Plan first.** The project asks three questions before the editor opens:
   what goes in and comes out, what steps it is split into, and what it is
   tried with. The questions are the same in every chapter, because the habit
   is the goal. The learner can skip the plan. After the program works, a
   fourth question asks what turned out differently. Nobody grades the plan:
   without an AI model (ADR 0010) that could not be done honestly. The hints
   and the solution give the learner something to compare it with.
3. **Checks look at behaviour.** Every thread project has `check=`. The check
   runs the whole program with several inputs and reads its output, so any
   structure and any names pass. QA runs it on the reference program, on
   known wrong ones, and on the previous chapter's program, which must fail.
4. **The learner's own program is the start.** The editor opens with the
   latest version the learner wrote in any earlier chapter of the thread. If
   chapters were skipped, it names them and offers the reference version as
   an alternative.
5. **Every stage closes with an independent program.** Growing one program
   teaches how to extend; it does not teach how to begin. The last thread
   chapter of a stage therefore has a second project without `thread=`: a
   table of inputs and expected outputs, no starting code, no similar example
   in the chapter. It uses the same plan, hints and behaviour checks. The
   first ones are a head count at a door (P4) and an equipment loan register
   (P7).

## Consequences

- A check depends on a few words and formats in the output. The project text
  must state each of them.
- The plan is stored with the learner's code (`plan-<thread>`), so backups,
  moving a profile and starting over cover it.
- The amount of support falls along the path: line-by-line examples, a worked
  example with a plan, a guided and an independent exercise, a transfer
  exercise, new situations (ADR 0017), and the project.
