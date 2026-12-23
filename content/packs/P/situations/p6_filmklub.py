TITLE = "Mit vetítsen a filmklub?"
CHAPTER = "P6"
OBJECTIVES = "P6.o3 P6.o4 P6.o5"

TASK = """
Egy filmklub tagjai pontozták a filmeket. Minden film egy `(cím, év, pont)` tuple, a filmek egy listában vannak, tetszőleges sorrendben.

Írj egy `ajanlat(filmek, ev, darab)` függvényt, amely a legjobb filmek **címeit** adja vissza listában. Csak a megadott évben vagy később készült filmek jöhetnek szóba. A legtöbb pontot kapott film legyen elöl; egyforma pontszámnál a cím szerinti sorrend döntsön. Legfeljebb `darab` cím kell, a kapott lista pedig nem változhat meg.

A program végén írd ki a legalább **$ev** óta készült **$darab** legjobb film címét ebből a listából:

`$filmek`
"""
SOLUTION = """
def ajanlat(filmek, ev, darab):
    ujak = [film for film in filmek if film[1] >= ev]
    sorrend = sorted(ujak, key=lambda film: (-film[2], film[0]))
    return [cim for cim, kiadas, pont in sorrend[:darab]]


print(ajanlat($filmek, $ev, $darab))
"""
WHY = """
A kérdés három műveletre bontható: szűrés az évre, rendezés a pontszámra, végül átalakítás, mert csak a címek kellenek. A sorrendjük számít: ha előbb veszed le az első néhányat, és utána szűrsz, kevesebb film marad a kértnél.

A tuple egyben tartja egy film adatait. A rendezés így a címet is viszi magával, és a végén elég kivenni belőle.
"""
MISTAKES = [
    (
        "A legjobbak kiválasztása megelőzi a szűrést: ha egy régi film is köztük van, kevesebb cím marad.",
        """
def ajanlat(filmek, ev, darab):
    sorrend = sorted(filmek, key=lambda film: (-film[2], film[0]))[:darab]
    return [cim for cim, kiadas, pont in sorrend if kiadas >= ev]

print(ajanlat($filmek, $ev, $darab))
""",
    ),
    (
        "Az éppen a megadott évben készült film kimarad.",
        """
def ajanlat(filmek, ev, darab):
    ujak = [film for film in filmek if film[1] > ev]
    sorrend = sorted(ujak, key=lambda film: (-film[2], film[0]))
    return [cim for cim, kiadas, pont in sorrend[:darab]]

print(ajanlat($filmek, $ev, $darab))
""",
    ),
    (
        "A `reverse=True` az egyforma pontszámú filmek címeit is fordított sorrendbe teszi.",
        """
def ajanlat(filmek, ev, darab):
    ujak = [film for film in filmek if film[1] >= ev]
    sorrend = sorted(ujak, key=lambda film: (film[2], film[0]), reverse=True)
    return [cim for cim, kiadas, pont in sorrend[:darab]]

print(ajanlat($filmek, $ev, $darab))
""",
    ),
    (
        "A legkevesebb pontot kapott filmek vannak elöl.",
        """
def ajanlat(filmek, ev, darab):
    ujak = [film for film in filmek if film[1] >= ev]
    sorrend = sorted(ujak, key=lambda film: (film[2], film[0]))
    return [cim for cim, kiadas, pont in sorrend[:darab]]

print(ajanlat($filmek, $ev, $darab))
""",
    ),
]
TITLES = [
    "Az alagút",
    "Éjszakai vonat",
    "Hideg part",
    "Kék ablak",
    "Két torony",
    "Lassú folyó",
    "Papírhajó",
    "Utolsó busz",
]


def films(rng, year, points):
    titles = rng.sample(TITLES, len(points))
    old = rng.randrange(len(points))
    return [(t, year - 5 if i == old else year + rng.randint(1, 6), p) for i, (t, p) in enumerate(zip(titles, points))]


def make(rng):
    year = rng.randint(2005, 2015)
    data = films(rng, year, rng.sample(range(50, 99), 5))
    best = max(data, key=lambda f: f[2])
    data[data.index(best)] = (best[0], year - rng.randint(2, 9), best[2])  # the best one is too old
    return {"filmek": data, "ev": year, "darab": 2}


def cases(rng, v):
    year = v["ev"]
    same = rng.randint(60, 80)
    tie = [("Papírhajó", year, same), ("Hideg part", year + 2, same), ("Kék ablak", year + 1, same + 9)]
    return [
        {"call": f"ajanlat({v['filmek']}, {year}, 2)"},
        {"call": f"ajanlat({tie}, {year}, 3)"},
        {"call": f"ajanlat({films(rng, year, rng.sample(range(40, 99), 6))}, {year}, 3)"},
        {"call": f"ajanlat({tie}, {year + 5}, 3)"},
        {"call": f"ajanlat([], {year}, 3)"},
        {"call": f"(lambda f: (ajanlat(f, {year}, 1), f))({v['filmek']})"},
    ]
