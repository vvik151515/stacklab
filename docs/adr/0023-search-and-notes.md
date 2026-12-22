# ADR 0023: Search and notes in the reader

- Status: Accepted
- Date: 2026-12-22

## Context

Ten chapters are too long to page through for one definition. The learner
also had no place for their own words: the section rating (ADR 0014) speaks
to the author, not to the learner.

## Decision

1. **Search with SQLite FTS5, in memory.** The index is built from the parsed
   chapters and rebuilt when a file changes. No new dependency, no index file.
2. **Hungarian without a stemmer.** Accents are ignored, and the beginning of
   a word is enough. If nothing is found, a word may lose its ending
   ("kulcsokról" finds "kulcs"), and the page says that the results are only
   similar. This is a rule a learner can read in twenty lines.
3. **Search does not spoil.** Hints, solutions, check questions, starter code
   and expected outputs are not indexed.
4. **One place to search.** Ctrl+K or the search button works on every page.
   Order: own notes, the term the query names, then relevance.
5. **A note belongs to a section and may quote it.** The quote is stored as
   text with its occurrence number, not as a position in the page. The reader
   finds it again after the chapter changed elsewhere; if the sentence itself
   changed, the note stays and says so.
6. **Highlights are drawn by the browser** (CSS Custom Highlight API), so the
   page's elements stay untouched. Where it is missing, the notes still work.
7. **Notes are learner data.** They are in the profile, in its backups and in
   the exported file. Starting a chapter again keeps them; only a clean slate
   removes them. They do not count in any estimate.

## Alternatives

- **A Hungarian stemmer (Snowball, Hunspell).** Better with irregular words,
  but it is another dependency, and the terms of ten chapters did not need it.
- **Vector search.** It needs a model, which ADR 0010 excludes.
- **Notes in files (Markdown).** Easy to edit elsewhere, but they would need
  their own backup and profile handling. The notes page exports Markdown.

## Consequences

- A search from a later chapter can show a term the learner has not reached;
  the result names its chapter.
- Colours, tags and bookmarks for highlights are left out until a learner
  misses them.
