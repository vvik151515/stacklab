"""D2 pb-esetek: esetek egy leírásból."""

# ruff: noqa: F821 - the check runner provides predicted


def check_groups(solution, stdout):
    """a csoportok"""
    predicted("csoportok", 3, "díjtalan, naponta nő, elérte a legtöbbet")


def check_edge(solution, stdout):
    """az első határ"""
    predicted("meg_dijtalan", (21, 0), "a 21. nap még a díjtalan időbe tartozik")
    predicted("mar_dijas", (22, 50), "ez az első további nap")


def check_top(solution, stdout):
    """a felső határ"""
    predicted("plafon", 81, "a 3000 forint 60 napi díj, és a számolás a 21. nap után indul")
    predicted("utana", 3000, "a díj ennél több nem lehet")
