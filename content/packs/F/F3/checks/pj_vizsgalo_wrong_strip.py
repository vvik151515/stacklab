# Adatvizsgáló, 3. változat (F3): méretek, számok és szövegek a bájtok szintjén.

import math
import unicodedata

EZRES = ["B", "kB", "MB", "GB", "TB"]
KETTES = ["B", "KiB", "MiB", "GiB", "TiB"]
BLOKK = 4096
VONAL_MBIT = 100
JEGYEK = "0123456789abcdef"
ALAPOK = {"0b": 2, "0x": 16}
LATHATATLAN = "\u00a0\u00ad\u200b\ufeff"

EGYSEG = {}  # kisbetűs egység -> bájt
for hatvany, nev in enumerate(EZRES):
    EGYSEG[nev.lower()] = 1000**hatvany
for hatvany, nev in enumerate(KETTES):
    EGYSEG[nev.lower()] = 1024**hatvany


def bajtban(szoveg):
    """A beírt méret bájtban, vagy None, ha a sor érthetetlen."""
    reszek = szoveg.replace(",", ".").split()
    if len(reszek) == 1:
        reszek.append("B")
    if len(reszek) != 2:
        return None
    szam, egyseg = reszek
    if not szam.replace(".", "", 1).isdecimal() or egyseg.lower() not in EGYSEG:
        return None
    return round(float(szam) * EGYSEG[egyseg.lower()])


def nagysag(bajt, lepes, egysegek):
    """A méret a legnagyobb egységben, amelyből legalább egy kitelik."""
    ertek = bajt
    hely = 0
    while ertek >= lepes and hely < len(egysegek) - 1:
        ertek /= lepes
        hely += 1
    return f"{ertek:.2f} {egysegek[hely]}"


def sorok(bajt):
    """A jelentés sorai egy mérethez."""
    blokkok = math.ceil(bajt / BLOKK)
    masodperc = math.ceil(bajt * 8 / (VONAL_MBIT * 1000**2))
    return [
        f"Bájt: {bajt}",
        f"Méret: {nagysag(bajt, 1000, EZRES)} = {nagysag(bajt, 1024, KETTES)}",
        f"Lemezen: {blokkok} blokk, {blokkok * BLOKK} bájt",
        f"Átvitel {VONAL_MBIT} Mbit/s vonalon: {masodperc} s",
    ]


def szambol(szoveg):
    """A beírt szám (tízes, 0b… vagy 0x… alakban), vagy None, ha érthetetlen."""
    jegyek = szoveg.strip().lower()
    alap = ALAPOK.get(jegyek[:2], 10)
    if alap != 10:
        jegyek = jegyek[2:]
    if not jegyek or not all(jegy in JEGYEK[:alap] for jegy in jegyek):
        return None
    return int(jegyek, alap)


def bajtokra(szam):
    """A szám bájtjai, a legnagyobb helyi értékűvel kezdve; a nulla is egy bájt."""
    bajtok = [szam % 256]
    while szam >= 256:
        szam //= 256
        bajtok.insert(0, szam % 256)
    return bajtok


def szam_sorok(szam):
    """A jelentés sorai egy számhoz."""
    bajtok = bajtokra(szam)
    kettes = [f"{bajt >> 4:04b} {bajt & 15:04b}" for bajt in bajtok]
    tizenhatos = [f"{bajt:02X}" for bajt in bajtok]
    elojeles = szam - 256 ** len(bajtok) if bajtok[0] >= 128 else szam
    return [
        f"Tízes: {szam}",
        f"Kettes: {' '.join(kettes)}",
        f"Tizenhatos: {' '.join(tizenhatos)}",
        f"Kicsi elöl: {' '.join(reversed(tizenhatos))}",
        f"Előjelesen: {elojeles}",
    ]


def szovegbol(szoveg):
    """A vizsgált szöveg változatlanul, vagy None, ha üres."""
    return szoveg or None


def szoveg_sorok(szoveg):
    """A jelentés sorai egy szöveghez."""
    adat = szoveg.encode("utf-8")
    rejtett = [f"U+{ord(k):04X}" for k in szoveg if k in LATHATATLAN or unicodedata.combining(k)]
    return [
        f"Karakterek: {len(szoveg)}",
        f"Kódpontok: {' '.join([f'U+{ord(k):04X}' for k in szoveg])}",
        f"UTF-8: {' '.join([f'{bajt:02X}' for bajt in adat])} ({len(adat)} bájt)",
        f"Rejtett: {' '.join(rejtett) or 'nincs'}",
    ]


def bajtokbol(szoveg):
    """Kétjegyű tizenhatos számokból bájtsorozat, vagy None, ha valamelyik hibás."""
    darabok = szoveg.lower().split()
    if not darabok:
        return None
    for darab in darabok:
        if len(darab) != 2 or not all(jegy in JEGYEK for jegy in darab):
            return None
    return bytes([int(darab, 16) for darab in darabok])


def bajt_sorok(adat):
    """A jelentés sorai egy bájtsorozathoz."""
    if all(bajt < 128 for bajt in adat):
        kodolas = "ASCII"
    elif adat.decode("utf-8", errors="ignore").encode("utf-8") == adat:
        kodolas = "UTF-8"
    else:
        kodolas = "nem UTF-8"
    olvasat = "cp1250" if kodolas == "nem UTF-8" else "utf-8"
    return [f"Kódolás: {kodolas}", f"Szövegként: {adat.decode(olvasat, errors='replace')}"]


meretek, szamok, szovegek = [], [], []
FAJTAK = {  # kulcsszó -> értelmező, jelentés, gyűjtő
    "szám": (szambol, szam_sorok, szamok),
    "szam": (szambol, szam_sorok, szamok),
    "szöveg": (szovegbol, szoveg_sorok, szovegek),
    "szoveg": (szovegbol, szoveg_sorok, szovegek),
    "bájtok": (bajtokbol, bajt_sorok, szovegek),
    "bajtok": (bajtokbol, bajt_sorok, szovegek),
}

while True:
    nyers = input("Méret, szám, szöveg vagy bájtok (üres: vége): ").strip()
    if not nyers.strip():
        break
    kulcsszo = nyers.split(" ")[0]
    if kulcsszo.lower() in FAJTAK:
        ertelmez, jelentes, gyujto = FAJTAK[kulcsszo.lower()]
        ertek = ertelmez(nyers[len(kulcsszo) + 1 :])
    else:
        jelentes, gyujto = sorok, meretek
        ertek = bajtban(nyers)
    if ertek is None:
        print(f"  Nem értem: {nyers}. Példák: 4.7 GB, szám 0xC8, szöveg Győr, bájtok C5 91")
        continue
    gyujto.append(ertek)
    for resz in jelentes(ertek):
        print(resz)

print(f"Összesen: {len(meretek)} méret, {sum(meretek)} bájt")
print(f"Vizsgált számok: {len(szamok)}")
print(f"Vizsgált szövegek: {len(szovegek)}")
