"""D2 pb-import: mi fut le importáláskor."""

# ruff: noqa: F821 - the check runner provides predicted


def check_first(solution, stdout):
    """az első sor"""
    predicted("elso", "betöltve", "az import a teszt első sora, és az egész ar.py lefut, mielőtt a teszt folytatódna")


def check_inside(solution, stdout):
    """a függvény belseje"""
    predicted("hanyszor", 1, "a def sornál a belseje még nem fut; hány hívás van a tesztben?")
    predicted("osszesen", 4, "írd le sorban, melyik fájl melyik print utasítása szólal meg")


def check_names(solution, stdout):
    """melyik fájl ismeri az AFA nevet"""
    predicted("atmegy", "igen", "a függvény annak a fájlnak a neveit használja, amelyikben megírták")
    predicted("afa", "NameError", "a tesztfájl az ar.py nevei közül csak azt kapta meg, amelyet kért")
