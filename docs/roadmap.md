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
| v0.4 | stages 2-4: P5-P7, F1-F3, the first language model (M1), then the developer's workplace: terminal, documentation, Git, own tests, debugging, checking AI-written code, a stage project; reader features built so far: search, notes, focus mode, PDF, offline Python documentation, mistakes, challenges, predictions, rewriting old exercises | in progress: P5-P7, F1-F3, M1, D1, F7, I5a, O7a, D2, E1a, E2a, K4 and the reader features done; short tries in P1 and P2 ([ADR 0022](adr/0022-short-tries-between-explanations.md)) are being tried by a learner |
| v0.5 | stage 5: files, errors, data formats, reading a program, the first trial, MiniAgent 1 | planned |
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

Teaching changes that follow the review of P1–P7, in this order:

1. **The learner's trial of P1 and P2** decides how P3–P7 and F1–F3 get their
   short tries, and where the text is too long.
2. **Tests written by the learner.** Simple `assert` lines from P5 on: first
   for a function that works, then to find the mistake in one that does not.
3. **The learner's own tools.** After P7 an editor, a terminal and a folder of
   one's own instead of the reader's editor; Git comes right after that.
4. **More challenges** ([ADR 0025](adr/0025-problems-that-do-not-name-their-method.md)):
   new ones with every stage, a requirement that changes after the program
   works, and descriptions with a gap the learner has to notice.
5. **Working on existing systems.** Reading unfamiliar code, comparing two designs, and a checklist for reviewing
   one's own program, in the stage-closing programs.

Not part of any milestone; each is the owner's separate decision:

- the pre-publication audit and a license;
- installing Terraform, kind or `gh`;
- Kubernetes in Docker Desktop;
- a history rewrite to remove identifying details from older commits;
- any optional lab that starts a real AI model;
- paid cloud resources.
