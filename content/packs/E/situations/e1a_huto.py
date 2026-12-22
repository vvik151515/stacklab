TITLE = "A riasztás legrövidebb oka"
CHAPTER = "E1a"
OBJECTIVES = "E1a.o1"

TASK = """
Egy gyógyszertár hűtőjének programja néha riaszt, de nem írja ki, melyik mérések miatt. A `riaszt(meresek)` függvényt nem ismered, csak meg tudod kérdezni: egy listára `True`, ha riasztana.

Írj egy `ok(meresek, riaszt)` függvényt, amely a **legrövidebb egybefüggő** szakaszt adja vissza, amely önmagában is riasztást okoz. Ha több egyforma hosszú van, a legkorábbit. Ha az egész lista sem riaszt, az eredmény `None`.

A program végén próbáld ki ezekkel: `$meresek`, a riasztás feltétele pedig legyen `lambda m: sum(fok > $hatar for fok in m) >= $kell`.
"""
SOLUTION = """
def ok(meresek, riaszt):
    if not riaszt(meresek):
        return None
    for hossz in range(1, len(meresek) + 1):
        for kezdet in range(len(meresek) - hossz + 1):
            szakasz = meresek[kezdet:kezdet + hossz]
            if riaszt(szakasz):
                return szakasz


print(ok($meresek, lambda m: sum(fok > $hatar for fok in m) >= $kell))
"""
WHY = """
A rövidektől haladunk a hosszabbak felé, ezért az első találat biztosan a legrövidebb, és azon belül a legkorábbi.

Az egybefüggő szakasz itt azért jobb, mint az egyenkénti elhagyás, mert a mérések sorrendje számít: ha középről hagynál ki egyet, két olyan mérés kerülne egymás mellé, amely a valóságban nem volt szomszédos. A kicsinyítésnél mindig gondold végig, mi az, amit **nem** szabad elrontani a bemenetben.
"""
MISTAKES = [
    (
        "Az utolsó mérést tartalmazó szakaszokat kihagyja, mert eggyel korábban áll meg.",
        """
def ok(meresek, riaszt):
    if not riaszt(meresek):
        return None
    for hossz in range(1, len(meresek) + 1):
        for kezdet in range(len(meresek) - hossz):
            szakasz = meresek[kezdet:kezdet + hossz]
            if riaszt(szakasz):
                return szakasz


print(ok($meresek, lambda m: sum(fok > $hatar for fok in m) >= $kell))
""",
    ),
    (
        "Csak az elejét kurtítja: mindig az első méréstől induló szakaszt adja.",
        """
def ok(meresek, riaszt):
    if not riaszt(meresek):
        return None
    for hossz in range(1, len(meresek) + 1):
        for kezdet in range(1):
            szakasz = meresek[kezdet:kezdet + hossz]
            if riaszt(szakasz):
                return szakasz


print(ok($meresek, lambda m: sum(fok > $hatar for fok in m) >= $kell))
""",
    ),
    (
        "Nem vizsgálja, hogy az egész lista riaszt-e, ezért üres listára rosszul válaszol.",
        """
def ok(meresek, riaszt):
    if not meresek:
        return []
    for hossz in range(1, len(meresek) + 1):
        for kezdet in range(len(meresek) - hossz + 1):
            szakasz = meresek[kezdet:kezdet + hossz]
            if riaszt(szakasz):
                return szakasz


print(ok($meresek, lambda m: sum(fok > $hatar for fok in m) >= $kell))
""",
    ),
]


def make(rng):
    limit, need = rng.choice([8, 10]), rng.choice([2, 3])
    values = [rng.randint(3, limit) for _ in range(9)]
    for i in rng.sample(range(9), need + 1):
        values[i] = limit + rng.randint(1, 5)
    return {"meresek": values, "hatar": limit, "kell": need}


def cases(rng, v):
    m, h, k = v["meresek"], v["hatar"], v["kell"]
    return [
        {"call": f"ok({m!r}, lambda m: sum(fok > {h} for fok in m) >= {k})"},
        {"call": f"ok({m!r}, lambda m: {m[-1]} in m[-1:])"},
        {"call": "ok([5, 9, 5, 9, 9], lambda m: m.count(9) >= 2)"},
        {"call": "ok([5, 6, 7], lambda m: max(m) > 8)"},
        {"call": "ok([], lambda m: len(m) > 3)"},
        {"call": "ok([4, 4, 4], lambda m: len(m) >= 3)"},
    ]
