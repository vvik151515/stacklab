"""P7 pb-szerkezet: a kérdéshez illő adatszerkezet."""

# ruff: noqa: F821 - the check runner provides predicted


def check_membership(solution, stdout):
    """rendszámok: igen vagy nem"""
    predicted("rendszamok", "halmaz", "csak az a kérdés, benne van-e; sorrend és darabszám nem kell")


def check_queue(solution, stdout):
    """várakozók: érkezési sorrend"""
    predicted("varakozok", "lista", "itt az számít, ki hányadik")


def check_lookup(solution, stdout):
    """munkaórák: név alapján"""
    predicted("munkaorak", "szótár", "egy névhez tartozik egy szám, és a nevet ismered")


def check_single(solution, stdout):
    """egyetlen dolog adatai"""
    predicted("pont", "tuple", "két szám, mindig ennyi, és a sorrendjük magától értetődik")
    predicted("konyv", "szótár", "tíz adatnál már nem a hely, hanem a név mondja meg, melyik micsoda")
