# Chapter standard (standard 2)

Every chapter in every pack follows this standard. It turns the owner's
requirements ([requirements](../engineering/requirements.md), "Chapter content") into
elements that `stacklab content check` can verify. The decision is recorded
in [ADR 0009](../adr/0009-chapter-standard.md) (standard 1) and
[ADR 0012](../adr/0012-pedagogy-and-learning-path.md) (standard 2, which adds
elements 19–23). The syntax of each element is in the
[content format](content-format.md). QA requires standard 2.

The standard sets no length limit. A chapter is long enough when a beginner
can understand the topic from it and apply it alone. That is judged by
review and by learner results, not by the validator. The validator checks
that every element is present and complete.

## Elements

| # | Element | How it is written | Machine check | Registry dimension |
| --- | --- | --- | --- | --- |
| 1 | Learning objectives | front matter `objectives`: id, text, competency | at least 2; competency is known and in the registry entry | `theory` |
| 2 | Prerequisites taught in place | `:::prereq chapter=<id>` with a recap, one for each registry prerequisite | every prerequisite has a recap with text | `prerequisites` |
| 3 | Textbook-level theory | headings and prose; claims marked `:::claim` | at least 3 sections (`##`); at least one claim | `theory` |
| 4 | Terms in Hungarian and English | front matter `terms`; glossary entry with `hu`, `en`, `definition` | every listed term is in the glossary, complete, and used as `[[term]]` | `glossary` |
| 5 | Figures | `:::figure id src alt` (static), `:::viz` (interactive), a ` ```plan ` block or `flow=open` on an example (flowchart) | at least one; the file of a figure exists; `alt` text present | `figures` |
| 6 | Graded, runnable examples | ` ```python id=… level=… ` or ` ```terminal … ` | at least 3 runnable examples, at least 2 levels, levels never decrease | `code_examples` |
| 7 | Explanation of the code | `:::explain for=<example id>` with items `L3:` or `L3-5:` | every runnable example has one; the first use of every construct the chapter introduces is explained; an item is a whole sentence of at least three words, and lines that belong together share one item ([ADR 0030](../adr/0030-checks-that-see-what-the-learner-sees.md), [ADR 0032](../adr/0032-show-what-really-happens.md)) | `line_explanations` |
| 8 | Programming, changing and debugging | `:::exercise id kind=program\|modify\|debug\|predict\|parsons\|design` | at least one `program` and one `debug`; each has a hint and a solution; the starting program of a `modify` task works. Advice: one `modify` | `exercises` |
| 9 | Real sysadmin and enterprise examples | `:::practice id kind=sysadmin\|enterprise` | at least one | `practice_examples` |
| 10 | Analysis of the agent project and StackLab | `:::case` and `:::code-ref` | if the registry entry lists `cases`: at least one; U and T chapters: at least one `code-ref` | `case_analysis` |
| 11 | Alternatives, with trade-offs | `:::alternatives id` containing a table; a second solution as ` ```python solves=<id> alt="<name>" ` | a table has rows; QA runs every second solution. Advice: one of each | `alternatives` |
| 12 | Typical errors and misconceptions | `:::misconception id` | at least two | `misconceptions` |
| 13 | Self-check questions | `:::check id`; `kind=choose`: which tool fits this need? | at least five, each with a solution. Advice: two `kind=choose` | `quiz_exam` |
| 14 | Exam tasks | `:::exam id check=…` | at least one, with a solution; a `check`, unless it is answered in words (`kind=design\|analysis`) | `quiz_exam` |
| 15 | Detailed solutions | `:::solution for=<id>` | every exercise, check and exam has one; at least 2 lines of text | `solutions` |
| 16 | Projects that build on earlier chapters | `:::project id builds_on="P1 P2"` | where present: `builds_on` are earlier chapters (registry target) | `projects` |
| 17 | Summary | `:::summary` | present | `theory` |
| 18 | Usable without an AI assistant | hints and solutions in the chapter; sources stored offline | no instruction to ask an AI; every claim has AI-independent evidence, and `external-doc` evidence carries an excerpt and its hash | `self_study`, `source_verification` |
| 19 | Only what was taught before | Python blocks; the plan in `content/syllabus.yaml` | every construct the code uses is introduced by this chapter or one of its prerequisites (read with `ast`) | `prerequisites` |
| 20 | Every new concept explained | `:::concept id covers="…"` with **Milyen problémát old meg?**, **Hogyan működik?**, **Mire használjuk?**, **Miről ismered fel?**, **Mire figyelj?** | at least 2; the first two parts, and at least one of the others; a concept that covers a construct says how to recognise it; every construct the chapter introduces is covered | `theory` |
| 21 | The thinking from problem to program | `:::worked id` with **A feladat**, **Terv**, **Megvalósítás**, **Ellenőrzés** | at least one, all four parts, before the first exercise (tries do not count) | `ladder` |
| 22 | Explanation, then guided, then independent practice | `ladder=guided\|independent\|transfer` on every exercise; `ladder=try` for a short task between explanations ([ADR 0022](../adr/0022-short-tries-between-explanations.md)) | the three rungs present, in that order; at most two concepts in a row with nothing to do in between (a try, an exercise, a prediction, or an example with `vary=`); a guided exercise has numbered steps or starter code; an example comes before the first task that is answered with a program | `ladder` |
| 23 | A program that grows | `:::project thread=<id> builds_on=<previous>`; `projects/<id>.py` | for chapters in a registry thread: the project builds on the previous thread chapter, the program file exists, the project has a `check`, at least two hints and a solution (ADR 0018); the project chapter of a stage (`project` in the registry) also has an independent program: a `:::project` with `check` and without `thread` | `projects` |
| 24 | What each item measures | `objective="o1 o2"` on `:::check`, `:::exercise`, `:::exam` (optional on `:::prediction`) | standard 2: every check, exercise and exam names known objective ids, and every objective is measured by at least one item; mastery is estimated per objective ([ADR 0011](../adr/0011-adaptive-learning.md)); every objective has two different situations, and can be mastered also after a failure ([ADR 0024](../adr/0024-every-objective-can-be-reached.md)); an objective that promises a way of working has `own_work: true` and a `place=folder` task that is not guided ([ADR 0030](../adr/0030-checks-that-see-what-the-learner-sees.md)); an objective with a reading situation says `writes: true` or `writes: false` ([ADR 0036](../adr/0036-reading-is-not-writing.md)) | `quiz_exam`, `exercises` |
| 25 | Graded hints | `:::hint for=<id> level=1`, `level=2`, … | standard 2: every exercise has at least two hints (a try at least one), numbered 1, 2, … in order, from a direction to a concrete step | `exercises` |
| 26 | A requirement that changes | `follows=<id>` on an exercise that continues the learner's own solution, or `place=folder` | QA requires that the solution of the earlier task does not pass. Advice: one per chapter | `exercises` |

| 27 | A working program is judged | `:::compare id of="ex1 ex2" names="… \| …"` ([content format](content-format.md#two-working-programs)) | both examples work and give the same output; at least three of the five viewpoints, each with a verdict and a reason. Advice: one in every chapter that builds on chapter 20 and has at least five written programs ([ADR 0037](../adr/0037-judging-a-program-that-works.md)) | `alternatives` |
| 28 | Earlier knowledge comes back | `recalls="P7.o5"` on an exercise or exam | the objective exists in an earlier chapter; the text does not name the chapter, a hint does. Advice: two such tasks in every chapter that builds on chapter 20 ([ADR 0038](../adr/0038-introduced-is-not-learned.md)) | `exercises` |

Elements 8, 11, 13, 20, 22, 24 and 26 were extended by
[ADR 0031](../adr/0031-from-following-to-planning.md) and made flexible by
[ADR 0032](../adr/0032-show-what-really-happens.md). *Advice* is printed as a
warning: the topic decides, and nothing is invented to satisfy it. `NOT_REWORKED` in
`core/standard.py` lists the chapters that still follow the earlier rules.

## Quality comes first

Depth, clarity and accuracy come before speed, the number of chapters and any
date ([ADR 0037](../adr/0037-judging-a-program-that-works.md)).

- **A new chapter is measured against the best reworked ones.** Read one of
  them again before writing: P7 (dictionaries), P3 (decisions), F1 (memory) or
  F2 (bits and figures).
- **Explanations do not get thinner as the course goes on.** What fades is the
  help in the tasks. A harder topic gets more explanation, more pictures and
  more practice than an easy one.
- **Every new concept answers four questions:** how it works, why it is needed,
  what it is good for in practice, and how it connects to what the learner
  already knows. Name the earlier chapter and link it.
- **A number warns, a reader decides.** Few words, examples or tasks for a
  concept compared with the best chapters is a reason to read it again. It is
  not a rule in the validator, because words can be added without explaining
  anything.
- **Introduced is not learned.** Before planning a chapter run
  `stacklab content returns`: it lists what no later task has used yet. Bring
  back what fits the topic, in a task that does not name the method.
- **An error message is read before it is explained.** Ask first what happened,
  where, and with what value. The explanation comes after the learner has had a
  chance to say it.

## From following to planning

A chapter leads through six steps ([ADR 0031](../adr/0031-from-following-to-planning.md)).
They are the backbone when a chapter is planned:

| Step | What the learner does | Element |
| --- | --- | --- |
| Understand | says what a program does before running it | `kind=predict` tries, predictions |
| Change | makes a working program do something else | `kind=modify` |
| Repair | finds the cause behind a symptom | `kind=debug` |
| Write | plans and builds, first with steps, then alone | `ladder=guided`, `independent` |
| Choose | recognises the tool from the need | **Miről ismered fel?**, `kind=choose`, situations |
| Cope with a change | keeps what is good and changes the rest | `follows=`, growing programs |

Rules for the text:

- **The topic chooses the method.** A decision asks for a value that can be
  changed (`vary=`) and a flowchart, a loop for a table of rounds, a reference
  for a picture of memory, a protocol for a request and its answer. Take the
  one that shows what is hard here, not all of them.
- **A compact form comes from its longer one.** At its first use show the steps
  it stands for, the order in which Python does them, and when the longer form
  is better.
- **Show how one gets there.** A worked example starts with the question "what
  do I do when I have no idea?": one concrete case by hand, then its steps,
  then the code, and what was tried first if that teaches something.
- **Help fades.** Early tasks give steps, later ones a direction, the last ones
  only what is needed. The explanation of a new idea does not get shorter for
  that.
- **Depth is open to those who want it.** What is not needed for the tasks goes
  into its own small section, and says so.
- **The problem comes first.** Show what is hard without the tool, then the
  tool. A name comes after the thing it names.
- **What happens inside.** For every tool, say in what order Python does what,
  on values that can be followed by eye.
- **A try sits right after the idea it practises** and has one goal: the
  mistake a beginner is likely to make there. It takes a minute or two.
- **An explanation of a line gives its role and its reason**, not its
  translation. "Kiírja az eredményt" is not one.
- **A solution starts with the thinking**: what the task gives, what it asks,
  which part decides the method, and only then the code. It also shows how one
  would notice a mistake.
- **Compare solutions by a reason**: easier to read, easier to change, works
  with more inputs. "Shorter" is not a reason by itself.
- **Two situations of an objective differ in the problem**: another goal,
  another form of data, or another kind of work (write, repair, read).

## Evidence in `claims.yaml` (standard 1)

The evidence types come from [ADR 0006](../adr/0006-evidence-model.md). Each
claim needs at least one AI-independent entry: `external-doc`,
`external-data`, `hand`, `run` or `code`.

```yaml
claims:
  - id: c-int
    text: Python integers have arbitrary precision.
    evidence:
      - type: external-doc
        source: Python Language Reference, 3.2 The standard type hierarchy
        url: https://docs.python.org/3.12/reference/datamodel.html
        excerpt: "These represent numbers in an unlimited range, subject to available (virtual) memory only."
        excerpt_sha256: <hash of the excerpt>
        checked: 2026-12-21
        version: "3.12"
```

- **`external-doc`** stores the exact excerpt and its hash. The learner can
  check the source offline, and a change at the source can be detected
  later.
- **`run`** names the runnable example (`example: ex1`). The QA pipeline runs
  that example.
- **`offline`** (optional, on `external-doc`) names a copy of the source that
  ships with Python itself: `pydoc:<topic>` for a Language Reference topic
  (what `help("<topic>")` shows) or `builtin:<name>` for the docstring of a
  built-in or of its method, such as `builtin:str.find` (`help(<name>)`).
  `stacklab qa run` then checks that the excerpt
  occurs in that text, whitespace aside. The learner can check the same
  source without a network connection.

  ```yaml
  - type: external-doc
    source: Python Language Reference 3.12, 6.7 Binary arithmetic operations
    url: https://docs.python.org/3.12/reference/expressions.html#binary-arithmetic-operations
    excerpt: "Division of integers yields a float, while floor division of integers results in an integer;"
    excerpt_sha256: <hash of the excerpt>
    checked: 2026-12-22
    offline: pydoc:binary
  ```

## The learning path and the syllabus (standard 2)

- **Numbers.** A chapter's number is its position in the registry's
  `stages`. Prerequisites always come earlier. The development order does
  not change the numbers.
- **Beginner first.** The first chapters assume no programming knowledge.
  A chapter may use a construct only after a chapter it depends on has
  taught it, and `stacklab content check` names the chapter that teaches it.
- **Practical examples.** Examples and exercises come from log analysis,
  server and resource monitoring, file processing, automation and API
  calls wherever the topic allows.
- **Programs that grow.** Nine threads run through the learning path, from
  the server monitor to a small language model with fixed numbers
  ([ADR 0020](../adr/0020-growing-programs-for-every-topic.md)). Each chapter's project starts
  from the previous version of the same program.
- **Independent programs.** The project chapter of a stage closes it
  with a program that has no starting code, no named parts and no similar
  example in the chapter. The learner gets the requirements, plans, and
  builds it from what the stage taught.
- **Transfer.** Every chapter ends its ladder with a problem it has not
  shown, so the learner practises solving new problems, not just repeating
  examples.

### Comparing with the live page

`stacklab sources check` opens every cited page and looks for the excerpt in
the section its link names. Run it when a chapter gets new claims and before
a release. The result goes to `qa/sources.json`, and the review sheet shows
it. It proves that the words are there. Whether they support the claim has to
be read: quote the part that carries the statement, not a fragment near it,
and give each part of a compound claim its own excerpt.

## Checks that can be trusted

From [ADR 0021](../adr/0021-checks-and-measurement-that-can-be-trusted.md) and
[ADR 0030](../adr/0030-checks-that-see-what-the-learner-sees.md).
`stacklab qa run` verifies the first three:

- **Both sides of every limit.** A check tries the value at the limit and the
  one next to it, for every resource the task names.
- **Every beginner's mistake is noticed.** QA spoils the reference solution in
  one place at a time (a limit, an operator, an early `round`, a missing
  `strip`, a wrong sign) and requires that a check fails. If a change does not
  matter, `checks/mutants.yaml` says why.
- **Right programs written another way pass.** Add a `checks/<check>_ok_*.py`
  when the task leaves a choice. Change the starting data with `run_with`,
  not by replacing text in the program. QA adds comments and other spacing by
  itself; look at what the program does, not at how it is written.
- **Wrong programs fail.** Add a `checks/<check>_wrong_*.py` for each typical
  mistake, also for a fixed output that fits the shown example. Go through the
  task sentence by sentence: each thing it asks for needs a program that lacks
  exactly that.
- **The task says what the check asks for.** Names, labels, the order of
  special cases, and what happens at 0, at an empty line and with extra
  spaces are written in the task.

Before a chapter is ready, read it once more for what no check can see.

First, does it teach?

- cover the code, and read only the explanations: do they say why a line is
  there and what would happen without it?
- for each new idea: does the learner know the problem before the tool, and can
  they tell from an unknown task that this tool is needed?
- which task would a learner solve by copying the last example? It needs a
  change that makes them decide something;
- what does each objective promise, and which task shows exactly that?

Then, is it true?

- the operation in the text is the one in the code (multiply or divide);
- a rule in a sentence has no exception that a beginner meets soon
  ("every", "always", "never", "exactly one", "only"); if it is true only for
  what was taught so far, say so;
- a field is found by its place, not by a word that may also be in the text;
- an impossible input (size 0, a full disk) has its own case or is marked
  *(egyszerűsítés)*;
- the question has exactly one right answer, and its explanation does not
  refer to the place of an option, because options are shuffled.

## New situations

A chapter with programming exercises needs at least three situations in the
pack's `situations/` folder ([ADR 0017](../adr/0017-new-situations.md)), and every
objective needs two that differ in the problem, not only in the numbers
([ADR 0031](../adr/0031-from-following-to-planning.md)). Take a
context the chapter does not use, and write the mistakes a learner is likely
to make. The format is in [content-format.md](content-format.md).

When a stage closes, it also gets at least one challenge that combines its
chapters with earlier ones
([ADR 0025](../adr/0025-problems-that-do-not-name-their-method.md)). A pair with
the same input and different questions is worth more than two unrelated
stories.

## Exemptions

An element that does not apply is listed in the front matter with a reason:

```yaml
exempt:
  figures: "A purely textual topic; the comparison table carries the structure."
```

`stacklab content check` reports every exemption. The independent review
judges whether it is justified. An exemption needs a reason.

## Review

Four kinds of verification are kept apart ([ADR 0013](../adr/0013-review-records.md),
[ADR 0014](../adr/0014-four-kinds-of-verification.md)):

1. **Automatic checks:** `stacklab qa run`.
2. **Source-backed checks:** the claims and their evidence (`source_verification`).
3. **Independent expert review:** `stacklab review record <chapter> --kind independent
   --by external-expert|peer --verdict approved|changes-requested` records a
   verdict against the current content hash. Only someone who knows the subject
   and did not write the chapter can give one. It is visible in the registry
   (`independent_review`), but no gate waits for it.
4. **Learner feedback:** given in the app, per section. It stays in the learner
   database, never in the repository, and is never approval.

`stacklab review sheet <chapter>` writes `REVIEW.md` with the four parts. Write
chapter-specific points outside the generated markers. The gate fails if a
sheet is out of date.

Mark a statement that no run or source proves with *(következtetés)* after
its sentence, and a deliberate simplification with *(egyszerűsítés)*, so the
sheet can list it.

## The template

`content/templates/chapter.md` contains every element in order. A new
chapter starts as a copy of it.
