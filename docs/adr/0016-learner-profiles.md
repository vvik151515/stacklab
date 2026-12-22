# ADR 0016: Learner profiles

- Status: Accepted
- Date: 2026-12-22

## Context

Until v0.3.0 there was one learner database for the whole installation. Now
several people should be able to use the program, each with their own
progress, knowledge level, solutions, projects and learning path. A profile
must survive a move to another computer. The learner must also be able to
start again: one exercise, one chapter, the knowledge profile, or everything.

## Decision

1. **One folder per learner**, `<userdata>/profiles/<id>/`, with
   `profile.json`, `learner.sqlite` and the backups of that database. The id
   is random; the name is only data, so it never becomes a path and can be
   changed.
2. **The page names the learner.** Every request carries the profile id in a
   header, next to the session token. The server keeps no "current user", so
   two browser tabs can serve two learners. Without a known profile, the
   server answers 428 and the page asks who is learning.
3. **The question comes once per start** of the program. The last used
   profile is first in the list and has the focus.
4. **Profiles separate, they do not protect.** There is no password. Whoever
   can use the computer account can read the files, and a password prompt
   would suggest otherwise. The start screen says so.
5. **Moving:** `export` writes one `.stacklab` file, a ZIP with a manifest
   (format, version, SHA-256) and the database. `import` always makes a new
   profile. It copies the rows of the known tables into an empty database
   with the current schema, and never opens the received file as the live
   one. A plain backup file can be imported the same way.
6. **Starting again** deletes the rows in the scope, after a backup that can
   be restored from the same page:

   | Scope | Answers, results, hints | Code | Bookmark | Own assessments |
   | --- | --- | --- | --- | --- |
   | exercise | of the exercise | of the exercise | kept | kept |
   | chapter | of the chapter | of the chapter | of the chapter | kept |
   | knowledge profile | all | kept | kept | kept |
   | everything | all | all | all | all |

   The learner's own assessments describe the material, not the learner, so
   only the last scope removes them.
7. **Deleting a profile sets it aside.** It can be brought back from the
   start screen until it is removed for good there.
8. **Existing data becomes the first profile.** At the first start, the
   database of v0.3.0 is copied, with its backups, into a profile called
   "Első tanuló". The old file is not changed.

## Alternatives considered

- *One database with a learner column.* Every query would need the filter,
  and one forgotten filter would mix two learners. Export, backup and
  deletion would have to pick rows instead of taking a file.
- *A current profile stored on the server.* Simpler requests, but choosing a
  learner in one tab would silently change whose data the other tab writes.
- *Merging on import.* Two histories of the same exercise have no correct
  order. A second profile is clear, and nothing is lost.

## Consequences

- Backups belong to a profile: `stacklab backup` takes `--profile` when there
  are several.
- Browser settings (theme, font size) stay per browser, not per learner.
