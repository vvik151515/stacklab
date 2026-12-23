"""O7a pb-vissza: melyik visszaállítás való ide."""

# ruff: noqa: F821 - the check runner provides predicted


def check_not_committed(solution, stdout):
    """ami még nem commit"""
    predicted("a", "restore --staged", "csak az előkészítést kell visszavonni, a fájl kell")
    predicted("c", "restore", "a munkamappa módosításait kell eldobni")


def check_history(solution, stdout):
    """ami már az előzmények része"""
    predicted("b", "revert", "mások is látták, és a későbbi munka kell")
    predicted("d", "restore --source", "egyetlen fájl kell egy régi állapotból")
