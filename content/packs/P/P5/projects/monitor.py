# Szervermonitor, 5. változat (P5): a bekérés, a számítás, a döntés és a kiírás külön függvény.
# A 6. fejezetben a szerverek adatai listába kerülnek, így a végén rendezni is lehet őket.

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


def allapot(lemez, memoria, figyelmeztetes=FIGYELMEZTETES, kritikus=KRITIKUS):
    """A szerver állapota a rosszabbik érték alapján."""
    rosszabb = lemez if lemez > memoria else memoria
    if rosszabb >= kritikus:
        return "KRITIKUS"
    if rosszabb >= figyelmeztetes:
        return "FIGYELEM"
    return "OK"


def allapotsor(nev, lemez, memoria):
    """Egy szerver sora a jelentésben."""
    return f"  {nev:<10} lemez {lemez:5.1f}%  memória {memoria:5.1f}%  {allapot(lemez, memoria)}"


ok_db = 0
figyelem_db = 0
kritikus_db = 0
legtelibb_nev = None
legtelibb_szazalek = 0.0

while True:
    print()
    szerver = input("Szerver neve (üres: vége): ").strip().upper()
    if not szerver:
        break

    lemez_meret_gb = egesz_bekeres("  Lemez mérete (GB): ", minimum=1)
    lemez_foglalt_gb = egesz_bekeres("  Foglalt hely (GB): ", maximum=lemez_meret_gb)
    memoria_meret_mib = egesz_bekeres("  Memória (MiB): ", minimum=1)
    memoria_foglalt_mib = egesz_bekeres("  Foglalt memória (MiB): ", maximum=memoria_meret_mib)

    lemez = szazalek(lemez_foglalt_gb, lemez_meret_gb)
    memoria = szazalek(memoria_foglalt_mib, memoria_meret_mib)
    print(allapotsor(szerver, lemez, memoria))

    eredmeny = allapot(lemez, memoria)
    if eredmeny == "KRITIKUS":
        kritikus_db += 1
    elif eredmeny == "FIGYELEM":
        figyelem_db += 1
    else:
        ok_db += 1
    if legtelibb_nev is None or lemez > legtelibb_szazalek:
        legtelibb_nev = szerver
        legtelibb_szazalek = lemez

print("=" * 44)
if legtelibb_nev is None:
    print("Nem ellenőriztél szervert.")
else:
    print(f"Ellenőrzött szerverek: {ok_db + figyelem_db + kritikus_db}")
    print(f"OK: {ok_db}, FIGYELEM: {figyelem_db}, KRITIKUS: {kritikus_db}")
    print(f"A legtelibb lemez: {legtelibb_nev} ({legtelibb_szazalek:.1f}%)")
