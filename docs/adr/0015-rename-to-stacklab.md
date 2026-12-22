# ADR 0015: The project is renamed to StackLab

- Status: Accepted
- Date: 2026-12-22

## Context

The project was called Tanoda until v0.3.0. The owner chose a new name,
StackLab, and asked for one consistent name in the code, the documentation
and on GitHub, without losing data or history.

The name is used in more places than the text shows: the Python package, the
command, launchers, environment variables, the folder of the local repository
identity, backup file names, browser settings, and an installed stable copy
that runs a release from before the rename.

## Decision

1. **One name everywhere it is current.** Package and command `stacklab`,
   `StackLab.cmd`, `scripts/stacklab.ps1`, `STACKLAB_*` variables,
   `.stacklab/`, and the display name StackLab.
2. **Records of the past are not rewritten.** Changelog entries up to v0.3.0,
   ADRs 0001-0014, release tags and commits say Tanoda. ADR file names stay,
   so links to them keep working.
3. **What the learner already has keeps working:**
   - the learner database keeps its file name until learner profiles give it
     a new place, so the data is migrated once, not twice;
   - `tanoda-*` backups are listed, sorted by age with the new ones, and can
     be restored;
   - browser settings are read under the old key when the new one is missing;
   - `stacklab learn` starts a v0.3.0 stable copy with that release's own
     command, `tanoda`.
4. **No alias for the old command or launcher.** There is one user, and two
   names for the same thing would have to be explained in every document.
5. **The GitHub repository is renamed, not recreated.** Its id, pull requests,
   releases and history stay. The visibility guard compares the recorded id,
   so it still proves that it is the same private repository.

## Alternatives considered

- *Changing only the display name.* Cheaper, but the learner studies this
  code as a case study, where two names for one system are confusing.
- *Renaming in the history as well.* It would change every commit id and
  break the references in pull requests, release notes and the casebook.

## Consequences

- The local folder of a checkout can have any name; nothing depends on it.
- The compatibility code is small and marked with this ADR. It can be removed
  when no `tanoda-*` backup and no v0.3.0 copy is left.
