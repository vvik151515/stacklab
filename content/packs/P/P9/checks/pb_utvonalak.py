"""P9 pb-utvonalak: melyik ág fut le, és milyen sorrendben."""

# ruff: noqa: F821 - the check runner provides predicted


def check_first(solution, stdout):
    """hiba nélkül"""
    predicted("elso", "ABDEF", "nincs hiba: a try végigfut, utána melyik két ág jön még, és mi áll a szerkezet alatt?")


def check_second(solution, stdout):
    """elkapott hiba, return az ágban"""
    predicted("masodik", "ACE", "az int elbukik, az ágban pedig return van; a kilépés előtt még lefut valami")


def check_third(solution, stdout):
    """kivétel, amelyre nincs ág"""
    predicted("harmadik", "AE", "a TypeError nem ValueError, az ág tehát nem illik rá; mi az, ami ilyenkor is lefut?")
