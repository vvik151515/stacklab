# ADR 0014: Four kinds of verification; the learner's feedback is not approval

- Status: Accepted
- Date: 2026-12-22
- Amends: [ADR 0013](0013-review-records.md)

## Context

ADR 0013 recorded a `human` review next to the `independent` one. The `human`
review could be recorded by the owner or a learner with the verdict
`approved`, and the v0.3 gate waited for it.

The owner uses the course as a beginner in Python. A beginner can judge
whether a section is understandable, usable and how hard it is. A beginner
cannot vouch for its technical correctness. An `approved` record from them
would look like a correctness check that did not take place. A gate that
waits for that record also blocks further work on a step the owner cannot
carry out.

## Decision

1. **Four kinds of verification are kept apart**, in this order on the review
   sheet and in the app:
   1. **Automatic checks** (`tanoda qa run`): examples run and match, the
      exercises accept the model solution and reject the known-wrong ones,
      and the chapter standard holds.
   2. **Source-backed checks**: every `:::claim` has a verbatim excerpt from
      an official source or a run. This is the registry dimension
      `source_verification`, written by QA.
   3. **Independent expert review**: someone who knows the subject and did
      not write the chapter. Recorded in `review.yaml` with the kind
      `independent`, and only with the roles `external-expert` or `peer`.
      Neither an AI nor the owner is an independent reviewer.
   4. **Learner feedback**: the owner's assessment of clarity, usability and
      difficulty. It is given **in the app, per section**, without the
      command line. It is learner data, so it stays in the learner database
      (`tanoda.store`) and never enters the repository. It is not a registry
      dimension and never counts as approval.
2. **The `human` kind and the `human_review` dimension are removed.** An old
   `human` record fails to load, with an error that points here.
3. **The missing review stays visible but does not block.** The
   `independent_review` dimension is `blocking: false`. Gates do not wait for
   it, but list it as open. The registry report and every review sheet show
   it. A chapter without a review is never shown as reviewed or approved.

## Consequences

- No chapter can be marked as approved by a person until an independent
  reviewer records it.
- Chapters and features continue without waiting for a review that may only
  come later.
- The developer learns the owner's feedback from what the owner shares, or
  from the app's summary, which the owner can copy. It is never read into
  the repository.
- If an independent reviewer is found, their verdicts are recorded as
  before, and a later edit shows them as `stale`.
