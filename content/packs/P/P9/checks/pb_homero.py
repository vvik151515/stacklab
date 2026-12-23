"""P9 pb-homero: addig kérdez, amíg egész számot nem kap."""

# ruff: noqa: F821 - the check runner provides run_program
STDIN = "mínusz négy\n-4\n"
ASK = "Egész számot kérek."


def _case(answers, bad, value):
    out = run_program("".join(a + "\n" for a in answers))
    assert out.count(ASK) == bad, f"{answers}: {bad} alkalommal kellene {ASK!r}, ez jött: {out!r}"
    assert f"Mért érték: {value} fok" in out, f"{answers}: 'Mért érték: {value} fok' kellene, ez jött: {out!r}"


def check_given(solution, stdout):
    """egy rossz válasz, aztán −4"""
    _case(["mínusz négy", "-4"], 1, -4)


def check_first(solution, stdout):
    """elsőre jó válasz"""
    _case(["12"], 0, 12)
    _case(["0"], 0, 0)


def check_many(solution, stdout):
    """több rossz válasz egymás után, köztük üres és törtszám"""
    _case(["", "3.5", "²", "sok", "-15"], 4, -15)
