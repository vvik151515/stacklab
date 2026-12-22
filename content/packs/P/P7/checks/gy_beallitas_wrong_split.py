def beolvas(szoveg):
    """Szótár a 'kulcs=érték; kulcs=érték' alakú szövegből."""
    beallitas = {}
    if not szoveg.strip():
        return beallitas
    for resz in szoveg.split(";"):
        kulcs, ertek = resz.split("=")[:2]
        beallitas[kulcs.strip()] = ertek.strip()
    return beallitas


def kiegeszit(sajat, alap):
    """Új szótár: az alapértékek, felülírva a saját értékekkel."""
    eredmeny = dict(alap)
    eredmeny.update(sajat)
    return eredmeny


def ismeretlen(sajat, alap):
    """A program által nem ismert kulcsok, rendezve."""
    return sorted(set(sajat).difference(alap))


ALAP = {"port": "8080", "naplozas": "info", "cel": ""}
sajat = beolvas("port=9000; naplzas=debug; cel=http://10.0.0.5/?q=1")
print(kiegeszit(sajat, ALAP))
print("Ismeretlen beállítás:", ismeretlen(sajat, ALAP))
