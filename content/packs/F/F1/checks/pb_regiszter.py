"""F1 pb-regiszter: betöltés és összeadás egyetlen regiszterrel."""

# ruff: noqa: F821 - the check runner provides predicted


def check_first(solution, stdout):
    """az első kiírás"""
    predicted("elso_kiiras", 7, "betöltés, aztán hozzáadás ugyanahhoz a regiszterhez")


def check_second(solution, stdout):
    """a második kiírás"""
    predicted("masodik_kiiras", 6, "mi történik a regiszter régi tartalmával, amikor új TOLT jön?")
