TITLE = "Lejátszási lista ellenőrzése"
CHAPTER = "P10"
OBJECTIVES = "P10.o4 P9.o4"

TASK = """
Egy zenelejátszó JSON-ból tölti be a lejátszási listát. A betöltött szám egy szótár: `{"cim": "…", "mp": $mp, "ertekeles": 4}`.

Írj egy `hibak(szamok)` függvényt, amely az **összes** tartalmi hibát egyetlen listában adja vissza, az adat útjával. A lista sorrendje: számonként, azon belül cím, hossz, értékelés.

- `szamok[2].cim`: a cím hiányzik, vagy nem szöveg, vagy üres;
- `szamok[2].mp`: nem egész szám, vagy nem 1 és $leghosszabb közé esik;
- `szamok[2].ertekeles`: ez a mező elhagyható, de ha ott van, 1 és 5 közötti egész szám kell.

Hibátlan listánál üres listát adjon. A program végén írd ki a `hibak([{"cim": "", "mp": $mp}])` értékét.
"""
SOLUTION = """
def egesz(ertek, alul, felul):
    return isinstance(ertek, int) and not isinstance(ertek, bool) and alul <= ertek <= felul


def hibak(szamok):
    talalt = []
    for i, szam in enumerate(szamok):
        cim = szam.get("cim")
        if not isinstance(cim, str) or not cim:
            talalt.append(f"szamok[{i}].cim")
        if not egesz(szam.get("mp"), 1, $leghosszabb):
            talalt.append(f"szamok[{i}].mp")
        if "ertekeles" in szam and not egesz(szam["ertekeles"], 1, 5):
            talalt.append(f"szamok[{i}].ertekeles")
    return talalt


print(hibak([{"cim": "", "mp": $mp}]))
"""
WHY = """
A JSON-t az értelmező beolvasta, tehát az **alakja** jó. Azt, hogy a tartalma is az, amit a lejátszó vár, neked kell megnézned, mezőnként három kérdéssel: ott van? jó a típusa? jó az értéke?

A típus vizsgálata előbb kell, mint az összehasonlítás: a `"200" <= $leghosszabb` `TypeError` hibával megállna. A `true` pedig a Pythonban egész számnak is számít, ezért azt külön kell kizárni.

A `mp` és az `ertekeles` ugyanazt a kérdést teszi fel más határokkal, ezért lett belőle egyetlen segédfüggvény.
"""
MISTAKES = [
    (
        "Az első hibánál visszatér. Aki a fájlt javítja, minden hibánál újra futtathatja a programot.",
        """
def egesz(ertek, alul, felul):
    return isinstance(ertek, int) and not isinstance(ertek, bool) and alul <= ertek <= felul


def hibak(szamok):
    talalt = []
    for i, szam in enumerate(szamok):
        cim = szam.get("cim")
        if not isinstance(cim, str) or not cim:
            return [f"szamok[{i}].cim"]
        if not egesz(szam.get("mp"), 1, $leghosszabb):
            talalt.append(f"szamok[{i}].mp")
        if "ertekeles" in szam and not egesz(szam["ertekeles"], 1, 5):
            talalt.append(f"szamok[{i}].ertekeles")
    return talalt


print(hibak([{"cim": "", "mp": $mp}]))
""",
    ),
    (
        "A `true` átcsúszik egész számként: `isinstance(True, int)` igaz, és `1 <= True` is az.",
        """
def egesz(ertek, alul, felul):
    return isinstance(ertek, int) and alul <= ertek <= felul


def hibak(szamok):
    talalt = []
    for i, szam in enumerate(szamok):
        cim = szam.get("cim")
        if not isinstance(cim, str) or not cim:
            talalt.append(f"szamok[{i}].cim")
        if not egesz(szam.get("mp"), 1, $leghosszabb):
            talalt.append(f"szamok[{i}].mp")
        if "ertekeles" in szam and not egesz(szam["ertekeles"], 1, 5):
            talalt.append(f"szamok[{i}].ertekeles")
    return talalt


print(hibak([{"cim": "", "mp": $mp}]))
""",
    ),
    (
        "Az értékelés hiányát is hibának veszi, pedig az a mező elhagyható.",
        """
def egesz(ertek, alul, felul):
    return isinstance(ertek, int) and not isinstance(ertek, bool) and alul <= ertek <= felul


def hibak(szamok):
    talalt = []
    for i, szam in enumerate(szamok):
        cim = szam.get("cim")
        if not isinstance(cim, str) or not cim:
            talalt.append(f"szamok[{i}].cim")
        if not egesz(szam.get("mp"), 1, $leghosszabb):
            talalt.append(f"szamok[{i}].mp")
        if not egesz(szam.get("ertekeles"), 1, 5):
            talalt.append(f"szamok[{i}].ertekeles")
    return talalt


print(hibak([{"cim": "", "mp": $mp}]))
""",
    ),
    (
        "A sorszám eggyel nagyobb az adat útjában lévőnél. A listában nullától számozunk, ezért így másik számnál keresnék a hibát.",
        """
def egesz(ertek, alul, felul):
    return isinstance(ertek, int) and not isinstance(ertek, bool) and alul <= ertek <= felul


def hibak(szamok):
    talalt = []
    for i, szam in enumerate(szamok, start=1):
        cim = szam.get("cim")
        if not isinstance(cim, str) or not cim:
            talalt.append(f"szamok[{i}].cim")
        if not egesz(szam.get("mp"), 1, $leghosszabb):
            talalt.append(f"szamok[{i}].mp")
        if "ertekeles" in szam and not egesz(szam["ertekeles"], 1, 5):
            talalt.append(f"szamok[{i}].ertekeles")
    return talalt


print(hibak([{"cim": "", "mp": $mp}]))
""",
    ),
]


def make(rng):
    return {"mp": rng.randint(90, 400), "leghosszabb": rng.randint(6, 40) * 100}


def cases(rng, v):
    top, mp = v["leghosszabb"], v["mp"]
    rows = [
        [{"cim": "", "mp": mp}],
        [{"cim": "A", "mp": 1, "ertekeles": 1}, {"cim": "B", "mp": top, "ertekeles": 5}, {"cim": "C", "mp": mp}],
        [{"cim": "A", "mp": top + 1}, {}, {"cim": 7, "mp": 0, "ertekeles": 6}],
        [{"cim": "A", "mp": str(mp)}, {"cim": "B", "mp": True}, {"cim": "C", "mp": mp + 0.5, "ertekeles": None}],
        [{"cim": None, "mp": None, "ertekeles": 0}, {"cim": "D", "mp": mp, "ertekeles": "5"}],
        [],
    ]
    return [{"call": f"hibak({row!r})"} for row in rows]
