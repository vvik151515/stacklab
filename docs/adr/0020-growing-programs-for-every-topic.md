# ADR 0020: Growing programs for every topic

- Status: Accepted
- Date: 2026-12-22

## Context

The server monitor grows with the Python chapters, and the owner wants the
same practice in the later topics. ADR 0012 planned two threads, `monitor`
and `service`. The chapters on computing foundations, operations, the web,
security and AI had none, so their practice would have been separate
exercises.

## Decision

Five more threads. A chapter belongs to at most one.

| Thread | Chapters | What the learner builds | Connection |
| --- | --- | --- | --- |
| `monitor` | P1–P16, X1 | command-line monitor and log analyser | |
| `inspector` | F1–F3 | shows what a file holds: sizes, numbers, bits, text encodings | finds the encoding of the logs the monitor reads from P8 on |
| `service` | P17–P19, X2, X3 | the monitor as a service with a database and an API | grows out of `monitor` |
| `ops` | O1–O15 | scripts, container, pipeline, manifests and cost sheet | runs `service` |
| `panel` | W1–W4 | status page in the browser | shows the data of `service` |
| `defence` | S1–S5 | threat model, sign-in, secrets, objectives, recovery plan | protects `service` |
| `model` | F4, F5, A1–A6, A8–A10, X5 | vectors, sampling, tokeniser, attention, generation, retrieval, and an agent with checked tool calls | the agent asks `service` for data |

**One system, seen from several sides.** Three threads work on the same
service, so its operation, interface and protection are practised on
something the learner wrote and understands.

**No model runs.** The `model` thread uses small matrices with fixed,
hand-checkable numbers and recorded answers, as ADR 0010 requires. It shows
how the calculation works; it does not produce useful text.

**Two forms.** `form: python` is one program that the application runs and
checks, like the monitor. `form: files` is a folder of scripts, pages or
configuration, edited in a practice copy (`stacklab lab`). How each kind is
checked is decided with the first chapter that needs it (O1, W1, S1). Until
then the validator does not accept such a chapter as complete, so an
unchecked project cannot pass as finished.

## Consequences

- F1 now depends on P7, because its program is written in Python. The
  learning path does not change; F1 already came after P7.
- The chapters of a thread need its previous version, so a thread is written
  in path order.
- Tools that must be installed separately (Docker, Kubernetes, Terraform)
  stay the owner's decision. Each `ops` chapter needs a variant that can be
  checked without them.
