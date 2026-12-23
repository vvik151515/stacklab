"""P4 pb-hova: mi kerül a ciklus elé, a magjába és utána."""

# ruff: noqa: F821 - the check runner provides predicted


def check_once_before(solution, stdout):
    """ami egyszer kell, a legelején"""
    predicted("szamlalo_nullazasa", "előtte", "ha a ciklusban nullázod, minden könyv után újraindul")


def check_every_round(solution, stdout):
    """ami minden könyvnél megtörténik"""
    predicted("kesesi_nap_bekerese", "benne", "minden könyvhöz külön válasz tartozik")
    predicted("legnagyobb_frissitese", "benne", "minden új késést össze kell vetni az eddigi legnagyobbal")
    predicted("ures_sor_vizsgalata", "benne", "bármelyik válasz lehet az utolsó, ezért mindegyik után meg kell nézni")


def check_once_after(solution, stdout):
    """amihez az összes adat kell"""
    predicted("atlag_kiszamitasa", "utána", "az átlaghoz már minden könyv kell")
