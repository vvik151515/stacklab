TITLE = "Mappák az íróasztalon"
CHAPTER = "F1"
OBJECTIVES = "F1.o2"

TASK = """
Egy könyvelő asztalán egyszerre **$hely** mappa fér el, a többi az irattárban van, a pincében. Ha olyan mappa kell, amely nincs az asztalon, le kell menni érte. Ha az asztal tele van, a könyvelő azt a mappát viszi vissza, amelyet a **legrégebben használt** (nem azt, amelyet a legrégebben hozott fel).

Írj egy `pincejaras(kerelmek, hely)` függvényt, amely megmondja, hányszor kell lemenni. A `kerelmek` a szükséges mappák nevei, sorrendben. Az asztal kezdetben üres. A kapott lista nem változhat meg.

A program végén írd ki az eredményt erre a sorrendre: `$kerelmek`, **$hely** hellyel.
"""
SOLUTION = """
def pincejaras(kerelmek, hely):
    asztal = []
    utak = 0
    for mappa in kerelmek:
        if mappa in asztal:
            asztal.remove(mappa)
        else:
            utak += 1
            if len(asztal) == hely:
                asztal.pop(0)
        asztal.append(mappa)
    return utak


print(pincejaras($kerelmek, $hely))
"""
WHY = """
A lista sorrendje tárolja, melyiket használtuk régebben: elöl a legrégebbi, a végén a legfrissebb. Ha egy mappa már az asztalon van, a végére kell áttenni, mert most használtuk. Ez az egy lépés különbözteti meg a fejezet példájától, amely a behozás sorrendjét nézte.

Ezt a szabályt LRU-nak hívják (least recently used), és a gyorsítótárak egyik legelterjedtebb módszere.
"""
MISTAKES = [
    (
        "A legrégebben felhozott mappa kerül vissza, nem a legrégebben használt.",
        """
def pincejaras(kerelmek, hely):
    asztal = []
    utak = 0
    for mappa in kerelmek:
        if mappa not in asztal:
            utak += 1
            asztal.append(mappa)
            if len(asztal) > hely:
                asztal.pop(0)
    return utak

print(pincejaras($kerelmek, $hely))
""",
    ),
    (
        "Az asztal korlátlan: csak az első kérésnél kell lemenni minden mappáért.",
        """
def pincejaras(kerelmek, hely):
    return len(set(kerelmek))

print(pincejaras($kerelmek, $hely))
""",
    ),
    (
        "Minden kérésnél lemegy, az asztalon lévőért is.",
        """
def pincejaras(kerelmek, hely):
    return len(kerelmek)

print(pincejaras($kerelmek, $hely))
""",
    ),
]


def make(rng):
    a, b, c, d = rng.sample(["bér", "adó", "bank", "leltár", "áfa", "szerződés"], 4)
    tail = [rng.choice([a, b, c, d]) for _ in range(rng.randint(1, 3))]
    return {"kerelmek": [a, b, c, a, d, a, *tail], "hely": 3}


def cases(rng, v):
    q = v["kerelmek"]
    calls = [
        f"pincejaras({q}, {v['hely']})",
        "pincejaras(['x', 'y', 'x', 'z', 'x', 'y'], 2)",
        "pincejaras([], 3)",
        "pincejaras(['x', 'x', 'x'], 1)",
        f"pincejaras({q}, 1)",
        f"pincejaras({q}, 10)",
    ]
    return [{"call": c} for c in calls]
