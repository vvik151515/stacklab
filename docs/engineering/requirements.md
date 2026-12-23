# Requirements

Recorded at project start (2026-12-21). Later changes are made through ADRs
and recorded in the changelog.

## Goal

A general-purpose, local learning environment that teaches programming, AI
and platform engineering from the basics. The learner should be able to
understand, design, build, verify, test, operate and extend systems like
the ones in the course, including systems built with AI help. The
competencies are general industry knowledge, not the profile of one job or
employer ([ADR 0010](../adr/0010-general-purpose-and-ai-free.md)).

The engine must be course-agnostic: other languages, university subjects or
company training are new content packs.

## Why

- Chapter 1 of the first course started as a Word document. Review found
  four technical errors in it:
  - a length limit counted characters instead of units;
  - two code paths mixed temperature and seed;
  - a branch described as reachable could never run;
  - an exercise solution did not reproduce the table it referenced.

  Content therefore has to be verified by running it and by checking it
  against sources.
- The step from basics to the first real exercises was too large. Exercises
  therefore come in graded ladders.

## Functional areas

| Module | Scope |
| --- | --- |
| M01 | Content manager and interactive textbook: courses, chapters, prerequisites, glossary (HU/EN), notes, highlights, search, versions, Word/PDF/slides export |
| M02 | Programming foundations and code lab: real Python execution, step forward and back, variable and call-stack views, Hungarian error explanations, auto-checked exercises, graded hints, Parsons problems |
| M03 | Visualizations: execution, memory, HTTP, databases, networking, tokenization, agent decisions |
| M04 | Agent lab: real code excerpts, the full path of one request, decision history, prediction stops, "what if" comparisons |
| M05 | AI lab: sampling, context, KV cache, quantization, hardware, RAG. Measurement and simulation are kept apart. |
| M06 | Operations and platform lab: Linux, networking, Docker, CI/CD, Kubernetes, IaC, cloud, AI gateway, FinOps |
| M07 | Troubleshooting scenarios with hypothesis tracking and graded reasoning |
| M08 | Reviewing AI-generated code |
| M09 | Assessment and progress. "Read", "understood" and "proven" are tracked separately, and so is the level of help used. Theory and practice are assessed separately. Comprehension is measured per section from v0.3 ([ADR 0011](../adr/0011-adaptive-learning.md)). |
| M10 | Professional communication (HU/EN): technical interviews, STAR stories, system design, portfolio export |
| M11 | Content verification and QA |
| M12 | UI and UX |
| M13 | Version control, CI/CD and project documentation |
| M14 | StackLab as a second case study: code references, casebook of real problems and decisions, bug replays, a separate practice copy, feature tasks ([ADR 0007](../adr/0007-tanoda-as-case-study.md)) |
| M15 | Adaptive learning with classical algorithms: prerequisite gaps, recurring errors, alternative explanations, targeted exercises, spaced reviews, a personal learning path and a competency map ([ADR 0011](../adr/0011-adaptive-learning.md)) |

## Constraints

- **Sources.** The case-study project's source code and evaluation data are
  read-only, and its user data is never accessed. No AI model is started.
- **No AI at run time.** StackLab needs no AI model, model download, training,
  external AI service or GPU, and runs offline on an ordinary computer
  ([ADR 0010](../adr/0010-general-purpose-and-ai-free.md)).
- **Anonymity.** No employer, job advertisement, name of the private project or
  other personal circumstance appears in code, documentation, content,
  interfaces, exports or Git history. The professional origin and purpose of
  the project may be told
  ([ADR 0039](../adr/0039-the-projects-own-story-is-public.md)).
- **Measurement data** is used from copies only.
- **Network.** The server binds to `127.0.0.1`. After a one-time install,
  normal learning works offline.
- **Owner's decisions.** Paid services or cloud resources, repository
  visibility and the license are decided separately by the owner.
- **Repository contents.** Only shareable material goes into the repository.
  These stay out of it:
  - personal data, credentials and local configuration;
  - notes, practice history and personal databases;
  - raw model calls;
  - private source code.
- **History.** Git history reflects the real course of the work.
- **Definition of done.** A module is done only when it works end to end, is
  tested, and its verification is documented.
- **Docker.** Docker may be used, but every core learning function also works
  without it.

## Chapter content

Every unit is a fully written, self-contained chapter. The Word edition of
chapter 1 is a starting point, not the result. Each topic has:

- textbook-level theory from the basics;
- the prerequisites, taught where they are needed;
- terms in Hungarian and English, explained in plain language;
- figures and flow charts, with interactive animations where they help;
- graded, runnable code examples, explained line by line;
- programming and debugging exercises to do alone;
- real sysadmin and enterprise examples;
- analysis of the agent project's and StackLab's own solutions;
- alternatives, with their advantages and drawbacks;
- typical errors and misconceptions;
- self-check questions, practice and exam tasks, with detailed solutions;
- projects that build on earlier chapters.

Technical claims are checked against official documentation, standards,
reliable literature or reproducible experiments. Runnable examples are
checked by actually running them.

Length follows what a beginner needs to understand and apply the topic.
There is no page limit in either direction.

The material must be learnable without any AI assistant. At the end, the
learner can design, build, test, operate and extend similar systems.

[Chapter standard 1](../authoring/chapter-standard.md) turns these requirements into
checks ([ADR 0009](../adr/0009-chapter-standard.md)).

## Added during review

- Repository visibility is checked with an authenticated API request. A 404
  is not accepted as proof, and when the result is uncertain, the push is
  refused.
- The development workflow must work without paid GitHub features.
- "Verified" needs at least one AI-independent piece of evidence. Two AI
  answers that agree are not enough.
- A curriculum registry lists every planned chapter from day one. v1.0
  requires the complete curriculum to be finished and verified.
- Learning starts with v0.3, while development continues.
- Milestone gates require only the features that exist by that milestone.
- StackLab teaches itself as a second case study, alongside the agent project.
  The examples are linked from each topic. Real problems, failed attempts
  and fixes become debugging exercises. A separate copy of StackLab is
  available for experiments, and the learning instance keeps working.
- New packs: computing foundations (F), web frontend (W), security and
  reliability (S) and capstone projects (X).
- Interactive figures, animations and simulations wherever they help
  understanding. They are built in, so they work offline.
- Claims are checked again whenever content changes, not only when it is
  first written.
- An offline reference shelf of freely licensed sources, faded worked
  examples, and item analysis of questions
  ([ADR 0011](../adr/0011-adaptive-learning.md)).
