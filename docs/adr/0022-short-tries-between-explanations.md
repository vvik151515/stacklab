# ADR 0022: Short tries between explanations

- Status: Accepted
- Date: 2026-12-22

## Context

The ladder of ADR 0012 puts all exercises at the end of a chapter. In the
first two chapters a beginner read ten to sixteen examples and all the
concepts before writing a line that was checked. Reading a program is easier
than writing one, so it was easy to believe that everything was clear. The
first exercise then asked for many new things at once.

## Decision

1. **A new rung, `ladder=try`.** It stands right after the explanation it
   belongs to. The learner completes, changes or writes two to five lines,
   and an automatic check answers. It should take one or two minutes.
2. **No long run of explanations.** After three `:::concept` blocks at most
   comes a try or another exercise. `stacklab content check` verifies it.
3. **One hint is enough**, because the explanation is right above. A try may
   come before the worked example, but never before the first example.
4. **A try is not evidence.** It does not enter the estimates, does not open
   new situations and is not needed to finish a chapter (ADR 0021). Making a
   mistake in it costs nothing, and the chapter says so.
5. **The explanations stay as they are.** A try replaces repetition, not
   depth.
6. **First chapters P1 and P2.** The chapters written before this decision
   are listed as exceptions in `core/standard.py`. How they change depends on
   how the first two work for a real learner. New chapters follow the rule.

What a try asks is chosen by the mistake a beginner is likely to make there:
quotation marks around a calculation, a result that is not computed again, a
deleted decimal comma, a slice shifted by one.

## Alternatives

- **Moving the exercises forward.** They combine several concepts, so most of
  them cannot come earlier.
- **More questions instead of code.** They are quicker to answer, but
  recognising the right line is not writing it.
- **Editable examples only.** Every example can already be changed and run,
  but without a goal and an answer few beginners do it.

## Consequences

- Chapter 1 has five tries, chapter 2 has six.
- The rule counts concepts; whether the try practises them is an editorial
  decision.
- The learner's rating of each section shows whether the tries are in the
  right place.
