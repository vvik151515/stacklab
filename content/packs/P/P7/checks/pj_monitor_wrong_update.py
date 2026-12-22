# Szervermonitor, 7. változat (P7): rekordok név szerint, szerepkörönkénti határértékek és összesítés.
# A 12. fejezetben az adatok fájlból jönnek, és a jelentés fájlba kerül.

import statistics

ALAP_HATAR = (80, 90)
HATAROK = {"adatbázis": (70, 85), "mentés": (90, 95)}
SULY = {"KRITIKUS": 0, "FIGYELEM": 1, "OK": 2}


def egesz_bekeres(kerdes, minimum=0, maximum=None):
    """Addig kérdez, amíg a határok közé eső egész számot nem kap."""
    while True:
        szoveg = input(kerdes).strip()
        if not szoveg.isdecimal():
            print("  Egész számot adj meg.")
            continue
        ertek = int(szoveg)
        if ertek < minimum:
            print(f"  Legalább {minimum} legyen.")
        elif maximum is not None and ertek > maximum:
            print(f"  Legfeljebb {maximum} legyen.")
        else:
            return ertek


def szazalek(resz, egesz):
    """Hány százaléka a rész az egésznek."""
    return resz / egesz * 100


def szerver_bekeres():
    """Egy szerver rekordja a felhasználó válaszaiból."""
    szerep = input("  Szerepkör (üres: egyéb): ").strip().lower() or "egyéb"
    lemez_meret_gb = egesz_bekeres("  Lemez mérete (GB): ", minimum=1)
    lemez_foglalt_gb = egesz_bekeres("  Foglalt hely (GB): ", maximum=lemez_meret_gb)
    memoria_meret_mib = egesz_bekeres("  Memória (MiB): ", minimum=1)
    memoria_foglalt_mib = egesz_bekeres("  Foglalt memória (MiB): ", maximum=memoria_meret_mib)
    return {
        "szerep": szerep,
        "lemez": szazalek(lemez_foglalt_gb, lemez_meret_gb),
        "memoria": szazalek(memoria_foglalt_mib, memoria_meret_mib),
    }


def rosszabbik(adat):
    """A két foglaltság közül a nagyobb."""
    return max(adat["lemez"], adat["memoria"])


def allapot(adat):
    """A szerver állapota a szerepköréhez tartozó határok alapján."""
    figyelmeztetes, kritikus = HATAROK.get(adat["szerep"], ALAP_HATAR)
    if rosszabbik(adat) >= kritikus:
        return "KRITIKUS"
    if rosszabbik(adat) >= figyelmeztetes:
        return "FIGYELEM"
    return "OK"


def rangsor(szerverek):
    """A nevek, a legsúlyosabb szerverrel az elején."""
    return sorted(szerverek, key=lambda nev: (SULY[allapot(szerverek[nev])], -rosszabbik(szerverek[nev]), nev))


def tablazat(szerverek):
    """A jelentés sorai, a fejléccel együtt."""
    sorok = [f"{'Szerver':<12}{'Szerepkör':<12}{'Lemez':>8}{'Memória':>10}  Állapot"]
    for nev in rangsor(szerverek):
        adat = szerverek[nev]
        sorok.append(f"{nev:<12}{adat['szerep']:<12}{adat['lemez']:>7.1f}%{adat['memoria']:>9.1f}%  {allapot(adat)}")
    return sorok


def osszesites(szerverek):
    """Állapotonként a szerverek száma, egy sorban."""
    allapotok = [allapot(adat) for adat in szerverek.values()]
    return ", ".join([f"{nev}: {allapotok.count(nev)}" for nev in ("OK", "FIGYELEM", "KRITIKUS")])


def szerepek(szerverek):
    """Szerepkörönként egy sor: darabszám és a legrosszabb állapot."""
    csoport = {}
    for adat in szerverek.values():
        csoport.setdefault(adat["szerep"], []).append(allapot(adat))
    return [
        f"{szerep}: {len(allapotok)} szerver, {min(allapotok, key=lambda a: SULY[a])}"
        for szerep, allapotok in sorted(csoport.items())
    ]


szerverek = {}  # név -> {"szerep", "lemez", "memoria"}

while True:
    print()
    nev = input("Szerver neve (üres: vége): ").strip().upper()
    if not nev:
        break
    if nev in szerverek:
        print(f"  {nev} már szerepel, az adatait frissítem.")
    if nev not in szerverek:
        szerverek[nev] = szerver_bekeres()
    else:
        szerver_bekeres()

print("=" * 54)
if not szerverek:
    print("Nem ellenőriztél szervert.")
else:
    print("\n".join(tablazat(szerverek)))
    print()
    print(osszesites(szerverek))
    print("\n".join(szerepek(szerverek)))
    print(f"Átlagos lemezfoglaltság: {statistics.mean([adat['lemez'] for adat in szerverek.values()]):.1f}%")
    gondok = [nev for nev in rangsor(szerverek) if allapot(szerverek[nev]) != "OK"]
    if gondok:
        print("Teendő van:", ", ".join(gondok))
