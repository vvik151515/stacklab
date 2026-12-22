TITLE = "Miből fogyott a legtöbb?"
CHAPTER = "P7"
OBJECTIVES = "P7.o2 P7.o3"

TASK = """
Egy műhely raktárprogramja minden mozgást felír, sorban: `$mozgasok`. Minden tuple egy alkatrész nevéből és egy darabszámból áll. A pozitív szám kivételt jelent, a negatív azt, hogy a felesleget visszahozták.

Írj egy `fogyas(mozgasok)` függvényt, amely `(alkatrész, darab)` tuple-ök listáját adja vissza: alkatrészenként azt, mennyi fogyott összesen. A legtöbbet fogyott alkatrész álljon elöl, egyezésnél a név szerinti sorrend döntsön. Amiből mindent visszahoztak, az ne szerepeljen. Ha nincs mozgás, üres lista az eredmény.

A program végén írd ki a példa eredményét.
"""
SOLUTION = """
def fogyas(mozgasok):
    osszeg = {}
    for nev, darab in mozgasok:
        osszeg[nev] = osszeg.get(nev, 0) + darab
    maradek = [(nev, darab) for nev, darab in osszeg.items() if darab != 0]
    return sorted(maradek, key=lambda par: (-par[1], par[0]))


print(fogyas($mozgasok))
"""
WHY = """
Ez csoportosítás, ahol a szótár értéke egy részösszeg: a kulcs az alkatrész, és minden mozgás hozzáadódik. A negatív szám külön elágazás nélkül is jól viselkedik, mert az összeadás kivonja.

A nullát csak a végén szabad kiszűrni. Bejárás közben még nem tudod, hogy jön-e újabb mozgás ugyanabból az alkatrészből.
"""
MISTAKES = [
    (
        "Az utolsó mozgás felülírja a korábbiakat, nem adódik hozzájuk.",
        """
def fogyas(mozgasok):
    osszeg = {}
    for nev, darab in mozgasok:
        osszeg[nev] = darab
    maradek = [(nev, darab) for nev, darab in osszeg.items() if darab != 0]
    return sorted(maradek, key=lambda par: (-par[1], par[0]))

print(fogyas($mozgasok))
""",
    ),
    (
        "A mozgások száma szerepel a darabszámok összege helyett.",
        """
def fogyas(mozgasok):
    osszeg = {}
    for nev, darab in mozgasok:
        osszeg[nev] = osszeg.get(nev, 0) + 1
    return sorted(osszeg.items(), key=lambda par: (-par[1], par[0]))

print(fogyas($mozgasok))
""",
    ),
    (
        "Az az alkatrész is a listában van, amelyből mindent visszahoztak.",
        """
def fogyas(mozgasok):
    osszeg = {}
    for nev, darab in mozgasok:
        osszeg[nev] = osszeg.get(nev, 0) + darab
    return sorted(osszeg.items(), key=lambda par: (-par[1], par[0]))

print(fogyas($mozgasok))
""",
    ),
    (
        "A visszahozott darabok nem vonódnak le.",
        """
def fogyas(mozgasok):
    osszeg = {}
    for nev, darab in mozgasok:
        if darab > 0:
            osszeg[nev] = osszeg.get(nev, 0) + darab
    return sorted(osszeg.items(), key=lambda par: (-par[1], par[0]))

print(fogyas($mozgasok))
""",
    ),
]

PARTS = ["csapágy", "csavar", "ékszíj", "szűrő", "tömítés", "anya"]


def make(rng):
    a, b, c = rng.sample(PARTS, 3)
    back = rng.randint(2, 6)
    first, second = rng.randint(10, 20), rng.randint(3, 8)
    return {"mozgasok": [(a, first), (b, back), (c, rng.randint(2, 9)), (a, second), (b, -back), (a, -1)]}


def cases(rng, v):
    a, b, c, d = rng.sample(PARTS, 4)
    n = rng.randint(4, 9)
    lists = [
        v["mozgasok"],
        [(a, n), (b, n), (c, n + 5), (d, 1)],
        [(a, n), (a, -n)],
        [(a, n), (a, -n), (a, 2)],
        [],
    ]
    return [{"call": f"fogyas({x})"} for x in lists]
