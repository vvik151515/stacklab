# ADR 0039: The project's own story is public, and so is the part of AI in it

Date: 2026-12-23. Status: accepted. Amends [ADR 0010](0010-general-purpose-and-ai-free.md).

## Context

ADR 0010 kept every personal motivation out of the public text. The README
therefore could not say why StackLab exists, and described its maker in the
third person. For a reader who wants to judge the project, that is the first
question.

A second rule rejected commit messages with an AI attribution trailer. It was
meant to keep the history uniform. Seen from outside, a guard against naming the
AI reads as an attempt to hide it, although the README has always said that an
assistant is used.

## Decision

- **The professional origin and purpose may be told**, in the first person: an own
  AI agent project, a background in system administration, and the goal of
  maintaining both systems alone.
- **Unchanged from ADR 0010:** no employer, company name, job advertisement, name
  or identifier of the private project, or other personal circumstance. The
  course material stays general, and nothing at run time uses AI.
- **The README says who does what.** The maintainer sets the concept, the
  requirements, the priorities and the direction. An AI coding assistant writes a
  large part of the code and of the course material.
- **The rule against attribution trailers is removed.** Commits carry no separate
  mark, because it would stand on nearly all of them. Pull requests that the
  maintainer writes by hand are marked instead, with the `hand-written` label.

## Alternatives

- **Adding a trailer to every commit from now on.** It would suggest that the
  earlier commits were made in another way.
- **Rewriting the history** with attribution, or without the commit that added the
  rule. The history shows how the project was really made, including the
  decisions that were changed later.

## Consequences

- The privacy scan keeps its other rules: secrets, local paths, e-mail addresses,
  raw model calls, archives and the local rules.
- A statement about the maintainer's part has to stay true. When it changes, for
  example with the first hand-written feature, the README changes with it.
