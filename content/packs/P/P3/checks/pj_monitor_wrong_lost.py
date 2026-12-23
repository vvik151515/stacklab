# Szervermonitor, 3. változat (P3): ellenőrzi a bemenetet, és küszöbök alapján állapotot ad.
# A 4. fejezetben több szervert ellenőriz egymás után, és addig kérdez, amíg érvényes adatot nem kap.

FIGYELMEZTETES = 80
KRITIKUS = 90

szerver = input("Szerver neve: ").strip().upper()
if not szerver:
    szerver = "ISMERETLEN"
lemez_meret_gb = int(input("Lemez mérete (GB): ").strip())
lemez_foglalt_gb = int(input("Foglalt hely (GB): ").strip())
memoria_meret_mib = int(input("Memória (MiB): ").strip())
memoria_foglalt_mib = int(input("Foglalt memória (MiB): ").strip())
uptime_mp = int(input("Üzemidő (másodperc): ").strip())

lemez_szazalek = lemez_foglalt_gb / lemez_meret_gb * 100 if lemez_meret_gb > 0 else 0.0
lemez_szabad_gib = (lemez_meret_gb - lemez_foglalt_gb) * 1024 ** 3 / 1000 ** 3
memoria_szazalek = memoria_foglalt_mib / memoria_meret_mib * 100 if memoria_meret_mib > 0 else 0.0

if lemez_szazalek >= KRITIKUS:
    lemez_allapot = "KRITIKUS"
elif lemez_szazalek >= FIGYELMEZTETES:
    lemez_allapot = "FIGYELEM"
else:
    lemez_allapot = "OK"

if memoria_szazalek >= KRITIKUS:
    memoria_allapot = "KRITIKUS"
elif memoria_szazalek >= FIGYELMEZTETES:
    memoria_allapot = "FIGYELEM"
else:
    memoria_allapot = "OK"

if lemez_allapot == "KRITIKUS" or memoria_allapot == "KRITIKUS":
    osszesitett = "KRITIKUS"
elif lemez_allapot == "FIGYELEM" or memoria_allapot == "FIGYELEM":
    osszesitett = "FIGYELEM"
else:
    osszesitett = "OK"

nap = uptime_mp // 86400
ora = uptime_mp % 86400 // 3600
perc = uptime_mp % 3600 // 60

print()
print("=" * 44)
print(f"{'Szerver:':<22}{szerver}")
print(f"{'Állapot:':<22}{osszesitett}")
print("=" * 44)
print(f"{'Lemez foglaltsága:':<22}{lemez_szazalek:>8.1f} %  {lemez_allapot}")
print(f"{'Szabad hely:':<22}{lemez_szabad_gib:>8.2f} GiB")
print(f"{'Memória foglaltsága:':<22}{memoria_szazalek:>8.1f} %  {memoria_allapot}")
print(f"{'Üzemidő:':<22}{nap} nap {ora:02d}:{perc:02d}")
if uptime_mp < 600:
    print("Megjegyzés: a szerver 10 percen belül újraindult.")
