"""D1 pb-mentes: a lemezen lévő fájl fut."""

# ruff: noqa: F821 - the check runner provides predicted


def check_unsaved(solution, stdout):
    """mentés előtt és után"""
    predicted("elso", "egy", "a változás még csak a szerkesztő memóriájában van")
    predicted("masodik", "kettő", "a mentés után a fájl új tartalma fut")


def check_copy(solution, stdout):
    """a másolat külön fájl"""
    predicted("harmadik", "kettő", "a másolat a másolás pillanatát őrzi, az eredeti későbbi változása nem érinti")
