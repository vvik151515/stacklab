# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versioning:
[SemVer](https://semver.org/).

## [Unreleased]

### Added
- Curriculum registry with 73 planned units and 12 completion dimensions.
  Completion is computed, and milestone gates require only the features that
  exist by then. A status report is generated.
- `tanoda` CLI: `status`, `registry check|report|gate`, `repo-check`,
  `privacy-scan`.
- Authenticated repository visibility check, run before every push and in CI.
- Privacy scanner for staged content, commit messages, tracked files and the
  full history.
- Git hooks (`pre-commit`, `commit-msg`, `pre-push`), a local quality gate
  and GitHub Actions CI.
- Requirements, architecture, roadmap, development guide, ADRs 0001–0006.

### Changed
- Bump `actions/checkout` and `actions/setup-python` to v7.

### Fixed
- The history scan rejected GitHub's own addresses in Dependabot commits.

### Notes
- 2026-12-21: AI co-author trailers were removed from the first ten commit
  messages, with a one-time, message-only rewrite of `main`. Trees, authors
  and dates are unchanged.
