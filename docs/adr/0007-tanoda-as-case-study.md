# ADR 0007: Tanoda as a second case study

- Status: Accepted
- Date: 2026-12-21

## Context

The first course uses an AI agent project as its case study: real code, real
measurements, real decisions. Tanoda is itself a real system. It covers most
of what the course teaches: a Python backend, an HTTP API, SQLite, a web
frontend, Git and pull requests, tests, CI, containers, dependency and
security guards, cost limits. It is also built with an AI coding assistant.

The original plan had module M14 and chapters T1–T10. That plan had three
gaps:

- **Timing.** The chapters were scheduled for v0.11, long after the topic
  chapters they illustrate.
- **History.** The chapters covered only the finished code. Problems, failed
  attempts and decisions were not collected, and they are hard to
  reconstruct later.
- **Exercises.** Extension tasks were GitHub issues. That needs a network
  connection and GitHub, and gives no safe place to experiment.

## Decision

1. **One module, content spread across the curriculum.** M14 provides the
   case-study mechanisms. Content is in two places:
   - a Tanoda example section in each topic chapter where Tanoda has
     something real to show (for example P13 SQL, O7 Git, E2 reviewing AI
     code);
   - deep-dive chapters in pack T.

   Each chapter lists its examples in the registry field `cases`. A T
   chapter targets the milestone by which both its topic chapter and the
   Tanoda feature it describes exist.
2. **Casebook from day one.** Every real problem, failed attempt, fix and
   significant decision gets a record:
   - the symptom and the exact output;
   - hypotheses, what did not work, the root cause;
   - the fix (commit or PR) and its regression test;
   - who or what caught it;
   - related topics and competencies.

   Raw records live in the private zone, because they are quick to write and
   may contain local details. Curated records are published in pack T after
   the usual QA.
3. **Regression tests for fixes.** A `fix:` commit includes a test that fails
   on the parent commit. This keeps every bug replayable.
4. **Code references.** The content format has a `code-ref` directive with
   these fields:
   - path;
   - commit;
   - symbol or line range;
   - content hash.

   A chapter whose referenced code changes becomes `stale`, like a chapter
   whose own content changed.
5. **A separate practice copy.** `tanoda lab create <name> [--at <ref>]`
   makes a local clone under the learner-data folder. The clone has its own
   virtual environment, data folder and port, and push is disabled.
   - Exercises run inside the clone:
     - bug replays at the commit before a fix;
     - new features with acceptance tests prepared in advance;
     - review of real AI-written diffs.
   - The learning instance runs from a release tag on the stable channel, so
     it is never affected.
   - A clone is used instead of a worktree, because a worktree shares refs
     with the original repository.

## Alternatives considered

- **A separate module at the end (the original M14).** Rejected. The
  examples would come after the topics, and the history would be lost.
- **Only inline examples, no T chapters.** Rejected. Topics such as how the
  frontend and backend fit together, or the code runner's isolation, need a
  chapter of their own.
- **A git worktree as the practice copy.** Rejected. It shares refs and
  hooks with the original repository.

## Consequences

- The curriculum grows from 73 to 78 units: T11–T15, and a new
  `app-security` competency.
- Development produces course material as a side effect, so incidents must
  be recorded when they happen.
- Code changes can make T chapters stale. The QA pipeline reports this.
- The M04 views (architecture map, request path, decision timeline) are
  built for any case-study system. Both the agent project and Tanoda use
  them.
