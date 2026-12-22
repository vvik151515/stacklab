# Adatvizsgáló, 2. változat (F2): méretek, és számok a bájtok szintjén.
# A 10. fejezetben szövegeket is vizsgál.

import math

EZRES = ["B", "kB", "MB", "GB", "TB"]
KETTES = ["B", "KiB", "MiB", "GiB", "TiB"]
BLOKK = 4096
VONAL_MBIT = 100
JEGYEK = "0123456789abcdef"
ALAPOK = {"0b": 2, "0x": 16}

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
    jegyek = szoveg.lower()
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


meretek = []
szamok = []
while True:
    sor = input("Méret vagy szám (üres: vége): ").strip()
    if not sor:
        break
    szavak = sor.split()
    if szavak[0].lower() in ("szám", "szam"):
        ertek = szambol(" ".join(szavak[1:]))
        gyujto, jelentes = meretek, szam_sorok
    else:
        ertek = bajtban(sor)
        gyujto, jelentes = meretek, sorok
    if ertek is None:
        print(f"  Nem értem: {sor}. Példák: 1500000, 4.7 GB, szám 200, szám 0xC8")
        continue
    gyujto.append(ertek)
    for resz in jelentes(ertek):
        print(resz)

print(f"Összesen: {len(meretek)} méret, {sum(meretek)} bájt")
print(f"Vizsgált számok: {len(szamok)}")
