TITLE = "Melyik összetevőtől?"
CHAPTER = "E1a"
OBJECTIVES = "E1a.o3"

TASK = """
Egy új étel egyik összetevője allergiás reakciót okoz, pontosan egy a $db közül. A bőrpróba egyszerre akárhány összetevőt tud vizsgálni: a `rosszul_lett(adag)` függvény egy listát kap, és `True`, ha a felelős összetevő benne van.

Írj egy `felelos(osszetevok, rosszul_lett)` függvényt, amely megadja a felelős összetevőt. Egy próba két nap, ezért 8 összetevőnél legfeljebb **3**, 16-nál legfeljebb **4** próbát végezhetsz.

A program végén próbáld ki ezekkel: `$osszetevok`, a felelős pedig legyen a `$bunos`.
"""
SOLUTION = """
def felelos(osszetevok, rosszul_lett):
    gyanusak = osszetevok
    while len(gyanusak) > 1:
        kozep = len(gyanusak) // 2
        fele = gyanusak[:kozep]
        if rosszul_lett(fele):
            gyanusak = fele
        else:
            gyanusak = gyanusak[kozep:]
    return gyanusak[0]


print(felelos($osszetevok, lambda adag: "$bunos" in adag))
"""
WHY = """
Itt nincs sorrend, mégis lehet felezni: a kérdés nem az, hogy „hányadiktól rossz”, hanem az, hogy „ebben a félben van-e”. Bármelyik válasz a gyanúsítottak felét zárja ki.

A jó fél is ad választ: ha az adag ártalmatlan, a felelős biztosan a másik félben van. Azt már nem kell külön kipróbálni. Aki mindkét felet megvizsgálja, kétszer annyi próbát használ el.

Ez csak azért működik, mert **pontosan egy** felelős van. Ha kettő együtt okozza a bajt, a felezés mindkét felet ártalmatlannak látja.
"""
MISTAKES = [
    (
        "Egyenként próbálja ki az összetevőket: jó válasz, sokkal több próbával.",
        """
def felelos(osszetevok, rosszul_lett):
    for osszetevo in osszetevok:
        if rosszul_lett([osszetevo]):
            return osszetevo
    return None


print(felelos($osszetevok, lambda adag: "$bunos" in adag))
""",
    ),
    (
        "A másik felet is megvizsgálja, pedig az eredménye már következik az elsőből.",
        """
def felelos(osszetevok, rosszul_lett):
    gyanusak = osszetevok
    while len(gyanusak) > 1:
        kozep = len(gyanusak) // 2
        fele = gyanusak[:kozep]
        if rosszul_lett(fele):
            gyanusak = fele
        elif rosszul_lett(gyanusak[kozep:]):
            gyanusak = gyanusak[kozep:]
    return gyanusak[0]


print(felelos($osszetevok, lambda adag: "$bunos" in adag))
""",
    ),
]

FOODS = ["dió", "eper", "fahéj", "hal", "kivi", "liszt", "mogyoró", "mustár", "szezám", "szója", "tej", "tojás"]


def make(rng):
    foods = rng.sample(FOODS, 8)
    return {"db": 8, "osszetevok": foods, "bunos": rng.choice(foods)}


def cases(rng, v):
    foods = v["osszetevok"]
    letters = list("abcdefghijklmnop")
    groups = [(foods, v["bunos"], 3), (foods, foods[0], 3), (foods, foods[-1], 3), (["tej"], "tej", 0)]
    groups += [(letters, "a", 4), (letters, "k", 4), (letters, "p", 4), (["a", "b", "c"], "c", 2)]
    watch = "(lambda n: (felelos({g!r}, lambda adag: n.append(1) or {x!r} in adag), len(n) <= {m}))([])"
    return [{"call": watch.format(g=g, x=x, m=m)} for g, x, m in groups]
