"""E1a pb-utvonal: a felezés lépései."""

# ruff: noqa: F821 - the check runner provides predicted


def check_path(solution, stdout):
    """a kérdések sorban"""
    predicted(
        "kerdesek", [8, 12, 10, 11], "mindig a két ismert végpont közepén kérdezünk, amíg szomszédosak nem lesznek"
    )


def check_double(solution, stdout):
    """négyszer annyi láda"""
    predicted("hatvannegy", 6, "minden duplázás egyetlen kérdést ad hozzá a négyhez")
