"""P9 gy-menetido: járatok menetideje, éjfélen át is."""

# ruff: noqa: F821 - the check runner provides ends_with


def _case(text, want):
    out, _, left = ends_with({"jaratok.txt": text})
    got = [line.strip() for line in out.splitlines() if line.strip()]
    assert not left, f"{text!r}: a program itt nem állhatna le, mégis ezzel ért véget: {left!r}"
    assert got == want, f"{text!r}: {want} kellene, ez jött: {got}"


def check_minutes(solution, stdout):
    """percek: létező időpontok"""
    for ido, want in (("7:45", 465), ("0:00", 0), ("23:59", 1439), ("10:05", 605)):
        got = solution.percek(ido)
        assert got == want, f"percek({ido!r}) értéke {want} kellene, de {got!r} lett"


def check_no_such_time(solution, stdout):
    """percek: nem létező időpontra ValueError"""
    for ido in ("24:00", "7:60", "-1:10", "7", "7:5:1", "hét:10", "7:-1", ""):
        try:
            got = solution.percek(ido)
        except ValueError:
            continue
        raise AssertionError(f"percek({ido!r}): ValueError kellene, de a függvény ezt adta: {got!r}")


def check_given(solution, stdout):
    """a mellékelt járatok"""
    want = ["7:45-9:10: 85 perc", "23:30-0:20: 50 perc", "Hibás: 8:15-25:00", "Összesen: 135 perc"]
    _case("7:45-9:10\n23:30-0:20\n8:15-25:00\n", want)


def check_others(solution, stdout):
    """más járatok"""
    _case("0:00-23:59\n12:00-11:59\n", ["0:00-23:59: 1439 perc", "12:00-11:59: 1439 perc", "Összesen: 2878 perc"])
    _case("8:00\n8:00-9:00-10:00\nx-y\n6:10-6:10\n", ["Hibás: 8:00", "Hibás: 8:00-9:00-10:00", "Hibás: x-y", "6:10-6:10: 0 perc", "Összesen: 0 perc"])


def check_missing(solution, stdout):
    """hiányzó fájl"""
    out, _, left = ends_with({})
    assert left.strip() == "Nincs jaratok.txt.", f"'Nincs jaratok.txt.' üzenettel kell leállnia; ez jött: {left or out!r}"
