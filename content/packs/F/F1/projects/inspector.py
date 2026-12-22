# Adatvizsgáló, 1. változat (F1): egy méret bájtban, két mértékegységben, a lemezen és a vonalon.
# A 9. fejezetben számokat és biteket, a 10. fejezetben szövegeket is vizsgál.

import math

EZRES = ["B", "kB", "MB", "GB", "TB"]
KETTES = ["B", "KiB", "MiB", "GiB", "TiB"]
BLOKK = 4096
VONAL_MBIT = 100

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


meretek = []
while True:
    sor = input("Méret (üres: vége): ").strip()
    if not sor:
        break
    bajt = bajtban(sor)
    if bajt is None:
        print(f"  Nem értem: {sor}. Példák: 1500000, 700 MiB, 4.7 GB")
        continue
    meretek.append(bajt)
    for resz in sorok(bajt):
        print(resz)

print(f"Összesen: {len(meretek)} méret, {sum(meretek)} bájt")
