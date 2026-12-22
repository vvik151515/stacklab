TITLE = "Melyik feltevés maradt?"
CHAPTER = "E1a"
OBJECTIVES = "E1a.o4"

TASK = """
Egy társasház internetje akadozik. A gondnok hibanaplót vezet: minden feltevéshez felírta, mit **jósol** egy-egy próbáról, aztán elvégezte a próbák egy részét.

Írj egy `allas(feltevesek, probak)` függvényt.

- `feltevesek`: szótár: feltevés neve → jóslatok szótára (próba neve → `True` vagy `False`);
- `probak`: az elvégzett próbák szótára (próba neve → a valódi eredmény).

Az eredmény egy pár. Az első azoknak a feltevéseknek a listája ábécérendben, amelyeket egyik próba sem cáfolt meg (amiről a feltevés nem jósol semmit, az nem cáfolja). A második annak az **el nem végzett** próbának a neve, amelyről a megmaradt feltevések között van `True` és `False` jóslat is; több ilyennél az ábécében első, ha nincs ilyen, `None`.

A program végén írd ki az eredményt erre: `$feltevesek`, `$probak`.
"""
SOLUTION = """
def allas(feltevesek, probak):
    maradt = {}
    for nev, joslat in feltevesek.items():
        if all(joslat.get(proba, eredmeny) == eredmeny for proba, eredmeny in probak.items()):
            maradt[nev] = joslat
    jelolt = {}
    for joslat in maradt.values():
        for proba, ertek in joslat.items():
            if proba not in probak:
                jelolt.setdefault(proba, set()).add(ertek)
    dontok = sorted(proba for proba, ertekek in jelolt.items() if len(ertekek) == 2)
    return sorted(maradt), dontok[0] if dontok else None


print(allas($feltevesek, $probak))
"""
WHY = """
Egy próba **cáfolni** tud, igazolni csak annyit, hogy a feltevés még versenyben van. Ha egyetlen maradt, az a legjobb jelölt, de csak azok közül, amelyekre gondoltál.

A következő próbát nem az dönti el, melyik a legkönnyebb, hanem hogy a megmaradt feltevések mást jósolnak-e róla. Amiről mind ugyanazt mondják, annak az eredményéből semmi nem derül ki.
"""
MISTAKES = [
    (
        "Ha egy feltevés nem jósol semmit egy próbáról, tévesen megcáfoltnak veszi.",
        """
def allas(feltevesek, probak):
    maradt = {}
    for nev, joslat in feltevesek.items():
        if all(joslat.get(proba) == eredmeny for proba, eredmeny in probak.items()):
            maradt[nev] = joslat
    jelolt = {}
    for joslat in maradt.values():
        for proba, ertek in joslat.items():
            if proba not in probak:
                jelolt.setdefault(proba, set()).add(ertek)
    dontok = sorted(proba for proba, ertekek in jelolt.items() if len(ertekek) == 2)
    return sorted(maradt), dontok[0] if dontok else None


print(allas($feltevesek, $probak))
""",
    ),
    (
        "A már megcáfolt feltevések jóslatait is figyelembe veszi a következő próba kiválasztásánál.",
        """
def allas(feltevesek, probak):
    maradt = {}
    for nev, joslat in feltevesek.items():
        if all(joslat.get(proba, eredmeny) == eredmeny for proba, eredmeny in probak.items()):
            maradt[nev] = joslat
    jelolt = {}
    for joslat in feltevesek.values():
        for proba, ertek in joslat.items():
            if proba not in probak:
                jelolt.setdefault(proba, set()).add(ertek)
    dontok = sorted(proba for proba, ertekek in jelolt.items() if len(ertekek) == 2)
    return sorted(maradt), dontok[0] if dontok else None


print(allas($feltevesek, $probak))
""",
    ),
    (
        "Olyan próbát is ajánl, amelyet már elvégeztek, vagy amelyről mindenki ugyanazt jósolja.",
        """
def allas(feltevesek, probak):
    maradt = {}
    for nev, joslat in feltevesek.items():
        if all(joslat.get(proba, eredmeny) == eredmeny for proba, eredmeny in probak.items()):
            maradt[nev] = joslat
    jelolt = {}
    for joslat in maradt.values():
        for proba, ertek in joslat.items():
            if proba not in probak:
                jelolt.setdefault(proba, set()).add(ertek)
    dontok = sorted(proba for proba, ertekek in jelolt.items() if ertekek)
    return sorted(maradt), dontok[0] if dontok else None


print(allas($feltevesek, $probak))
""",
    ),
]


TESTS = ["éjjel is", "kábellel is", "más gépen is", "szomszédnál is", "újraindítás után is"]
CAUSES = ["elavult router", "gyenge wifi", "hibás kábel", "szolgáltató", "túl sok eszköz"]


def make(rng):
    tests, causes = rng.sample(TESTS, 4), rng.sample(CAUSES, 4)
    truth = {t: rng.random() < 0.5 for t in tests}
    book = {}
    for i, cause in enumerate(causes):
        book[cause] = {t: truth[t] if i < 2 else rng.random() < 0.5 for t in tests[: 4 if i else 3]}
    book[causes[1]][tests[2]] = not truth[tests[2]]
    book[causes[2]][tests[0]] = not truth[tests[0]]
    book[causes[3]].pop(tests[1])
    return {"feltevesek": book, "probak": {t: truth[t] for t in tests[:2]}}


def cases(rng, v):
    ab = {"b": {"x": True, "y": True}, "a": {"x": True, "y": False}}
    calls = [
        (v["feltevesek"], v["probak"]),
        (v["feltevesek"], {}),
        (ab, {"x": True}),
        (ab, {"y": True}),
        (ab, {"x": False}),
        ({"c": {"q": True}, "d": {"p": False}, "e": {"p": True, "z": False}}, {"z": True}),
        ({"c": {"q": True, "p": True}, "d": {"q": False, "p": False}}, {}),
        ({}, {"x": True}),
    ]
    return [{"call": f"allas({a!r}, {b!r})"} for a, b in calls]
