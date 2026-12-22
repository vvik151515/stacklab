"""P2 pb-szam: szövegből szám."""


def _expect(port, want):
    _, out = run_with({"port": port})  # noqa: F821 - the check runner provides it
    assert out.strip() == want, f"port = {port!r} esetén {want} kellene, ez jött: {out.strip()!r}"


def check_next(solution, stdout):
    """8080 után 8081"""
    _expect("8080", "8081")


def check_carry(solution, stdout):
    """1999 után 2000"""
    _expect("1999", "2000")
