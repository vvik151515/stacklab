# Szervermonitor, 8. változat (P8): mérések naplófájlból, jelentés fájlba, előzmény a korábbi futásokról.
# A 21. fejezetben a hiányzó fájl és a váratlan hiba kezelése jön.

import statistics

ALAP_HATAR = (80, 90)
HATAROK = {"adatbázis": (70, 85), "mentés": (90, 95)}
SULY = {"KRITIKUS": 0, "FIGYELEM": 1, "OK": 2}


def szazalek(resz, egesz):
    """Hány százaléka a rész az egésznek."""
    return resz / egesz * 100


def rekord(mezok):
    """Egy mérés mezőiből a szerver rekordja, vagy None, ha a mezők hibásak."""
    if len(mezok) != 7 or not all([mezo.isdecimal() for mezo in mezok[3:]]):
        return None
    lemez, lemez_foglalt, memoria, memoria_foglalt = [int(mezo) for mezo in mezok[3:]]
    if lemez == 0 or memoria == 0 or lemez_foglalt > lemez or memoria_foglalt > memoria:
        return None
    return {
        "szerep": mezok[2].lower(),
        "lemez": szazalek(lemez_foglalt, lemez),
        "memoria": szazalek(memoria_foglalt, memoria),
    }


def beolvas(sorok):
    """Név -> az utolsó mérés rekordja; a hibás sorok (sorszám, sor) párban; az utolsó jó időpont."""
    szerverek = {}
    hibasak = []
    utolso = ""
    for szam, sor in enumerate(sorok, start=1):
        sor = sor.strip()
        if not sor or sor.startswith("#"):
            continue
        mezok = sor.split()
        adat = rekord(mezok)
        if adat is None:
            hibasak.append((szam, sor))
            continue
        szerverek[mezok[1].upper()] = adat
        utolso = mezok[0]
    return szerverek, hibasak, utolso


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


def jelentes(szerverek):
    """A teljes jelentés sorai."""
    if not szerverek:
        return ["Nincs mérés."]
    atlag = statistics.mean([adat["lemez"] for adat in szerverek.values()])
    sorok = [*tablazat(szerverek), "", osszesites(szerverek), *szerepek(szerverek), f"Átlagos lemezfoglaltság: {atlag:.1f}%"]
    gondok = [nev for nev in rangsor(szerverek) if allapot(szerverek[nev]) != "OK"]
    if gondok:
        sorok.append("Teendő van: " + ", ".join(gondok))
    return sorok


assert beolvas([]) == ({}, [], "")
assert beolvas(["# fejléc\n", "\n", "t1 web01 web 100\n"]) == ({}, [(3, "t1 web01 web 100")], "")
assert beolvas(["t1 a web 100 90 100 1\n", "t2 a web 100 10 100 1\n"])[0]["A"]["lemez"] == 10

with open("meresek.log", encoding="utf-8") as f:
    szerverek, hibasak, utolso = beolvas(f)

with open("jelentes.txt", "w", encoding="utf-8") as f:
    print("\n".join(jelentes(szerverek)), file=f)
if szerverek:
    with open("elozmeny.txt", "w", encoding="utf-8") as f:
        print(utolso, osszesites(szerverek), file=f)

for szam, sor in hibasak:
    print(f"Hibás sor ({szam}): {sor}")
print(f"{len(szerverek)} szerver, {len(hibasak)} hibás sor")
