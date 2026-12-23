"""P9 pb-kedvezmeny: ValueError a rossz árra és kedvezményre."""


def _raises(solution, ar, szazalek, bad):
    call = f"kedvezmenyes({ar}, {szazalek})"
    try:
        got = solution.kedvezmenyes(ar, szazalek)
    except ValueError as exc:
        assert str(bad) in str(exc), f"{call}: az üzenetben legyen benne a rossz érték ({bad}); ez jött: {str(exc)!r}"
    except Exception as exc:
        raise AssertionError(f"{call}: ValueError kellene, de {type(exc).__name__} jött") from None
    else:
        raise AssertionError(f"{call}: ValueError kellene, de a függvény ezt adta: {got!r}")


def check_good(solution, stdout):
    """jó adatnál a csökkentett ár"""
    for ar, szazalek, want in [(2000, 25, 1500), (900, 0, 900), (900, 100, 0), (0, 10, 0), (300, 1, 297), (99, 10, 89.1)]:
        got = solution.kedvezmenyes(ar, szazalek)
        assert abs(got - want) < 1e-6, f"kedvezmenyes({ar}, {szazalek}) értéke {want} kellene, de {got!r} lett"


def check_percent(solution, stdout):
    """0 alatti és 100 fölötti kedvezmény"""
    _raises(solution, 2000, 101, 101)
    _raises(solution, 2000, -1, -1)


def check_price(solution, stdout):
    """negatív ár"""
    _raises(solution, -1, 25, -1)
