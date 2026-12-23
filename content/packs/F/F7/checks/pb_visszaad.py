"""F7 pb-visszaad: mit ad vissza, és mit változtat meg."""

# ruff: noqa: F821 - the check runner provides predicted


def check_in_place(solution, stdout):
    """helyben"""
    predicted("uj", "None", "in place: a kapott listát alakítja át, és nem ad vissza semmit")


def check_new_list(solution, stdout):
    """új lista"""
    predicted("maradt", 10, "unchanged: az eredeti lista nem változik")


def check_default(solution, stdout):
    """alapérték"""
    predicted("pont", 0, "a hiányzó kulcsról az else utáni rész szól")
