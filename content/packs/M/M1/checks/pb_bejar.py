"""M1 pb-bejar: mit írhat le a modell."""

# ruff: noqa: F821 - the check runner provides predicted


def check_seen(solution, stdout):
    """ahol minden pár ismerős"""
    predicted("elso", True, "minden szomszédos párja szerepelt")
    predicted("harmadik", True, "minden párja szerepelt valahol, még ha nem is ugyanabban a mondatban")


def check_unseen(solution, stdout):
    """ahol van ismeretlen pár"""
    predicted("masodik", False, "az adatbázis után sosem állt hibával")
    predicted("negyedik", False, "a webszerver után sosem állt lassan")
