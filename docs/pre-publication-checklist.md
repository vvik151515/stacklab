# Before the repository is made public

The repository is private. Making it public, and choosing a license, are the
owner's decisions. Before that happens, every item below is checked again.

- **History scan.** `uv run stacklab privacy-scan --history` reports no findings,
  with the local rules loaded.
- **Pull-request copies.** GitHub keeps the head commit of every closed pull
  request under `refs/pull/<n>/head`, and these refs cannot be changed by a
  push. The heads of pull requests #1–#8 predate the content rewrite of
  2026-12-21 and still hold the older versions of the rewritten files. Before
  publication, ask GitHub Support to remove those refs, or publish a fresh
  repository that contains only the rewritten history.
- **Dependabot branches.** Pull requests #1 and #2 were opened by Dependabot
  and closed. Their refs are covered by the previous item.
- **Private pack.** No file from the private pack, the learner data folder or
  the local configuration is tracked (`git ls-files` against the privacy
  rules).
- **Content anonymity.** No employer, company name, job advertisement,
  personal motivation or workplace information appears in code, documents,
  content, test data or exports ([ADR 0010](adr/0010-general-purpose-and-ai-free.md)).
- **License.** A license file is chosen and added.
- **Visibility guard.** The `repo-check` step of the pre-push hook expects a
  private repository. It must be changed in the same pull request that
  prepares publication.
