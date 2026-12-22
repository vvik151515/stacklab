TITLE = "Bevásárlólista egy angol leírásból"
CHAPTER = "I5a"
OBJECTIVES = "I5a.o3"

TASK = """
Egy bevásárlóprogram `osszesit(tetelek)` függvényének ez a leírása:

> *Returns a new dictionary with the total quantity of each item. Item names are compared regardless of case; the first spelling is kept. Entries with zero or negative quantity are ignored. If an item occurs more than once, its quantities are added up, but the total is capped at $korlat. If nothing remains, an empty dictionary is returned. The original list is left unchanged.*

(*Capped at*: legfeljebb ennyi lehet.) Írd meg a függvényt. A `tetelek` párok listája: név és darabszám.

A program végén írd ki az eredményt erre a listára: `$tetelek`
"""
SOLUTION = """
def osszesit(tetelek):
    irasmod = {}
    ossz = {}
    for nev, db in tetelek:
        if db <= 0:
            continue
        elso = irasmod.setdefault(nev.lower(), nev)
        ossz[elso] = min(ossz.get(elso, 0) + db, $korlat)
    return ossz


print(osszesit($tetelek))
"""
WHY = """
Mondatonként egy döntés: a kis- és nagybetű nem számít az összehasonlításnál, de a megjelenő név az **első** írásmód. Ezért két szótár kell: az egyik megjegyzi, hogyan írták először, a másik összead.

Az *ignored* itt azt is jelenti, hogy a nullás tétel az írásmódot sem határozza meg: olyan, mintha ott sem volna.

A *capped* az összegre vonatkozik. Elég minden összeadás után levágni, mert a mennyiségek pozitívak, tehát az összeg már nem csökkenhet vissza a korlát alá.
"""
MISTAKES = [
    (
        "A nevet kisbetűvel adja vissza, pedig az első írásmódot kellene megtartania.",
        """
def osszesit(tetelek):
    ossz = {}
    for nev, db in tetelek:
        if db <= 0:
            continue
        nev = nev.lower()
        ossz[nev] = min(ossz.get(nev, 0) + db, $korlat)
    return ossz

print(osszesit($tetelek))
""",
    ),
    (
        "A korlátot tételenként alkalmazza, nem az összegre.",
        """
def osszesit(tetelek):
    irasmod = {}
    ossz = {}
    for nev, db in tetelek:
        if db <= 0:
            continue
        elso = irasmod.setdefault(nev.lower(), nev)
        ossz[elso] = ossz.get(elso, 0) + min(db, $korlat)
    return ossz

print(osszesit($tetelek))
""",
    ),
    (
        "A negatív mennyiséget levonja, pedig az ignored azt jelenti, hogy ki kell hagyni.",
        """
def osszesit(tetelek):
    irasmod = {}
    ossz = {}
    for nev, db in tetelek:
        if db == 0:
            continue
        elso = irasmod.setdefault(nev.lower(), nev)
        ossz[elso] = min(ossz.get(elso, 0) + db, $korlat)
    return ossz

print(osszesit($tetelek))
""",
    ),
]


def make(rng):
    a, b, c = rng.sample(["Tej", "Kifli", "Alma", "Sajt", "Tojás", "Rizs"], 3)
    cap = rng.choice([10, 12, 20])
    items = [(a, cap - 3), (b.lower(), rng.randint(1, 5)), (a.lower(), rng.randint(4, 9)), (c, -2), (b, rng.randint(1, 4))]
    return {"korlat": cap, "tetelek": items}


def cases(rng, v):
    cap = v["korlat"]
    calls = [
        v["tetelek"],
        [("a", 0), ("A", 2), ("a", 1)],
        [("a", 5), ("a", -3), ("B", -1)],
        [("a", 0)],
        [],
        [("x", cap), ("X", 1), ("y", cap + 5)],
    ]
    return [{"call": f"osszesit({items!r})"} for items in calls]
