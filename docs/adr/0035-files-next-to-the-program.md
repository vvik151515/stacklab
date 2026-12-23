# ADR 0035: Files next to the program

Date: 2026-12-23. Status: accepted.

## Context

From chapter 20 on, programs read and write files. In the reader a program ran
in an empty folder that disappeared with it, so the learner saw neither what
the program had read nor what it had left behind. A file is exactly the part
one has to look into when the result is wrong.

## Decision

- **A chapter puts a file next to a program with a `file` block.** The reader
  shows it above the code. The learner may rewrite it, because a program that
  reads a file is tried out by changing the file.
- **After a run the reader shows what changed in the folder:** new, changed and
  deleted files, with their content and size.
- **Bytes stay as they are.** The encoding and the line ending are part of the
  block. Nothing converts them on the way, so an example about them shows the
  same on every computer.
- **QA compares the written files** with the ones the chapter shows, and
  situations compare them with those of the reference program.
- **Checks bring their own files** (`with_files`). A program that only fits the
  shown file does not pass.

## Alternatives

- **Only work in the learner's own folder** (ADR 0029). It stays, for whole
  programs. For a two-line example the way there and back is longer than the
  example.
- **Files in the chapter's `data/` folder.** They stay for recorded measurements.
  Their content is not in the text, so neither the reader nor the author sees
  it next to the code.

## Consequences

- The folder still disappears after a run. A program that should find its earlier
  result needs a folder of its own, and the chapter says so.
- At most twelve files are shown, each up to 20 000 characters.
