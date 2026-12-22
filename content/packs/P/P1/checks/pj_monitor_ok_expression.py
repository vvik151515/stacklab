# Szervermonitor, 1. változat (P1): rögzített adatokból számol.
# A 2. fejezetben az adatokat a felhasználó adja meg, és a kimenet formázott lesz.

szerver = "web01"
lemez_meret_bajt = 500_000_000_000
lemez_foglalt_bajt = 365 * 1000 ** 3
memoria_meret_mib = 16384
memoria_foglalt_mib = 11469
uptime_mp = 1234567

lemez_szazalek = lemez_foglalt_bajt / lemez_meret_bajt * 100
lemez_szabad_gib = (lemez_meret_bajt - lemez_foglalt_bajt) / 1024 ** 3
memoria_szazalek = memoria_foglalt_mib / memoria_meret_mib * 100

nap = uptime_mp // 86400
maradek = uptime_mp % 86400
ora = maradek // 3600
perc = maradek % 3600 // 60

print("=" * 40)
print("Szerver:", szerver)
print("=" * 40)
print("Lemez foglaltsága:", round(lemez_szazalek, 1), "%")
print("Szabad hely:", round(lemez_szabad_gib, 1), "GiB")
print("Memória foglaltsága:", round(memoria_szazalek, 1), "%")
print("Üzemidő:", nap, "nap", ora, "óra", perc, "perc")
