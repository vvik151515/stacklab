# ADR 0027: The Python documentation on the learner's computer

- Status: Accepted
- Date: 2026-12-22

## Context

ADR 0011 planned an offline shelf of freely licensed documentation. The
chapters already hold the quoted sentences, but the page around a quote was
only on the web. Reading the official documentation is also a skill the
learner needs, and most of the cited pages belong to it.

## Decision

1. **The Python 3.12 documentation, in its official archive.** The PSF licence
   allows the copy; the licence text stays in it. It covers most citations.
2. **Only when the learner asks.** The download starts from the profile page or
   with `stacklab docs download`. Nothing checks for a newer one. Everything
   works without it, as before.
3. **Not in the repository.** The copy belongs to the user-data folder, shared by the
   profiles. It is not part of a profile's backup or export.
4. **One file, read in place.** The archive is repacked without the pictures
   made for social media, which are most of its size, and without the page sources.
   The pages are served from the file, so a harmful path in an archive has no effect.
5. **The pages are isolated.** They run scripts of their own. The `sandbox` policy
   gives them another origin, so they cannot reach the learner's data, and the
   same policy stops the visit counter built into the pages. In return the pages
   forget their colour setting; they follow the system's.
6. **The web address stays visible** next to the local link, because the copy
   may be older than the page.

## Consequences

- `shelf.py` is one more module that may open a connection
  ([network.md](../guide/network.md), `tests/test_offline.py`).
- When the chapters move to another Python version, `DOCS` in `shelf.py` moves
  with them.
- The other sources have licences of their own. The RFCs can come next; the
  rest stays a link with the quoted sentence.
