# ADR 0011: Comprehension measurement and adaptive learning with classical algorithms

[Magyarul](0011-adaptive-learning.md)

- Status: accepted
- Date: 2026-12-21

## Context

The owner wants Tanoda to measure how well each part of a chapter is
understood, from v0.3. The measurements should also drive a personalised
learning system:

- spotting missing prerequisites and recurring errors;
- offering alternative explanations and targeted exercises;
- scheduling reviews and knowledge checks;
- building a personal learning path;
- showing a visual competency map;
- assessing theory and practice separately.

ADR 0010 rules out AI at run time, so this must use conventional,
explainable algorithms.

## Decision

**What is recorded.** Data stays local, in the learner database, outside
the repository. Tanoda records events per content element. Every objective,
section, example, exercise, check and misconception already has an id under
chapter standard 1. The events are:

- answers, with time taken and the hint level used;
- "I don't understand" flags per section;
- pre-tests and post-tests per chapter;
- code-lab results, with the failing test or error class.

**Model of the learner.** Every rule is transparent and has tests.

- **Mastery per objective**, with Bayesian Knowledge Tracing. Theory items
  (checks, predictions) and practice items (programming and debugging
  exercises) are estimated separately.
- **Prerequisite gaps.** Low mastery is propagated back along the
  registry's prerequisite graph. Tanoda then suggests the prerequisite's
  recap or chapter.
- **Recurring errors.** Wrong answers and failing tests are mapped to
  misconception ids, and repeats are counted. A repeated misconception opens
  its alternative explanation and its targeted exercise.
- **Reviews.** A Leitner-box or SM-2 schedule decides review times, per
  objective.
- **Learning path.** The next item comes from a topological order of the
  registry, filtered by mastery, prerequisite gaps and due reviews.
- **Competency map.** Mastery is aggregated per competency and shown as a
  graph of the registry, with theory and practice side by side.

**Content side.** Chapter standard 1 already provides objectives, checks,
exercises and misconceptions with ids. The following are added in later
versions of the standard:

- links from answer options and test failures to misconception ids;
- an alternative explanation for each misconception;
- pre-test and post-test items per chapter.

**Teaching methods added with this decision:**

- **Offline reference shelf.** Local copies of freely licensed official
  documentation and standards (for example the Python documentation and
  RFCs), with their licence and version recorded. Claim excerpts link to
  the shelf, so sources can be read without a network connection.
- **Faded worked examples.** A worked example is shown in full first. In
  later variants its steps are removed one at a time, until the learner
  solves the task alone. Fading follows the learner's mastery.
- **Item analysis.** Classical test statistics per question, computed from
  local answers: difficulty (share of correct answers), discrimination
  (how well the item separates strong and weak results) and distractor
  use. Items that are too easy, too hard or misleading are listed for
  revision.

**Using the data to improve content.** Sections with many flags or a low
mastery gain are listed in a content report for revision.

## Consequences

- The v0.3 assessment core grows to cover the event log, flags, pre-tests
  and post-tests, and a first mastery estimate. The other features come
  later:
  - v0.4: the reference shelf;
  - v0.5: scheduling, the learning path, faded examples and item analysis;
  - v0.10: the competency map.
- All algorithms are deterministic or seeded, so their outputs can be
  tested and explained to the learner.
