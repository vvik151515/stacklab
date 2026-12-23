"""P6 pb-szamla: két lista párban, összeggel."""

# ruff: noqa: F821 - the check runner provides run_with


def _lines(out):
    return [line.strip() for line in out.splitlines() if line.strip()]


def check_sample(solution, stdout):
    """a három tétel és az összeg"""
    want = ["kenyér: 620 Ft", "tej: 380 Ft", "alma: 540 Ft", "Összesen: 1540 Ft"]
    assert _lines(stdout) == want, f"ez a négy sor kellene: {want}; ez jött: {_lines(stdout)}"


def check_other(solution, stdout):
    """más listákkal, azonos árakkal is"""
    out = run_with({"tetelek": ["só", "liszt"], "arak": [200, 200]})[1]
    want = ["só: 200 Ft", "liszt: 200 Ft", "Összesen: 400 Ft"]
    assert _lines(out) == want, f"két tételnél ez kellene: {want}; ez jött: {_lines(out)}"
