"""P5 pb-helye: None, ha nincs találat."""

# ruff: noqa: F821 - the check runner provides run_with


def check_found(solution, stdout):
    """helye: 1-től számol, az első találatot adja"""
    for szoveg, jel, want in (("a.b", ".", 2), (".rejtett", ".", 1), ("a-b-c", "-", 2), ("web01", "1", 5)):
        got = solution.helye(szoveg, jel)
        assert got == want, f"helye({szoveg!r}, {jel!r}) értéke {want} kellene, de {got!r} lett"


def check_missing(solution, stdout):
    """helye: None, ha a jel nincs benne"""
    got = solution.helye("web01", ".")
    assert got is None, f"helye('web01', '.') értéke None kellene, de {got!r} lett"


def check_program(solution, stdout):
    """a főprogram: nincs benne, illetve helye: 4"""
    _, out = run_with({"szoveg": "web01"})
    assert out.strip() == "nincs benne", f"a 'web01' szövegre 'nincs benne' kellene, ez jött: {out.strip()!r}"
    _, out = run_with({"szoveg": "web.01"})
    assert out.strip() == "helye: 4", f"a 'web.01' szövegre 'helye: 4' kellene, ez jött: {out.strip()!r}"
