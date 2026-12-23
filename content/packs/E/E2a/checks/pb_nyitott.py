"""E2a pb-nyitott: mi dől el egy kérésből."""

# ruff: noqa: F821 - the check runner provides predicted


def check_settled(solution, stdout):
    """amit a kérés eldönt"""
    predicted("a", "eldől", "a kérés szerint az ár egész szám")
    predicted("b", "eldől", "a kérés szerint 0 vagy több")


def check_open(solution, stdout):
    """amit nem"""
    predicted("c", "nyitott", "a kerekíti szó nem mondja meg, merre")
    predicted("d", "nyitott", "a kimenet alakjáról nincs szó")


def check_cause(solution, stdout):
    """honnan jött a két válasz"""
    predicted("oka", "c", "az egyik lefelé, a másik a legközelebbire kerekített")
