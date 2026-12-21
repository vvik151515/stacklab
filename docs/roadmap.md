# Roadmap

Each milestone closes when its gate passes. The gate covers the module's
definition of done and the curriculum gate:

```
tanoda registry gate --milestone vX.Y
```

Content chapters are added continuously, alongside the milestones, and each
goes through the full verification pipeline. The Tanoda case-study chapters
(pack T) follow their topic chapters
([ADR 0007](adr/0007-tanoda-as-case-study.md)). The casebook is kept from
the start.

| Milestone | Scope | Status |
| --- | --- | --- |
| **v0.1 Foundations** | repository, guards and hooks, local gate, reference CI workflow, curriculum registry, CLI; content format, AST and validator; pack loader; no-stub gate | complete on branch; tagged after merge |
| **v0.2 Vertical slice I** | reader basics (M01), verification core (M11), design system and four key screens (M12), Word export; chapter U1 migrated and verified | planned |
| **v0.3 First learning release** | code lab core (M02): editor, local runner, checker, graded hints, step forward and back; assessment core (M09); chapters U1, P1, P2 complete; a stable learning channel that updates only from release tags; backup and restore of learner data; `tanoda lab` practice copies | planned |
| v0.4 | M01 and M12 complete: notes, search, changelog, PDF, slides, content map, focus mode, accessibility | planned |
| v0.5 | M02 and M03 complete: container runner, all exercise types, visualizations | planned |
| v0.6 | M04 agent lab and the public MiniAgent; chapters U2, U3 | planned |
| v0.7 | M05 AI lab; chapters A1–A6 | planned |
| v0.8 | M07 troubleshooting scenarios, M08 code review | planned |
| v0.9 | M06 operations lab: Docker labs, observability stack, AI gateway | planned |
| v0.10 | M09 and M10 complete: placement test, projects, interview module, portfolio export | planned |
| v0.11 | M14 complete (feature tasks, bug-replay catalogue), M15 tutor interface | planned |
| **v1.0** | full regression and QA run; **every registered chapter complete and verified in every dimension** | planned |

Not part of any milestone; each is the owner's separate decision:

- the pre-publication audit and a license;
- installing Terraform, kind or `gh`;
- Kubernetes in Docker Desktop;
- activating the AI tutor;
- paid cloud resources.
