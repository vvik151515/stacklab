TITLE = "Melyik járat késik a legtöbbet?"
CHAPTER = "P7"
OBJECTIVES = "P7.o1 P7.o2"

TASK = """
Egy pályaudvar kijelzője szótárban tartja, melyik járat hány percet késik. Óránként egy másik szótár érkezik, amelyben csak a **változások** vannak: új késés egy ismert járathoz, vagy egy új járat. A `-1` azt jelenti, hogy a járatot törölték.

Írj egy `kijelzo(regi, valtozas)` függvényt, amely `(járat, késés)` tuple-ök listáját adja vissza. A legtöbbet késő járat álljon elöl, egyezésnél a járat neve döntsön. A törölt járat ne szerepeljen, a pontos (0 perc) igen. A két kapott szótár nem változhat meg.

A program végén írd ki az eredményt ezekre: `$regi`, `$valtozas`.
"""
SOLUTION = """
def kijelzo(regi, valtozas):
    most = dict(regi)
    most.update(valtozas)
    parok = [(jarat, perc) for jarat, perc in most.items() if perc != -1]
    return sorted(parok, key=lambda par: (-par[1], par[0]))


print(kijelzo($regi, $valtozas))
"""
WHY = """
Három lépés: másolat a régiről, rá a változások, végül a rendezett párok. A másolat azért kell, mert az `update` magát a szótárt írja át, és azt a kijelző többi része is használja.

A `-1` nem késés, hanem jelzés. Az ilyen értéket a rendezés előtt kell kiszűrni, különben egy eltűnt járat is a listában marad.
"""
MISTAKES = [
    (
        "A régi szótár is megváltozik, mert nem készült róla másolat.",
        """
def kijelzo(regi, valtozas):
    regi.update(valtozas)
    parok = [(jarat, perc) for jarat, perc in regi.items() if perc != -1]
    return sorted(parok, key=lambda par: (-par[1], par[0]))


print(kijelzo($regi, $valtozas))
""",
    ),
    (
        "Az új járatok hiányoznak: csak a már ismertek kaptak új értéket.",
        """
def kijelzo(regi, valtozas):
    most = {jarat: valtozas.get(jarat, perc) for jarat, perc in regi.items()}
    parok = [(jarat, perc) for jarat, perc in most.items() if perc != -1]
    return sorted(parok, key=lambda par: (-par[1], par[0]))


print(kijelzo($regi, $valtozas))
""",
    ),
    (
        "A törölt járat is a listában van, -1 perccel.",
        """
def kijelzo(regi, valtozas):
    most = dict(regi)
    most.update(valtozas)
    return sorted(most.items(), key=lambda par: (-par[1], par[0]))


print(kijelzo($regi, $valtozas))
""",
    ),
    (
        "A `reverse=True` az egyforma késésű járatok nevét is fordított sorrendbe teszi.",
        """
def kijelzo(regi, valtozas):
    most = dict(regi)
    most.update(valtozas)
    parok = [(jarat, perc) for jarat, perc in most.items() if perc != -1]
    return sorted(parok, key=lambda par: (par[1], par[0]), reverse=True)


print(kijelzo($regi, $valtozas))
""",
    ),
]

LINES = ["Bakony", "Dráva", "Kékes", "Mecsek", "Napfény", "Tisza", "Vértes", "Zala"]


def board(rng, count):
    names = rng.sample(LINES, count)
    late = rng.choice([5, 10, 15])
    old = {name: rng.choice([0, 5, 10, 20, 35]) for name in names[:-1]}
    change = {names[0]: late, names[1]: -1, names[2]: late, names[-1]: rng.choice([0, 40, 55])}
    return old, change


def make(rng):
    old, change = board(rng, 5)
    return {"regi": old, "valtozas": change}


def cases(rng, v):
    pairs = [(v["regi"], v["valtozas"]), board(rng, 4), board(rng, 6), board(rng, 7), (v["regi"], {}), ({}, {})]
    return [{"call": f"(lambda a, b: (kijelzo(a, b), a, b))({old}, {change})"} for old, change in pairs]
