# Szervermonitor, 6. változat (P6): a szerverek adatai listába kerülnek, a jelentés súlyosság szerint rendezett.
# A 7. fejezetben a tuple-ök helyét szótárak veszik át, és a mezőknek nevük lesz.

import statistics

FIGYELMEZTETES = 80
KRITIKUS = 90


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


def rosszabbik(szerver):
    """A két foglaltság közül a nagyobb: ez dönti el az állapotot és a sorrendet."""
    return max(szerver[1], szerver[2])


def allapot(szerver, figyelmeztetes=FIGYELMEZTETES, kritikus=KRITIKUS):
    """A szerver állapota a rosszabbik érték alapján."""
    if rosszabbik(szerver) >= kritikus:
        return "KRITIKUS"
    if rosszabbik(szerver) >= figyelmeztetes:
        return "FIGYELEM"
    return "OK"


def rangsor(szerverek):
    """Új lista, a legsúlyosabb szerverrel az elején; egyezésnél név szerint."""
    return sorted(szerverek, key=lambda szerver: (-rosszabbik(szerver), szerver[0]))


def darab(szerverek, keresett):
    """Hány szerver van az adott állapotban."""
    return sum(1 for szerver in szerverek if allapot(szerver) == keresett)


def tablazat(szerverek):
    """A jelentés sorai, a fejléccel együtt."""
    sorok = [f"{'Szerver':<12}{'Lemez':>8}{'Memória':>10}  Állapot"]
    for szerver in szerverek:
        nev, lemez, memoria = szerver
        sorok.append(f"{nev:<12}{lemez:>7.1f}%{memoria:>9.1f}%  {allapot(szerver)}")
    return sorok


szerverek = []

while True:
    print()
    nev = input("Szerver neve (üres: vége): ").strip().upper()
    if not nev:
        break

    lemez_meret_gb = egesz_bekeres("  Lemez mérete (GB): ", minimum=1)
    lemez_foglalt_gb = egesz_bekeres("  Foglalt hely (GB): ", maximum=lemez_meret_gb)
    memoria_meret_mib = egesz_bekeres("  Memória (MiB): ", minimum=1)
    memoria_foglalt_mib = egesz_bekeres("  Foglalt memória (MiB): ", maximum=memoria_meret_mib)

    lemez = szazalek(lemez_foglalt_gb, lemez_meret_gb)
    memoria = szazalek(memoria_foglalt_mib, memoria_meret_mib)
    szerverek.append((nev, lemez, memoria))

print("=" * 44)
if not szerverek:
    print("Nem ellenőriztél szervert.")
else:
    print("\n".join(tablazat(rangsor(szerverek))))
    print()
    print(f"Ellenőrzött szerverek: {len(szerverek)}")
    print(", ".join([f"{nev}: {darab(szerverek, nev)}" for nev in ("OK", "FIGYELEM", "KRITIKUS")]))
    print(f"Átlagos lemezfoglaltság: {statistics.mean([lemez for nev, lemez, memoria in szerverek]):.1f}%")
    gondok = [szerver[0] for szerver in rangsor(szerverek) if allapot(szerver) != "OK"]
    if gondok:
        print("Teendő van:", ", ".join(gondok))
