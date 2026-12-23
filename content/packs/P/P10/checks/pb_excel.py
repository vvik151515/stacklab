"""P10 pb-excel: elválasztó jel, tizedesvessző, cikkszám."""

# ruff: noqa: F821 - the check runner provides ends_with


def _case(rows, want):
    text = "\ufeffnev;cikkszam;ar\n" + "".join(row + "\n" for row in rows)
    out, _, left = ends_with({"arak.csv": text})
    assert not left, f"a program ezzel állt le: {left!r}"
    got = [line.strip() for line in out.splitlines() if line.strip()]
    assert got == want, f"{rows}: {want} kellene, ez jött: {got}"


def check_given(solution, stdout):
    """a mellékelt fájl"""
    _case(["kábel;00417;12,5", "csavar;00950;3,25"], ["00417 12.5", "00950 3.25", "Összesen: 15.75"])


def check_other(solution, stdout):
    """egész ár, betűs cikkszám, elválasztó jel a névben"""
    _case(['"zár; lakat";A-7;2400', "anya;000;0,5"], ["A-7 2400.0", "000 0.5", "Összesen: 2400.50"])
