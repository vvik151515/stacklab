TITLE = "Mi kerül a következő commitba?"
CHAPTER = "O7a"
OBJECTIVES = "O7a.o1"

TASK = """
Egy recepttár mappájában a `git status --short` ezt a három sort írta: `$sorok`. Egy sor első két karaktere a jelzés, utána egy szóköz és a fájlnév áll. Az első karakter az előkészített területről szól, a második a munkamappáról; a `??` nem követett fájlt jelent.

Írj egy `rendez(sorok)` függvényt, amely egy hármast ad vissza, mindhárom eleme fájlnevek listája a kapott sorrendben:

1. amiből **valami** bekerül a következő commitba;
2. amiben olyan módosítás is van, amely **nem** kerül bele (a nem követett fájl ide nem tartozik);
3. amit a Git még nem követ.

Egy fájl az első két listában egyszerre is szerepelhet. A program végén írd ki az eredményt a fenti sorokra.
"""
SOLUTION = """
def rendez(sorok):
    bekerul, kimarad, uj = [], [], []
    for sor in sorok:
        elso, masodik, nev = sor[0], sor[1], sor[3:]
        if elso == "?":
            uj.append(nev)
            continue
        if elso != " ":
            bekerul.append(nev)
        if masodik != " ":
            kimarad.append(nev)
    return bekerul, kimarad, uj


print(rendez($sorok))
"""
WHY = """
A két oszlop két külön kérdésre felel, ezért két **független** feltétel kell, nem `elif`. Az `MM` jelzésű fájl egy része előkészítve van, egy másik része azóta változott: mindkét listába való.

A fájlnév a harmadik karakter után kezdődik. A `split()` itt félrevinne: a sor eleji szóköz jelentést hordoz, és szóköz a fájlnévben is lehet.
"""
MISTAKES = [
    (
        "Az MM jelzésű fájlt csak az első listába teszi, mert a két oszlopot egymást kizáró esetnek nézi.",
        """
def rendez(sorok):
    bekerul, kimarad, uj = [], [], []
    for sor in sorok:
        elso, masodik, nev = sor[0], sor[1], sor[3:]
        if elso == "?":
            uj.append(nev)
            continue
        if elso != " ":
            bekerul.append(nev)
        elif masodik != " ":
            kimarad.append(nev)
    return bekerul, kimarad, uj


print(rendez($sorok))
""",
    ),
    (
        "Felcserélte a két oszlopot: a második a munkamappáról szól.",
        """
def rendez(sorok):
    bekerul, kimarad, uj = [], [], []
    for sor in sorok:
        masodik, elso, nev = sor[0], sor[1], sor[3:]
        if elso == "?":
            uj.append(nev)
            continue
        if elso != " ":
            bekerul.append(nev)
        if masodik != " ":
            kimarad.append(nev)
    return bekerul, kimarad, uj


print(rendez($sorok))
""",
    ),
    (
        "A nem követett fájlt is a kimaradó módosítások közé sorolja.",
        """
def rendez(sorok):
    bekerul, kimarad, uj = [], [], []
    for sor in sorok:
        elso, masodik, nev = sor[0], sor[1], sor[3:]
        if elso == "?":
            uj.append(nev)
            kimarad.append(nev)
            continue
        if elso != " ":
            bekerul.append(nev)
        if masodik != " ":
            kimarad.append(nev)
    return bekerul, kimarad, uj


print(rendez($sorok))
""",
    ),
]


NAMES = ["leves.txt", "torta.txt", "sütemény recept.txt", "saláta.txt", "kenyér.txt", "lekvár.txt", "alma pite.txt"]


def make(rng):
    marks = [rng.choice(["M ", "A "]), " M", "MM", "??"]
    rng.shuffle(marks)
    marks = sorted(marks[:3], key=lambda m: m == "??")
    return {"sorok": [f"{m} {n}" for m, n in zip(marks, rng.sample(NAMES, 3), strict=True)]}


def cases(rng, v):
    calls = [
        v["sorok"],
        ["MM a.txt", "M  b.txt", " M c.txt", "?? d.txt"],
        ["A  új lista.txt", "AM e.txt", " D f.txt", "D  g.txt"],
        ["?? x.txt"],
        [],
    ]
    return [{"call": f"rendez({lines!r})"} for lines in calls]
