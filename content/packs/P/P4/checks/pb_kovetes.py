"""P4 pb-kovetes: nyomkövető táblázat fejben."""

# ruff: noqa: F821 - the check runner provides predicted


def check_rounds(solution, stdout):
    """hány kör van"""
    predicted("korok", 4, "a számok 2, 5, 8, 11; a continue-val rövidebb kör is kör")


def check_values(solution, stdout):
    """az összeg a körök végén"""
    predicted("elso", 2, "0 + 2")
    predicted("masodik", 7, "2 + 5")
    predicted("harmadik", 7, "a 8-nál a continue kihagyja a hozzáadást")
    predicted("negyedik", 18, "7 + 11")
