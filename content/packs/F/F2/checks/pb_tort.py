"""F2 pb-tort: mikor pontos az egyenlőség."""

# ruff: noqa: F821 - the check runner provides predicted


def check_half(solution, stdout):
    """fél és negyed"""
    predicted("a", True, "ezek pontosan felírhatók kettes törtként")


def check_tenth(solution, stdout):
    """tizedek"""
    predicted("b", False, "a 0.1 és a 0.2 csak közelítve tárolható")


def check_quarter(solution, stdout):
    """tízszer negyed"""
    predicted("c", True, "2.5 = 2 + 1/2, pontosan tárolható")
