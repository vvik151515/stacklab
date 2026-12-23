# Szervermonitor, 10. változat (D3): érti az időpontokat, és észreveszi, ha egy szerver elhallgatott.
# A 23. fejezetben minden beállítás egyetlen TOML-fájlba kerül.

import statistics
from datetime import datetime, timedelta, timezone
from pathlib import Path

ALAP_HATAR = (80, 90)
HATAROK = {"adatbázis": (70, 85), "mentés": (90, 95)}
SULY = {"KRITIKUS": 0, "FIGYELEM": 1, "OK": 2}
CSEND = timedelta(minutes=15)  # ennyi idő után számít egy szerver hallgatónak


def szazalek(resz, egesz):
    """Hány százaléka a rész az egésznek. Előbb szoroz: 58 / 100 * 100 értéke 57.99999999999999 lenne."""
    return resz * 100 / egesz


def vilagido(szoveg):
    """Egy ISO-alakú, eltolást is tartalmazó időpont világidőben; más szövegnél ValueError, az okkal."""
    try:
        mikor = datetime.fromisoformat(szoveg)
    except ValueError:
        raise ValueError(f"nem időpont az eleje: {szoveg}")
    if mikor.tzinfo is None:
        raise ValueError(f"hiányzik az időpont eltolása: {szoveg}")
    return mikor.astimezone(timezone.utc)


def rekord(mezok):
    """Egy mérés mezőiből a szerver rekordja; hibás mezőknél ValueError, az okkal."""
    if len(mezok) != 7:
        raise ValueError(f"hét mező kell, {len(mezok)} van")
    mikor = vilagido(mezok[0])
    try:
        lemez, lemez_foglalt, memoria, memoria_foglalt = [int(mezo) for mezo in mezok[3:]]
    except ValueError:
        raise ValueError(f"egész számok kellenek, ez jött: {' '.join(mezok[3:])}")
    if lemez <= 0 or memoria <= 0:
        raise ValueError("a méret legyen nagyobb 0-nál")
    if not 0 <= lemez_foglalt <= lemez or not 0 <= memoria_foglalt <= memoria:
        raise ValueError("a foglalt rész 0 és a méret közé essen")
    return {
        "mikor": mikor,
        "szerep": mezok[2].lower(),
        "lemez": szazalek(lemez_foglalt, lemez),
        "memoria": szazalek(memoria_foglalt, memoria),
    }


def beolvas(sorok):
    """Név -> a legkésőbbi mérés rekordja; a hibás sorok (sorszám, ok) párban."""
    szerverek = {}
    hibasak = []
    for szam, sor in enumerate(sorok, start=1):
        sor = sor.strip()
        if not sor or sor.startswith("#"):
            continue
        mezok = sor.split()
        try:
            adat = rekord(mezok)
        except ValueError as hiba:
            hibasak.append((szam, str(hiba)))
            continue
        nev = mezok[1].upper()
        if nev not in szerverek or adat["mikor"] >= szerverek[nev]["mikor"]:
            szerverek[nev] = adat
    return szerverek, hibasak


def hatarok(sorok):
    """Szerepkör -> (figyelmeztetés, kritikus); az első rossz sornál ValueError, a sorszámmal."""
    talalt = {}
    for szam, sor in enumerate(sorok, start=1):
        sor = sor.strip()
        if not sor or sor.startswith("#"):
            continue
        try:
            szerep, figyelmeztetes, kritikus = sor.split(";")
            figyelmeztetes, kritikus = int(figyelmeztetes), int(kritikus)
        except ValueError:
            raise ValueError(f"{szam}. sor: szerepkör;egész;egész kell, ez jött: {sor}")
        if not 0 < figyelmeztetes < kritikus <= 100:
            raise ValueError(f"{szam}. sor: 0 < figyelmeztetés < kritikus <= 100 kell, ez jött: {sor}")
        talalt[szerep.strip().lower()] = (figyelmeztetes, kritikus)
    return talalt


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


def hallgatok(szerverek, most):
    """(név, csend) párok, a legrégebben hallgatóval kezdve."""
    csendek = [(nev, most - adat["mikor"]) for nev, adat in szerverek.items()]
    return sorted([par for par in csendek if par[1] >= CSEND], key=lambda par: (-par[1], par[0]))


def jelentes(szerverek, most):
    """A teljes jelentés sorai."""
    atlag = statistics.mean([adat["lemez"] for adat in szerverek.values()])
    sorok = [
        f"Utolsó mérés: {most.isoformat()}",
        "",
        *tablazat(szerverek),
        "",
        osszesites(szerverek),
        *szerepek(szerverek),
        f"Átlagos lemezfoglaltság: {atlag:.1f}%",
    ]
    gondok = [nev for nev in rangsor(szerverek) if allapot(szerverek[nev]) != "OK"]
    if gondok:
        sorok.append("Teendő van: " + ", ".join(gondok))
    csend = [f"{nev} ({int(ido.total_seconds() // 60)} perce)" for nev, ido in hallgatok(szerverek, most)]
    if csend:
        sorok.append("Hallgat: " + ", ".join(csend))
    return sorok


def szol(mezok):
    """Igaz, ha a rekord ezekre a mezőkre ValueError kivételt ad."""
    try:
        rekord(mezok)
    except ValueError:
        return True
    return False


assert vilagido("2027-03-03T08:00+01:00") == vilagido("2027-03-03T07:00Z")
assert beolvas([]) == ({}, [])
assert beolvas(["# fejléc\n", "\n", "2027-03-03T07:00Z web01 web 100\n"])[1] == [(3, "hét mező kell, 4 van")]
kesett = ["2027-03-03T08:30+01:00 a web 100 10 100 1\n", "2027-03-03T07:00Z a web 100 90 100 1\n"]
assert beolvas(kesett)[0]["A"]["lemez"] == 10
IDO = "2027-03-03T07:00Z"
assert not szol(f"{IDO} a web 100 100 7 0".split())
assert szol(f"{IDO} a web 100 101 7 0".split()) and szol(f"{IDO} a web 0 0 7 0".split())
assert szol("reggel a web 100 10 7 0".split()) and szol("2027-03-03T07:00 a web 100 10 7 0".split())
assert hatarok(["# fejléc\n", "web;70;85\n"]) == {"web": (70, 85)}

try:
    with open("hatarok.txt", encoding="utf-8") as f:
        HATAROK.update(hatarok(f))
except FileNotFoundError:
    pass  # nem kötelező fájl, a beépített határok érvényesek
except ValueError as hiba:
    raise SystemExit(f"hatarok.txt, {hiba}")

try:
    with open("meresek.log", encoding="utf-8") as f:
        szerverek, hibasak = beolvas(f)
except FileNotFoundError:
    raise SystemExit("Nincs meresek.log.")

for szam, ok in hibasak:
    print(f"Hibás sor ({szam}): {ok}")
if not szerverek:
    raise SystemExit("Nincs érvényes mérés.")

most = max([adat["mikor"] for adat in szerverek.values()])
uj = Path("jelentes.uj")
uj.write_text("\n".join(jelentes(szerverek, most)) + "\n", encoding="utf-8")
uj.replace("jelentes.txt")
with open("elozmeny.txt", "a", encoding="utf-8") as f:
    print(most.isoformat(), osszesites(szerverek), file=f)
print(f"{len(szerverek)} szerver, {len(hibasak)} hibás sor")
