TITLE = "Ahol eddig egy ár volt"
CHAPTER = "K4"
OBJECTIVES = "K4.o2"

TASK = """
Egy buszjáratnál minden megálló $ar forint. Az új követelmény: **a(z) $hatar. megállótól** (azt is beleértve) megállónként csak $olcso forint jár, tehát az első $elso megálló a régi áron megy, a többi az újon.

A mostani program három helyen is ugyanazzal a számmal szoroz. Írd át úgy, hogy mindhárom függvény az új szabály szerint működjön, és a szabály **egyetlen** függvényben, az `ar(megallok)` függvényben legyen: ez a teljes utat árazza be. A `retur` oda-vissza út, a két irány külön-külön számít. A `csoport` minden utasra ugyanazt az utat fizeti.

A `print` sor maradjon.
"""
STARTER = """
def ar(megallok):
    return megallok * $ar


def retur(megallok):
    return 2 * megallok * $ar


def csoport(fo, megallok):
    return fo * megallok * $ar


print(ar($minta), retur($minta), csoport(3, $minta))
"""
SOLUTION = """
def ar(megallok):
    olcsobb = max(megallok - $elso, 0)
    return (megallok - olcsobb) * $ar + olcsobb * $olcso


def retur(megallok):
    return 2 * ar(megallok)


def csoport(fo, megallok):
    return fo * ar(megallok)


print(ar($minta), retur($minta), csoport(3, $minta))
"""
WHY = """
A követelmény egy feltételezést tört meg: *minden megálló ugyanannyi*. Ezért nem elég a számot kicserélni; az egész út hosszát kell ismerni.

Ha előbb a `retur` és a `csoport` az `ar` függvényt hívja (ez az átalakítás, változatlan eredménnyel), az új szabály már egy helyen elfér. A `retur` esetében ez a különbség látszik is: a kétszeres **út** ára nem ugyanaz, mint az út árának kétszerese, mert az utóbbinál a kedvezmény irányonként indul újra.
"""
MISTAKES = [
    (
        "A returnél a két irányt egyetlen hosszú útnak veszi, ezért hamarabb jár a kedvezmény.",
        """
def ar(megallok):
    olcsobb = max(megallok - $elso, 0)
    return (megallok - olcsobb) * $ar + olcsobb * $olcso


def retur(megallok):
    return ar(2 * megallok)


def csoport(fo, megallok):
    return fo * ar(megallok)


print(ar($minta), retur($minta), csoport(3, $minta))
""",
    ),
    (
        "Hosszú útnál az összes megállót olcsóbban adja, az elsőket is.",
        """
def ar(megallok):
    olcsobb = megallok if megallok > $elso else 0
    return (megallok - olcsobb) * $ar + olcsobb * $olcso


def retur(megallok):
    return 2 * ar(megallok)


def csoport(fo, megallok):
    return fo * ar(megallok)


print(ar($minta), retur($minta), csoport(3, $minta))
""",
    ),
    (
        "A határ eggyel elcsúszott: a kedvezmény csak a következő megállótól indul.",
        """
def ar(megallok):
    olcsobb = max(megallok - $elso - 1, 0)
    return (megallok - olcsobb) * $ar + olcsobb * $olcso


def retur(megallok):
    return 2 * ar(megallok)


def csoport(fo, megallok):
    return fo * ar(megallok)


print(ar($minta), retur($minta), csoport(3, $minta))
""",
    ),
    (
        "A csoport függvény a régi áron maradt.",
        """
def ar(megallok):
    olcsobb = max(megallok - $elso, 0)
    return (megallok - olcsobb) * $ar + olcsobb * $olcso


def retur(megallok):
    return 2 * ar(megallok)


def csoport(fo, megallok):
    return fo * megallok * $ar


print(ar($minta), retur($minta), csoport(3, $minta))
""",
    ),
]


def make(rng):
    first, price = rng.randint(4, 9), rng.choice([60, 70, 80])
    return {"elso": first, "hatar": first + 1, "ar": price, "olcso": price - rng.randint(15, 35), "minta": first + rng.randint(2, 5)}


def cases(rng, v):
    n = v["elso"]
    calls = [f"ar({k})" for k in [0, 1, n - 1, n, n + 1, 3 * n]] + [f"retur({n})", f"retur({n + 3})", f"csoport(4, {n + 2})", f"csoport(0, {n})"]
    return [{"call": c} for c in calls]
