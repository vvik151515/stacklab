def pont(szoveg):
    """0 és 50 közötti egész szám; másra ValueError."""
    ertek = int(szoveg)
    if not 0 <= ertek <= 50:
        raise ValueError(f"a pont 0 és 50 közé essen, ez jött: {ertek}")
    return ertek


pontok = {}
ki = open("rangsor.txt", "w", encoding="utf-8")
ki.close()
hibasak = 0
try:
    with open("pontok.txt", encoding="utf-8") as f:
        for szam, sor in enumerate(f, start=1):
            sor = sor.strip()
            if not sor:
                continue
            try:
                csapat, szoveg = sor.split(";")
                pontok[csapat] = pont(szoveg)
            except ValueError:
                print(f"{szam}. sor hibás: {sor}")
                hibasak += 1
except FileNotFoundError:
    raise SystemExit("Nincs pontok.txt.")

if hibasak:
    raise SystemExit(f"{hibasak} hibás sor, a rangsor nem változott.")
if not pontok:
    raise SystemExit("Nincs érvényes eredmény.")
with open("rangsor.txt", "w", encoding="utf-8") as f:
    for csapat, ertek in sorted(pontok.items(), key=lambda par: (-par[1], par[0])):
        print(f"{csapat}: {ertek}", file=f)
print(f"Kész: {len(pontok)} csapat")
