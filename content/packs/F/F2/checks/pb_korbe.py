"""F2 pb-korbe: egy bájtos számlálók."""

# ruff: noqa: F821 - the check runner provides predicted


def check_level(solution, stdout):
    """255 után"""
    predicted("palya", 0, "a 256-hoz kilenc bit kellene")


def check_up(solution, stdout):
    """250 + 20"""
    predicted("fordulat", 14, "270-ből egy teljes kör, azaz 256 kiesik")


def check_down(solution, stdout):
    """3 - 5"""
    predicted("visszafele", 254, "3, 2, 1, 0, és utána a legnagyobb szám jön")
