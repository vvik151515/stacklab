# Design system

StackLab is named after two things: the stack, where each frame rests on the
ones below it, and the lab, where things are tried out and checked. The look
follows from the first. **Knowledge is a stack built from the bottom up, and
amber marks the frame on top**: the place where the learner is now. The rest
is quiet, because the app is built for long study sessions. The tokens live
in `web/src/styles/tokens.css`.

## Mark

An S made of two stacked frames. The upper, amber one is the frame that was
just put on top. The files are `web/public/favicon.svg`,
`docs/img/stacklab-vilagos.svg` and `docs/img/stacklab-sotet.svg` (for light
and dark backgrounds); in the app it is the `Mark` icon. The name is written
StackLab, in Archivo Bold at 118% width.

## Colour

| Token | Light | Use |
| --- | --- | --- |
| `--ground` | `#eaf0f2` | page background |
| `--sheet` | `#fdfefe` | cards, code cells, boxes |
| `--ink` | `#10242e` | text |
| `--graphite` | `#4a606b` | secondary text, captions |
| `--rule` | `#cfdade` | hairlines, borders |
| `--petrol` | `#0b5a75` | actions, links, the learner's own marks |
| `--amber` | `#f5a800` | "you are here": the current stage, the section being read, continuing |
| `--red` | `#b3261e` | errors, failed checks, misconceptions |
| `--green` | `#22704d` | a real run, passed checks |
| `--ochre` | `#855600` | recorded or measured data |
| `--violet` | `#66469a` | simulations and code from a source repository |

Amber is always a surface or a bar, never a text colour, and it means one
thing only, so it stays noticeable. Text on amber uses `--on-amber`.

The green, ochre and violet badges say *where a figure's data comes from*
(a real run, a recording, a simulation). They are information, not
decoration, and keep the same meaning everywhere. Every colour has a dark
theme counterpart; `?tema=vilagos` or `?tema=sotet` forces one, for
screenshots.

## Type

- **Literata** for reading text, at 18 px, line height 1.72, measure 40 rem.
- **Archivo** (variable, weight and width) for headings and the interface.
  Headings are set slightly wider (112%), which sets them apart from labels
  without another typeface.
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

1. **The stack shows where you are.** The overview draws the learning path as
   a stack of its stages, the first at the bottom.
2. **The margin shows the evidence.** Claims carry a stamp in the margin that
   opens it (source excerpt, measured data, a run or the code).
3. **Feedback explains.** A failed check says what was expected and why; a
   wrong quiz option explains itself; an exception gets a plain-language
   explanation. Feedback never just says "wrong".
4. **Motion answers the learner.** No decorative animation. Steps move only
   when the learner plays or steps them; `prefers-reduced-motion` is
   respected.
5. **Honest labels.** Status says what was actually checked ("Gépi
   ellenőrzés: 17 / 17 szempont rendben"), and a figure says whether it
   shows a real run or a simulation.
6. **Keyboard first.** Ctrl+Enter runs code, arrow keys step a trace,
   Ctrl+K searches and jumps anywhere; focus is always visible.
7. **Amber is the learner's.** Where they are now, and what they marked or
   wrote themselves.
