"""D2 pb-megall: hol áll meg a teszt."""

# ruff: noqa: F821 - the check runner provides predicted


def check_stops(solution, stdout):
    """meddig jut el"""
    predicted("kiirt", 3, "a 100 és a 104 átmegy, a harmadik szám kiíródik, és utána bukik el")
    predicted("masik", "nem", "az assert az első hibánál megállítja a programot")


def check_message(solution, stdout):
    """a hibaüzenet"""
    predicted("uzenet", "105: 110 kellene, de 100 lett", "az f-szövegbe az ar, a vart és a kapott értéke kerül")
