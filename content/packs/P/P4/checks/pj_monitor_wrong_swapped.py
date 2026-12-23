# Szervermonitor, 4. változat (P4): több szervert ellenőriz, érvényes adatig kérdez, és összesít.
# Az 5. fejezetben a négyszer ismétlődő bekérő kód egyetlen függvény lesz.

FIGYELMEZTETES = 80
KRITIKUS = 90

szerverek = 0
ok_db = 0
figyelem_db = 0
kritikus_db = 0
legtelibb_nev = ""
legtelibb_szazalek = -1.0

while True:
    print()
    szerver = input("Szerver neve (üres: vége): ").strip().upper()
    if not szerver:
        break

    while True:
        szoveg = input("  Lemez mérete (GB): ").strip()
        if szoveg.isdecimal():
            lemez_meret_gb = int(szoveg)
            break
        print("  Egész számot adj meg.")
    while True:
        szoveg = input("  Foglalt hely (GB): ").strip()
        if szoveg.isdecimal():
            lemez_foglalt_gb = int(szoveg)
            break
        print("  Egész számot adj meg.")
    while True:
        szoveg = input("  Memória (MiB): ").strip()
        if szoveg.isdecimal():
            memoria_meret_mib = int(szoveg)
            break
        print("  Egész számot adj meg.")
    while True:
        szoveg = input("  Foglalt memória (MiB): ").strip()
        if szoveg.isdecimal():
            memoria_foglalt_mib = int(szoveg)
            break
        print("  Egész számot adj meg.")

    lemez_szazalek = lemez_foglalt_gb / lemez_meret_gb * 100 if lemez_meret_gb > 0 else 0.0
    memoria_szazalek = memoria_foglalt_mib / memoria_meret_mib * 100 if memoria_meret_mib > 0 else 0.0

    if lemez_szazalek >= KRITIKUS or memoria_szazalek >= KRITIKUS:
        allapot = "KRITIKUS"
        kritikus_db += 1
    elif lemez_szazalek >= FIGYELMEZTETES or memoria_szazalek >= FIGYELMEZTETES:
        allapot = "FIGYELEM"
        figyelem_db += 1
    else:
        allapot = "OK"
        ok_db += 1
    szerverek += 1

    if lemez_szazalek > legtelibb_szazalek:
        legtelibb_szazalek = lemez_szazalek
        legtelibb_nev = szerver

    print(f"  {szerver:<10} lemez {memoria_szazalek:5.1f}%  memória {lemez_szazalek:5.1f}%  {allapot}")

print("=" * 44)
if szerverek == 0:
    print("Nem ellenőriztél szervert.")
else:
    print(f"Ellenőrzött szerverek: {szerverek}")
    print(f"OK: {ok_db}, FIGYELEM: {figyelem_db}, KRITIKUS: {kritikus_db}")
    print(f"A legtelibb lemez: {legtelibb_nev} ({legtelibb_szazalek:.1f}%)")
