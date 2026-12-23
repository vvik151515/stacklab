"""D3 gy-hivasok: nevenként az összes beszélgetés percben."""

from datetime import timedelta

# ruff: noqa: F821 - the check runner provides ends_with


def _lines(text):
    return [line.strip() for line in text.splitlines() if line.strip()]


def _case(text, want):
    out, _, left = ends_with({"hivasok.txt": text})
    assert not left, f"{text!r}: a program itt nem állhatna le, mégis ezzel ért véget: {left!r}"
    assert _lines(out) == want, f"{text!r}: {want} kellene, ez jött: {_lines(out)}"


def check_function(solution, stdout):
    """hossz: egy jó sor, éjfélen is át"""
    for sor, want in (
        ("Kati;27.03.2026 23:50;28.03.2026 00:20", ("Kati", timedelta(minutes=30))),
        ("Ede;31.12.2026 22:00;01.01.2027 01:05", ("Ede", timedelta(hours=3, minutes=5))),
        ("Anna;28.03.2026 18:00;28.03.2026 18:00", ("Anna", timedelta())),
    ):
        got = solution.hossz(sor)
        assert got == want, f"hossz({sor!r}): {want} kellene, de {got!r} lett"


def check_function_bad(solution, stdout):
    """hossz: rossz sorra ValueError"""
    for sor in ("Kati;27.03.2026 23:50", "A;27.03.2026 8:00;x", "A;30.02.2026 08:00;01.03.2026 08:00", "A;27.03.2026 12:30;27.03.2026 12:29", ""):
        try:
            got = solution.hossz(sor)
        except ValueError:
            continue
        raise AssertionError(f"hossz({sor!r}): ValueError kellene, de a függvény ezt adta: {got!r}")


def check_given(solution, stdout):
    """a mellékelt fájl"""
    text = "Kati;27.03.2026 23:50;28.03.2026 00:20\nAnna;28.03.2026 18:00;28.03.2026 18:40\nBence;28.03.2026 19:10\n\n"
    text += "Kati;29.03.2026 12:30;29.03.2026 12:10\nKati;30.03.2026 08:15;30.03.2026 09:00\n"
    bad = ["Hibás sor (3): Bence;28.03.2026 19:10", "Hibás sor (5): Kati;29.03.2026 12:30;29.03.2026 12:10"]
    _case(text, [*bad, "Kati: 75 perc", "Anna: 40 perc"])


def check_long(solution, stdout):
    """egy napnál hosszabb összeg, és név szerinti sorrend egyenlőségnél"""
    day = "{0};0{1}.05.2026 08:00;0{1}.05.2026 21:00\n"
    _case("".join(day.format("Zoé", k) for k in (4, 5)) + day.format("Ede", 6) + day.format("Áron", 7), ["Zoé: 1560 perc", "Ede: 780 perc", "Áron: 780 perc"])
    _case("Cili;28.03.2026 18:00;28.03.2026 18:10\nBea;28.03.2026 18:00;28.03.2026 18:20\nAnna;28.03.2026 18:00;28.03.2026 18:10", ["Bea: 20 perc", "Anna: 10 perc", "Cili: 10 perc"])


def check_empty(solution, stdout):
    """üres fájl"""
    _case("", [])
    _case("\n\n", [])
