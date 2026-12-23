def olvas(fajl):
    """A fájl sorai sorvége jel nélkül; hiányzó fájlnál kilép."""
    try:
        with open(fajl, encoding="utf-8") as f:
            return f.read().splitlines()
    except FileNotFoundError:
        raise SystemExit(f"Nincs {fajl}.")


def utalas(sor):
    """(név, összeg) egy sorból; hibás sornál ValueError."""
    nev, szoveg = sor.split(";")
    osszeg = int(szoveg)
    if osszeg <= 0:
        raise ValueError(f"az összeg legyen pozitív, ez jött: {osszeg}")
    return nev, osszeg


try:
    egyenleg = int("".join(olvas("egyenleg.txt")))
except ValueError:
    raise SystemExit("Hibás egyenleg.")

utalasok = []
hibasak = 0
for szam, sor in enumerate(olvas("utalasok.txt"), start=1):
    if not sor.strip():
        continue
    try:
        utalasok.append(utalas(sor))
        with open("naplo.txt", "a", encoding="utf-8") as f:
            print(sor, file=f)
    except ValueError:
        print(f"{szam}. sor hibás: {sor}")
        hibasak += 1
if hibasak:
    raise SystemExit(f"{hibasak} hibás sor, nem történt utalás.")

uj = egyenleg - sum([osszeg for nev, osszeg in utalasok])
if uj < 0:
    raise SystemExit("Nincs elég fedezet.")

with open("naplo.txt", "a", encoding="utf-8") as f:
    for nev, osszeg in utalasok:
        print(f"{nev}: {osszeg}", file=f)
with open("egyenleg.txt", "w", encoding="utf-8") as f:
    print(uj, file=f)
print("Új egyenleg:", uj)
