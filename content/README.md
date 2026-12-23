# The course

Everything the learner reads is in this folder, and nothing here is program code
of StackLab: the engine reads these files, checks them and runs the examples in
them ([decision](../docs/adr/0003-content-as-data.md)).

| | |
| --- | --- |
| [`registry.yaml`](registry.yaml) | every planned chapter: order, prerequisites, stage, milestone |
| [`syllabus.yaml`](syllabus.yaml) | which chapter teaches which element of Python. An example may only use what came before it |
| [`competencies.yaml`](competencies.yaml) | the skills the chapters belong to |
| [`packs/`](packs) | the finished chapters |
| [`templates/`](templates) | the starting point of a new chapter |

## Packs

A chapter id is the letter of its pack and a number: `P3` is the third chapter
planned in *Programming foundations*. The id says where a chapter belongs, not
when it is read; the order of learning is in the registry, and with titles in the
[curriculum status](../docs/project/curriculum-status.md).

| Pack | Topic | | Pack | Topic |
| --- | --- | --- | --- | --- |
| `P` | Programming foundations | | `O` | Operations and platform |
| `F` | Computing foundations | | `L` | Operations practice |
| `D` | Developer practice | | `W` | Web frontend |
| `E` | Engineering practice | | `S` | Security and reliability |
| `R` | Reading unfamiliar code | | `K` | Stage projects |
| `M` | First model | | `N` | On your own |
| `A` | AI foundations | | `X` | Capstone projects |
| `G` | MiniAgent | | `I` | Professional communication and career |
| `T` | StackLab as a case study | | | |

A pack has a folder here from its first finished chapter on.

## A chapter folder

[`packs/P/P3`](packs/P/P3), for example:

| | |
| --- | --- |
| `chapter.md` | the text, the examples, the exercises, the hints and the solutions |
| `claims.yaml` | the key statements with their sources: address, quoted sentence, date of the check |
| `checks/` | what judges each exercise. `_wrong_` and `_ok_` files are known wrong and unusual right solutions, which the checks are tried on |
| `projects/` | the program that grows from chapter to chapter |
| `data/`, `start/` | files that belong to an example or an exercise |
| `qa/` | results written by `stacklab qa run`, never by hand |
| `REVIEW.md` | a generated sheet: what a machine has checked, and what a reviewer still has to read |

Next to the chapters, a pack holds its `glossary.yaml`, its `situations/` (problems
no chapter shows) and its `challenges/` (problems that need several chapters).

The rules are in the [content format](../docs/authoring/content-format.md) and the
[chapter standard](../docs/authoring/chapter-standard.md).
