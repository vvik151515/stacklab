def osszesit(sorok):
    oldalak = {}
    for sor in sorok:
        nev, cim, darab = sor.split(";")
        oldalak[nev] = oldalak.get(nev, 0) + int(darab)
    return oldalak


def rangsor(oldalak):
    parok = sorted(oldalak.items(), key=lambda par: str(par[1]), reverse=True)
    return [f"{darab} oldal: {nev}" for nev, darab in parok]


NAPLO = [
    "Zoli;Kincses sziget;240",
    "Eta;A két torony;420",
    "Zoli;Rumini;180",
    "Eta;A gyűrű szövetsége;600",
    "Zoli;Pöttyös Panni;120",
]
print(rangsor(osszesit(NAPLO)))
