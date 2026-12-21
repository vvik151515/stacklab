# Rules for development sessions (Claude and humans)

Read `docs/dev/STATUS.md` first. It says what is done, what was verified, and
the exact next step.

## Hard constraints

- **Read-only sources.** The private project's source checkout and evaluation
  data are read-only. Never modify them, and never start a model. The
  project's user-data folder is never read at all. Their local paths are in
  the local config outside the repository, not in this repository.
- **Measurement data.** Use copies only, and record each copy's source path
  and sha256 in the private zone.
- **Network.** The app server binds to `127.0.0.1` only. Normal learning must
  work offline after installation.
- **Separate decisions, always the learner's:**
  - paid services or cloud resources;
  - repository visibility or a license;
  - installing Terraform, kind or `gh`;
  - enabling Docker Desktop's Kubernetes;
  - activating the AI tutor.
- **Docker Desktop** may be used, but tell the learner **before starting it**.
  Every core learning function must also work without Docker.
- **Git.** Commit and push are allowed to this repository only. The commit
  e-mail is the noreply address, set in the *local* repo config. Never change
  the global git config.

## Privacy (ADR 0004)

- Only shareable material goes into the repository. Private packs, learner
  data, local config, raw model calls and private source code stay outside it.
- Never weaken a guard to make a commit pass. Fix the content, or add a
  one-line suppression with a reason and mention it in the PR.
- Demos use synthetic or explicitly approved sample data.

## Verification (ADR 0006)

- The status "verified" needs at least one AI-independent piece of evidence
  that bears on the claim. Two agreeing AI answers are not enough.
- Run every example you claim works. Report test failures with their output.
  Never claim done without evidence.

## Process (docs/dev/WORKFLOW.md)

- Work in small commits on a branch, run `scripts\check.ps1`, open a PR and
  merge after green checks.
- No direct pushes to `main`. The one-time bootstrap push is done.
- At the end of every work unit, update `docs/dev/STATUS.md`
  (Következő lépés), `docs/dev/SESSION_LOG.md` and `CHANGELOG.md`.
- Raise `tanoda.FEATURE_LEVEL` only when that milestone's features really
  work end to end.
