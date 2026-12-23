"""P7 pb-bevasarlas: két szótár, közös kulccsal."""

# ruff: noqa: F821 - the check runner provides run_with


def check_sample(solution, stdout):
    """a példa kosara"""
    assert "Fizetendő: 2240 Ft" in stdout, f"'Fizetendő: 2240 Ft' kellene, ez jött: {stdout.strip()!r}"


def check_other(solution, stdout):
    """más árak, más kosár, üres kosár is"""
    prices = {"kifli": 90, "sajt": 2100, "alma": 350}
    for basket, want in (({"kifli": 10, "alma": 2}, 1600), ({"sajt": 1}, 2100), ({}, 0)):
        out = run_with({"arak": prices, "kosar": basket})[1].strip()
        assert out == f"Fizetendő: {want} Ft", f"a {basket} kosárnál 'Fizetendő: {want} Ft' kellene, ez jött: {out!r}"
