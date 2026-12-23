"""D1 pb-szavak: egy parancs részei."""

# ruff: noqa: F821 - the check runner provides predicted


def check_typed(solution, stdout):
    """amit begépelsz"""
    predicted("elso_szo", "program", "a parancs első szava az elinduló program")
    predicted("masodik", "adat", "a python ezt a fájlt olvassa be")
    predicted("harmadik", "kapcsoló", "a kötőjelek a kapcsoló jelei")


def check_prompt(solution, stdout):
    """amit a terminál ír ki"""
    predicted("jel", "nem gépelem be", "ez csak azt mutatja, hogy a terminál várja a parancsot")
