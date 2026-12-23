"""F2 pb-alakok: szövegből szám, számból szöveg."""

# ruff: noqa: F821 - the check runner provides predicted


def check_two(solution, stdout):
    """kettes alap"""
    predicted("a", 3, "kettesben a bal oldali jegy 2-t ér")


def check_sixteen(solution, stdout):
    """tizenhatos alap"""
    predicted("b", 17, "tizenhatosban a bal oldali jegy 16-ot ér")


def check_literal(solution, stdout):
    """0x10 + 1"""
    predicted("c", 17, "a 0x10 egy szám, az értéke 16")


def check_format(solution, stdout):
    """nyolc jegy"""
    predicted("d", "00000101", "a 08 nyolc jegyre egészít ki, elöl nullákkal")
