# ADR 0006: Evidence model for content verification

[Magyarul](0006-evidence-model.md)

- Status: Accepted
- Date: 2026-12-21

## Context

When the same AI pipeline writes the explanation, the model solution, the
expected output and the tests, one wrong assumption can appear in all of them,
and everything turns green. Chapter 1, edition 1 had exactly this failure. Its
exercise solution and its text agreed with each other, but not with the real
measurement table they claimed to reproduce. A second AI agreeing does not fix
this: the errors can be correlated.

## Decision

1. **Evidence types.** Every claim and every expected result records its
   evidence type:

   | Type | Independent of AI? | What it can prove |
   | --- | --- | --- |
   | `external-doc` (official documentation, spec, RFC, paper) | yes | documented behaviour, technical facts |
   | `external-data` (data produced outside this pipeline: the project's own logs, measurements, tests) | yes | measured facts, expected results |
   | `hand` (the learner's own manual check) | yes | small expected results, a spec's correctness |
   | `run` (actual execution, environment recorded) | yes, **only** for what the code does | "this snippet prints X" |
   | `code` (reading the real project's source at a hash) | yes | "the project does X" |
   | `reference-run` (running the AI-written model solution) | no | — |
   | `blind-run` (an independent AI solution written from the frozen spec only) | no | supporting check only |
   | AI review | no | finds problems; never proves correctness |

2. **The "verified" status requires at least one AI-independent piece of
   evidence that bears on the claim itself.** Agreement between two AIs is
   never sufficient. Running the AI's own solution proves only what that
   solution does, not that it is correct.

3. **AI-internal evidence.** Items with only AI-internal evidence get the
   status **"AI-n belül igazolt"** (verified within AI only). They may be used
   for practice, with the label visible. They are excluded from exams, from
   knowledge checks and from "proven skill" in progress tracking (M09).

4. **Further safeguards** against correlated errors (details in the plan,
   M11):
   - specs are written first and frozen by hash;
   - blind second implementations;
   - mutation testing of the tests;
   - known-bad solutions must fail;
   - alternative correct solutions must pass (an over-fitting check);
   - property-based and metamorphic tests derived from the spec;
   - canary set: a fixed set of deliberately broken claims, outputs and tests
     must be caught on every QA run.

## Alternatives considered

- **Multiple AI reviewers voting.** Rejected as sufficient evidence, because
  their errors are correlated. We keep it as a way to find problems.
- **Manual review of everything by the learner.** Rejected as the main
  mechanism: it does not scale, and the learner is still learning the topic.
  It is used where no external anchor exists, and for the flagged uncertain
  points.

## Consequences

- Some exercises will stay practice-only until an independent anchor exists.
  The registry shows this honestly.
- The learner's manual checks double as prediction exercises.
