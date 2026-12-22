TITLE = "Melyik kézikönyv érvényes?"
CHAPTER = "F7"
OBJECTIVES = "F7.o4"

TASK = """
Egy szerelőnél több leírás van ugyanahhoz a kazánhoz: a gyártó kézikönyvei különböző szoftverváltozatokhoz, és mások jegyzetei. A munkához azt kell elővenni, amelyik a legmegbízhatóbb, **és** a kazánon lévő változatra vonatkozik.

Írj egy `melyik(leirasok, verzio)` függvényt. A `leirasok` hármasok listája: cím, készítő, és hogy melyik változattól érvényes (például `(3, 9)`). A szabályok:

- egy leírás addig érvényes, amíg ugyanattól a készítőtől nincs újabb; a `verzio` utáni változathoz készült leírás **nem** használható;
- ha van használható leírás a `"gyártó"` készítőtől, azok közül a legkésőbbi változathoz tartozó kell;
- ha nincs, a többi használható közül a legkésőbbi, a címe elé írva: `"ellenőrizd: "`;
- ha egyik sem használható, `"nincs használható leírás"`.

A program végén írd ki az eredményt erre a változatra: `$verzio`, ezekkel a leírásokkal: `$leirasok`
"""
SOLUTION = """
def melyik(leirasok, verzio):
    jok = [l for l in leirasok if l[2] <= verzio]
    gyari = [l for l in jok if l[1] == "gyártó"]
    if gyari:
        return max(gyari, key=lambda l: l[2])[0]
    if jok:
        return "ellenőrizd: " + max(jok, key=lambda l: l[2])[0]
    return "nincs használható leírás"


print(melyik($leirasok, $verzio))
"""
WHY = """
Két szempont van, és a sorrendjük számít. Előbb kiesik minden, ami a kazánon lévőnél **későbbi** változatról szól: a legfrissebb leírás olyan funkciókat is említhet, amelyek nálad nincsenek. Utána dönt az, hogy ki írta.

A nem gyári leírást sem kell eldobni, de az eredmény jelzi, hogy más forrásból is meg kell erősíteni.

A változatok tuple-ként helyesen rendeződnek: `(3, 9) < (3, 10)`. Szövegként a `"3.10"` kisebb volna, mint a `"3.9"`.
"""
MISTAKES = [
    (
        "Mindig a legújabb gyári leírást választja, akkor is, ha az későbbi változathoz készült.",
        """
def melyik(leirasok, verzio):
    gyari = [l for l in leirasok if l[1] == "gyártó"]
    if gyari:
        return max(gyari, key=lambda l: l[2])[0]
    jok = [l for l in leirasok if l[2] <= verzio]
    if jok:
        return "ellenőrizd: " + max(jok, key=lambda l: l[2])[0]
    return "nincs használható leírás"

print(melyik($leirasok, $verzio))
""",
    ),
    (
        "Csak a frissességet nézi, így egy jegyzet megelőzi a gyári leírást.",
        """
def melyik(leirasok, verzio):
    jok = [l for l in leirasok if l[2] <= verzio]
    if not jok:
        return "nincs használható leírás"
    legjobb = max(jok, key=lambda l: l[2])
    if legjobb[1] == "gyártó":
        return legjobb[0]
    return "ellenőrizd: " + legjobb[0]

print(melyik($leirasok, $verzio))
""",
    ),
    (
        "A változatokat szövegként hasonlítja össze, ezért a 3.10 megelőzi a 3.9-et.",
        """
def melyik(leirasok, verzio):
    jel = lambda v: f"{v[0]}.{v[1]}"
    jok = [l for l in leirasok if jel(l[2]) <= jel(verzio)]
    gyari = [l for l in jok if l[1] == "gyártó"]
    if gyari:
        return max(gyari, key=lambda l: jel(l[2]))[0]
    if jok:
        return "ellenőrizd: " + max(jok, key=lambda l: jel(l[2]))[0]
    return "nincs használható leírás"

print(melyik($leirasok, $verzio))
""",
    ),
]


def make(rng):
    major = rng.randint(2, 6)
    old, middle = rng.sample(range(1, 10), 2)
    if old > middle:
        old, middle = middle, old
    now = rng.randint(11, 14)
    docs = [
        (f"Kézikönyv, {major}.{old}", "gyártó", (major, old)),
        (f"Kézikönyv, {major}.{middle}", "gyártó", (major, middle)),
        (f"Kézikönyv, {major + 1}.0", "gyártó", (major + 1, 0)),
        (rng.choice(["Fórumjegyzet", "Kolléga jegyzete", "Videó leirata"]), "más", (major, now)),
    ]
    rng.shuffle(docs)
    return {"leirasok": docs, "verzio": (major, now)}


def cases(rng, v):
    calls = [
        (v["leirasok"], v["verzio"]),
        ([("a", "gyártó", (3, 9)), ("b", "gyártó", (3, 10)), ("c", "más", (3, 11))], (3, 11)),
        ([("a", "gyártó", (3, 9)), ("b", "gyártó", (3, 10))], (3, 9)),
        ([("a", "más", (2, 9)), ("b", "más", (2, 12)), ("c", "gyártó", (4, 0))], (3, 1)),
        ([("c", "gyártó", (4, 0)), ("d", "más", (4, 1))], (3, 1)),
        ([], (1, 0)),
    ]
    return [{"call": f"melyik({a!r}, {b!r})"} for a, b in calls]
