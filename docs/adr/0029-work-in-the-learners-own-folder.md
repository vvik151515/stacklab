# ADR 0029: Work in the learner's own folder and terminal

- Status: Accepted
- Date: 2026-12-22

## Context

From chapter 12 on the learner uses an editor, a terminal and Git, as they will
at work. The app could check only code typed into its own editor. A chapter
about the terminal also shows commands and their output, and nothing confirmed
that these are still right.

## Decision

1. **A `terminal` block is replayed.** QA types its commands into PowerShell in
   an empty folder and compares the output. `…` marks what differs from
   computer to computer. Git gets a made-up name and fixed dates.
2. **An exercise can be done in a folder** (`place=folder`). The learner names
   the folder, the app copies it, and the checks run on the copy. The original
   never changes, and an environment such as `.venv` is not copied.
3. **The app writes into the learner's folder in one case only:** when they ask
   for the starting folder of an exercise, and the folder is new or empty.
4. **The samples are scripts.** The reference solution, the known-wrong ones and
   the starting folder are small Python scripts that write files and make
   commits, so QA tests a folder exercise the same way as any other.
5. **It counts like any other exercise,** because an automatic check decides.
   It does not come back as "write it again" (ADR 0026): the old solution is in
   the learner's folder, not in the app.

## Consequences

- The chapters show Windows PowerShell. The Linux chapters will need a second
  kind of terminal; that depends on the owner's decision about WSL.
- QA of these chapters needs Windows and Git. Learning needs Git only from the
  Git chapter on.
- The path of the folder is saved with the learner's answers, on their own
  computer.
- The checks run the learner's program with the learner's permissions, as the
  terminal does.
