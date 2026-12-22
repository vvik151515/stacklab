# Szervermonitor, 2. változat (P2): bekéri az adatokat, és igazított jelentést ír.
# A 3. fejezetben riaszt, ha egy érték átlép egy küszöböt.

szerver = input("Szerver neve: ").strip().upper()
lemez_meret_gb = int(input("Lemez mérete (GB): ").strip())
lemez_foglalt_gb = int(input("Foglalt hely (GB): ").strip())
memoria_meret_mib = int(input("Memória (MiB): ").strip())
memoria_foglalt_mib = int(input("Foglalt memória (MiB): ").strip())
uptime_mp = int(input("Üzemidő (másodperc): ").strip())

lemez_szazalek = lemez_foglalt_gb / lemez_meret_gb * 100
lemez_szabad_gib = (lemez_meret_gb - lemez_foglalt_gb) * 1000 ** 3 / 1024 ** 3
memoria_szazalek = memoria_foglalt_mib / memoria_meret_mib * 100

nap = uptime_mp // 86400
ora = uptime_mp % 86400 // 3600
perc = uptime_mp % 3600 // 60

print()
print("=" * 40)
print(f"{'Szerver:':<22}{szerver}")
print("=" * 40)
print(f"{'Lemez foglaltsága:':<22}{lemez_szazalek:>8.1f} %")
print(f"{'Szabad hely:':<22}{lemez_szabad_gib:>8.2f} GiB")
print(f"{'Memória foglaltsága:':<22}{memoria_szazalek:>8.1f} %")
print(f"{'Üzemidő:':<22}{nap} nap {ora:02d}:{perc:02d}")
