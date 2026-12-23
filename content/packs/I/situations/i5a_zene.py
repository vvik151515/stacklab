TITLE = "Válogatás a házibulira"
CHAPTER = "I5a"
OBJECTIVES = "I5a.o3"

TASK = """
Egy zenelejátszó `valogatas(szamok)` függvényének ez a leírása:

> *Returns a new list with the titles of at most $darab songs. Songs longer than $leghosszabb seconds are skipped. If a title occurs more than once, only the first suitable one is kept. The original order is preserved. If there are no songs at all, None is returned instead.*

(*Suitable*: megfelelő; *preserved*: megőrzött.) A `szamok` párok listája: cím és hossz másodpercben. Írd meg a függvényt.

A program végén írd ki az eredményt erre: `$szamok`
"""
SOLUTION = """
def valogatas(szamok):
    if not szamok:
        return None
    lista = []
    for cim, hossz in szamok:
        if hossz > $leghosszabb or cim in lista:
            continue
        lista.append(cim)
    return lista[:$darab]


print(valogatas($szamok))
"""
WHY = """
Az *at most* a végeredményre vonatkozik, ezért a kihagyások **után** kell levágni. Aki előbb veszi az első néhány számot, és utána szűr, kevesebbet kap a megengedettnél.

A *first suitable one* mondatrész egy különleges esetről szól: ha ugyanaz a cím előbb túl hosszú, később pedig rövid változatban szerepel, a rövid számít.

Az utolsó mondat csak a teljesen üres bemenetről beszél. Ha volt szám, de mind kimaradt, az eredmény üres lista, nem `None`. A kettő mást jelent annak, aki használja: „nem kaptam semmit” és „semmi sem felelt meg”.
"""
MISTAKES = [
    (
        "Előbb vág, és csak utána szűr, ezért kevesebb szám marad.",
        """
def valogatas(szamok):
    if not szamok:
        return None
    lista = []
    for cim, hossz in szamok[:$darab]:
        if hossz > $leghosszabb or cim in lista:
            continue
        lista.append(cim)
    return lista[:$darab]


print(valogatas($szamok))
""",
    ),
    (
        "Akkor is None az eredmény, ha minden szám kimaradt.",
        """
def valogatas(szamok):
    if not szamok:
        return None
    lista = []
    for cim, hossz in szamok:
        if hossz > $leghosszabb or cim in lista:
            continue
        lista.append(cim)
    return lista[:$darab] or None


print(valogatas($szamok))
""",
    ),
    (
        "Az első előfordulást a kihagyott számoknál is számolja.",
        """
def valogatas(szamok):
    if not szamok:
        return None
    lista = []
    volt = set()
    for cim, hossz in szamok:
        if cim in volt:
            continue
        volt.add(cim)
        if hossz > $leghosszabb:
            continue
        lista.append(cim)
    return lista[:$darab]


print(valogatas($szamok))
""",
    ),
]

TITLES = ["Lámpafény", "Kavics", "Hajnal", "Villamos", "Zápor", "Körhinta", "Papírhajó"]


def make(rng):
    longest = rng.choice([240, 270, 300])
    a, b, c, d, e = rng.sample(TITLES, 5)
    songs = [
        (a, longest + rng.randint(10, 90)),
        (b, rng.randint(120, longest)),
        (c, longest),
        (b, rng.randint(120, longest)),
        (a, rng.randint(120, longest)),
        (d, rng.randint(120, longest)),
        (e, rng.randint(120, longest)),
    ]
    return {"darab": rng.randint(3, 4), "leghosszabb": longest, "szamok": songs}


def cases(rng, v):
    longest = v["leghosszabb"]
    many = [(t, longest - k) for k, t in enumerate(TITLES)]
    groups = [
        v["szamok"],
        [],
        [("Zápor", longest + 1)],
        [("Zápor", longest)],
        [("Zápor", longest + 1), ("Zápor", longest)],
        many,
        [("Kavics", longest + 5), *many],
    ]
    return [{"call": f"valogatas({group!r})"} for group in groups]
