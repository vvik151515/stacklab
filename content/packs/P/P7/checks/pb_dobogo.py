"""P7 pb-dobogo: a három legdrágább, egyezésnél név szerint."""

# ruff: noqa: F821 - the check runner provides run_with


def _names(prices):
    return [line.strip() for line in run_with({"arak": prices})[1].splitlines() if line.strip()]


def check_sample(solution, stdout):
    """a példa: egyforma árral"""
    got = [line.strip() for line in stdout.splitlines() if line.strip()]
    assert got == ["lábas", "serpenyő", "kés"], f"lábas, serpenyő, kés kellene ebben a sorrendben, ez jött: {got}"


def check_other(solution, stdout):
    """más árak"""
    got = _names({"a": 5, "b": 40, "c": 12, "d": 300})
    assert got == ["d", "b", "c"], f"d, b, c kellene (300, 40, 12), ez jött: {got}"


def check_few(solution, stdout):
    """háromnál kevesebb áru"""
    got = _names({"a": 5, "b": 40})
    assert got == ["b", "a"], f"két árunál b, a kellene, ez jött: {got}"
