# AI-assisted development

This project is developed with an AI coding assistant (Claude). This document
describes that collaboration openly. It records who decides what, how
AI-written code and content are checked, and what went wrong.

## Roles

| | Learner (project owner) | AI assistant |
| --- | --- | --- |
| Requirements and priorities | defines, approves | proposes, questions |
| Architecture and plan | reviews, corrects, approves | drafts, justifies alternatives |
| Code, tests, docs | reviews; optional own contributions (marked `Learner-Authored`) | writes |
| Verification | final human review of flagged points; manual checks (`hand` evidence) | runs code, cites sources, independent sub-reviews |
| Separate decisions (visibility, license, paid services, installs) | decides | asks, never assumes |

## How AI output is checked

- Tests and the local gate run on every push, and CI runs on every PR.
- Content claims follow the evidence model
  ([ADR 0006](adr/0006-evidence-model.md)). AI agreement alone never makes a
  claim "verified".
- Reviews run in a separate context from the authoring, and their findings
  are recorded in the PR.

## Log of notable corrections

| Date | What | Found by | Outcome |
| --- | --- | --- | --- |
| 2026-12-21 | Chapter 1, edition 1. Four technical errors: the length limit counted characters instead of units; temperature and seed code paths mixed; an unreachable branch presented as reachable; an exercise solution that did not reproduce its reference table. | learner review | Fixed in edition 2 and noted there. This led to the evidence model (ADR 0006) and the practice ladders. |
| 2026-12-21 | Plan said an unauthenticated 404 proves a private repository. | learner review | Replaced by an authenticated check with identity pinning (`tanoda.gh.repo_check`). |
| 2026-12-21 | Plan described Pyodide as "not real CPython". | learner review | Corrected in ADR 0002: it is a CPython port, rejected for its documented constraints. |
| 2026-12-21 | The first registry draft had five chapters that depended on chapters planned for later milestones. | the registry validator | Prerequisites were moved to earlier milestones. |
