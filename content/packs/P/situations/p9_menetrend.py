TITLE = "Új menetrend csak hibátlanul"
CHAPTER = "P9"
OBJECTIVES = "P9.o5 P9.o2"

TASK = """
Egy buszmegálló kijelzője a `menetrend.txt` fájlt mutatja. Az új menetrend az `uj.txt` fájlban érkezik, soronként `óra:perc;cél` alakban, összevissza sorrendben: `$ora:$perc;$cel`.

A program idő szerint rendezve írja át a `menetrend.txt` fájlt, a sorok alakját nem változtatva, és ezt írja ki: `Új menetrend: 3 járat`. De csak akkor, ha minden sor jó. Ha van hibás sor, mindegyik jelenjen meg (`Hibás: 25:10;Vác`), a program álljon le `A régi menetrend maradt.` üzenettel, és a `menetrend.txt` ne változzon.

Hibás a sor, ha nincs meg a két mezője, vagy az időpont nem létezik. Azonos időpontnál a fájlbeli sorrend számít. Az `uj.txt` mindig létezik, üres sor nincs benne.
"""
SOLUTION = """
def percek(sor):
    ido, cel = sor.split(";")
    ora, perc = ido.split(":")
    ora, perc = int(ora), int(perc)
    if not 0 <= ora <= 23 or not 0 <= perc <= 59:
        raise ValueError(f"nincs ilyen időpont: {ido}")
    return ora * 60 + perc


jaratok = []
hibas = False
with open("uj.txt", encoding="utf-8") as f:
    for sor in f:
        sor = sor.strip()
        try:
            jaratok.append((percek(sor), sor))
        except ValueError:
            print("Hibás:", sor)
            hibas = True
if hibas:
    raise SystemExit("A régi menetrend maradt.")
jaratok.sort(key=lambda jarat: jarat[0])
with open("menetrend.txt", "w", encoding="utf-8") as f:
    for ido, sor in jaratok:
        print(sor, file=f)
print("Új menetrend:", len(jaratok), "járat")
"""
WHY = """
A kijelző előtt állók semmit nem tudnak a hibás sorról: egy hiányos menetrend számukra jónak látszik. Ezért itt az egész fájl az egység. A `w` mód a megnyitáskor kiürít, tehát a megnyitás csak az összes sor ellenőrzése **után** jöhet.

A rendezéshez az időpontot számmá kell alakítani. Szövegként a `10:15` megelőzné a `7:05` időpontot. A rendezés kulcsa csak az idő, mert azonos időnél a régi sorrend maradjon.
"""
MISTAKES = [
    (
        "A jó sorokból hiányos menetrend készül. A leírás szerint egyetlen hibás sor is megállítja az egészet.",
        """
def percek(sor):
    ido, cel = sor.split(";")
    ora, perc = ido.split(":")
    ora, perc = int(ora), int(perc)
    if not 0 <= ora <= 23 or not 0 <= perc <= 59:
        raise ValueError(f"nincs ilyen időpont: {ido}")
    return ora * 60 + perc


jaratok = []
hibas = False
with open("uj.txt", encoding="utf-8") as f:
    for sor in f:
        sor = sor.strip()
        try:
            jaratok.append((percek(sor), sor))
        except ValueError:
            print("Hibás:", sor)
            hibas = True
jaratok.sort(key=lambda jarat: jarat[0])
with open("menetrend.txt", "w", encoding="utf-8") as f:
    for ido, sor in jaratok:
        print(sor, file=f)
if hibas:
    raise SystemExit("A régi menetrend maradt.")
print("Új menetrend:", len(jaratok), "járat")
""",
    ),
    (
        "A `menetrend.txt` a hibás sornál már üres. A `w` mód a megnyitás pillanatában kiürít, akkor is, ha utána semmit nem írsz bele.",
        """
def percek(sor):
    ido, cel = sor.split(";")
    ora, perc = ido.split(":")
    ora, perc = int(ora), int(perc)
    if not 0 <= ora <= 23 or not 0 <= perc <= 59:
        raise ValueError(f"nincs ilyen időpont: {ido}")
    return ora * 60 + perc


jaratok = []
hibas = False
with open("menetrend.txt", "w", encoding="utf-8") as f:
    pass
with open("uj.txt", encoding="utf-8") as f:
    for sor in f:
        sor = sor.strip()
        try:
            jaratok.append((percek(sor), sor))
        except ValueError:
            print("Hibás:", sor)
            hibas = True
if hibas:
    raise SystemExit("A régi menetrend maradt.")
jaratok.sort(key=lambda jarat: jarat[0])
with open("menetrend.txt", "w", encoding="utf-8") as f:
    for ido, sor in jaratok:
        print(sor, file=f)
print("Új menetrend:", len(jaratok), "járat")
""",
    ),
    (
        "Szövegként rendezi az időpontokat, így a `10:15` a `7:05` elé kerül.",
        """
def percek(sor):
    ido, cel = sor.split(";")
    ora, perc = ido.split(":")
    ora, perc = int(ora), int(perc)
    if not 0 <= ora <= 23 or not 0 <= perc <= 59:
        raise ValueError(f"nincs ilyen időpont: {ido}")
    return ora * 60 + perc


jaratok = []
hibas = False
with open("uj.txt", encoding="utf-8") as f:
    for sor in f:
        sor = sor.strip()
        try:
            jaratok.append((percek(sor), sor))
        except ValueError:
            print("Hibás:", sor)
            hibas = True
if hibas:
    raise SystemExit("A régi menetrend maradt.")
jaratok.sort(key=lambda jarat: jarat[1])
with open("menetrend.txt", "w", encoding="utf-8") as f:
    for ido, sor in jaratok:
        print(sor, file=f)
print("Új menetrend:", len(jaratok), "járat")
""",
    ),
    (
        "A 25 órát és a 60 percet is elfogadja. Az `int` csak azt nézi, szám-e.",
        """
def percek(sor):
    ido, cel = sor.split(";")
    ora, perc = ido.split(":")
    ora, perc = int(ora), int(perc)
    return ora * 60 + perc


jaratok = []
hibas = False
with open("uj.txt", encoding="utf-8") as f:
    for sor in f:
        sor = sor.strip()
        try:
            jaratok.append((percek(sor), sor))
        except ValueError:
            print("Hibás:", sor)
            hibas = True
if hibas:
    raise SystemExit("A régi menetrend maradt.")
jaratok.sort(key=lambda jarat: jarat[0])
with open("menetrend.txt", "w", encoding="utf-8") as f:
    for ido, sor in jaratok:
        print(sor, file=f)
print("Új menetrend:", len(jaratok), "járat")
""",
    ),
]


def make(rng):
    return {"ora": rng.randint(6, 9), "perc": f"{rng.randint(10, 55)}", "cel": rng.choice(["Vác", "Érd", "Pomáz"])}


def cases(rng, v):
    old = "6:00;Régi\n7:30;Másik\n"
    mine = f"{v['ora']}:{v['perc']};{v['cel']}"
    news = [
        ["10:15;Gödöllő", mine, "5:05;Dabas"],
        ["10:15;Gödöllő", "25:10;Vác", mine, "8:60;Érd"],
        ["23:59;Aszód", "0:00;Tököl", "9:07;Vác", "9:07;Aba", "10:00;Őr"],
        [mine, "11:20"],
        ["dél;Vác"],
    ]
    return [{"files": {"menetrend.txt": old, "uj.txt": "\n".join(rows) + "\n"}} for rows in news]
