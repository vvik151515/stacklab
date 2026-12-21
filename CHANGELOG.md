# Changelog

All notable changes to this project are documented here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/).

## [Unreleased]

### Added
- Concept, original requirements and the approved implementation plan
  (`docs/concept/`).
- ADRs 0001–0006: decision records, technology stack, content as data, privacy
  zones, GitHub plan and a workflow without paid features, and the evidence
  model.
- Authenticated repository visibility guard (`tanoda.gh.repo_check`). It
  requires HTTP 200, `private: true`, `visibility: "private"`, a matching
  identity and the recorded repository id.
- Publish guard (`tanoda.privacy.scan`) for staged content, tracked files and
  the full history, including commit messages and authors.
- Git hooks:
  - pre-commit: privacy scan;
  - pre-push: `main` block with a one-time bootstrap exception, visibility
    check, history scan and local gate.
- Curriculum registry with all 73 planned units, 12 completion dimensions with
  `required_from`, computed states, milestone gates and a generated status
  report.
- `tanoda` CLI: `status`, `registry check|report|gate`, `repo-check`,
  `privacy-scan`.
- Local quality gate (`scripts/check.ps1`) and GitHub Actions CI.
