"""K4 pb-szelek: melyik bemenet fog meg egy elcsúszott határt."""

# ruff: noqa: F821 - the check runner provides predicted


def check_lower(solution, stdout):
    """a 18 körüli határ"""
    predicted("a", 18, "a két feltétel csak ennél a kornál mond mást")
    predicted("b", 17, "a két feltétel csak ennél a kornál mond mást")


def check_upper(solution, stdout):
    """a 65 körüli határ"""
    predicted("c", 65, "a két feltétel csak ennél a kornál mond mást")


def check_recorded(solution, stdout):
    """amit rögzítünk"""
    predicted("d", 1200, "a jellemző teszt azt várja, amit a program most ad")
