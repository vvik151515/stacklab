# ADR 0036: Reading is not writing

Date: 2026-12-23. Status: accepted.

## Context

An objective often has two halves: "you write the result into a file, and you
tell beforehand what happens to its old content". Since ADR 0024 a situation
may ask only for reading: the learner writes down what a program prints. Its
outcome was stored like that of a written program. With right answers to the
questions and one program read, nine objectives could be shown as mastered
although the learner had written nothing. A second external review found this.

Two rules about time had the same weakness. A success an hour after looking at
a solution confirmed lasting knowledge. A folder made from the solution counted
as own work three days later if its check was run once more.

## Decision

- **An objective says whether it promises writing.** `writes: true` needs a
  program the learner wrote without help: a task that is not guided, or a
  situation that asks for a program. `writes: false` says that reading shows
  all of it. `stacklab content check` asks for one of them wherever a reading
  situation belongs to the objective, unless it has the stricter `own_work`.
- **The page names what is missing,** and the situation offered for such an
  objective asks for a program.
- **After a failure the next success counts three days later** for lasting
  knowledge too, the same wait as for making up for a failure (ADR 0024).
- **The same folder with the same content is the same work.** The event of a
  check keeps a hash of both. The path and the content are not stored.

## Alternatives

- **Practice evidence for every objective.** Some objectives are about reading:
  what a traceback says, which line runs after an exception. A written program
  would not show those better.
- **Taking the verb of the objective.** "You tell", "you write" can be searched
  for, but the sentences are for the learner and change with the text.
- **Not opening the situations after the post-test alone.** The review suggested
  that a chapter should not count as practised without a program. The state only
  opens the situations and the review, and claims no knowledge. Somebody who
  knows a topic already should get to the situations quickly.

## Consequences

- An objective that was mastered through reading alone is open again, and the
  page tells what is needed.
- Two folders that are the same in every byte but have another place count as two
  works. A learner can get around that; the measurement is for the learner, not
  against them.
