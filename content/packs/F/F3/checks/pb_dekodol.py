"""F3 pb-dekodol: két bájt visszafejtése papíron."""

# ruff: noqa: F821 - the check runner provides predicted


def check_code(solution, stdout):
    """a kódpont"""
    predicted("kodpont", 233, "00011 és 101001: 3 · 64 + 41")


def check_letter(solution, stdout):
    """a betű"""
    predicted("betu", "é", "melyiknek a kódpontja 233?")
