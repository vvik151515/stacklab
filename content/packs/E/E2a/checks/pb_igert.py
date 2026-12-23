"""E2a pb-igert: mit ígér és mit ad egy függvény."""

# ruff: noqa: F821 - the check runner provides predicted


def check_real(solution, stdout):
    """amit a kód ad"""
    predicted("valodi", [90, 90, 85], "a rendezett lista első három eleme, az ismétlődővel együtt")
    predicted("rovid", [60], "a szelet rövidebb listából annyit vesz, amennyi van")


def check_asked(solution, stdout):
    """amit a kérés mond"""
    predicted("kert", [90, 85, 70], "a három legjobb különböző pontszám")


def check_effect(solution, stdout):
    """a hívó listája"""
    predicted("valtozik", "nem", "a sorted új listát készít")
