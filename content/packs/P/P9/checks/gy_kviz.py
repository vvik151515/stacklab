"""P9 gy-kviz: vetélkedő pontjai, hibás sorokkal."""

# ruff: noqa: F821 - the check runner provides ends_with


def _lines(text):
    return [line.strip() for line in text.splitlines() if line.strip()]


def _run(text):
    out, _, left = ends_with({} if text is None else {"pontok.txt": text})
    return _lines(out), left.strip()


def _case(text, want):
    got, left = _run(text)
    assert not left, f"{text!r}: a program itt nem állhatna le, mégis ezzel ért véget: {left!r}"
    assert got == want, f"{text!r}: {want} kellene, ez jött: {got}"


def check_function_good(solution, stdout):
    """pont: jó értékek és a két határ"""
    for szoveg, want in (("12", 12), ("0", 0), ("50", 50), (" 7\n", 7)):
        got = solution.pont(szoveg)
        assert got == want, f"pont({szoveg!r}) értéke {want} kellene, de {got!r} lett"


def check_function_bad(solution, stdout):
    """pont: rossz értékre ValueError"""
    for szoveg in ("51", "-1", "sok", "", "12.5"):
        try:
            got = solution.pont(szoveg)
        except ValueError:
            continue
        raise AssertionError(f"pont({szoveg!r}): ValueError kellene, de a függvény ezt adta: {got!r}")


def check_given(solution, stdout):
    """a mellékelt fájl"""
    text = "Baglyok;41\nRókák;23\nZsiráfok;sok\nMedvék;32\n\nHódok;77\n"
    _case(text, ["3. sor hibás: Zsiráfok;sok", "6. sor hibás: Hódok;77", "Átlag: 32.0 pont, 3 csapat"])


def check_rows(solution, stdout):
    """hibás és üres sorok máshol"""
    _case("\nA;1;2\nB;50\nC\nD;0\nE;-1", ["2. sor hibás: A;1;2", "4. sor hibás: C", "6. sor hibás: E;-1", "Átlag: 25.0 pont, 2 csapat"])
    _case("A;1\nB;2\n", ["Átlag: 1.5 pont, 2 csapat"])
    _case("A;0\n", ["Átlag: 0.0 pont, 1 csapat"])


def check_stops(solution, stdout):
    """amikor nincs miből számolni"""
    got, left = _run(None)
    assert left == "Nincs pontok.txt.", f"hiányzó fájlnál 'Nincs pontok.txt.' üzenettel kell leállnia; ez jött: {left or got!r}"
    for text in ("", "A;x\n"):
        got, left = _run(text)
        assert left == "Nincs érvényes eredmény.", f"{text!r}: 'Nincs érvényes eredmény.' üzenettel kell leállnia; ez jött: {left or got!r}"
