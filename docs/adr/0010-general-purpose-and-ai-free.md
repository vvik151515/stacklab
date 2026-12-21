# ADR 0010: A general-purpose, anonymous system that runs without AI

- Status: accepted
- Date: 2026-12-21

## Context

The owner set two principles for the whole project:

1. **Anonymity.** Tanoda is a general-purpose learning system. No employer,
   job advertisement, personal goal, private data or other identifying
   detail may appear in code, documentation, content, user interfaces,
   exports or Git history. Competencies are described as general industry
   knowledge.
2. **No AI at run time.** Tanoda is conventional interactive learning
   software. It needs no AI model, model download, training, external AI
   service or dedicated graphics card, and it works offline on an ordinary
   computer. AI is used only to develop Tanoda and to draft and check its
   content.

An audit of the tree at the time found these identifying details:

- a personal career paragraph in both READMEs;
- a named target role in the requirements and the competency file;
- the hosting account name in the README, ADR 0005 and `.tanoda/repo.json`;
- the private case-study project's name in the registry and config examples.

## Decision

**Anonymity:**

- Public text describes the learner and the maintainer in neutral terms.
  The competency map is a curriculum map, not a job profile.
- The private case-study project is called "the agent case study" in public
  material. Its real name and paths live only in local configuration.
- The repository identity that the visibility guard pins (account,
  repository, id) moves to `.tanoda/local/repo.json`, which is not tracked.
  `.tanoda/repo.example.json` shows the format.
- Local privacy rules can be scoped to `tree`. Such a rule checks the
  current tree, staged content and new commit messages, but not older
  history. The account name and the private project name are tree-scoped
  local rules. Older commits are an audit question, not a push blocker.
- Commit authorship uses the hosting provider's noreply address, as the
  owner decided. The account that hosts the repository is visible to anyone
  who can see the repository; that cannot be removed by editing files.

**No AI at run time:**

- No runtime dependency on a model, a model file, an inference server, a
  GPU or an external AI API. The reader, code lab, checks, assessment and
  personalisation use only conventional code ([ADR 0011](0011-adaptive-learning.md)).
- The AI tutor (former module M15) is removed from the plan. M15 becomes
  the adaptive-learning module.
- AI chapters teach how models work with:
  - recorded data from real runs (copies with hashes);
  - small, transparent simulations in plain code, such as softmax,
    sampling, a toy tokenizer or a bigram counter. They run instantly on a
    CPU and need no download.
- Optional labs that would start a real model are not part of the core.
  Activating one would be a separate owner decision.

## Consequences

- A test keeps the repository identity file untracked. The tree-scoped
  rules stop identifying details from being added again.
- Older commits still contain the earlier README paragraph and the account
  name. Removing them needs a history rewrite and a force push to `main`,
  which is a separate owner decision.
- `tests/test_no_ai_runtime.py` fails if `pyproject.toml` or `uv.lock`
  contains a package that loads, runs, trains or calls AI models.
