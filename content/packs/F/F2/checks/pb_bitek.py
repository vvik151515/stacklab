"""F2 pb-bitek: hány érték, hány bit."""

# ruff: noqa: F821 - the check runner provides predicted


def check_three(solution, stdout):
    """3 bit"""
    predicted("harom", 8, "a darabszám a kérdés: 2 a harmadikon")


def check_ten(solution, stdout):
    """10 bit"""
    predicted("tiz", 1023, "1024 érték van, de nullától számozva")


def check_shelves(solution, stdout):
    """100 polc"""
    predicted("polcok", 7, "melyik az első hatvány, amely legalább 100?")
