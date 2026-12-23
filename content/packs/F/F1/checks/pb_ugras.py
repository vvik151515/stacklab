"""F1 pb-ugras: feltételes ugrás előre."""

# ruff: noqa: F821 - the check runner provides predicted


def check_value(solution, stdout):
    """mit ír ki"""
    predicted("kimenet", 5, "a két adat összege kerül a regiszterbe, mielőtt a kiíráshoz ér")


def check_skipped(solution, stdout):
    """hány sort ír ki"""
    predicted("sorok", 1, "a regiszter nem nulla, tehát ugrik; melyik KIIR marad ki?")


def check_both(solution, stdout):
    """ha nincs ugrás"""
    predicted("sorok_masik", 2, "3 + (-3) nulla: ilyenkor az ugrás nem történik meg")
