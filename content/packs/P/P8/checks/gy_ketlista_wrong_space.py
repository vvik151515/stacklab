def nevek(fajl):
    """A fájlban szereplő nevek halmaza, a tárolás módjától függetlenül."""
    talalt = set()
    with open(fajl, encoding="utf-8-sig") as f:
        for sor in f:
            if sor.strip():
                talalt.add(sor.rstrip("\n"))
    return talalt


def felsorolas(halmaz):
    return ", ".join(sorted(halmaz)) or "senki"


jelentkezett = nevek("jelentkezett.txt")
befizetett = nevek("befizetett.txt")
print("Nem fizetett:", felsorolas(jelentkezett.difference(befizetett)))
print("Nem jelentkezett:", felsorolas(befizetett.difference(jelentkezett)))
