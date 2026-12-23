"""K4 pb-varhato: várt értékek a kérésből."""

# ruff: noqa: F821 - the check runner provides predicted


def check_winter(solution, stdout):
    """télen"""
    predicted("a", "nem", "10 nap telt el, télen 14 kell")
    predicted("b", "igen", "pontosan 14 nap telt el")


def check_spring(solution, stdout):
    """a tél után"""
    predicted("c", "igen", "a 60. nap már nem tél, 7 nap is elég")


def check_proof(solution, stdout):
    """mi bizonyít"""
    predicted("bukik", "a", "a régi program 7 naptól mindig igent mond, ez pedig csak itt rossz")
