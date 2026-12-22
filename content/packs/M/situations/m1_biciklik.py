TITLE = "Hol keressük a bicikliket?"
CHAPTER = "M1"
OBJECTIVES = "M1.o2"

TASK = """
Egy közbicikli-szolgáltató tudni szeretné, hová viszik tovább a kerékpárokat egy-egy állomásról. Minden kerékpárról van egy lista azokról az állomásokról, ahol sorban letették. Például `["Fő tér", "Uszoda", "Fő tér"]`: a biciklit előbb a Fő térről az Uszodához vitték, aztán vissza.

Írj egy `tovabb(utak, honnan)` függvényt, amely egy szótárt ad: célállomás → a `honnan` állomásról induló utak hány **százaléka** ment oda, egészre kerekítve (`round`). A célállomások az első előfordulásuk sorrendjében legyenek. Ha az állomásról egyetlen út sem indult, üres szótár kell. Két különböző kerékpár listája között nincs út.

A program végén írd ki az eredményt a `$honnan` állomásra, ezekkel az utakkal: `$utak`
"""
SOLUTION = """
def tovabb(utak, honnan):
    darab = {}
    for allomasok in utak:
        for elozo, kovetkezo in zip(allomasok, allomasok[1:]):
            if elozo == honnan:
                darab[kovetkezo] = darab.get(kovetkezo, 0) + 1
    osszes = sum(darab.values())
    return {cel: round(100 * db / osszes) for cel, db in darab.items()}


print(tovabb($utak, "$honnan"))
"""
WHY = """
Az állomások itt a „szavak”, egy kerékpár útja pedig egy „mondat”. A szomszédos párok száma adja az utak számát, és az esélyhez a **kiinduló állomásról** induló összes úttal kell osztani, nem az összes úttal.

Két lista között azért nincs pár, mert a belső ciklus minden kerékpárnál elölről kezdi a párosítást. Ha előbb egyetlen hosszú listát fűznél össze, kitalált utak kerülnének bele.

Üres szótárnál a szótárértelmezés egyszer sem oszt, ezért a nulla összeg nem okoz hibát.
"""
MISTAKES = [
    (
        "Az összes út számával oszt, nem az erről az állomásról induló utakéval.",
        """
def tovabb(utak, honnan):
    darab = {}
    osszes = 0
    for allomasok in utak:
        for elozo, kovetkezo in zip(allomasok, allomasok[1:]):
            osszes += 1
            if elozo == honnan:
                darab[kovetkezo] = darab.get(kovetkezo, 0) + 1
    return {cel: round(100 * db / osszes) for cel, db in darab.items()}

print(tovabb($utak, "$honnan"))
""",
    ),
    (
        "Összefűzi a listákat, ezért két különböző kerékpár állomásai közé is utat számol.",
        """
def tovabb(utak, honnan):
    mind = []
    for allomasok in utak:
        mind.extend(allomasok)
    darab = {}
    for elozo, kovetkezo in zip(mind, mind[1:]):
        if elozo == honnan:
            darab[kovetkezo] = darab.get(kovetkezo, 0) + 1
    osszes = sum(darab.values())
    return {cel: round(100 * db / osszes) for cel, db in darab.items()}

print(tovabb($utak, "$honnan"))
""",
    ),
    (
        "Fordítva párosít: azt számolja, honnan jöttek, és nem azt, hová mentek tovább.",
        """
def tovabb(utak, honnan):
    darab = {}
    for allomasok in utak:
        for elozo, kovetkezo in zip(allomasok, allomasok[1:]):
            if kovetkezo == honnan:
                darab[elozo] = darab.get(elozo, 0) + 1
    osszes = sum(darab.values())
    return {cel: round(100 * db / osszes) for cel, db in darab.items()}

print(tovabb($utak, "$honnan"))
""",
    ),
]

STATIONS = ["Fő tér", "Uszoda", "Egyetem", "Piac", "Vasút", "Mozi"]


def make(rng):
    a, b, c, d = rng.sample(STATIONS, 4)
    trips = [[a, b, a, c], [d, a, b], [b, a], [a, b, d, a], [c, d]]
    rng.shuffle(trips)
    return {"utak": trips, "honnan": a}


def cases(rng, v):
    a = v["honnan"]
    b, c, d = [s for s in STATIONS if s != a][:3]
    calls = [
        (v["utak"], a),
        ([[a, b], [a, c], [a, b], [c, b, a]], a),
        ([[b, a], [c, d], [d, a]], a),
        ([[a, a, b]], a),
        ([[b, c]], a),
        ([], a),
    ]
    return [{"call": f"tovabb({x!r}, {y!r})"} for x, y in calls]
