# Content format

This is the contract between content packs and the engine
([ADR 0003](../adr/0003-content-as-data.md)):

- `stacklab.core.parse` turns a chapter into a JSON AST;
- `stacklab content check` validates the AST against the rules below;
- the gate and CI run the same check.

## Layout

```
<pack root>/
├── glossary.yaml            terms used as [[term]] (optional)
└── <CHAPTER ID>/            folder name = registry id, e.g. P1
    ├── chapter.md
    ├── claims.yaml          required if the chapter has :::claim
    ├── qa/status.json       written by the QA pipeline, not by hand
    └── …                    images, data, exercise files
```

- **Public packs:** `content/packs/<PACK>/`.
- **Private packs:** outside the repository, listed in `config.local.toml`
  ([ADR 0004](../adr/0004-privacy-zones.md)).
- **Registry check:** a folder that starts with its pack letter must be in
  the registry.

## `chapter.md`

**Front matter**, YAML:

```yaml
---
id: P1                       # must match the folder
title: Értékek, típusok, operátorok
title_en: Values, types, operators
---
```

**Body:** CommonMark plus tables, with the extensions below. Raw HTML is
rejected: the reader renders the AST, never HTML.

### Glossary links

```
[[változó]]
[[változó|változók]]
```

Both forms link to the term `változó` in the pack's `glossary.yaml`:

```yaml
terms:
  változó: {hu: változó, en: variable}
```

If the pack has no glossary, terms are reported once as unchecked.

### Other chapters

A chapter is named by its number in the learning path, and the link holds its
id:

```markdown
A kivételeket a [13. fejezet](chapter:P9) tanítja.
```

`stacklab content check` compares the number with the path and rejects a
chapter number without a link. The reader opens the chapter if it is written;
a planned one stays plain text.

An example or a task of the same chapter is named by its number, never by its
id. `content check` compares the number with the reading order, and the Word
export prints it:

```
Nézd meg újra a [4. példát](example:ex4), aztán oldd meg a [2. feladatot](task:gy-port).
```

### Directives

```
:::name key=value key="value with spaces"
Markdown body
:::
```

| Directive | Required | Checked now | Checked later |
| --- | --- | --- | --- |
| `claim` | `id` | `id` is in `claims.yaml` | evidence (M11, v0.2) |
| `exercise` | `id` | unique `id` | exercise files and checker (M02, v0.3) |
| `prediction` | `id` | unique `id` | answer recording (M02, v0.3) |
| `viz` | `id` | unique `id` | widget registry (M03, v0.5) |
| `walkthrough` | `id` | unique `id` | step data (M04, v0.6) |
| `scenario` | `id` | unique `id` | scenario engine (M07, v0.8) |
| `case` | `id` like `C001` | the record exists in `content/packs/T/cases/` | |
| `code-ref` | `path`, `symbol` or `lines`, `sha256` | file and target exist, hash matches | other repositories (`repo=`) |

The [chapter standard](chapter-standard.md) adds these directives:

- `prereq`, `figure`, `explain`, `hint`, `solution`;
- `practice`, `alternatives`, `misconception`;
- `check`, `exam`, `project`, `summary`.

`explain`, `hint` and `solution` take `for=` instead of `id=`.

Unknown directive names, attributes that are not `key=value`, and blocks
without a closing `:::` are errors. Ids are unique within a chapter.

### Code references

`code-ref` ties a passage to real code. When that code changes, the chapter
is flagged as stale.

```
:::code-ref path=engine/stacklab/registry.py symbol=_find_cycle sha256=<hash>
Cycle detection with three colours.
:::
```

- `symbol` is a Python function, class or assignment. Methods use dotted
  names (`Class.method`). Decorators belong to the span.
- `lines=10-24` works for any text file.
- The hash is the SHA-256 of the span's lines, with LF line endings. Get it
  with this command:

  ```
  uv run stacklab content ref --path engine/stacklab/registry.py --symbol _find_cycle
  ```

- A missing hash is an error, and the error shows the current one. A hash
  that does not match is a `stale` warning.

### Code blocks

````
```python
print(2 ** 100)
```

```python runnable=false
for item in ...:
```
````

- Python blocks must compile, unless marked `runnable=false` or
  `expect=error`.
- `expect=error` marks an example that must fail, for example to show an
  error message. It may be a syntax error such as a missing indentation;
  QA compares the error line with the `output` block.
- An `output` block holds the expected output of one example:

  ````
  ```python id=ex2 level=1
  print(2**100)
  ```

  ```output for=ex2
  1267650600228229401496703205376
  ```
  ````

  For normal examples it is compared with stdout. For `expect=error` it is
  compared with the last line of stderr, which is the exception. Trailing
  spaces and blank lines at the ends do not count.
- A `stdin` block holds the keyboard input of one example, one answer per
  line. QA feeds it to the program's `input()` calls; the reader shows it in
  an editable input box. The typed text is not echoed, so the expected
  output holds only the prompts:

  ````
  ```stdin for=ex3
  web01
  ```
  ````
- `stacklab qa run <chapter>` runs every runnable block in a fresh, isolated
  interpreter (`python -I`), in an empty temporary folder, with a minimal
  environment and a timeout.

### Files next to a program

A `file` block is a file in the folder where a program starts
([ADR 0035](../adr/0035-files-next-to-the-program.md)):

````
```file name=belepes.log for="ex1 gy-hibas"
08:02 anna sikeres
```

```file name=jelentes.txt after=ex5
anna: 1
```
````

- `for=` names the examples and tasks that find it there. The reader shows it
  next to them, and the learner can rewrite it. A check uses the original.
- `after=` is the content after the example has run. `qa run` compares it.
- `name` is a relative path with forward slashes and an ending; not a `.py` file.
- `encoding=cp1250` and `newline=crlf` decide which bytes are written. The
  default is UTF-8 with LF, and the file ends with a line ending.
- In a check, `with_files({"belepes.log": "…"}, stdin)` runs the program in a
  folder with exactly these files, and returns what it prints and the folder
  afterwards. Text comes back with its line endings; a value may also be bytes.
  `ends_with(…)` does the same for a program that may stop itself, and also returns
  the text of its `SystemExit` (empty if it ran to its end). In the other helpers
  such a stop is a failure.

### Values to change, flowcharts and plans

`vary=` on an example names the values the reader may change on the spot
([ADR 0032](../adr/0032-show-what-really-happens.md)):

````
```python id=ex3 level=2 vary="szazalek:60:100:0.5, nev:web01|db01"
nev = "web01"
szazalek = 85.0
```
````

- A number is `name:min:max` or `name:min:max:step`; a text is
  `name:first|second`; a logical value is `name:False|True`.
- The program must give the name a plain value on one line of its own.
- QA runs the example with every text, and with both ends and the middle of a
  range. It must not fail, and the output must depend on the value.

Every Python example, solution and recorded run that decides or repeats has a
**Folyamatábra** button (up to 45 lines). `flow=open` shows the flowchart from
the start.

In the step view a program with a list, tuple, dictionary or set also has a
**Memória** button: names on the left, objects on the right, an arrow from each
name to its object. `memory=open` shows it from the start. Use it where the
question is which name stands for which object.

A `plan` block is an algorithm in Hungarian. The reader shows it next to its
flowchart:

````
```plan
kérd be a foglaltságot
ha legalább 90:
    írd ki: KRITIKUS
különben ha legalább 80:
    írd ki: FIGYELEM
különben:
    írd ki: OK
minden névre:
    írd ki a nevet
```
````

- `ha …:`, `különben ha …:` and `különben:` open a decision; a line starting
  with `minden`, `amíg` or `ismételd` a loop. What belongs to them is indented.
- `web/src/flow.ts` reads plans and programs with the same rules.

### Data files

A chapter may ship small data files under `data/` (`.json`, `.jsonl`,
`.csv`, `.txt`, `.log`). An example or exercise that reads one names it:

````
```python id=ex-d52 level=3 data=data/d52_answers.jsonl
with open("data/d52_answers.jsonl", encoding="utf-8") as f: ...
```
````

The runner copies the named files, at the same relative path, into the
empty folder the code runs in. Several files are comma-separated. A path
outside `data/` is an error. Copied measurement data carries its source
and SHA-256 in `data/README.txt`, and an `external-data` claim pins the hash.

### Exercises with automatic checks

````
:::exercise id=gy-parse kind=program check=gy_parse data=data/x.jsonl
The task.
:::

```python starter=gy-parse
# what the editor starts with
```

```python solves=gy-parse
# the reference solution; shown after "Megoldás megnézése"
```
````

- `checks/<check>.py` holds `check_*(solution, stdout)` functions. The
  docstring is the title the learner sees; the assertion message is the
  feedback, so it says what was expected and why. `solution` is the
  learner's code loaded as a module; `stdout` is what loading it printed.
- A check file may set `STDIN = "500\n365\n"`: the learner's program reads
  it with `input()` when it is loaded.
- `checks/<check>_wrong_*.py` are known-wrong solutions, one per typical
  mistake. `stacklab qa run` requires that the reference passes every check
  and that each wrong solution fails at least one.
- `checks/<check>_ok_*.py` are right solutions written another way. Each must
  pass.
- `checks/mutants.yaml` lists changes of the reference solution that do not
  matter, each with a `program`, a `change` and a `why`. QA prints the `change`
  of every one that no check notices. `part: main` (or a function's name)
  instead of `change` accepts a whole part that the task does not ask for.
- In a check, `run_program(stdin)` runs the learner's program again with
  other input and returns what it prints. `run_with({"mp": 120})` runs it
  with another starting value by name, `run_with(data={200000: 180})` by the
  old value; both return the variables and the output.
- For the printed report: `numbers(text)` returns its numbers with their signs,
  `rounds_to(shown, exact)` compares with the exact value at the places shown,
  and `shows(text, value, what, units, about, other)` also asks for the unit and
  the label, wherever they stand. `typed_in(value)` tells whether the program
  contains the number itself; comments do not count.
- `predicted(name, want, why)` checks what the learner wrote into a variable
  before running the program; `why` points to the rule. `decides(out, want,
  options, given)` requires exactly one of the possible messages.
- A check that returns a text passes, and the learner sees the text. Use it for
  what a program can show but not judge.
- An exam's reference solution is the first Python block in its
  `solution for=` block. An exercise may use a `solves=` block instead.
- The API takes the exercise id (`/api/check/U1/gy-parse`); the server
  finds the check file from `check=`.
- `starter` and `solves` blocks are exercise code: they are not run as
  examples and need no `id`/`level`.
- The starting code has to end by itself. `kind=debug endless=true` is the
  exception: there the learner has to find out why it never stops.
- `kind=modify` is a working program with a different need
  ([ADR 0031](../adr/0031-from-following-to-planning.md)). It needs a `starter`,
  which has to run without an error and must not pass yet.
- `wording=own` says that the task leaves the words after a colon to the
  learner ("write in your own words why the line is wrong"). In the learner's own
  test cases a line on the screen is then compared up to its colon.
- `follows=<id>` names an earlier checked exercise. The editor starts from the
  learner's own solution of it, or from the reference if they looked at that.
  QA requires that the earlier reference does not pass here.
- `recalls="P7.o5"` names objectives of earlier chapters that an exercise or
  exam needs ([ADR 0038](../adr/0038-introduced-is-not-learned.md)). The text must
  not link to that chapter, and one of the hints must. The reader says at first
  only that earlier knowledge is needed; which one appears with the solution,
  after the task is solved, or after three attempts.
- A `solves=<id> alt="Ciklus nélkül"` block is a second right solution under a
  name of its own. QA runs it like an `_ok_` file; the reader shows it below the
  reference, and the solution text compares the two.

### Terminal sessions

A `terminal` block shows what the learner sees in Windows PowerShell
([ADR 0029](../adr/0029-work-in-the-learners-own-folder.md)):

````
```terminal id=t2 level=1 files="lakat.py=ex3" after=t1
> python lakat.py
A lakat nyitva
> git commit -m "Első változat"
[main (root-commit) …] Első változat
…
```
````

- A line that starts with `> ` is a command; the lines under it are its
  output. QA types the commands in and compares the output.
- `…` within a line matches anything, alone on a line any number of lines.
- `files` saves examples under a file name first. `start=<name>` runs
  `start/<name>.py`. `after` types the commands of an earlier block first.
- The session starts in an empty folder called `tanulas`; a path in the output
  is written as `…\tanulas`, because its start differs on every computer.
- It counts as an example: it needs `id` and `level`, and an `explain` block
  for the lines with commands.

### Exercises in the learner's own folder

`place=folder` on an `exercise`, `exam` or `project`: the learner works in
their own editor and terminal, then names the folder. The checks run on a copy.

- `checks/<check>.py` holds `check_*(folder)` functions. `folder` can `read`,
  list (`files`) and `run` a program, and call `git`; `need_repo` asks for a
  repository in the folder itself. The methods are in
  `engine/stacklab/lab/_folder.py`.
- The samples are scripts that fill the folder with `folder.write`,
  `folder.replace` and `folder.commit`: `<check>_ref.py` the reference,
  `<check>_wrong_*.py` and `<check>_ok_*.py` the others.
- `start=<name>` names `start/<name>.py`, which builds the folder the
  exercise starts from. The learner can ask for it on the page; the samples
  start from it too.

### Checks, predictions, visualisations and walkthroughs

- `check`: the options are a list; `[x]` marks a right option, `[ ]` a
  wrong one. The first line of an item is the option, the rest explains
  it. More than one `[x]` makes it a multiple-choice question. A
  `solution for=` block gives the detailed reasoning.
- `prediction id= for=<example>`: the learner writes what the example
  prints, then runs it. `lines=N` compares only the first N lines.
- `viz id= kind=sampling|tokenizer|jsonscan|bits|encoding|nextword|terminal|signature|grammar|numberline|parts|gitboard|caselab|probe|review|commits|filecursor|excclimb|clocks|jsonpath`:
  the parameters are a
  ```` ```json ```` block inside the directive; the rest of the body is
  the caption. The data is computed by `stacklab.viz` on the server, so the
  same code is unit-tested. `bits` is a row of switches: `width` (4, 8 or 16),
  `value`, `show` (any of `sum`, `hex`, `signed`, `count`), `targets`
  (`{"text": …, "value": …}`, numbers to set by hand), and `mask` with `op`
  for a second row and the result. `encoding` takes a text apart into
  characters, code points and bytes: `samples` (`{"label": …, "text": …}`),
  `write`, `read` (another code page reads the same bytes), `bits`, `names`.
  `nextword` lets the learner continue a sentence with the words a counted model
  allows: `sentences`, `context` (how many words it looks back) and `choose` (the
  learner sets that number). `terminal` is a pretended PowerShell: `cwd`, `dirs`,
  `files` (path and what the program in it prints) and `goals` (`text`, with
  `cwd`, `has`, `says` or `who` as the condition).
  `signature` shows which value of a typed call goes to which parameter:
  `samples` (`{"header": …, "call": …}`) and `goals` (`text`, with `got` for
  the expected values or `says` for a word of the problem). `grammar` measures a
  text against ABNF rules: `rules` (a list, the last one is the goal) and `samples`.
  On a `numberline` the learner marks the numbers a sentence allows: `first`,
  `last`, `items` (`{"text": …, "test": "3 <= n < 8", "why": …}`). In `parts`
  the learner gives a role to every marked part of a sentence: `roles` and
  `items` (`{"parts": [["text", "role"], ["text"]], "why": …}`); a part without
  a role is only shown. `gitboard` is a model of the three places of Git, with one
  text per file: `work`, `index`, `commits` (`{"id": …, "message": …, "files": …}`)
  and `goals`, met one after the other (`text`, with `status`, `commits`, `lost`,
  `work` or `ran` as the condition). `caselab` hides broken programs behind the
  learner's own test cases: `rule` and every `steps` of `broken` (with a `why`) list
  where a group starts and the answer from there (`[[0, "free"], [6, "paid"]]`),
  `first`, `last` and `unit` describe the input. `probe` has `items`, each a wrong
  calculation: `input`, the result `want`ed, and `steps` (`does`, `code` with `x` as
  the value of the step before, `value`); the faulty step also has `want`, and the
  item its `fixed` code. The tests run every `code` and compare the values.
  `review` puts a received function next to its request: `items` with `request`,
  `code` (a list of lines) and `needs` (`text`, the `lines` that decide about it,
  empty if there is none, `holds`, and a `call` with what it `got` and what the
  request `want`s). The tests run the calls here too.
  `filecursor` is one text file with its reading place, the text that waits in the
  memory, and the disk: `name`, `text`, `write` (the line the write button adds) and
  `goals` (`text`, with `met`: `nothing`, `emptied`, `added` or `waiting`). The tests
  give the same commands to a real file.
  `excclimb` is a fixed program of three levels. The reader sets what goes wrong
  and which `except` line stands at each level, and sees which lines ran, where the
  exception was raised and where it stopped. It has `goals` (`text`, with `met`:
  `row`, `file`, `hidden` or `honest`). The tests run all the programs it can make.
  `clocks` moves one moment over the clocks of several `places` (`name`, `zone`):
  `days` (`label`, `start` in UTC), `every` (minutes between two steps), `count` and
  `goals` (`text`, with `met`: `again`, `dates`, `closer` or `differs`). The values
  come from Python's `zoneinfo`; the tests reach every goal.
  `jsonpath` shows nested data (`value`, called `name`) as JSON text. The reader
  picks a value or types the way to it, and sees at each step what kind of value
  that is, or where Python would stop. It has `goals` (`text`, with `met`: `deep`,
  `none`, `missing` or `type`). The tests compare every step with Python.
  `commits` lets the reader put a piece of work together from six `pieces` with
  fixed ids (`net`, `shape`, `featureTest`, `feature`, `fixTest`, `fix`; each with
  `kind`, `title`, `text`, the test pieces also with `cases`). `code` lists the
  lines of the program with the pieces they need (`if: "shape&!feature"`). The
  tests run every state of the program and let Git say when a revert clashes.
- `walkthrough id= kind=request title=`: the steps are an ordered list;
  each item starts with a bold title, and a `✗` in the title marks a
  failure path. `kind=trace for=<example>` records a real run instead.

### A private pack

A private pack lives outside the repository. Its folder is named in
`config.local.toml` and holds the chapter folders, `glossary.yaml` and a
`registry.yaml` ([ADR 0028](../adr/0028-learning-path-of-small-steps.md)):

```yaml
schema: 1
pack: {id: U, hu: "Esettanulmány", en: "Case study", visibility: private, case_study: true}
chapters:
  - {id: U1, after: P11, target: v0.5, hu: "…", en: "…", prerequisites: [P11], competencies: [python], twins: [G1]}
route: {own-features: [U1]}        # optional: goals added to a station
introduces: {U1: [meth:choices]}   # optional: as in content/syllabus.yaml
```

`after` gives the place in the learning path. The chapter has no number, so a
link to it uses its title, and no public chapter may link to it.

### Concepts, worked examples, the ladder and threads (standard 2)

A **concept** explains one new idea in five labelled parts. `covers` lists
the syllabus constructs it explains:

```markdown
:::concept id=fo-for covers="for bi:range"
**Milyen problémát old meg?** Why it exists: the problem without it.

**Hogyan működik?** How it works, on a small example.

**Mire használjuk?** Real uses.

**Miről ismered fel?** What in the wording of a problem points to it, and how it
differs from the tool next to it.

**Mire figyelj?** Limits and common errors.
:::
```

A **worked** example shows the thinking from problem to program, with the
parts **A feladat**, **Terv**, **Megvalósítás** and **Ellenőrzés**. Code
blocks may follow any part.

Every **exercise** carries `ladder=try`, `ladder=guided`,
`ladder=independent` or `ladder=transfer`.

A **check** with `kind=choose` describes a need without naming the tool, and
asks which one fits. Its wrong options are tools that nearly work.

A **project** in a registry thread names it: `:::project id=pj1
thread=monitor builds_on="P3"`. The program at the end of the chapter is
in `projects/monitor.py`. The reader starts the project editor from the
learner's own latest version, or from the previous chapter's
`projects/monitor.py`.

The project text states what the program must do, not how to split it up
(ADR 0018); a possible design goes into its `:::hint` and `:::solution`
blocks. `check=<file>` is required. Its check file can call
`run_program("web01\n500\n")`, which runs the learner's whole program with
that keyboard input and returns what it prints. QA expects the check to pass
on `projects/<thread>.py` and to fail on the previous chapter's version.

### Placeholders

`TODO`, `TBD`, `FIXME` and "lorem ipsum" in prose are errors. A chapter
needs at least one heading and some text.

## `claims.yaml`

```yaml
claims:
  - id: c-int
    text: Python integers have arbitrary precision.
    evidence: []             # evidence types: ADR 0006
```

Every `:::claim` must have an entry here. An entry that no `:::claim` uses
is a warning.

## `situations/<name>.py`

A new situation ([ADR 0017](../adr/0017-new-situations.md)): a practical task
outside the chapters, with data drawn from a seed. The file sits in the pack
folder, next to the chapter folders. It runs in the same isolated process as
an example.

| Name | Meaning |
| --- | --- |
| `TITLE`, `TASK`, `WHY` | title, task text and explanation of the solution (Markdown, Hungarian) |
| `CHAPTER` | the chapter after which it opens |
| `OBJECTIVES` | full ids, `"P3.o2 P2.o4"`; at least one from its own chapter |
| `KIND` | `program` (default), `debug` or `read`; an objective with a `read` situation needs `writes: true` or `writes: false` in the front matter of its chapter ([ADR 0036](../adr/0036-reading-is-not-writing.md)) |
| `STARTER` | the code the learner starts from; may be missing |
| `DESCRIBED` | constructs not taught yet, `"meth:center"`; the task quotes their description in a `>` block, because reading it is the task |
| `SOLUTION` | the reference program; its output is the expected output |
| `MISTAKES` | at least two pairs of (explanation, wrong program) |
| `make(rng)` | the drawn values; `$name` in the texts and programs stands for them |
| `cases(rng, values)` | at least four cases; the learner sees the first |

A case is a dictionary: `stdin` (lines for `input()`), `values` (new values
for the starting variables of the program), `call` (an expression, such as
`"average(3, 4)"`; then only its value is compared, not what the program
prints), `raises` (with a `call`: the name of the exception the function has to
raise there, `"ValueError"`; a derived one is right too), `files` (name and text of the files in the folder, and `encodings` for those
that are not UTF-8). The files a program writes, changes or deletes are compared too,
and so is the text of a `SystemExit`, if the program stops itself.

In a `read` task the learner writes down what a program prints
([ADR 0024](../adr/0024-every-objective-can-be-reached.md)). `SOLUTION` is the
program shown, each program in `MISTAKES` prints a typical wrong answer, and
`cases` returns `[{}]`. The drawn values must change the output, so that a
later variant cannot be answered from memory.

`stacklab situations check` runs every situation with several seeds.

## `challenges/<name>.py`

A challenge ([ADR 0025](../adr/0025-problems-that-do-not-name-their-method.md)):
a problem that combines several chapters. The format is that of a situation,
with these differences:

- `OBJECTIVES` come from at least three chapters; `CHAPTER` is the last one;
- it has no `STARTER` and no `KIND`, and every case is a `stdin`;
- `MISTAKES` holds at least three programs;
- `HELP` is a list of three texts: a question, the parts, the tools;
- `TITLE` and `TASK` do not name a tool or a function;
- `WHY` contains "Miről ismerhető fel": how to recognise such a problem.

## The AST

Each node has these fields:

- `type`;
- optionally `attrs`, `text`, `children`;
- `line`, the 1-based source line, for block nodes.

| Node | Kind | Fields |
| --- | --- | --- |
| `document` | block | |
| `heading` | block | `level` |
| `paragraph` | block | |
| `bullet_list`, `ordered_list` | block | `start` |
| `list_item` | block | |
| `blockquote` | block | |
| `code` | block | `lang`, `params`, `text` |
| `table`, `table_head`, `table_body`, `table_row` | block | |
| `table_cell` | block | `header`, `align` |
| `thematic_break` | block | |
| `directive` | block | `name`, `params`, `unclosed`, `error` |
| `text` | inline | |
| `strong`, `emphasis` | inline | |
| `inline_code` | inline | |
| `link` | inline | `href` |
| `image` | inline | `src` |
| `term` | inline | `term`; the label is in `text` |
| `softbreak`, `hardbreak` | inline | |
| `raw_html` | | kept so the validator can report it |

To print a chapter's AST:

```
uv run stacklab content ast P1
```

## Two working programs

`:::compare id= of="ex1 ex2" names="Témánként egy ciklus | Egy szótár"` puts two
examples of the chapter side by side. Both have to work and to give the same
output. The text before the list is the task, the list holds the verdicts, and
the text after it appears when every row has been judged:

```
:::compare id=ke-hivasok of="ex1 ex2" names="Témánként egy ciklus | Egy szótár"
Válassz mind az öt sorban.

- **Átlátható** egyforma: miért …
- **Karbantartható** B: miért …
- **Megbízható** B: miért …

Mikor volna mégis a másik a jobb?
:::
```

The viewpoints are *átlátható, karbantartható, bővíthető, hatékony, megbízható*,
in this order; at least three are needed. A verdict is `A`, `B` or `egyforma`,
then a colon and the reason. The learner chooses first and sees the verdict and
the reason afterwards. Nothing is scored or stored
([ADR 0037](../adr/0037-judging-a-program-that-works.md)). A reason names something
that can be counted or tried: how many lines change, which input goes wrong, how
often the file is read.

## Trace tables

`:::trace id= for=<example> watch="i, osszeg" line=3 first="1 | 1"` asks the
learner for the values of the watched names after each time that line has run.
The right values come from a real run; `first=` (optional) gives the first row.
`qa run` wants 2 to 12 rows and a value for every name.
