TITLE = "Melyik lépést érdemes gyorsítani?"
CHAPTER = "F1"
OBJECTIVES = "F1.o6"

TASK = """
Egy autószervizben egy kocsi útja egymás utáni lépésekből áll, a lépések ideje percben: `$lepesek`. A tulajdonos ajánlatokat kapott, mindegyik egyetlen lépést gyorsítana meg, és egyre van pénze. Az ajánlat azt mondja meg, hány perc lenne az a lépés **utána**: `$ajanlatok`.

Írj egy `legjobb(lepesek, ajanlatok)` függvényt. Mindkettő szótár: lépés → perc. Az eredmény egy tuple: melyik lépést érdemes gyorsítani, és hány perc lenne így egy kocsi teljes ideje. A legjobb ajánlat mindig egyértelmű. A kapott szótárak nem változhatnak meg.

A program végén írd ki az eredményt a fenti adatokra.
"""
SOLUTION = """
def legjobb(lepesek, ajanlatok):
    nyereseg = {nev: lepesek[nev] - uj for nev, uj in ajanlatok.items()}
    valasztott = max(nyereseg, key=lambda nev: nyereseg[nev])
    return valasztott, sum(lepesek.values()) - nyereseg[valasztott]


print(legjobb($lepesek, $ajanlatok))
"""
WHY = """
A lépések egymás után jönnek, ezért az idejük **összeadódik**, és minden megspórolt perc ugyanannyit ér. Az a jó ajánlat, amelyik a legtöbb percet takarítja meg.

Nem az számít, hányszorosára gyorsul egy lépés: a hatszor gyorsabb mosás is csak néhány perc. Az sem elég, hogy a leghosszabb lépésről szóljon, ha ott alig javít. A pékség esete más volt, mert ott a lépések egyszerre folytak, és a leglassabb szabta meg a tempót.
"""
MISTAKES = [
    (
        "A leghosszabb lépésre szóló ajánlatot választottad, pedig azon ez az ajánlat keveset javít.",
        """
def legjobb(lepesek, ajanlatok):
    valasztott = max(ajanlatok, key=lambda nev: lepesek[nev])
    return valasztott, sum(lepesek.values()) - lepesek[valasztott] + ajanlatok[valasztott]


print(legjobb($lepesek, $ajanlatok))
""",
    ),
    (
        "Azt választottad, amelyik a legtöbbszörösére gyorsul. A percek számítanak, nem az arány.",
        """
def legjobb(lepesek, ajanlatok):
    valasztott = max(ajanlatok, key=lambda nev: lepesek[nev] / ajanlatok[nev])
    return valasztott, sum(lepesek.values()) - lepesek[valasztott] + ajanlatok[valasztott]


print(legjobb($lepesek, $ajanlatok))
""",
    ),
    (
        "A választás jó, de a teljes idő helyett a leghosszabb lépést adtad vissza. A lépések egymás után jönnek, tehát összeadódnak.",
        """
def legjobb(lepesek, ajanlatok):
    valasztott = max(ajanlatok, key=lambda nev: lepesek[nev] - ajanlatok[nev])
    utana = dict(lepesek)
    utana[valasztott] = ajanlatok[valasztott]
    return valasztott, max(utana.values())


print(legjobb($lepesek, $ajanlatok))
""",
    ),
]


def make(rng):
    wait = rng.randint(100, 140)
    fix = rng.randint(60, 80)
    wash = rng.randint(18, 24)
    return {
        "lepesek": {"átvétel": rng.randint(8, 14), "alkatrészre várás": wait, "szerelés": fix, "mosás": wash},
        "ajanlatok": {
            "alkatrészre várás": wait - rng.randint(5, 14),
            "szerelés": fix - rng.randint(25, 35),
            "mosás": 3,
        },
    }


def cases(rng, v):
    n = rng.randint(10, 30)
    groups = [
        (v["lepesek"], v["ajanlatok"]),
        ({"a": n * 10, "b": n}, {"a": n * 9, "b": 1}),
        ({"a": n, "b": n + 40, "c": 5}, {"a": 1, "b": n + 38, "c": 1}),
        ({"a": n + 60}, {"a": n}),
        ({"a": n + 9, "b": 50, "c": 90}, {"b": 20, "c": 85}),
    ]
    return [{"call": f"(lambda s, o: (legjobb(s, o), s, o))({steps}, {offers})"} for steps, offers in groups]
