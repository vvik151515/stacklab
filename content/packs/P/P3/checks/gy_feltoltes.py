"""P3 gy-feltoltes: minden megszegett szabály egyszerre."""

# ruff: noqa: F821 - the check runner provides run_program
STDIN = "napi mentes.pdf\n900\n"
SPACE, KIND, SIZE, FINE = "szóköz van a névben", "nem zip fájl", "hibás méret", "feltölthető"


def _expect(name, size, *wants):
    try:
        out = run_program(f"{name}\n{size}\n").lower()
    except ValueError:
        raise AssertionError(f"a {size!r} méretre leáll a program: előbb derüljön ki, hogy szám-e") from None
    got = [m for m in (SPACE, KIND, SIZE, FINE) if m in out]
    want = list(wants or (FINE,))
    assert got == want, f"név: {name!r}, méret: {size!r}. Ezt vártam: {', '.join(want)}; ez jött: {', '.join(got) or 'semmi'}"


def check_good(solution, stdout):
    """jó fájl: csak a Feltölthető. jelenik meg"""
    _expect("mentes.zip", "120")
    _expect("MENTES.ZIP", "1")
    _expect("mentes.zip", "500")
    _expect("  mentes.zip ", " 20 ")


def check_each_rule(solution, stdout):
    """egy-egy megszegett szabály"""
    _expect("napi mentes.zip", "10", SPACE)
    _expect("jelentes.pdf", "10", KIND)
    _expect("mentes.zip.txt", "10", KIND)
    _expect("mentes.zip", "501", SIZE)
    _expect("mentes.zip", "0", SIZE)


def check_not_a_number(solution, stdout):
    """nem szám a méret: hibás méret, leállás nélkül"""
    for size in ("nagy", "", "-5", "12 MB"):
        _expect("mentes.zip", size, SIZE)


def check_all_at_once(solution, stdout):
    """több hiba egyszerre: mindegyik megjelenik"""
    _expect("napi mentes.pdf", "900", SPACE, KIND, SIZE)
    _expect("mentes.pdf", "0", KIND, SIZE)
