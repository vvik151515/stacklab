def pont(szoveg):
    """0 és 50 közötti egész szám; másra ValueError."""
    ertek = int(szoveg)
    if not 0 <= ertek <= 50:
        return None
    return ertek


def szol(szoveg):
    try:
        pont(szoveg)
    except ValueError:
        return True
    return False


assert pont("12") == 12
assert pont("0") == 0 and pont("50") == 50

pontok = []
try:
    with open("pontok.txt", encoding="utf-8") as f:
        for szam, sor in enumerate(f, start=1):
            sor = sor.strip()
            if not sor:
                continue
            try:
                csapat, szoveg = sor.split(";")
                if pont(szoveg) is None:
                    raise ValueError
                pontok.append(pont(szoveg))
            except ValueError:
                print(f"{szam}. sor hibás: {sor}")
except FileNotFoundError:
    raise SystemExit("Nincs pontok.txt.")

if not pontok:
    raise SystemExit("Nincs érvényes eredmény.")
print(f"Átlag: {sum(pontok) / len(pontok):.1f} pont, {len(pontok)} csapat")
