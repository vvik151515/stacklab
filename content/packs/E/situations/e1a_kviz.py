TITLE = "Kinél nem indul el?"
CHAPTER = "E1a"
OBJECTIVES = "E1a.o1"

TASK = """
Egy telefonos kvízjáték egyes készülékeken nem indul el. A bejelentésekből szótárak lettek, mindegyik egy készülék tulajdonságait írja le, például `$minta`.

Írj egy `gyanus(hibasak, jok)` függvényt. A `hibasak` azoknak a készülékeknek a listája, ahol a hiba jelentkezik (legalább egy van), a `jok` azoké, ahol minden rendben. Az eredmény azoknak a `(tulajdonság, érték)` pároknak a listája ábécérendben, amelyek

- **minden** hibás készüléknél ugyanazok, és
- **egyetlen** jó készüléknél sem fordulnak elő.

Ezek között érdemes keresni azt, amitől a hiba mindig előidézhető. A program végén írd ki az eredményt erre: `$hibasak`, `$jok`.
"""
SOLUTION = """
def gyanus(hibasak, jok):
    maradek = []
    for tulajdonsag, ertek in hibasak[0].items():
        mindben = all(eset.get(tulajdonsag) == ertek for eset in hibasak)
        joban = any(eset.get(tulajdonsag) == ertek for eset in jok)
        if mindben and not joban:
            maradek.append((tulajdonsag, ertek))
    return sorted(maradek)


print(gyanus($hibasak, $jok))
"""
WHY = """
A „néha nem indul” mondatból így lesz feltétel. Ami az összes hibás esetben közös, az lehet az ok; ami egy jó készüléknél is megvan, az önmagában nem az.

Elég az első hibás készülék tulajdonságain végigmenni: ami abban nincs benne, az nem lehet mindben közös.

A `get` azért kell, mert egy készüléknél hiányozhat egy adat. Ilyenkor `None` jön, és az nem egyezik a keresett értékkel.

Ha az eredmény üres, az is hír: a hiba valami olyantól függ, amit még nem jegyeztetek fel.
"""
MISTAKES = [
    (
        "Csak azt nézi, mi közös a hibásaknál, pedig ugyanaz a jó készülékeknél is meglehet.",
        """
def gyanus(hibasak, jok):
    maradek = []
    for tulajdonsag, ertek in hibasak[0].items():
        mindben = all(eset.get(tulajdonsag) == ertek for eset in hibasak)
        joban = any(eset.get(tulajdonsag) == ertek for eset in jok)
        if mindben:
            maradek.append((tulajdonsag, ertek))
    return sorted(maradek)


print(gyanus($hibasak, $jok))
""",
    ),
    (
        "Azt hiszi, elég, ha valamelyik másik hibás készüléknél is megvan.",
        """
def gyanus(hibasak, jok):
    maradek = []
    for tulajdonsag, ertek in hibasak[0].items():
        mindben = any(eset.get(tulajdonsag) == ertek for eset in hibasak)
        joban = any(eset.get(tulajdonsag) == ertek for eset in jok)
        if mindben and not joban:
            maradek.append((tulajdonsag, ertek))
    return sorted(maradek)


print(gyanus($hibasak, $jok))
""",
    ),
    (
        "Csak akkor zár ki valamit, ha az minden jó készüléknél megvan.",
        """
def gyanus(hibasak, jok):
    maradek = []
    for tulajdonsag, ertek in hibasak[0].items():
        mindben = all(eset.get(tulajdonsag) == ertek for eset in hibasak)
        joban = bool(jok) and all(eset.get(tulajdonsag) == ertek for eset in jok)
        if mindben and not joban:
            maradek.append((tulajdonsag, ertek))
    return sorted(maradek)


print(gyanus($hibasak, $jok))
""",
    ),
]

SYSTEMS = ["10", "11", "12", "13"]
BRANDS = ["Aero", "Bolt", "Cirrus", "Delta"]
LANGUAGES = ["angol", "magyar", "német", "török"]


def make(rng):
    system, other = rng.sample(SYSTEMS, 2)
    a, b, c = rng.sample(BRANDS, 3)
    lang, second = rng.sample(LANGUAGES, 2)
    bad = [
        {"rendszer": system, "márka": a, "nyelv": lang},
        {"rendszer": system, "márka": b, "nyelv": lang},
    ]
    good = [
        {"rendszer": other, "márka": a, "nyelv": lang},
        {"rendszer": other, "márka": c, "nyelv": second},
    ]
    return {"hibasak": bad, "jok": good, "minta": {"rendszer": "12", "márka": "Aero", "nyelv": "magyar"}}


def cases(rng, v):
    a, b = {"x": 1, "y": 2}, {"x": 1, "y": 3}
    pairs = [
        (v["hibasak"], v["jok"]),
        (v["hibasak"], []),
        ([a], [b]),
        ([a, b], [{"y": 2}]),
        ([{"z": 5, "a": 1}, {"a": 1, "z": 5}], [{"q": 1}]),
        ([a, {"y": 2}], []),
        ([a, a, b], [{"x": 9}]),
        ([a], [a]),
    ]
    return [{"call": f"gyanus({bad!r}, {good!r})"} for bad, good in pairs]
