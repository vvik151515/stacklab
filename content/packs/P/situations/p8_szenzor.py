TITLE = "A szenzor napi csúcsa"
CHAPTER = "P8"
OBJECTIVES = "P8.o2 P8.o6"

TASK = """
Egy szenzor $mit mér, és a `$fajl` fájlba írja: `03-01 08:00 $minta`, tehát nap, időpont, egész érték, szóközökkel elválasztva. A sorok nem feltétlenül időrendben érkeznek, és áramszünetnél csonka vagy hibás sor is keletkezik.

Írd meg a `napok(sorok)` függvényt, amely fájl nélkül, listával is működik. Két értéket ad vissza: egy szótárt (nap → tuple a mérések számával és a legmagasabb értékkel), és a hibás sorok sorszámának listáját. Az üres sor nem hiba.

A program ezután a `napi.txt` fájlba naponta egy sort ír, a napok sorrendjében: `03-01: 4 mérés, legfeljebb $minta`, a képernyőre pedig ennyit: `Hibás sorok: 2`.
"""
SOLUTION = """
def napok(sorok):
    \"\"\"Naponta a mérések száma és a legmagasabb érték; a hibás sorok sorszáma.\"\"\"
    eredmeny = {}
    hibasak = []
    for szam, sor in enumerate(sorok, start=1):
        mezok = sor.split()
        if not mezok:
            continue
        if len(mezok) != 3 or not mezok[2].isdecimal():
            hibasak.append(szam)
            continue
        darab, csucs = eredmeny.get(mezok[0], (0, 0))
        eredmeny[mezok[0]] = (darab + 1, max(csucs, int(mezok[2])))
    return eredmeny, hibasak


with open("$fajl", encoding="utf-8") as f:
    eredmeny, hibasak = napok(f)
with open("napi.txt", "w", encoding="utf-8") as f:
    for nap in sorted(eredmeny):
        darab, csucs = eredmeny[nap]
        print(f"{nap}: {darab} mérés, legfeljebb {csucs}", file=f)
print("Hibás sorok:", len(hibasak))
"""
WHY = """
A függvény sorokat kap, ezért mindegy neki, hogy lista vagy megnyitott fájl adja őket. A főprogram dolga a két megnyitás és a kiírás.

Naponta két adat gyűlik, ezért a szótár értéke tuple. A tuple nem módosítható, minden mérésnél újat teszünk a helyére: eggyel több mérés, és a régi csúcs meg az új érték közül a nagyobb.
"""
MISTAKES = [
    (
        "A csúcs mindig az utolsó mérés, nem a legnagyobb.",
        """
def napok(sorok):
    \"\"\"Naponta a mérések száma és a legmagasabb érték; a hibás sorok sorszáma.\"\"\"
    eredmeny = {}
    hibasak = []
    for szam, sor in enumerate(sorok, start=1):
        mezok = sor.split()
        if not mezok:
            continue
        if len(mezok) != 3 or not mezok[2].isdecimal():
            hibasak.append(szam)
            continue
        darab, csucs = eredmeny.get(mezok[0], (0, 0))
        eredmeny[mezok[0]] = (darab + 1, int(mezok[2]))
    return eredmeny, hibasak


with open("$fajl", encoding="utf-8") as f:
    eredmeny, hibasak = napok(f)
with open("napi.txt", "w", encoding="utf-8") as f:
    for nap in sorted(eredmeny):
        darab, csucs = eredmeny[nap]
        print(f"{nap}: {darab} mérés, legfeljebb {csucs}", file=f)
print("Hibás sorok:", len(hibasak))
""",
    ),
    (
        "A csonka sorokat hibaként számolja, de az üreseket is.",
        """
def napok(sorok):
    \"\"\"Naponta a mérések száma és a legmagasabb érték; a hibás sorok sorszáma.\"\"\"
    eredmeny = {}
    hibasak = []
    for szam, sor in enumerate(sorok, start=1):
        mezok = sor.split()
        if len(mezok) != 3 or not mezok[2].isdecimal():
            hibasak.append(szam)
            continue
        darab, csucs = eredmeny.get(mezok[0], (0, 0))
        eredmeny[mezok[0]] = (darab + 1, max(csucs, int(mezok[2])))
    return eredmeny, hibasak


with open("$fajl", encoding="utf-8") as f:
    eredmeny, hibasak = napok(f)
with open("napi.txt", "w", encoding="utf-8") as f:
    for nap in sorted(eredmeny):
        darab, csucs = eredmeny[nap]
        print(f"{nap}: {darab} mérés, legfeljebb {csucs}", file=f)
print("Hibás sorok:", len(hibasak))
""",
    ),
    (
        "A napok abban a sorrendben vannak, ahogy a fájlban előkerültek.",
        """
def napok(sorok):
    \"\"\"Naponta a mérések száma és a legmagasabb érték; a hibás sorok sorszáma.\"\"\"
    eredmeny = {}
    hibasak = []
    for szam, sor in enumerate(sorok, start=1):
        mezok = sor.split()
        if not mezok:
            continue
        if len(mezok) != 3 or not mezok[2].isdecimal():
            hibasak.append(szam)
            continue
        darab, csucs = eredmeny.get(mezok[0], (0, 0))
        eredmeny[mezok[0]] = (darab + 1, max(csucs, int(mezok[2])))
    return eredmeny, hibasak


with open("$fajl", encoding="utf-8") as f:
    eredmeny, hibasak = napok(f)
with open("napi.txt", "w", encoding="utf-8") as f:
    for nap in eredmeny:
        darab, csucs = eredmeny[nap]
        print(f"{nap}: {darab} mérés, legfeljebb {csucs}", file=f)
print("Hibás sorok:", len(hibasak))
""",
    ),
    (
        "A hibás sorokat csendben kihagyja.",
        """
def napok(sorok):
    \"\"\"Naponta a mérések száma és a legmagasabb érték; a hibás sorok sorszáma.\"\"\"
    eredmeny = {}
    hibasak = []
    for szam, sor in enumerate(sorok, start=1):
        mezok = sor.split()
        if not mezok:
            continue
        if len(mezok) != 3 or not mezok[2].isdecimal():
            continue
        darab, csucs = eredmeny.get(mezok[0], (0, 0))
        eredmeny[mezok[0]] = (darab + 1, max(csucs, int(mezok[2])))
    return eredmeny, hibasak


with open("$fajl", encoding="utf-8") as f:
    eredmeny, hibasak = napok(f)
with open("napi.txt", "w", encoding="utf-8") as f:
    for nap in sorted(eredmeny):
        darab, csucs = eredmeny[nap]
        print(f"{nap}: {darab} mérés, legfeljebb {csucs}", file=f)
print("Hibás sorok:", len(hibasak))
""",
    ),
]


def make(rng):
    mit, fajl, low = rng.choice(
        [("zajszintet", "zaj.log", 40), ("páratartalmat", "para.log", 30), ("fényerőt", "feny.log", 200)]
    )
    return {"mit": mit, "fajl": fajl, "minta": low + rng.randint(5, 30)}


def cases(rng, v):
    def row(day):
        return f"03-{day:02} {rng.randint(0, 23):02}:00 {v['minta'] + rng.randint(-20, 20)}"

    def log(days, junk):
        rows = [row(d) for d in days] + junk
        rng.shuffle(rows)
        return "\n".join(rows) + "\n"

    empty = "03-01 00:00 1\n"
    fixed = f"03-09 08:00 {v['minta']}\n\n03-02 09:00 {v['minta'] + 9}\n03-02 10:00 {v['minta'] - 3}\n03-02 11:0\n"
    rows = ["03-04 01:00 5\n", "\n", "03-04 02:00\n", "03-04 03:00 -\n", "03-03 04:00 7", "03-04 05:00 2\n"]
    return [
        {"files": {v["fajl"]: fixed}},
        {"files": {v["fajl"]: log([1, 1, 2, 3, 3, 3], ["", "03-0", "03-02 10:00 hiba"])}},
        {"files": {v["fajl"]: log([12, 5, 5], [])}},
        {"files": {v["fajl"]: empty}, "call": f"napok({rows!r})"},
        {"files": {v["fajl"]: empty}, "call": "napok([])"},
    ]
