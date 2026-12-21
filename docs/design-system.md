# Design system

The web app is built for long study sessions, so it is designed as an
**engineering notebook**: quiet paper, blue ink for what the learner does,
red pencil for errors and misconceptions, and a margin where every claim
shows its evidence. The tokens live in `web/src/styles/tokens.css`.

## Colour

| Token | Light | Use |
| --- | --- | --- |
| `--paper` | `#f4f5f1` | page background |
| `--sheet` | `#fbfbf9` | cards, code cells, boxes |
| `--ink` | `#1e242b` | text |
| `--graphite` | `#5b6670` | secondary text, captions |
| `--rule` | `#d9ded9` | hairlines, borders |
| `--blue` | `#2b44a8` | actions, links, the learner's own marks |
| `--red` | `#b3261e` | errors, failed checks, misconceptions |
| `--green` | `#2f7d5b` | a real run, passed checks |
| `--ochre` | `#8a5a00` | recorded or measured data |
| `--violet` | `#6e4ba0` | simulations and code from a source repository |

The green, ochre and violet badges say *where a figure's data comes from*
(a real run, a recording, a simulation). They are information, not
decoration, and keep the same meaning everywhere. Every colour has a dark
theme counterpart; `?tema=vilagos` or `?tema=sotet` forces one, for
screenshots.

## Type

- **Literata** for reading text, at 18 px, line height 1.72, measure 40 rem.
- **Atkinson Hyperlegible** for the interface: labels, buttons, captions.
- **JetBrains Mono** for code, with ligatures off so `->` and `>=` look
  the way they are typed.
- Scale: ratio 1.25 from the reading size. Sentence case everywhere; no
  all-caps labels.

All fonts are bundled (`@fontsource`), so the app works offline.

## Layout

```
┌──┬──────────┬────────────────────────────┬──────────────┐
│ra│ contents │ reading column (40 rem)    │ evidence     │
│il│ 1 …      │ text, code cells, figures, │ margin:      │
│  │ 2 …      │ exercises, quizzes         │ claim stamps │
└──┴──────────┴────────────────────────────┴──────────────┘
```

- The section numbers in the contents also stand at the left of each
  heading, so a reference like "8. rész" can be followed on screen and in
  the Word export.
- Below 1280 px the evidence margin folds into the text; below 900 px the
  contents collapse behind a button and the rail moves to the top.
- Text is left-aligned. Tables scroll sideways on narrow screens.

## Principles

1. **The margin is the signature.** One distinctive element: claims carry a
   stamp in the margin that opens the evidence (source excerpt, measured
   data, a run or the code). Everything else stays quiet.
2. **Feedback explains.** A failed check says what was expected and why; a
   wrong quiz option explains itself; an exception gets a plain-language
   explanation. Feedback never just says "wrong".
3. **Motion answers the learner.** No decorative animation. Steps move only
   when the learner plays or steps them; `prefers-reduced-motion` is
   respected.
4. **Honest labels.** Status says what was actually checked ("Gépi
   ellenőrzés: 17 / 17 szempont rendben"), and a figure says whether it
   shows a real run or a simulation.
5. **Keyboard first.** Ctrl+Enter runs code, arrow keys step a trace,
   Ctrl+K jumps anywhere; focus is always visible.
