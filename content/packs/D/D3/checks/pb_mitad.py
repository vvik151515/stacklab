"""D3 pb-mitad: melyik művelet mit ad."""

# ruff: noqa: F821 - the check runner provides predicted


def check_difference(solution, stdout):
    """b - a"""
    predicted("kulonbseg", "időtartam", "két kilométerkő között a távolság van")


def check_quarter(solution, stdout):
    """időpont és negyedóra"""
    predicted("negyedora", "időpont", "egy kőtől elindulsz, és mész valamennyit: hol vagy?")


def check_sum(solution, stdout):
    """két időpont összege"""
    predicted("osszeg", "hiba", "mennyi a 120-as kő meg a 80-as kő? Próbáld ki a szerkesztőben")


def check_seconds(solution, stdout):
    """total_seconds"""
    predicted("masodperc", "szám", "ez a művelet az időtartamot egyetlen értékké alakítja, amellyel osztani is lehet")


def check_later(solution, stdout):
    """összehasonlítás"""
    predicted("kesobb", "igaz/hamis", "a > jel eredménye itt is ugyanaz, mint a számoknál")


def check_twice(solution, stdout):
    """kétszeres"""
    predicted("ketszer", "időtartam", "a zárójelben távolság van; mi lesz egy távolság kétszerese?")


def check_middle(solution, stdout):
    """félidő"""
    predicted("felido", "időpont", "előbb a zárójel és az osztás: az egy távolság. Utána a kőhöz adod")
