"""F3 pb-hossz: egy betű, két kódpont."""

# ruff: noqa: F821 - the check runner provides predicted


def check_one(solution, stdout):
    """egyben"""
    predicted("egyben", 1, "egyetlen kódpont")


def check_two(solution, stdout):
    """bontva"""
    predicted("bontva", 2, "az e és a kombináló jel külön kódpont")


def check_equal(solution, stdout):
    """egyenlőség"""
    predicted("egyenlo", False, "az == kódpontonként hasonlít")
