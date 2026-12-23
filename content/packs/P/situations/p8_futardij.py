TITLE = "Ne kelljen a programhoz nyúlni"
CHAPTER = "P8"
OBJECTIVES = "P8.o7 P8.o1"
KIND = "debug"

TASK = """
Egy futárcég programja a nap csomagjaihoz írja ki a szállítási díjat. A `csomagok.txt` egy sora: `név;zóna`. Eddig két zóna volt, a díjuk a programba van beírva, és a program jól működött.

Januártól a díjak a `dijak.txt` fájlban vannak, soronként `zóna;díj` alakban, és bármikor változhatnak: lehet új zóna, és lehet új díj is. Alakítsd át a programot úgy, hogy ilyenkor ne kelljen hozzányúlni.

- A csomagok sora és a végösszeg formája maradjon a mostani.
- Ha egy csomag zónájához nincs díj, ezt írja ki: `$nev: ismeretlen zóna (X)`, és az összegbe ne számítson bele.
"""
STARTER = r"""
osszes = 0
with open("csomagok.txt", encoding="utf-8") as f:
    for sor in f:
        nev, zona = sor.rstrip("\n").split(";")
        if zona == "A":
            print(f"{nev}: 900 Ft")
            osszes += 900
        elif zona == "B":
            print(f"{nev}: 1400 Ft")
            osszes += 1400
print("Összesen:", osszes, "Ft")
"""
SOLUTION = r"""
dijak = {}
with open("dijak.txt", encoding="utf-8") as f:
    for sor in f:
        zona, dij = sor.rstrip("\n").split(";")
        dijak[zona] = int(dij)

osszes = 0
with open("csomagok.txt", encoding="utf-8") as f:
    for sor in f:
        nev, zona = sor.rstrip("\n").split(";")
        if zona not in dijak:
            print(f"{nev}: ismeretlen zóna ({zona})")
            continue
        print(f"{nev}: {dijak[zona]} Ft")
        osszes += dijak[zona]
print("Összesen:", osszes, "Ft")
"""
WHY = r"""
A régi programban a szabály **kód** volt: zónánként egy ág, a díj kétszer beírva. Az átalakítás után a szabály **adat**, egy szótár, amely a fájlból töltődik fel. Díjváltozásnál a fájlt kell átírni, a programot nem.

A `dijak.txt` beolvasása a csomagok ciklusa **előtt** áll: ha a cikluson belül lenne, minden csomagnál újra végigolvasná. Az ismeretlen zónáról a régi program nem szólt, csak kihagyta. Ez volt benne a legveszélyesebb: a végösszeg hihetőnek látszott.
"""
MISTAKES = [
    (
        "A díjak még mindig a programban vannak. A két régi zónára jó, de új díjnál vagy új zónánál megint át kellene írni.",
        r"""
dijak = {"A": 900, "B": 1400}
osszes = 0
with open("csomagok.txt", encoding="utf-8") as f:
    for sor in f:
        nev, zona = sor.rstrip("\n").split(";")
        if zona not in dijak:
            print(f"{nev}: ismeretlen zóna ({zona})")
            continue
        print(f"{nev}: {dijak[zona]} Ft")
        osszes += dijak[zona]
print("Összesen:", osszes, "Ft")
""",
    ),
    (
        "Az ismeretlen zónájú csomag 0 forinttal jelenik meg, így ingyenesnek látszik. A feladat külön üzenetet kér.",
        r"""
dijak = {}
with open("dijak.txt", encoding="utf-8") as f:
    for sor in f:
        zona, dij = sor.rstrip("\n").split(";")
        dijak[zona] = int(dij)

osszes = 0
with open("csomagok.txt", encoding="utf-8") as f:
    for sor in f:
        nev, zona = sor.rstrip("\n").split(";")
        dij = dijak.get(zona, 0)
        print(f"{nev}: {dij} Ft")
        osszes += dij
print("Összesen:", osszes, "Ft")
""",
    ),
    (
        "Az ismeretlen zónájú csomag nyom nélkül kimarad, ahogy a régi programban is.",
        r"""
dijak = {}
with open("dijak.txt", encoding="utf-8") as f:
    for sor in f:
        zona, dij = sor.rstrip("\n").split(";")
        dijak[zona] = int(dij)

osszes = 0
with open("csomagok.txt", encoding="utf-8") as f:
    for sor in f:
        nev, zona = sor.rstrip("\n").split(";")
        if zona in dijak:
            print(f"{nev}: {dijak[zona]} Ft")
            osszes += dijak[zona]
print("Összesen:", osszes, "Ft")
""",
    ),
]


def make(rng):
    return {"nev": rng.choice(["Bodnár", "Kocsis", "Szalai", "Hegedűs"]), "uj": 10 * rng.randint(150, 290)}


def cases(rng, v):
    parcels = f"Tóth;A\n{v['nev']};B\nVarga;A\n"
    other = f"Fodor;C\n{v['nev']};A\nNémeth;D\nLukács;C\n"
    return [
        {"files": {"csomagok.txt": parcels, "dijak.txt": "A;900\nB;1400\n"}},
        {"files": {"csomagok.txt": parcels, "dijak.txt": f"A;950\nB;{v['uj']}\n"}},
        {"files": {"csomagok.txt": other, "dijak.txt": f"A;900\nB;1400\nC;{v['uj']}\n"}},
        {"files": {"csomagok.txt": "", "dijak.txt": "A;900\n"}},
    ]
