"""F2 gy-kassza: szövegből egész cent, és pontos összeg."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_cents(solution, stdout):
    """centben: jó összegek"""
    for text, want in (("12.30", 1230), ("5", 500), ("0", 0), ("19.99", 1999), ("1.15", 115), ("0.29", 29)):
        _eq(solution.centben(text), want, f"centben({text!r})")


def check_one_digit(solution, stdout):
    """centben: egy és két jegy a pont után"""
    for text, want in (("0.7", 70), ("0.07", 7), ("12.3", 1230), ("3.05", 305)):
        _eq(solution.centben(text), want, f"centben({text!r})")


def check_invalid(solution, stdout):
    """centben: hibás alakra None"""
    for text in ("12,30", "1.234", "12.", ".5", "-3", "", "alma", "1.2.3", "1.x", " 5", "."):
        _eq(solution.centben(text), None, f"centben({text!r})")


def check_total(solution, stdout):
    """vegosszeg: pontos összeg két tizedessel"""
    for items, want in (
        (["1.10", "2.20"], "3.30"),
        (["0.1"] * 10, "1.00"),
        (["3", "0.05"], "3.05"),
        ([], "0.00"),
        (["0.99", "0.01"], "1.00"),
    ):
        _eq(solution.vegosszeg(items), want, f"vegosszeg({items})")


def check_total_invalid(solution, stdout):
    """vegosszeg: egyetlen hibás tétel is megállítja"""
    for items in (["1.10", "2,20"], ["", "5"], ["5", "x"]):
        _eq(solution.vegosszeg(items), None, f"vegosszeg({items})")
