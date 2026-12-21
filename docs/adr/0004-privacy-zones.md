# ADR 0004: Privacy zones and publish guards

- Status: Accepted
- Date: 2026-12-21

## Context

The repository must be fit for publication at any time, even while it is
private. Course material draws on a private project, and that project's source
code, raw model calls and measurements must not be published. The learner's
own data must not be published either: notes, progress, practice history and
personal databases.

## Decision

1. **Three zones, separated by location.**

   | Zone | Location | Content |
   | --- | --- | --- |
   | Repository | `python_training/` | engine, public packs, MiniAgent, docs, tests |
   | Private content | `<TANULAS_ROOT>/private/` | private packs, excerpts of private code and measurements |
   | Learner data | `<TANULAS_ROOT>/userdata/` | progress DB, notes, saved code, logs |

   The private zones are siblings of the repository, not subfolders, so
   `git add` cannot reach them. The local config (`config.local.toml`, also
   outside the repository) points to them. The loader refuses any private pack
   or userdata path that resolves inside the repository.

2. **Automated publish guards** (`tanoda.privacy.scan`).
   - **Where they run:** the pre-commit hook (staged content), the pre-push
     hook (every blob and commit message in history) and CI.
   - **Generic rules (published):**
     - absolute local paths;
     - tokens and keys, private keys, hard-coded secrets;
     - e-mail addresses, except GitHub noreply and documentation domains;
     - raw model-call records;
     - SQLite content and forbidden file types;
     - files over 5 MB;
     - top-level entries outside an allow-list.
   - **Local rules (private):** an optional JSON file in the private zone
     holds patterns that are themselves private, such as distinctive
     identifiers of the private code base. They run locally only.
   - **Suppression:** one line at a time, with a mandatory reason, and always
     reported.

3. **Visibility guard.** See [ADR 0005](0005-github-plan-and-free-workflow.md)
   and `tanoda.gh.repo_check`. A push requires *authenticated* proof that the
   repository is private, checked against the recorded repository id.

4. **Sample data.** Public demos use synthetic data written for the purpose.
   A specific private excerpt may become public only with the learner's
   explicit approval. That approval is recorded in `publish_allowlist.yaml`
   with the source hash and date.

5. **Identity.** Commits use the GitHub noreply address, set in this
   repository's local git config only. The author name and the full history
   are reviewed in the pre-publication audit.

## Alternatives considered

- **A `.gitignore` alone.** Rejected: it does not stop `git add -f`, files
  copied in under a new name, or secrets pasted into tracked files. We keep
  it as a second safety net only.
- **Encrypting private material inside the repository.** Rejected: it raises
  key-management risk and keeps encrypted history forever.

## Consequences

- A history rewrite is painful, so the guards are in place from the first
  commit.
- CI cannot see private packs. Their QA runs locally, and only aggregate
  results (counts, hashes) may enter the repository.
- Before the repository is made public, a full audit of files, history and CI
  logs is a separate milestone and the learner's decision.
