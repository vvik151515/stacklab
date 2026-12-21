# ADR 0001: Record architecture decisions

- Status: Accepted
- Date: 2026-12-21

## Context

This project is a learning tool and a professional reference. Decisions,
their alternatives and later reversals must be traceable. That serves new
development sessions, reviewers and the learner, who studies the decisions as
course material (T and E packs).

## Decision

- We record significant decisions as numbered ADRs in `docs/adr/`. Each ADR
  uses the sections Context, Decision, Alternatives considered (with reasons
  for rejection) and Consequences.
- An accepted ADR is not rewritten. A reversal is a new ADR that marks the old
  one `Superseded by ADR nnnn`.
- Failed approaches also get a short ADR, or a "Rejected" section, so the
  history stays honest.

## Consequences

- Writing an ADR is a small cost on each significant change.
- In return, the reasoning stays reviewable, and interview questions about
  trade-offs (M10) can cite real decisions.
