TITLE = "Mit hallgat legközelebb?"
CHAPTER = "M1"
OBJECTIVES = "M1.o5"

TASK = """
Egy zenelejátszó a múlt heti hallgatásból akarja kitalálni, milyen műfaj következik. Két ötlet van: az előző **egy** szám műfajából vagy az előző **kettőből** jósoljon.

Írj egy `talalatok(mult, uj, n)` függvényt, amely megmondja, hányszor találta volna el a jóslás az új hét műfajait. A `mult` és az `uj` egy-egy lista műfajokból, sorrendben; az `n` az előzmény hossza.

- A `mult` listából számold meg, melyik `n` hosszú előzmény után mi következett.
- Az `uj` listában minden olyan helyen jósolj, amely előtt az **új** listában van már `n` elem. A jóslat a leggyakoribb folytatás, egyenlőségnél az elsőként látott. Ha ezt az előzményt a múlt héten nem láttuk, nincs jóslat, tehát találat sincs.

A program végén írd ki a két eredményt (`n` = 1, majd `n` = 2) erre: múlt hét `$mult`, új hét `$uj`.
"""
SOLUTION = """
def talalatok(mult, uj, n):
    modell = {}
    for hely in range(n, len(mult)):
        folytatasok = modell.setdefault(tuple(mult[hely - n : hely]), {})
        folytatasok[mult[hely]] = folytatasok.get(mult[hely], 0) + 1
    db = 0
    for hely in range(n, len(uj)):
        folytatasok = modell.get(tuple(uj[hely - n : hely]))
        if folytatasok and max(folytatasok, key=lambda m: folytatasok[m]) == uj[hely]:
            db += 1
    return db


print(talalatok($mult, $uj, 1), talalatok($mult, $uj, 2))
"""
WHY = """
A modell kulcsa az előző `n` elem tuple-je, ezért ugyanaz a függvény mindkét ötletet ki tudja próbálni. Csak a `mult` lista kerül a tanításba; az `uj` a félretett adat, és azon csak mérünk.

Hogy egy vagy két előzmény a jobb, az az adattól függ. A kettő pontosabb lehet, de gyakrabban találkozik ismeretlen előzménnyel. Ezért érdemes megmérni, mielőtt bármelyik mellett döntenél.
"""
MISTAKES = [
    (
        "Az új hét adataiból tanul, így a saját megoldását jósolja meg.",
        """
def talalatok(mult, uj, n):
    modell = {}
    for hely in range(n, len(uj)):
        f = modell.setdefault(tuple(uj[hely - n : hely]), {})
        f[uj[hely]] = f.get(uj[hely], 0) + 1
    db = 0
    for hely in range(n, len(uj)):
        f = modell.get(tuple(uj[hely - n : hely]))
        if f and max(f, key=lambda m: f[m]) == uj[hely]:
            db += 1
    return db

print(talalatok($mult, $uj, 1), talalatok($mult, $uj, 2))
""",
    ),
    (
        "Mindig csak az utolsó elemet nézi, az `n` értékét nem veszi figyelembe.",
        """
def talalatok(mult, uj, n):
    modell = {}
    for elozo, kov in zip(mult, mult[1:]):
        f = modell.setdefault(elozo, {})
        f[kov] = f.get(kov, 0) + 1
    db = 0
    for elozo, kov in zip(uj, uj[1:]):
        f = modell.get(elozo)
        if f and max(f, key=lambda m: f[m]) == kov:
            db += 1
    return db

print(talalatok($mult, $uj, 1), talalatok($mult, $uj, 2))
""",
    ),
    (
        "Azt számolja, hány helyen lett volna jóslat, és nem azt, hányszor talált.",
        """
def talalatok(mult, uj, n):
    modell = {}
    for hely in range(n, len(mult)):
        f = modell.setdefault(tuple(mult[hely - n : hely]), {})
        f[mult[hely]] = f.get(mult[hely], 0) + 1
    db = 0
    for hely in range(n, len(uj)):
        if tuple(uj[hely - n : hely]) in modell:
            db += 1
    return db

print(talalatok($mult, $uj, 1), talalatok($mult, $uj, 2))
""",
    ),
]

STYLES = ["rock", "jazz", "népzene", "pop", "komoly", "blues"]


def make(rng):
    a, b, c, d = rng.sample(STYLES, 4)
    past = [a, b, c, a, b, c, d, b, a, d, b, a, a, b, c]
    new = [a, b, c, d, b, a, a, c, b, a]
    return {"mult": past, "uj": new}


def cases(rng, v):
    past, new = v["mult"], v["uj"]
    a, b, c = past[:3]
    calls = [
        (past, new, 1),
        (past, new, 2),
        ([a, b, a, c, a, c], [b, a, c, a, b], 1),
        ([a, b, c, a, b, c], [c, c, b, c], 2),
        ([a, b, c], [a, b], 2),
        ([a], [a, b, a], 1),
        (past, [], 1),
    ]
    return [{"call": f"talalatok({p!r}, {n!r}, {k})"} for p, n, k in calls]
