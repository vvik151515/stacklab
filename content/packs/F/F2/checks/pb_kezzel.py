"""F2 pb-kezzel: helyi értékek fejben."""

# ruff: noqa: F821 - the check runner provides predicted


def check_first(solution, stdout):
    """0110"""
    predicted("elso", 6, "a 4-es és a 2-es hely van bekapcsolva")


def check_second(solution, stdout):
    """10000001"""
    predicted("masodik", 129, "nyolc jegy van, tehát az első hely 128-at ér")


def check_third(solution, stdout):
    """a 9 kettesben"""
    predicted("kilenc", "1001", "melyik két hely értéke ad együtt kilencet?")
