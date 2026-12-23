"""P4 pb-ulohely: sorok és székek."""

# ruff: noqa: F821 - the check runner provides run_with


def _expect(sorok, szekek, want):
    _, out = run_with({"sorok": sorok, "szekek": szekek})
    got = [line.rstrip() for line in out.splitlines() if line.strip()]
    assert got == want, f"{sorok} sor, {szekek} székek: {want} kellene, ez jött: {got}"


def check_sample(solution, stdout):
    """3 sor, ABCD"""
    _expect(3, "ABCD", ["1A 1B 1C 1D", "2A 2B 2C 2D", "3A 3B 3C 3D"])


def check_other(solution, stdout):
    """más terem: 2 sor, XY"""
    _expect(2, "XY", ["1X 1Y", "2X 2Y"])
