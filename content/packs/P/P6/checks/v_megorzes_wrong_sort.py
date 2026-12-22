szoveg = """2026-12-14 teljes-51 410
2026-12-21 teljes-52 430
2026-11-30 teljes-49 395
2026-12-07 teljes-50 402"""

def mentesek(szoveg):
    """(dátum, név, gb) tuple-ök listája."""
    eredmeny = []
    for sor in szoveg.split("\n"):
        datum, nev, gb = sor.split()
        eredmeny.append((datum, nev, int(gb)))
    return eredmeny

def megorzes(lista, darab):
    """A megtartandó és a törölhető mentések, a legfrissebbel kezdve."""
    lista.sort(reverse=True)
    frissek = lista
    return frissek[:darab], frissek[darab:]

def osszes_gb(lista):
    """A mentések összmérete GB-ban."""
    return sum(gb for datum, nev, gb in lista)

marad, torolheto = megorzes(mentesek(szoveg), 2)
print("Marad:", ", ".join([nev for datum, nev, gb in marad]))
for datum, nev, gb in torolheto:
    print(f"Törölhető: {datum} {nev} ({gb} GB)")
print("Felszabadul:", osszes_gb(torolheto), "GB")
