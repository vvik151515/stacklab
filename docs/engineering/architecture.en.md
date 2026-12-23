# Architecture

[Magyarul](architecture.md)

StackLab is one program on one computer: a Python engine, a local web server and
a page in the browser. The course is not part of the program. It is data, which
the engine reads, checks and runs.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../img/architecture-dark.svg">
  <img src="../img/architecture-light.svg" alt="Chapters are text files; the engine checks them; the local server serves the browser, runs the learner's code in a separate process, and stores progress outside the repository">
</picture>

This page describes the parts and the rules between them. To see them at work,
follow one click through the code in the [code tour](code-tour.en.md).

## Where things are

```
<any folder>/
├── stacklab/               the repository: engine, web part, public course, docs, tests
├── private/                private course packs, development notes
├── userdata/               one folder per learner, backups, the stable copy
└── config.local.toml       paths to the two folders above
```

Only the first of them is in Git. Private packs and learner data are kept apart
by their place, not by an ignore list: the loader refuses a configured path that
points into the repository ([ADR 0004](../adr/0004-privacy-zones.md)).

## The engine

`engine/stacklab/` is divided by task. The right-hand column is a rule, not a
description: [`tests/test_architecture.py`](../../tests/test_architecture.py)
reads every import, and fails when a package uses one that is built on it.

| Package | What it does | What it must not know about |
| --- | --- | --- |
| `core` | reads a chapter into a tree, and checks it against the format and the chapter standard | learners, storage, server |
| `lab` | runs, steps through and checks a program in a separate process | learners, storage, server |
| `viz` | computes the data of the interactive figures | everything else |
| `learning` | estimates what the learner knows, chooses reviews and new situations | storage, server |
| `storage` | profiles, the database, backups, the copies of the program | learning, server |
| `export` | writes a chapter as a Word document | learning, storage, server |
| `qa` | verifies the course: examples, checks, sources, objectives | the command line |
| `server` | the API and the page, on `127.0.0.1` | the command line |
| `cli` | the `stacklab` command | – |
| `privacy`, `gh` | the guards before a commit and a push | |

`learning` gets events and returns numbers. It does not know where the events
come from, so every number shown to the learner can be computed again in a test
from a list of events.

The programs that run inside the learner's process (`lab/_harness.py`,
`_tracer.py`, `_folder.py`, `_situation.py`) import nothing from the engine: that
process cannot see it.

## From a text file to the page

1. A chapter is a folder with a `chapter.md`, the sources of its claims, and the
   checks of its exercises ([content format](../authoring/content-format.md)).
2. `core/parse.py` turns the Markdown and its directives into a tree that can be
   written as JSON. It never stops at a mistake; it notes what it saw.
3. `core/validate.py` and `core/standard.py` judge the tree: is the format right,
   and does the chapter have everything the
   [chapter standard](../authoring/chapter-standard.md) asks for?
4. The page, the Word export and the search are all made from the same tree. A
   test compares the Word file with it, text by text.

The engine contains no topic. Another course is another folder
([ADR 0003](../adr/0003-content-as-data.en.md)).

## Running the learner's code

Every run is a new `python -I` process in an empty temporary folder, with a
minimal environment, a time limit and a limit on the output
(`lab/sandbox.py`). Three things are built on it:

- **checks**: the learner's program is loaded next to the exercise's own check
  file, which tries it with other inputs and says what broke;
- **the step-by-step view**: the program runs once under `sys.settrace`, every
  step is recorded, and the page plays the recording. Stepping back is exact
  because nothing is run again
  ([ADR 0032](../adr/0032-show-what-really-happens.md));
- **work in the learner's own folder**: the check runs on a copy of the folder
  ([ADR 0029](../adr/0029-work-in-the-learners-own-folder.md)).

This keeps runs apart from each other and stops endless loops. It is not a
defence against hostile code: see [Limits](#limits).

## The server

`server/app.py` puts four parts together:

- `guard.py` decides who may talk to the server. It runs the learner's code, so
  a web page from somewhere else must not reach it. The `Host` header has to be
  the local address, and every API call has to carry a token that is new at each
  start and stands only in the page that this server sent.
- `context.py` holds what the routes share, and lets a route name what it needs
  in its signature: the course, the learner's database, the learner's
  measurement.
- `routes/` has one file per topic.
- `serve_page` sends the built page. A missing part of the page is a 404, so a
  tab left open over an update notices and loads itself again.

## Learner data

Each learner has a folder with one SQLite database, written in plain SQL
(`storage/store.py`). Its centre is a log of events: an answer, a check, a hint,
an opened solution. Events are only added; starting over removes them, after a
backup. The estimates are computed from
the log when they are needed, so a better rule can be applied to old events too
([ADR 0011](../adr/0011-adaptive-learning.en.md)).

A backup is made once a day, and before every restore and every reset. A profile
can be carried to another computer as one file
([ADR 0016](../adr/0016-learner-profiles.md)).

## Verifying the course

`stacklab qa run <chapter>` runs the examples, compares the outputs, tries the
checks with right and wrong solutions, and confirms the sources. The result is
kept next to the chapter in `qa/status.json`, together with a hash of the text.
When the text changes, the hash no longer matches, and the result counts as
stale. A result can therefore never be read as a statement about another version.

The [registry](../../content/registry.yaml) lists every planned chapter with its
prerequisites. Together with the recorded results it gives the
[curriculum status](../project/curriculum-status.md) and the milestone gates.

## The web part

`web/` is written in React and TypeScript, and is needed only for building: the
finished page is a few static files. It draws the tree of the chapter, and leaves
running, checking and measuring to the server.

Each page is fetched when it is first opened, and so is the code editor
([ADR 0040](../adr/0040-quality-tools-for-the-web-part.md)). Some figures compute
in the browser; their models are run by Python tests and compared with the real
tool ([ADR 0034](../adr/0034-a-figure-made-for-its-topic.md)). The colours, type
and layout are described in the [design system](design-system.md).

## Copies of the program

The learner does not learn from the checkout that is being developed.
`StackLab.cmd` starts the **stable copy** if there is one: a clone at the newest
release tag. An update that fails leaves the earlier version in place. A **practice copy**
(`stacklab lab`) is a clone with its own learner data, for experiments. Neither
can push ([ADR 0007](../adr/0007-tanoda-as-case-study.md)).

## Limits

- **The learner's code runs with the learner's rights.** The separate process
  protects from accidents, not from intent. For one person who runs their own
  code on their own machine this is a reasonable risk. A server for several
  people would need containers.
- **A profile has no password.** It keeps the progress of two people apart, and
  hides nothing.
- **The estimates have never been calibrated.** They use fixed parameters from
  the literature. There are no records of enough learners to fit them to.
- **Windows is the only system it has been tried on.** The engine is plain
  Python, but the terminal exercises use Windows PowerShell.
- **All course text is read into memory** for the search. That is fast for 23
  chapters, and has not been measured with 186.
