TITLE = "Hány kép készült aznap?"
CHAPTER = "D3"
OBJECTIVES = "D3.o2"

TASK = """
Egy fényképezőgép a készítés idejét a fájlnévbe írja. A `fotok.txt` soronként egy nevet tartalmaz:

```text
${elotag}_20260714_183205.jpg
${elotag}_20260715_070011.jpg
jegyzet.jpg
```

Az első kép 2026. július 14-én, 18 óra 32 perc 5 másodperckor készült. A program naponként számolja össze a képeket, a napok sorrendjében, és azt is írja ki, mikor készült aznap az első:

```text
Kimarad: jegyzet.jpg
2026-07-14: 1 kép, az első 18:32
2026-07-15: 1 kép, az első 07:00
```

Ami nem ilyen alakú, vagy nem létező időpontot tartalmaz, az a helyén `Kimarad: …` sort kap. A fájl sorai nincsenek időrendben, üres sor nincs köztük.
"""
SOLUTION = """
from datetime import datetime

idopontok = []
with open("fotok.txt", encoding="utf-8") as f:
    for sor in f:
        nev = sor.strip()
        try:
            idopontok.append(datetime.strptime(nev, "${elotag}_%Y%m%d_%H%M%S.jpg"))
        except ValueError:
            print("Kimarad:", nev)

napok = {}
for t in sorted(idopontok):
    nap = t.date()
    if nap not in napok:
        napok[nap] = [t]
    else:
        napok[nap].append(t)

for nap, kepek in napok.items():
    print(f"{nap}: {len(kepek)} kép, az első {kepek[0]:%H:%M}")
"""
WHY = """
A minta a **teljes** nevet leírja: ami állandó (`${elotag}_`, `_`, `.jpg`), azt úgy, ahogy van, ami változik, azt jellel. Így egyetlen lépés beolvassa az időpontot, és egyben ellenőrzi az alakot is. Ha darabonként vágnád ki a számokat, a nem létező napokat neked kellene kiszűrnöd.

A csoportosítás kulcsa a `date()`, a nap az óra nélkül. Mivel az időpontok rendezve érkeznek, a szótárba a napok is sorrendben kerülnek, és minden nap listájában az első elem a legkorábbi kép.
"""
MISTAKES = [
    (
        "Szövegdarabokból rakta össze a napot, ezért a nem létező időpontokat is képnek számolta.",
        """
napok = {}
with open("fotok.txt", encoding="utf-8") as f:
    for sor in f:
        nev = sor.strip()
        reszek = nev.removesuffix(".jpg").split("_")
        if len(reszek) != 3 or len(reszek[1]) != 8:
            print("Kimarad:", nev)
            continue
        nap = f"{reszek[1][:4]}-{reszek[1][4:6]}-{reszek[1][6:]}"
        napok[nap] = [*napok.get(nap, []), f"{reszek[2][:2]}:{reszek[2][2:4]}"]

for nap in sorted(napok):
    print(f"{nap}: {len(napok[nap])} kép, az első {min(napok[nap])}")
""",
    ),
    (
        "Az aznapi első képnek azt vette, amelyik a fájlban előbb áll. A sorok nincsenek időrendben.",
        """
from datetime import datetime

napok = {}
with open("fotok.txt", encoding="utf-8") as f:
    for sor in f:
        nev = sor.strip()
        try:
            t = datetime.strptime(nev, "${elotag}_%Y%m%d_%H%M%S.jpg")
        except ValueError:
            print("Kimarad:", nev)
            continue
        napok[t.date()] = [*napok.get(t.date(), []), t]

for nap in sorted(napok):
    print(f"{nap}: {len(napok[nap])} kép, az első {napok[nap][0]:%H:%M}")
""",
    ),
    (
        "A mintában felcserélődött a hónap és a perc jele: a perc a nagy `M`.",
        """
from datetime import datetime

idopontok = []
with open("fotok.txt", encoding="utf-8") as f:
    for sor in f:
        nev = sor.strip()
        try:
            idopontok.append(datetime.strptime(nev, "${elotag}_%Y%M%d_%H%m%S.jpg"))
        except ValueError:
            print("Kimarad:", nev)

napok = {}
for t in sorted(idopontok):
    napok[t.date()] = [*napok.get(t.date(), []), t]
for nap, kepek in napok.items():
    print(f"{nap}: {len(kepek)} kép, az első {kepek[0]:%H:%M}")
""",
    ),
]


def make(rng):
    return {"elotag": rng.choice(["IMG", "FOTO", "KEP", "DSC", "PIC", "CAM", "NYAR", "UTI", "KERT", "TURA"])}


def cases(rng, v):
    def name(month, day):
        clock = f"{rng.randint(6, 21):02}{rng.randint(0, 59):02}{rng.randint(0, 59):02}"
        return f"{v['elotag']}_2026{month:02}{day:02}_{clock}.jpg"

    p = v["elotag"]
    first = [f"{p}_20260714_183205.jpg", f"{p}_20260715_070011.jpg", "jegyzet.jpg", name(7, 14), f"{p}_20260714_060102.jpg"]
    second = [name(8, 20), name(8, 19), f"{p}_20260231_101010.jpg", name(8, 20), name(8, 19), f"{p}_20260819_055959.jpg"]
    third = [f"{p}_20261301_101010.jpg", f"{p}_20260801_246060.jpg", "x_20260801_101010.jpg", name(12, 31)]
    fourth = [f"{p}_20260801.jpg", f"{p}_20270101_000500.jpg", f"{p}_20261231_235900.jpg"]
    return [{"files": {"fotok.txt": "\n".join(rows) + "\n"}} for rows in (first, second, third, fourth)]
