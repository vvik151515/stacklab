"""F2 pb-maszk: három művelet négy biten."""

# ruff: noqa: F821 - the check runner provides predicted


def check_both(solution, stdout):
    """érték & maszk"""
    predicted("es", "0100", "ott 1, ahol mindkettőben 1 áll")


def check_either(solution, stdout):
    """érték | maszk"""
    predicted("vagy", "1111", "ott 1, ahol legalább az egyikben")


def check_differ(solution, stdout):
    """érték ^ maszk"""
    predicted("kizaro", "1011", "ott 1, ahol a kettő eltér")
