# Content format

This is the contract between content packs and the engine
([ADR 0003](adr/0003-content-as-data.md)):

- `tanoda.core.parse` turns a chapter into a JSON AST;
- `tanoda content check` validates the AST against the rules below;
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
  ([ADR 0004](adr/0004-privacy-zones.md)).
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
:::code-ref path=engine/tanoda/registry.py symbol=_find_cycle sha256=<hash>
Cycle detection with three colours.
:::
```

- `symbol` is a Python function, class or assignment. Methods use dotted
  names (`Class.method`). Decorators belong to the span.
- `lines=10-24` works for any text file.
- The hash is the SHA-256 of the span's lines, with LF line endings. Get it
  with this command:

  ```
  uv run tanoda content ref --path engine/tanoda/registry.py --symbol _find_cycle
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

- Python blocks must compile, unless marked `runnable=false`.
- `expect=error` marks an example that must fail, for example to show an
  error message.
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
- `tanoda qa run <chapter>` runs every runnable block in a fresh, isolated
  interpreter (`python -I`), in an empty temporary folder, with a minimal
  environment and a timeout.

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
uv run tanoda content ast P1
```
