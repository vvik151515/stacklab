# Szervermonitor, 11. változat (P10): minden beállítása a monitor.toml fájlban van,
# és a jelentést más programok is el tudják olvasni.

import json
import statistics
import tomllib
from datetime import datetime, timezone
from pathlib import Path

BEEPITETT = {
    "csend_perc": 15,  # ennyi perc után számít egy szerver hallgatónak
    "alap": {"figyelem": 80, "kritikus": 90},
    "szerepek": {
        "adatbázis": {"figyelem": 70, "kritikus": 85},
        "mentés": {"figyelem": 90, "kritikus": 95},
    },
}
SULY = {"KRITIKUS": 0, "FIGYELEM": 1, "OK": 2}


def egesz(ertek):
    """Igaz, ha az érték egész szám. A True is int, ezért azt külön ki kell zárni."""
    return isinstance(ertek, int) and not isinstance(ertek, bool)


def hatarpar(hely, alap, sajat):
    """Az alap két határa, a saját értékekkel felülírva; rossz értéknél ValueError, a hellyel."""
    if not isinstance(sajat, dict):
        raise ValueError(f"{hely}: figyelem és kritikus kell alá, ez jött: {sajat!r}")
    figyelem = sajat.get("figyelem", alap["figyelem"])
    kritikus = sajat.get("kritikus", alap["kritikus"])
    if not egesz(figyelem) or not egesz(kritikus) or not 0 < figyelem < kritikus <= 100:
        raise ValueError(f"{hely}: egész számok kellenek, 0 < figyelem < kritikus <= 100, ez jött: {figyelem!r} és {kritikus!r}")
    return {"figyelem": figyelem, "kritikus": kritikus}


def beallitasok(sajat):
    """A beépített beállítások, a sajátokkal kiegészítve. A BEEPITETT nem változik."""
    csend = sajat.get("csend_perc", BEEPITETT["csend_perc"])
    if not egesz(csend) or csend <= 0:
        raise ValueError(f"csend_perc: pozitív egész szám kell, ez jött: {csend!r}")
    alap = hatarpar("alap", BEEPITETT["alap"], sajat.get("alap", {}))
    szerepek = dict(BEEPITETT["szerepek"])
    sajat_szerepek = sajat.get("szerepek", {})
    if not isinstance(sajat_szerepek, dict):
        raise ValueError(f"szerepek: szerepkörönként egy tábla kell, ez jött: {sajat_szerepek!r}")
    for szerep, hatar in sajat_szerepek.items():
        kisbetus = szerep.lower()
        szerepek[kisbetus] = hatarpar(f"szerepek.{szerep}", szerepek.get(kisbetus, alap), hatar)
    return {"csend_perc": csend, "alap": alap, "szerepek": szerepek}


def ismeretlenek(sajat):
    """Azoknak a kulcsoknak az útja, amelyeket a program nem ismer, ábécérendben."""
    utak = [kulcs for kulcs in sajat if kulcs not in BEEPITETT]
    tablak = {"alap": sajat.get("alap")}
    szerepek = sajat.get("szerepek")
    if isinstance(szerepek, dict):
        for szerep, hatar in szerepek.items():
            tablak[f"szerepek.{szerep}"] = hatar
    for hely, tabla in tablak.items():
        if isinstance(tabla, dict):
            utak += [f"{hely}.{kulcs}" for kulcs in tabla if kulcs not in BEEPITETT["alap"]]
    return sorted(utak)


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


def rosszabbik(adat):
    """A két foglaltság közül a nagyobb."""
    return max(adat["lemez"], adat["memoria"])


def allapot(adat, beallitas):
    """A szerver állapota a szerepköréhez tartozó határok alapján."""
    hatar = beallitas["szerepek"].get(adat["szerep"], beallitas["alap"])
    if rosszabbik(adat) >= hatar["kritikus"]:
        return "KRITIKUS"
    if rosszabbik(adat) >= hatar["figyelem"]:
        return "FIGYELEM"
    return "OK"


def jelentesadat(szerverek, beallitas):
    """A jelentes.json tartalma. A szöveges jelentés is ebből készül, így a kettő nem mondhat mást."""
    most = max([adat["mikor"] for adat in szerverek.values()])
    allapotok = {nev: allapot(adat, beallitas) for nev, adat in szerverek.items()}
    sorrend = sorted(szerverek, key=lambda nev: (SULY[allapotok[nev]], -rosszabbik(szerverek[nev]), nev))
    csendek = [(nev, int((most - adat["mikor"]).total_seconds() // 60)) for nev, adat in szerverek.items()]
    csendek.sort(key=lambda par: (szerverek[par[0]]["mikor"], par[0]))
    return {
        "utolso_meres": most.isoformat(),
        "szerverek": [
            {
                "nev": nev,
                "szerep": szerverek[nev]["szerep"],
                "lemez": round(szerverek[nev]["lemez"], 1),
                "memoria": round(szerverek[nev]["memoria"], 1),
                "allapot": allapotok[nev],
            }
            for nev in sorrend
        ],
        "osszesites": {nev: list(allapotok.values()).count(nev) for nev in ("OK", "FIGYELEM", "KRITIKUS")},
        "hallgat": [{"nev": nev, "perc": perc} for nev, perc in csendek if perc >= beallitas["csend_perc"]],
    }


def osszesites(adat):
    """Állapotonként a szerverek száma, egy sorban."""
    return ", ".join([f"{nev}: {db}" for nev, db in adat["osszesites"].items()])


def szerepsorok(adat):
    """Szerepkörönként egy sor: darabszám és a legrosszabb állapot."""
    csoport = {}
    for szerver in adat["szerverek"]:
        csoport.setdefault(szerver["szerep"], []).append(szerver["allapot"])
    return [
        f"{szerep}: {len(allapotok)} szerver, {min(allapotok, key=lambda a: SULY[a])}"
        for szerep, allapotok in sorted(csoport.items())
    ]


def jelentes(adat, atlag):
    """A szöveges jelentés sorai."""
    sorok = [
        f"Utolsó mérés: {adat['utolso_meres']}",
        "",
        f"{'Szerver':<12}{'Szerepkör':<12}{'Lemez':>8}{'Memória':>10}  Állapot",
    ]
    for szerver in adat["szerverek"]:
        szazalekok = f"{szerver['lemez']:>7.1f}%{szerver['memoria']:>9.1f}%"
        sorok.append(f"{szerver['nev']:<12}{szerver['szerep']:<12}{szazalekok}  {szerver['allapot']}")
    sorok += ["", osszesites(adat), *szerepsorok(adat), f"Átlagos lemezfoglaltság: {atlag:.1f}%"]
    gondok = [szerver["nev"] for szerver in adat["szerverek"] if szerver["allapot"] != "OK"]
    if gondok:
        sorok.append("Teendő van: " + ", ".join(gondok))
    if adat["hallgat"]:
        sorok.append("Hallgat: " + ", ".join([f"{h['nev']} ({h['perc']} perce)" for h in adat["hallgat"]]))
    return sorok


def szol(fuggveny, ertek):
    """Igaz, ha a függvény erre az értékre ValueError kivételt ad."""
    try:
        fuggveny(ertek)
    except ValueError:
        return True
    return False


IDO = "2027-03-03T07:00Z"
assert vilagido("2027-03-03T08:00+01:00") == vilagido(IDO)
assert beolvas([]) == ({}, [])
assert beolvas(["# fejléc\n", "\n", f"{IDO} web01 web 100\n"])[1] == [(3, "hét mező kell, 4 van")]
kesett = ["2027-03-03T08:30+01:00 a web 100 10 100 1\n", f"{IDO} a web 100 90 100 1\n"]
assert beolvas(kesett)[0]["A"]["lemez"] == 10
assert not szol(rekord, f"{IDO} a web 100 100 7 0".split())
assert szol(rekord, f"{IDO} a web 100 101 7 0".split()) and szol(rekord, f"{IDO} a web 0 0 7 0".split())
assert szol(rekord, "reggel a web 100 10 7 0".split()) and szol(rekord, "2027-03-03T07:00 a web 100 10 7 0".split())
assert beallitasok({}) == BEEPITETT
kesz = beallitasok({"alap": {"kritikus": 99}, "szerepek": {"adatbázis": {"figyelem": 60}, "web": {"figyelem": 70}}})
assert kesz["szerepek"]["adatbázis"] == {"figyelem": 60, "kritikus": 85}
assert kesz["szerepek"]["web"] == {"figyelem": 70, "kritikus": 99}
assert BEEPITETT["szerepek"]["adatbázis"] == {"figyelem": 70, "kritikus": 85}
assert szol(beallitasok, {"csend_perc": 0}) and szol(beallitasok, {"alap": {"figyelem": 95}})
assert ismeretlenek({"csend": 5, "szerepek": {"web": {"kritkus": 9}}}) == ["csend", "szerepek.web.kritkus"]

try:
    with open("monitor.toml", "rb") as f:
        sajat = tomllib.load(f)
except FileNotFoundError:
    sajat = {}  # nem kötelező fájl, a beépített értékek érvényesek
except ValueError as hiba:
    raise SystemExit(f"monitor.toml: {hiba}")

for ut in ismeretlenek(sajat):
    print("Ismeretlen beállítás:", ut)
try:
    beallitas = beallitasok(sajat)
except ValueError as hiba:
    raise SystemExit(f"monitor.toml, {hiba}")

try:
    with open("meresek.log", encoding="utf-8") as f:
        szerverek, hibasak = beolvas(f)
except FileNotFoundError:
    raise SystemExit("Nincs meresek.log.")

for szam, ok in hibasak:
    print(f"Hibás sor ({szam}): {ok}")
if not szerverek:
    raise SystemExit("Nincs érvényes mérés.")

adat = jelentesadat(szerverek, beallitas)
atlag = statistics.mean([szerver["lemez"] for szerver in szerverek.values()])
szoveges = Path("jelentes.txt.uj")
gepi = Path("jelentes.json.uj")
szoveges.write_text("\n".join(jelentes(adat, atlag)) + "\n", encoding="utf-8")
gepi.write_text(json.dumps(adat, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
szoveges.replace("jelentes.txt")  # csak akkor kerülnek a helyükre, ha már mindkettő teljes
gepi.replace("jelentes.json")
with open("elozmeny.txt", "a", encoding="utf-8") as f:
    print(adat["utolso_meres"], osszesites(adat), file=f)
print(f"{len(szerverek)} szerver, {len(hibasak)} hibás sor")
