# ADR 0010: A general-purpose, anonymous system that runs without AI

[Magyarul](0010-general-purpose-and-ai-free.md)

- Status: accepted; [ADR 0039](0039-the-projects-own-story-is-public.md) narrowed the
  anonymity: the project's professional origin may be told
- Date: 2026-12-21

## Context

The owner set two principles for the whole project:

1. **Anonymous content.** Tanoda is a general-purpose learning system. No
   employer, company name, job advertisement, personal motivation,
   workplace information or other private data may appear in the source
   code, the program, documentation, content, test data or exports, nor in
   the content of older commits. Competencies are described as general
   industry knowledge that anyone can use. The maintainer's own identity is
   not hidden: the GitHub account, the author name and the noreply address
   stay visible, so the project can serve as a professional reference.
2. **No AI at run time.** Tanoda is conventional interactive learning
   software. It needs no AI model, model download, training, external AI
   service or dedicated graphics card, and it works offline on an ordinary
   computer. AI is used only to develop Tanoda and to draft and check its
   content.

An audit found:

- a sentence about personal motivation in both READMEs;
- one specific job title as the goal in the requirements and the
  competency file;
- the learner's background and studies in two early planning documents
  that were later removed from the tree;
- the private case-study project's name in the registry and config examples.

## Decision

**Anonymity:**

- Public text describes the learner and the maintainer in neutral terms.
  The competency map is a curriculum map, not a job profile.
- The private case-study project is called "the agent case study" in public
  material. Its real name and paths live only in local configuration.
- The repository identity that the visibility guard pins (account,
  repository, id) is local configuration. It moves to the untracked
  `.tanoda/local/repo.json`; `.tanoda/repo.example.json` shows the format.
- Local privacy rules can be scoped to `tree`. Such a rule checks the
  current tree, staged content and new commit messages, but not older
  history. The private project's name is a tree-scoped rule. Personal
  profile phrases are a rule for the whole history.
- Older commits with private content are rewritten once, keeping authors,
  dates and the final tree. Authorship itself is not private.

**No AI at run time:**

- No runtime dependency on a model, a model file, an inference server, a
  GPU or an external AI API. The reader, code lab, checks, assessment and
  personalisation use only conventional code ([ADR 0011](0011-adaptive-learning.en.md)).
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
- The history rewrite cannot reach copies that the hosting service keeps
  for closed pull requests (`refs/pull/*`). Only the provider's support can
  remove them.
- `tests/test_no_ai_runtime.py` fails if `pyproject.toml` or `uv.lock`
  contains a package that loads, runs, trains or calls AI models.
