# ADR 0034: A figure made for its topic

Date: 2026-12-23. Status: accepted.

## Context

Reading about a mechanism and seeing its result are both possible without
understanding what happens in between. The step view (ADR 0032) shows that for
a Python program. It says nothing about a Git index, a byte, a requirement that
no line keeps, or a history that proves nothing.

## Decision

- **The topic chooses the figure.** Chapters 9 to 19 each have one of their own:
  switches for bits, letters taken apart into bytes, a sentence written with a
  word model, a pretended terminal, a call measured against its header, a text
  against its grammar, numbers a sentence allows, the parts of a sentence, the
  places of Git, test cases against hidden broken programs, a wrong calculation
  opened between its steps, a request read against the received code, and a
  history put together from pieces.
- **The reader acts, the figure answers.** Something is decided, typed or put in
  order first. What follows from it is computed for that answer, also for a
  wrong one.
- **A model is compared with the real thing.** Figures run no command and change
  nothing on the computer. The tests type the same lines into a real Git, run
  every program a figure shows, and compare. Where the two differ, the model is
  wrong.
- **What a figure leaves out is said in its caption.**
- **A situation may ask for something not taught yet if it is described there.**
  `DESCRIBED` names the construct, and the task quotes its description. Chapters
  that teach reading documentation need such tasks; elsewhere the rule of ADR
  0012 holds.

## Alternatives

- **One general figure tool for every topic.** Its controls would have to be
  learned first, and it would show each topic in the shape of the tool.
- **A real shell or Git in the page.** The learner has them from chapter 12 on,
  in a folder of their own. A figure is for what they do not show.
- **Videos and animations.** They cannot be asked anything.

## Consequences

- A new kind of figure costs code and a test, so a chapter gets one where a
  picture or an example does not show the mechanism.
- Chapters 1 to 8 use the step view, the flowchart, the memory picture and
  values that can be changed instead of a figure of their own.
