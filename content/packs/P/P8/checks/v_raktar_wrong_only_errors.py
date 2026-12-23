from pathlib import Path


def konyvel(sorok, keszlet):
    """A mozgásokat a készletre vezeti; a hibás sorokat (sorszám, sor) párokban adja vissza."""
    hibak = []
    for szam, sor in enumerate(sorok, start=1):
        sor = sor.strip()
        if not sor:
            continue
        mezok = sor.split(";")
        jo = len(mezok) == 3 and mezok[0] in ("be", "ki") and mezok[2].isdecimal()
        if jo and mezok[0] == "ki":
            jo = int(mezok[2]) <= keszlet.get(mezok[1], 0)
        if not jo:
            hibak.append((szam, sor))
            continue
        irany, aru, darab = mezok
        valtozas = int(darab) if irany == "be" else -int(darab)
        keszlet[aru] = keszlet.get(aru, 0) + valtozas
    return hibak


keszlet = {}
hibasorok = []
for ut in sorted(Path("mozgasok").glob("*.txt")):
    with open(ut, encoding="utf-8") as f:
        for szam, sor in konyvel(f, keszlet):
            hibasorok.append(f"{ut.name}, {szam}. sor: {sor}")

with open("keszlet.txt", "w", encoding="utf-8") as f:
    for aru in sorted(keszlet):
        print(f"{aru}: {keszlet[aru]}", file=f)
if hibasorok:
    with open("hibak.txt", "w", encoding="utf-8") as f:
        for sor in hibasorok:
            print(sor, file=f)
print("Kész:", len(keszlet), "áru,", len(hibasorok), "hibás sor")
