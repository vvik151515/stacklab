<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/img/stacklab-sotet.svg">
    <img src="docs/img/stacklab-vilagos.svg" alt="" width="84">
  </picture>
</p>

<h1 align="center">StackLab</h1>

<p align="center">
  An interactive programming course, from the first lines of Python to understanding complex systems.<br>
  It runs on your own machine, and checks its examples, exercises and sources automatically.
</p>

<p align="center">
  <a href="README.md">Magyar</a> ·
  <a href="#the-story">The story</a> ·
  <a href="#how-it-stays-reliable">How it works</a> ·
  <a href="#try-it">Try it</a> ·
  <a href="docs/README.en.md">Documentation</a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/demo-dark.gif">
  <img src="docs/img/demo-light.gif" alt="A short recording. An example runs line by line: next to the code you see which condition was true, and the flowchart shows the path taken. Then a wrong solution is checked, corrected, and checked again.">
</picture>

*From chapter 3: an example line by line, then an exercise whose solution goes wrong at the limits of the ranges. The course, its interface and most of the documentation are in Hungarian; the code is in English.*

## The story

The idea of StackLab came while I was building a modular AI agent of my own that runs locally. As that project grew more complex, it became more and more important to me to understand the technologies behind it, its software architecture and the decisions made along the way.

Building on my experience as a system administrator, I wanted to create an interactive learning environment that starts from the basics of programming and leads, through real IT problems, to understanding complex systems. That is why the exercises are about port numbers, log files, backups and disks filling up, and why a server monitor grows along the way, able to do more with every chapter.

During development StackLab became a case study itself. The way it works, its architecture, its mistakes and its design decisions appear in the course too.

My long-term goal is to maintain and develop both systems on my own, and to be able to judge professionally what an AI has written.

## What it does

**It shows what happens inside a program.** Every example can be edited, run and stepped through line by line. You see which condition was true, what Python worked out within a line, and which branch was skipped.

**It says what is wrong.** A solution is also tried with other inputs, and the check names the one that failed and how.

<table>
  <tr>
    <td width="50%"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/understanding-dark.png"><img src="docs/img/understanding-light.png" alt="The state of one objective: theory 77 percent, familiar exercises 85 percent, no new situation yet, and below them what is still missing"></picture></td>
    <td width="50%"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/clocks-dark.png"><img src="docs/img/clocks-light.png" alt="The clocks of three cities on the night the clocks go back: one hour more has passed than the wall clock shows"></picture></td>
  </tr>
  <tr>
    <td><b>It measures understanding.</b> Theory, familiar exercises and new situations are estimated separately for every objective, and it says what is still missing.</td>
    <td><b>Figures you can operate.</b> Here, the night the clocks go back: the wall clock shows one hour less than has really passed.</td>
  </tr>
</table>

- **It brings back what you would forget.** Spaced review, and a collection of your own mistakes.
- **It teaches planning too.** In the larger exercises the test cases and the steps come first, and only then the code.

All features with pictures: [Features](docs/guide/features.md) (in Hungarian)

## How it stays reliable

Course material can break without anyone noticing: an output goes stale, or an exercise accepts a wrong solution. So StackLab tests the chapters as well as the code.

| Question | How it is answered | Code |
| --- | --- | --- |
| Does the program really print this? | Every example is run, and its output must match the text. | [`qa/runner.py`](engine/stacklab/qa/runner.py) |
| Does it only use what was taught before? | The syntax tree of the code is compared with the syllabus. | [`core/constructs.py`](engine/stacklab/core/constructs.py) |
| Does an exercise notice a wrong solution? | The reference solution is broken on purpose, and the check must fail. | [`qa/mutants.py`](engine/stacklab/qa/mutants.py) |
| Is the statement true? | Key statements have a source, and the quote is looked up on the live page too. | [`qa/sources.py`](engine/stacklab/qa/sources.py) |
| Can every objective be reached? | Two made-up learners play through each chapter: one knows everything, the other gets everything wrong at first. | [`qa/measurable.py`](engine/stacklab/qa/measurable.py) |

## Architecture

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/architecture-dark.svg">
  <img src="docs/img/architecture-light.svg" alt="Chapters are text files; the engine checks them; the local server serves the browser, runs the learner's code in a separate process, and stores progress outside the repository">
</picture>

Python 3.12, FastAPI and SQLite behind it, React and TypeScript in the browser.

- **The course is data.** Chapters are Markdown and YAML files; the engine reads, checks and runs them ([decision](docs/adr/0003-content-as-data.en.md)).
- **No AI at run time.** Understanding is estimated with a classic, explainable method, without a model ([decision](docs/adr/0010-general-purpose-and-ai-free.en.md)).
- **Only on your machine.** The server listens on `127.0.0.1`, and other websites cannot reach the code runner ([architecture](docs/engineering/architecture.en.md)).

## How it is made

StackLab is built with AI-assisted development. I set the concept, the requirements, the priorities and the direction. An AI coding assistant writes a large part of the code, the course material and the documentation, commit messages included. The code and the commits are in English, as is usual in the field; the course and the documentation are in Hungarian first.

I try the finished parts as a learner, and the next requirements often come from that. Some examples that are part of the system today:

- the program must not need AI at run time ([decision](docs/adr/0010-general-purpose-and-ai-free.en.md));
- understanding is measured part by part, theory and practice apart ([decision](docs/adr/0011-adaptive-learning.en.md));
- the step-by-step view shows what a line did, not the state before it ([case](docs/cases/the-value-from-before-the-line.en.md));
- only positive proof counts when the visibility of the repository is checked ([case](docs/cases/a-404-is-not-proof.en.md)).

Automated tests accompany the changes, and the course material is checked against its sources. Every bug fix has a test, and the more instructive ones have a [write-up](docs/cases/README.en.md).

## Status

The first 23 chapters are ready: Python basics, data representation, a developer's workplace, testing, debugging, files, exceptions, data formats. That is 439 examples that are run and 462 exercises that are checked. The whole path has 186 chapters; what comes next is in the [roadmap](docs/project/roadmap.md) (in Hungarian).

The [curriculum status](docs/project/curriculum-status.md) (in Hungarian, with English chapter titles) lists every chapter, and what has and has not been checked in it.

## Try it

You need Windows 10 or 11, [uv](https://docs.astral.sh/uv/), Git, and Node.js 24 for the first start.

```powershell
git clone https://github.com/vvik151515/stacklab.git
cd stacklab
.\StackLab.cmd
```

The first start downloads the packages, builds the web page and opens it in the browser. After that it works without the internet. Details: [Installation and data](docs/guide/installation.md) (in Hungarian).

## Where to go next

| If you are interested in | Start here |
| --- | --- |
| how the code works | [Code tour: one click followed through the program](docs/engineering/code-tour.en.md) |
| why it was made this way | [Decisions](docs/adr/README.en.md) |
| what went wrong, and what came of it | [Cases](docs/cases/README.en.md) |
| how a chapter is made | [Chapter standard](docs/authoring/chapter-standard.md) (in Hungarian) |

## Licence

No licence has been chosen yet. Until then, all rights are reserved. The fonts and packages it uses are listed in the
[notices](NOTICE.md).
