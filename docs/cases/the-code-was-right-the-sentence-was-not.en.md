# The code was right, the sentence was not

[Magyarul](the-code-was-right-the-sentence-was-not.md)

**Symptom.** Two mistakes came through every automatic check:

- In chapter 2 the solution divided by `1024 ** 3`, correctly. The sentence below
  it said that the result was `1024 ** 3` *times* the value.
- In chapter 3 the model solution looked for errors in a log with
  `" ERROR " in sor`. It raised an alarm for this line:

```text
2026-12-22 03:14:07 INFO previous ERROR resolved
```

**Cause.** The first is a gap that cannot be closed by running anything: a program
does not know what is written about it. In the second, the example was run, and
its output was compared with the text. Both contained the same mistake, so they
agreed.

**The fix.** The level is now cut out by its position in the line. The old solution
was kept among the known wrong ones, so the check has to refuse it from now on. The
question "does the text do the same calculation as the code?" went onto the
reading list for every new chapter.

**What it says beyond this project.** An automatic check answers the question it
was given. "Every example runs" is worth having, and it is not the same as "every
statement is true". The list of what only a reader can find has to be written down
as well; otherwise the green result is read as more than it is.

*Fix: `f50193b`, reading list: [development guide](../engineering/development.md#hibából-őr) (in Hungarian)*
