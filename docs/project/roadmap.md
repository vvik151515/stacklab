# Roadmap

StackLab grows along its learning path: a feature is built when a chapter needs
it. The first four stages are finished, the fifth is in progress. Which chapters
are ready is in the [curriculum status](curriculum-status.md).

## Milestones

A milestone closes when its chapters are complete and verified, and its features
work from end to end (`stacklab registry gate --milestone vX.Y`).

| Milestone | Scope | Status |
| --- | --- | --- |
| **v0.1** Foundations | content format, validator, curriculum registry, guards and the local gate | released |
| **v0.2** One chapter from end to end | the reader, the verification pipeline, chapter standard, Word export | released |
| **v0.3** First learning release | stage 1; editor, runner, step-by-step view, checked exercises, measurement, learner profiles, the stable copy | released |
| **v0.4** The developer's workplace | stages 2–4; search and notes, spaced review, new situations, challenges, work in the learner's own folder, offline Python documentation | released (v0.4.3) |
| **v0.5** | stage 5: files, errors, times, data formats, reading a program, a first small agent. Chapters 20 to 23 are ready | in progress |
| v0.6 | stage 6: Linux, Bash, scheduling, modules, command-line programs, the first weeks of operation | planned |
| v0.7 | stage 7: modular design, classes, types, pytest, Git branches, refactoring, a release | planned |
| v0.8 | stage 8: algorithms, unfamiliar code, bisection, sampling, capstone X1 | planned |
| v0.9 | stage 9: SQL, networks, HTTP, REST | planned |
| v0.10 | stage 10: observability, threats, concurrency, tool calls, a service with a database in operation | planned |
| v0.11 | stage 11: the inside of a language model | planned |
| v0.12 | stage 12: containers, PostgreSQL, CI/CD, capstone X2 | planned |
| v0.13 | stage 13: web and desktop interfaces | planned |
| v0.14 | stage 14: system design, security, incidents, a feature of one's own in StackLab | planned |
| v0.15 | stage 15: search, RAG, agents, evaluation | planned |
| v0.16 | stage 16: large agent systems and unfamiliar large projects, capstone X5 | planned |
| v0.17 | stage 17: Kubernetes, Terraform, cloud, capstone X3 | planned |
| v0.18 | stage 18: operating an AI platform | planned |
| **v1.0** | stage 19, slides; full regression and QA run; **every registered chapter complete and verified in every dimension** | planned |

From v0.5 a milestone needs the chapters of its stage that belong to the
shorter route; the others may follow until v1.0
([ADR 0028](../adr/0028-learning-path-of-small-steps.md)). Checks for services
come in v0.9, Docker labs in v0.12.

## Teaching: what is planned, and where

Depth and clarity come before the number of chapters and any date
([chapter standard](../authoring/chapter-standard.md#quality-comes-first)). Chapters 1 to
23 have been gone through again before chapter 24 is started. From then on, each
new chapter is written together with a second look at two to four finished ones,
so that new ways of teaching reach the earlier chapters too.

| What | State | Where it continues |
| --- | --- | --- |
| Earlier knowledge in a new setting ([ADR 0038](../adr/0038-introduced-is-not-learned.md)) | chapters 2-23 | at least two such tasks in every programming chapter from 20 on; `stacklab content returns` is read before a chapter is planned |
| Judging a program that works ([ADR 0037](../adr/0037-judging-a-program-that-works.md)) | chapters 20-23; one question of it in chapter 18 | one comparison in every programming chapter; a list for reviewing one's own program in chapter 29; two designs from chapter 57 on |
| Advice on the learner's own solution | planned for v0.5, after chapter 24 | after the task is solved, and only with constructs already taught. What can be shown from the code or by running it (a value never used, the same block twice, a measured slow step) is stated: what is there and in which line, why it matters, what can be done. What depends on the situation is put as a question. One or two remarks at a time, never a score. A rule that speaks up without reason in more than 2% of the sample solutions is left out |
| From an error message to its cause | chapters 17 and 21 teach the method; chapters 1-23 ask before they explain; the lab explains the concrete message, on request | the help fades with the chapters |
| Trace tables ([ADR 0033](../adr/0033-practice-between-hint-and-solution.md)) | 24 in 15 chapters | new chapters where a line repeats |
| Named steps in worked examples | started in chapter 22 | the same step has the same name in the code of every worked example |
| Learning something new alone | chapters 13, 14, 22 and 23 | a small task per chapter with a tool known only from its description; trials in chapters 26, 59 and later |
| Seeing the same structure in another story | started in chapter 23 | one question per chapter: which earlier program has the same skeleton? |
| Small design decisions | started in chapter 23: which format, and what it loses | from chapter 24 a decision in three sentences; from chapter 28 a table of what happens when a part fails |
| Requirements with a gap, or that change later | `follows=` tasks; challenges ([ADR 0025](../adr/0025-problems-that-do-not-name-their-method.md)) | chapter 29 and every stage project |
| Broken systems to repair | planned | with files and settings in chapter 29, with services from stage 6, a change in a live system in chapter 109, incidents in stage 14 |
| What learners report | in the reader | decides which explanations are rewritten and where the text is too long |

## Decided separately

These belong to no milestone, and none of them is started without a decision of
its own:

- the licence;
- anything that costs money, such as cloud resources;
- an optional lab that starts a real AI model;
- Kubernetes, Terraform and similar tools on the development machine.
