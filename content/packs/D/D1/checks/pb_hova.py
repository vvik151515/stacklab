"""D1 pb-hova: relatív lépések egymás után."""

# ruff: noqa: F821 - the check runner provides predicted


def check_down_and_across(solution, stdout):
    """befelé, majd át egy másik mappába"""
    predicted("elso", "regi", "a tura mappából egy lépés befelé")
    predicted("masodik", "zene", "a regi mappából két lépés kifelé, egy befelé")


def check_up_and_stay(solution, stdout):
    """kifelé és helyben"""
    predicted("harmadik", "tanulas", "a zene szülője")
    predicted("negyedik", "tanulas", "a pont az aktuális mappa, tehát ott maradsz")
