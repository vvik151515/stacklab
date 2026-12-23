"""P6 pb-alak: egy vagy sok dolog, egy vagy több adattal."""

# ruff: noqa: F821 - the check runner provides predicted


def check_one(solution, stdout):
    """egy dolog: könyv, eladott jegyek"""
    predicted("egy_konyv", "tuple", "egy dolog, három különböző szerepű adattal")
    predicted("eladott_jegyek", "egy érték", "csak a darabszám kell, az egyes eladások nem")


def check_many(solution, stdout):
    """sok dolog: hőmérsékletek, könyvek, látogatók"""
    predicted("heti_homersekletek", "lista", "hét egyforma szerepű szám, sorrendben")
    predicted("konyvtar", "tuple-ök listája", "sok könyv, mindegyik három adattal")
    predicted("latogatok", "tuple-ök listája", "sok látogató, mindegyik névvel és időponttal")
