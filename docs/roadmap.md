# Roadmap

Each milestone closes when its gate passes. The gate covers the module's
definition of done and the curriculum gate:

```
stacklab registry gate --milestone vX.Y
```

Content chapters are added continuously, alongside the milestones, and each
goes through the full verification pipeline. Milestones say when a chapter
is written; the learning path in the registry says in which order it is
learned ([ADR 0012](adr/0012-pedagogy-and-learning-path.md)). The StackLab case-study chapters
(pack T) follow their topic chapters
([ADR 0007](adr/0007-tanoda-as-case-study.md)). The casebook is kept from
the start.

| Milestone | Scope | Status |
| --- | --- | --- |
| **v0.1 Foundations** | repository, guards and hooks, local gate, reference CI workflow, curriculum registry, CLI; content format, AST and validator; pack loader; no-stub gate | released (v0.1.0) |
| **v0.2 Vertical slice I** | chapter standard 1; reader basics (M01) with interactive figures; verification core (M11): running examples, evidence checks, QA status; design system and four key screens (M12); Word export; chapter U1 rewritten to the standard and verified; the learning path, the syllabus and chapter standard 2 ([ADR 0012](adr/0012-pedagogy-and-learning-path.md)); review records ([ADR 0013](adr/0013-review-records.md)) | released (v0.2.0) |
| **v0.3 First learning release** | code lab core (M02): editor, local runner, checker, graded hints, step forward and back; assessment core (M09): mastery per objective, theory and practice apart, a per-section summary, pre- and post-tests; the learner's own assessment per section ([ADR 0014](adr/0014-four-kinds-of-verification.md)); the first stage of the learning path, chapters P1–P4 (Python from zero), complete (P1–P4 written and verified); a stable learning channel that updates only from release tags; backup and restore of learner data; `stacklab lab` practice copies | released (v0.3.0) |
| **v0.4 The developer's workplace** | stages 2-4: P5-P7, F1-F3, the first language model (M1), then the developer's workplace: terminal, documentation, Git, own tests, debugging, checking AI-written code, a stage project; reader features built so far: search, notes, focus mode, PDF, offline Python documentation, mistakes, challenges, predictions, rewriting old exercises; all 19 chapters reworked around deciding and planning, with tries between the explanations and figures of their own ([ADR 0031](adr/0031-from-following-to-planning.md)–[0034](adr/0034-a-figure-made-for-its-topic.md)) | released (v0.4.2) |
| v0.5 | stage 5: files, errors, data formats, reading a program, the first trial, MiniAgent 1; built so far: chapters 20 (files), 21 (exceptions), 22 (times and time zones) and 23 (JSON, CSV, settings), files next to the examples and tasks ([ADR 0035](adr/0035-files-next-to-the-program.md)), two working programs compared ([ADR 0037](adr/0037-judging-a-program-that-works.md)), tasks that need earlier knowledge ([ADR 0038](adr/0038-introduced-is-not-learned.md)) | in progress |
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
([ADR 0028](adr/0028-learning-path-of-small-steps.md)). A feature is built when
a chapter needs it: a check for the learner's own folder in v0.4, several
input files in v0.5, checks for services in v0.9, Docker labs in v0.12.

### Teaching: what is planned, and where

Depth and clarity come before the number of chapters and any date
([chapter standard](chapter-standard.md#quality-comes-first)). Each new chapter
is written together with a second look at two to four finished ones, so that
new ways of teaching reach the earlier chapters too.

| What | State | Where it continues |
| --- | --- | --- |
| Earlier knowledge in a new setting ([ADR 0038](adr/0038-introduced-is-not-learned.md)) | chapters 12, 14, 15 and 20-23 | at least two such tasks in every programming chapter from 20 on; the others at their second look; `stacklab content returns` is read before a chapter is planned |
| Judging a program that works ([ADR 0037](adr/0037-judging-a-program-that-works.md)) | chapters 20-23; one question of it in chapter 18 | one comparison in every programming chapter; a list for reviewing one's own program in chapter 29; two designs from chapter 57 on |
| Advice on the learner's own solution | planned for v0.5, after chapter 24 | after the task is solved, and only with constructs already taught. What can be shown from the code or by running it (a value never used, the same block twice, a measured slow step) is stated: what is there and in which line, why it matters, what can be done. What depends on the situation is put as a question. One or two remarks at a time, never a score. A rule that speaks up without reason in more than 2% of the sample solutions is left out |
| From an error message to its cause | chapters 17 and 21 teach the method | v0.5: the lab asks first (which line, what value, is the value right?) and explains the concrete message on request; the help fades with the chapters |
| Trace tables ([ADR 0033](adr/0033-practice-between-hint-and-solution.md)) | 13 | chapters 4, 6, 8 and 9 at their second look; new chapters where a line repeats |
| Named steps in worked examples | started in chapter 22 | the same step has the same name in the code of every worked example |
| Learning something new alone | chapters 13, 14, 22 and 23 | a small task per chapter with a tool known only from its description; trials in chapters 26, 59 and later |
| Seeing the same structure in another story | started in chapter 23 | one question per chapter: which earlier program has the same skeleton? |
| Small design decisions | started in chapter 23: which format, and what it loses | from chapter 24 a decision in three sentences; from chapter 28 a table of what happens when a part fails |
| Requirements with a gap, or that change later | `follows=` tasks; challenges ([ADR 0025](adr/0025-problems-that-do-not-name-their-method.md)) | chapter 29 and every stage project |
| Broken systems to repair | planned | with files and settings in chapter 29, with services from stage 6, a change in a live system in chapter 109, incidents in stage 14 |
| What learners report | in the reader | decides which explanations are rewritten and where the text is too long |

Not part of any milestone; each is the owner's separate decision:

- the pre-publication audit and a license;
- installing Terraform, kind or `gh`;
- Kubernetes in Docker Desktop;
- a history rewrite to remove identifying details from older commits;
- any optional lab that starts a real AI model;
- paid cloud resources.
