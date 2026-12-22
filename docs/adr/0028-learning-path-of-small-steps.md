# ADR 0028: A learning path of smaller steps, with a shorter route

- Status: Accepted
- Date: 2026-12-22
- Changes: [ADR 0012](0012-pedagogy-and-learning-path.md) (stages and milestones), [ADR 0020](0020-growing-programs-for-every-topic.md) (threads)

## Context

The first plan had 103 chapters in 14 stages. Written chapters are about 9000
words, which is a lot for one topic. Practice was thin between them: the first
program with several modules came late, debugging and testing had one chapter
each, and reading other people's code, changing requirements and long-running
operation had none. AI topics came in one block near the end. One public
project depended on a private chapter, so the course was not complete without
the private pack.

## Decision

1. **Start from what the learner can do alone.** Every stage names what the
   learner can plan, build, check and operate at its end (`outcomes`), and the
   chapter that proves it (`project`). The stage closes with that chapter.
2. **Split, do not shorten.** Large chapters become two or three parts with the
   same content (`origin`). Every topic of the first plan stays; a test checks it.
3. **New chapters are mostly practice:** stage projects (K), operations
   practice (L), reading unfamiliar code (R), the MiniAgent (G), developer
   practice (D) and five trials without help (N).
4. **AI from the third stage on.** The first model counts word pairs, because
   dictionaries are enough for that. Later chapters appear as soon as their
   prerequisites allow it.
5. **The public course stands alone.** A private pack brings its own
   `registry.yaml`. Its chapters are inserts: they have a place in the path but
   no number, and each names the public chapters that teach the same knowledge
   (`twins`). A public chapter must not depend on an insert. `registry check`
   validates the course without the private packs too.
6. **One shorter route, computed.** Its five stations list goals; the chapters
   come from the prerequisites. It is the same text in the same order, not a
   second, thinner course. All five trials belong to it, because learning
   without this system is a goal of the course.
7. **Milestones follow the stages.** Stages 2-4 close v0.4, and stage n closes
   v0.n from the fifth on. Chapters outside the shorter route may come later; v1.0 needs all.
   Slides move from v0.4 to v1.0: content comes before features.

## Alternatives

- **A separate short course.** It would need its own upkeep, and the depth
  would be the first thing it loses.
- **A fixed number of chapters.** The number follows from the depth and may
  still change when a chapter turns out to be too large.
- **AI in every chapter.** Before dictionaries and functions it could only be
  decoration.

## Consequences

- 186 public chapters in 19 stages. The first ten keep their numbers.
- References in the written chapters point to the new numbers; their content
  did not change otherwise.
- Kubernetes, Terraform and cloud chapters stay conceptual without a real
  environment, and say so.
- The checker still sees only Python. A chapter that needs a terminal or Git
  needs a way of checking the learner's own folder.
