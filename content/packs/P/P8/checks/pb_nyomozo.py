"""P8 pb-nyomozo: az eltérés oka a bájtokból."""

# ruff: noqa: F821 - the check runner provides predicted


def check_a(solution, stdout):
    """a: alma"""
    predicted("a", 'sorvége', "mivel végződik a két sor?")


def check_b(solution, stdout):
    """b: körte"""
    predicted("b", 'kódolás', "ugyanaz a betű az egyikben két bájt, a másikban egy")


def check_c(solution, stdout):
    """c: nev;ar"""
    predicted("c", 'BOM', "három bájt van az egyik legelején")


def check_d(solution, stdout):
    """d: alma"""
    predicted("d", 'tartalom', "nem a tárolás módja tér el, hanem egy valódi karakter")
