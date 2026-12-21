# Chapter standard (standard 1)

Every chapter in every pack follows this standard. It turns the owner's
requirements ([requirements](requirements.md), "Chapter content") into
elements that `tanoda content check` can verify. The decision is recorded
in [ADR 0009](adr/0009-chapter-standard.md). The syntax of each element is
in the [content format](content-format.md).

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
| 5 | Figures | `:::figure id src alt` (static), `:::viz` (interactive) | at least one figure; file exists; `alt` text present | `figures` |
| 6 | Graded, runnable examples | ` ```python id=… level=… ` | at least 3 runnable examples, at least 2 levels, levels never decrease | `code_examples` |
| 7 | Line-by-line explanation | `:::explain for=<example id>` with items `L3:` or `L3-5:` | every non-blank, non-comment line of every runnable example is covered | `line_explanations` |
| 8 | Programming and debugging exercises | `:::exercise id kind=program\|debug\|predict\|parsons\|design` | at least one `program` and one `debug`; each has a hint and a solution | `exercises` |
| 9 | Real sysadmin and enterprise examples | `:::practice id kind=sysadmin\|enterprise` | at least one | `practice_examples` |
| 10 | Analysis of the agent project and Tanoda | `:::case` and `:::code-ref` | if the registry entry lists `cases`: at least one; U and T chapters: at least one `code-ref` | `case_analysis` |
| 11 | Alternatives, with trade-offs | `:::alternatives id` containing a table | at least one, with a table | `alternatives` |
| 12 | Typical errors and misconceptions | `:::misconception id` | at least two | `misconceptions` |
| 13 | Self-check questions | `:::check id` | at least five, each with a solution | `quiz_exam` |
| 14 | Exam tasks | `:::exam id` | at least one, with a solution | `quiz_exam` |
| 15 | Detailed solutions | `:::solution for=<id>` | every exercise, check and exam has one; at least 2 lines of text | `solutions` |
| 16 | Projects that build on earlier chapters | `:::project id builds_on="P1 P2"` | where present: `builds_on` are earlier chapters (registry target) | `projects` |
| 17 | Summary | `:::summary` | present | `theory` |
| 18 | Usable without an AI assistant | hints and solutions in the chapter; sources stored offline | no instruction to ask an AI; every claim has AI-independent evidence, and `external-doc` evidence carries an excerpt and its hash | `self_study`, `source_verification` |

## Evidence in `claims.yaml` (standard 1)

The evidence types come from [ADR 0006](adr/0006-evidence-model.md). Each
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

## Exemptions

An element that does not apply is listed in the front matter with a reason:

```yaml
exempt:
  figures: "A purely textual topic; the comparison table carries the structure."
```

`tanoda content check` reports every exemption. The independent review
judges whether it is justified. An exemption needs a reason.

## The template

`content/templates/chapter.md` contains every element in order. A new
chapter starts as a copy of it.
