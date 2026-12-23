TITLE = "Mi fér fel a kocsira?"
CHAPTER = "P9"
OBJECTIVES = "P9.o1"
KIND = "read"

TASK = """
Egy költöztető programja csomagokat rak fel a kocsira. Két csomag címkéje hibás. Olvasd végig a programot, és írd le pontosan, mit ír ki. Minden körnél kövesd, mely sorok futnak le, és mely sorok maradnak ki.
"""
SOLUTION = """
felrakva = []
suly = 0
for csomag in ["$elso:$a", "$masodik", "$harmadik:sok", "$negyedik:$b"]:
    try:
        nev, kg = csomag.split(":")
        felrakva.append(nev)
        suly += int(kg)
    except ValueError:
        print("gond:", csomag)
    else:
        print("rendben:", nev)
print(len(felrakva), "csomag,", suly, "kg")
print(felrakva[-2])
"""
WHY = """
A két hibás címke más-más soron bukik el, ezért más nyoma marad.

- A `$masodik` címkében nincs kettőspont. Már a kicsomagolás elbukik, az `append` el sem indul, ez a csomag nincs a listában.
- A `$harmadik` csomagnál a kicsomagolás és az `append` is lefut, csak az `int` bukik el. A név **bent marad** a listában, a súlya viszont nem számít bele az összegbe.
- Az `else` ág csak hiba nélküli körben fut le.

A lista hossza ezért 3, bár csak két csomagnál jelent meg, hogy rendben van.
"""
MISTAKES = [
    (
        "A lista hosszánál a `$harmadik` csomagot nem számoltad. Az `append` lefutott, mielőtt az `int` elbukott, és a kivétel nem vonja vissza.",
        """
felrakva = []
suly = 0
for csomag in ["$elso:$a", "$masodik", "$harmadik:sok", "$negyedik:$b"]:
    try:
        nev, kg = csomag.split(":")
        suly += int(kg)
        felrakva.append(nev)
    except ValueError:
        print("gond:", csomag)
    else:
        print("rendben:", nev)
print(len(felrakva), "csomag,", suly, "kg")
print(felrakva[-2])
""",
    ),
    (
        "Az első hibánál befejezted a ciklust. A `try` a cikluson **belül** van, ezért a következő csomaggal folytatódik.",
        """
felrakva = []
suly = 0
for csomag in ["$elso:$a", "$masodik", "$harmadik:sok", "$negyedik:$b"]:
    try:
        nev, kg = csomag.split(":")
        felrakva.append(nev)
        suly += int(kg)
    except ValueError:
        print("gond:", csomag)
        break
    else:
        print("rendben:", nev)
print(len(felrakva), "csomag,", suly, "kg")
print(felrakva[-1])
""",
    ),
    (
        "Az `else` ág sorát a hibás csomagoknál is kiírtad. Az csak akkor fut le, ha a `try` blokkban nem volt kivétel.",
        """
felrakva = []
suly = 0
for csomag in ["$elso:$a", "$masodik", "$harmadik:sok", "$negyedik:$b"]:
    try:
        nev, kg = csomag.split(":")
        felrakva.append(nev)
        suly += int(kg)
    except ValueError:
        print("gond:", csomag)
    print("rendben:", nev)
print(len(felrakva), "csomag,", suly, "kg")
print(felrakva[-2])
""",
    ),
]


def make(rng):
    names = rng.sample(["szék", "lámpa", "polc", "tükör", "asztal", "szőnyeg", "ágy", "doboz"], 4)
    a, b = rng.sample(range(3, 30), 2)
    return dict(zip(["elso", "masodik", "harmadik", "negyedik"], names)) | {"a": a, "b": b}


def cases(rng, v):
    return [{}]
