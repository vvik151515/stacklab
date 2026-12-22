def belefer(szoveg, hely):
    """Igaz, ha a szöveg UTF-8-ban elfér ennyi bájton."""
    return len(szoveg.encode("utf-8")) <= hely


def levag(szoveg, hely):
    """A szöveg leghosszabb eleje, amely elfér ennyi bájton."""
    return szoveg.encode("utf-8")[:hely].decode("utf-8", errors="replace")


for nev in ("Kiss Anna", "Őry Örs", "Szűcs Győző"):
    print(nev, belefer(nev, 9), repr(levag(nev, 9)))
