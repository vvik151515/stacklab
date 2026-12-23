"""The learner's mistakes (ADR 0024): what counts as one, and what puts it right."""

from __future__ import annotations

from datetime import date
from typing import Any

import pytest

from stacklab.core.parse import parse_chapter
from stacklab.learning import assess, mistakes

BODY = parse_chapter(
    """# F

## Rész

:::check id=k1 objective=o1
Mennyi `7 // 2`?

```python
print(7 // 2)
```

- [ ] 3.5
  Ez a `/` eredménye.
- [x] 3
  Egészosztás.
- [ ] 4
:::

:::prediction id=p1 for=pelda objective=o1
Mit ír ki?
:::

:::exercise id=gy1 objective=o2 check=gy1 ladder=guided
Számold ki a **maradékot**.
:::

:::exercise id=pb1 objective=o2 check=pb1 ladder=try
Próbáld ki.
:::
"""
).body.to_dict()
ITEMS = assess.items(BODY)


def _ev(item: str, kind: str, day: int, **payload: Any) -> dict[str, Any]:
    return {"chapter": "P1", "item": item, "kind": kind, "payload": payload, "ts": f"2026-12-{day:02d}T12:00:00Z"}


def _of(*events: dict[str, Any], solved: Any = ()) -> list[mistakes.Mistake]:
    return mistakes.in_chapter("P1", BODY, ITEMS, events, solved)


def test_a_wrong_answer_is_listed_without_the_right_one() -> None:
    (m,) = _of(_ev("k1", "answer", 1, choice=[0], correct=False, confidence="biztos"))
    assert (m.label, m.what, m.sure, m.fixed) == ("Mennyi 7 // 2?", ["3.5"], True, None)
    assert m.code == "print(7 // 2)"
    assert m.link == "/olvaso/P1#kerdes-k1" and m.objectives == ("P1.o1",)


@pytest.mark.parametrize(
    ("later", "fixed"),
    [
        (_ev("k1", "answer", 1, choice=[1], correct=True), False),  # right after the explanation
        (_ev("k1", "answer", 5, choice=[1], correct=True), False),  # the explanation is next to it
        (_ev("k1", "review", 1, choice=[1], correct=True), False),  # the same day
        (_ev("k1", "review", 2, choice=[1], correct=True, confidence="tipp"), False),
        (_ev("k1", "review", 2, choice=[1], correct=True), True),
    ],
)
def test_only_a_later_answer_from_memory_puts_it_right(later: dict[str, Any], fixed: bool) -> None:
    (m,) = _of(_ev("k1", "answer", 1, choice=[0], correct=False), later)
    assert (m.fixed is not None) is fixed


def test_the_same_mistake_again_opens_it_again() -> None:
    (m,) = _of(
        _ev("k1", "answer", 1, choice=[0], correct=False),
        _ev("k1", "review", 2, choice=[1], correct=True),
        _ev("k1", "review", 5, choice=[2], correct=False),
    )
    assert (m.times, m.what, m.fixed) == (2, ["4"], None)


def test_the_pre_test_and_the_short_tries_are_not_mistakes() -> None:
    assert _of(_ev("k1", "pretest", 1, choice=[0], correct=False), _ev("pb1", "check", 1, passed=False)) == []


def test_an_exercise_is_right_when_it_passes_unless_the_solution_was_shown() -> None:
    failed = _ev("gy1", "check", 1, passed=False, failed=["A maradék jó"])
    (m,) = _of(failed, _ev("gy1", "check", 1, passed=True))
    assert m.fixed and m.what == ["A maradék jó"] and m.label == "Számold ki a maradékot."
    copied = (failed, _ev("gy1", "reveal", 1), _ev("gy1", "check", 2, passed=True))
    assert _of(*copied)[0].fixed is None, "the solution can be loaded into the editor"
    assert _of(*copied, solved=[(date(2026, 12, 1), ("P1.o2",))])[0].fixed is None
    assert _of(*copied, solved=[(date(2026, 12, 4), ("P1.o1",))])[0].fixed is None
    assert _of(*copied, solved=[(date(2026, 12, 4), ("P1.o2",))])[0].fixed


def test_a_prediction_is_put_right_by_a_later_question_of_its_objective() -> None:
    wrong = _ev("p1", "answer", 1, guess="3.5", correct=False)
    assert _of(wrong)[0].what == ["3.5"]
    assert _of(wrong, _ev("k1", "review", 3, choice=[1], correct=True))[0].fixed


def test_a_situation_is_one_mistake_whatever_its_data() -> None:
    known = {"a": ("Cím", ("P1.o2",))}

    def of(*events: dict[str, Any]) -> mistakes.Mistake:
        (m,) = mistakes.in_situations(events, known)
        return m

    failed = _ev("helyzet:a:1", "check", 1, passed=False, failed=["Fordítva osztottál."])
    assert of(failed, _ev("helyzet:a:1", "check", 1, passed=True)).fixed
    shown = (failed, _ev("helyzet:a:1", "reveal", 1))
    assert of(*shown, _ev("helyzet:a:2", "check", 1, passed=True)).fixed is None
    later = of(*shown, _ev("helyzet:a:2", "check", 5, passed=True), _ev("helyzet:a:1", "lesson", 5, text="Értem."))
    assert later.fixed and later.lesson == "Értem." and later.what == ["Fordítva osztottál."]
