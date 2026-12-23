"""M1 pb-szeletel: bontás fejben."""

# ruff: noqa: F821 - the check runner provides predicted


def check_marks(solution, stdout):
    """az írásjelek is darabok"""
    predicted("hossz", 4, "elég, pont, elég, felkiáltójel")
    predicted("harmadik", "zárva", "a sorrend: nyitva, ?, zárva, !")


def check_same(solution, stdout):
    """egységes alak"""
    predicted("benne", True, "a kisbetűsítés és a felkiáltójel leválasztása után ugyanaz a szó")
