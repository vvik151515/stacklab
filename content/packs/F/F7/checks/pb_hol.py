"""F7 pb-hol: melyik kérdéshez melyik leírás."""

# ruff: noqa: F821 - the check runner provides predicted


def check_precise(solution, stdout):
    """pontos mondat vagy magyarázat"""
    predicted("elso", "referencia", "egyetlen függvény pontos viselkedése a kérdés")
    predicted("harmadik", "háttéranyag", "a miért kérdésre nem a referencia felel")


def check_start(solution, stdout):
    """kezdés vagy feladat"""
    predicted("masodik", "bevezető", "teljesen új a téma, valakinek sorrendben végig kell vezetnie")
    predicted("negyedik", "útmutató", "az alapok megvannak, egy konkrét feladatot kell elvégezni")
