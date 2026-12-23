"""P6 pb-kozos: közös lista, másolat és új lista."""

# ruff: noqa: F821 - the check runner provides predicted


def check_shared(solution, stdout):
    """a: a közös lista"""
    predicted("a", [1, 2, 3, 5], "a b.append(3) még a közös listát bővítette, a 4 viszont a másolatba került")


def check_moved(solution, stdout):
    """b: új listára mutat"""
    predicted("b", [0], "a b = [0] után a b már nem az a listájára mutat, ezért az 5 sem kerül bele")


def check_copy(solution, stdout):
    """c: másolat"""
    predicted("c", [1, 2, 4], "a c a harmadik sorban különvált")
