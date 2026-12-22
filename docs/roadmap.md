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
| v0.4 | M01 and M12 complete: notes, search, changelog, PDF, slides, content map, focus mode, accessibility; offline reference shelf; chapters P5–P10; foundations F1–F3, F7 | in progress: P5–P7, F1–F3, search, notes, focus mode, PDF, the offline Python documentation ([ADR 0027](adr/0027-offline-documentation.md)), the list of mistakes, the first six challenges, predictions on every example and rewriting old exercises ([ADR 0026](adr/0026-think-before-running-and-write-it-again.md)) done; short tries in P1 and P2 ([ADR 0022](adr/0022-short-tries-between-explanations.md)) are being tried by a learner |
| v0.5 | M02 and M03 complete: container runner, all exercise types, visualizations; M15 learning path (spaced reviews are already built, ADR 0019), faded worked examples and item analysis; chapters P11–P14, O1, U1 (written in v0.2, revised to standard 2), F6 | planned |
| v0.6 | M04 agent lab and the public MiniAgent; F4, F5 | planned |
| v0.7 | M05 AI lab with recorded data and simulations; chapters A1–A6 (after F4, F5 in v0.6) | planned |
| v0.8 | M07 troubleshooting scenarios, M08 code review; chapters P15–P18, O2, O3, U2, U3; web frontend W1–W4; capstone X1 | planned |
| v0.9 | M06 operations lab: Docker labs, observability stack, AI gateway; security and reliability S1–S5; capstone X2 | planned |
| v0.10 | M09 and M10 complete: placement test, projects, professional communication, portfolio export; M15 competency map | planned |
| v0.11 | M14 complete (feature tasks, bug-replay catalogue); M15 complete; capstones X3, X4 | planned |
| **v1.0** | capstone X5; full regression and QA run; **every registered chapter complete and verified in every dimension** | planned |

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
