def pont(szoveg):
    """0 és 50 közötti egész szám; másra ValueError."""
    ertek = int(szoveg)
    if not 0 <= ertek <= 50:
        raise ValueError(f"a pont 0 és 50 közé essen, ez jött: {ertek}")
    return ertek


def szol(szoveg):
    try:
        pont(szoveg)
    except ValueError:
        return True
    return False


assert pont("12") == 12
assert pont("0") == 0 and pont("50") == 50
assert szol("51") and szol("sok")

pontok = []
try:
    with open("pontok.txt", encoding="utf-8") as f:
        for szam, sor in enumerate(f, start=1):
            sor = sor.strip()
            if not sor:
                continue
            try:
                csapat, szoveg = sor.split(";")
                pontok.append(pont(szoveg))
            except ValueError:
                print(f"{szam}. sor hibás: {sor}")
except FileNotFoundError:
    raise SystemExit("Nincs pontok.txt.")
if not pontok:
    print("Nincs érvényes eredmény.")
else:
    print(f"Átlag: {sum(pontok) / len(pontok):.1f} pont, {len(pontok)} csapat")
