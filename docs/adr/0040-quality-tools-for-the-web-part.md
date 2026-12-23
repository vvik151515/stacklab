# ADR 0040: Quality tools for the web part, and pages that load when needed

Date: 2026-12-23. Status: accepted.

## Context

The web part has grown to a hundred files. Until now only the type checker looked
at it, and Python tests ran those of its modules that need no browser. Nobody
checked the components: what a click records, what happens to a late answer, where
the focus goes. It was also one file of 873 kB, read whole before the first page
appeared.

## Decision

- **Lint: Biome.** The usual choice would be ESLint with `typescript-eslint`. That
  accepts TypeScript below 6.1, and this project builds with TypeScript 7. Biome
  brings its own parser, so it does not hold the compiler back. It is one program
  without plugins, and it knows the rules that matter here: the dependencies of
  React hooks, and accessibility.
- A rule that does not fit the program is turned off in `biome.json`. An exception
  in one place is written there, with its reason. The formatter is not used.
- **Tests: Vitest with Testing Library, in jsdom.** They look for what a learner
  sees (a button, a label, a sentence), not for how a component is built.
- **The data of the tests comes from the engine.** `tests/test_web_data.py` makes a
  chapter tree and a recorded run with the real parser and tracer, and fails when
  the files kept for the web tests differ. The two sides cannot drift apart.
- **Each page is fetched when it is first opened**, and so is the code editor. An
  error in a page stays in that page. A page left open over an update asks for parts
  that are gone; the server answers 404, and the page loads itself again, once.

## Consequences

- The first page needs 257 kB instead of 873 kB.
- Lint and tests are steps of the local gate, and of the reference workflow.
- The packages are development tools: none of them gets into the built page.
- The first run found a figure that could be used only with a mouse.
