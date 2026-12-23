"""P9 pb-tipus: melyik kivétel keletkezik."""

# ruff: noqa: F821 - the check runner provides predicted


def check_a(solution, stdout):
    """a) hiányzó kulcs"""
    predicted("a", "KeyError", "szótárból kérünk olyat, ami nincs benne; futtasd le, és nézd meg az üzenet első szavát")


def check_b(solution, stdout):
    """b) a lista vége után"""
    predicted("b", "IndexError", "két elemnél a 2-es index már nem létezik; ez lista, nem szótár")


def check_c(solution, stdout):
    """c) vesszős szám"""
    predicted("c", "ValueError", "az int szöveget vár, és azt is kapott; a szöveg tartalmával van baj")


def check_d(solution, stdout):
    """d) szöveg és szám összege"""
    predicted("d", "TypeError", "semmilyen értéknél nem lehetne összeadni őket, a típusokkal van baj")


def check_e(solution, stdout):
    """e) osztás nullával"""
    predicted("e", "ZeroDivisionError", "ennek saját neve van; futtasd le, és nézd meg az üzenet első szavát")


def check_f(solution, stdout):
    """f) hiányzó fájl"""
    predicted("f", "FileNotFoundError", "a család neve OSError, de a pontos típust kérjük")
