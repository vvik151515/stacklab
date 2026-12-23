TITLE = "Miért nem jutott a döntőbe?"
CHAPTER = "F2"
OBJECTIVES = "F2.o5"
KIND = "debug"

TASK = """
Egy úszóversenyen az jut a döntőbe, akinek a részidői összesen **legfeljebb** a szintidőt teszik ki. Az idők másodpercben jönnek, századmásodperc pontossággal, például `27.31`.

Ma egy versenyző pontosan szintidőt úszott: a részidői $reszidok, a szintidő $szint. A program szerint mégsem jutott be. A zsűri papíron összeadta, és a versenyzőnek van igaza.

Javítsd ki a `bejut(reszidok, szint)` függvényt úgy, hogy egyetlen századon se tévedjen, egyik irányban sem. Az eredmény `True` vagy `False`.
"""
STARTER = """
def bejut(reszidok, szint):
    return sum(reszidok) <= szint


print(bejut($reszidok, $szint))
"""
SOLUTION = """
def bejut(reszidok, szint):
    osszeg = 0
    for ido in reszidok:
        osszeg += round(ido * 100)
    return osszeg <= round(szint * 100)


print(bejut($reszidok, $szint))
"""
WHY = """
A részidők többsége nem írható fel pontosan kettes törtként, ezért az összegük egy hajszállal a szintidő fölé kerülhet. A `<=` ezt a hajszálat is különbségnek látja.

Az idő természetes egysége itt a század: ennél finomabb adat nincs. Ha minden időt egész századra váltasz, az összeg pontos, és az összehasonlítás is. A váltáshoz `round` kell, nem `int`: a szorzat is lehet egy hajszállal az egész alatt, és az `int` olyankor elvesz egy egész századot.
"""
MISTAKES = [
    (
        "Az `int` levágja a törtrészt: ha a szorzat egy hajszállal az egész alatt marad, eltűnik egy század, és olyan is bejut, aki lassabb volt.",
        """
def bejut(reszidok, szint):
    osszeg = 0
    for ido in reszidok:
        osszeg += int(ido * 100)
    return osszeg <= round(szint * 100)


print(bejut($reszidok, $szint))
""",
    ),
    (
        "Egész másodpercre kerekítettél. Így az is bejut, aki néhány századdal lassabb volt.",
        """
def bejut(reszidok, szint):
    return round(sum(reszidok)) <= round(szint)


print(bejut($reszidok, $szint))
""",
    ),
    (
        "Túl nagy a ráhagyás: aki egy századdal lemaradt, az nem jutott be.",
        """
def bejut(reszidok, szint):
    return sum(reszidok) <= szint + 0.015


print(bejut($reszidok, $szint))
""",
    ),
]


def _splits(rng, tricky):
    """Four split times whose float sum lands above the exact one, or that lose a hundredth when cut off."""
    while True:
        parts = [rng.randint(2500, 3500) for _ in range(4)]
        times = [p / 100 for p in parts]
        above = sum(times) > sum(parts) / 100
        cut = sum(int(t * 100) for t in times) < sum(parts)
        if above if tricky == "above" else cut:
            return times, sum(parts)


def make(rng):
    times, total = _splits(rng, "above")
    return {"reszidok": times, "szint": total / 100}


def cases(rng, v):
    out = [(v["reszidok"], v["szint"])]
    for kind in ("above", "cut"):
        times, total = _splits(rng, kind)
        out += [(times, total / 100), (times, (total - 1) / 100), (times, (total + 1) / 100)]
    out.append(([0.1, 0.2], 0.3))
    return [{"call": f"bejut({times}, {limit})"} for times, limit in out]
