"""P2 pb-tipusok: öt átalakítás fejben."""

# ruff: noqa: F821 - the check runner provides predicted


def check_sums(solution, stdout):
    """összeadás számmal és szöveggel"""
    predicted("elso", 15, "az int után mindkét oldal szám")
    predicted("masodik", "123", "mindkét oldal szöveg: a + egymás után illeszti őket, az eredmény is szöveg")
    predicted("negyedik", "50", "a str után mindkét oldal szöveg")


def check_int(solution, stdout):
    """int számból és szövegből"""
    predicted("harmadik", 7, "az int levágja a tört részt, nem kerekít")
    predicted("otodik", "hiba", "az int szövegben csak egész szám leírását fogadja el")
