TITLE = "Kié a kihúzott szelvény?"
CHAPTER = "M1"
OBJECTIVES = "M1.o3"

TASK = """
Egy iskolai tombolán mindenki annyi szelvényt kapott, ahányat vett. A szelvények sorszáma 1-től indul, és a vásárlások sorrendjében folytatódik: ha az első vevő három szelvényt vett, övé az 1., a 2. és a 3., a második vevőé a 4.-től kezdődik.

Írj egy `nyertes(vasarlasok, sorszam)` függvényt, amely megmondja, kié a kihúzott szelvény. A `vasarlasok` szótár: név → a vett szelvények száma. Van, aki végül nullát vett. Ha nincs ilyen sorszámú szelvény, az eredmény `None`.

A program végén írd ki, kié a(z) `$sorszam` sorszámú szelvény, ha a vásárlások: `$vasarlasok`
"""
SOLUTION = """
def nyertes(vasarlasok, sorszam):
    if sorszam < 1:
        return None
    for nev, db in vasarlasok.items():
        sorszam -= db
        if sorszam <= 0:
            return nev
    return None


print(nyertes($vasarlasok, $sorszam))
"""
WHY = """
Ez a súlyozott sorsolás belseje. Mindenki akkora szakaszt kap a számegyenesen, ahány szelvénye van, és a kihúzott szám egy szakaszba esik. Aki kétszer annyit vett, kétszer akkora eséllyel nyer.

A ciklus minden vevőnél levonja a szakasz hosszát. Amikor a maradék már nem pozitív, a szám ebben a szakaszban van. A határ a `<= 0`: a 3. szelvény még az első vevőé, ha hármat vett.

Aki nullát vett, annak a szakasza üres, ezért sosem nyerhet, külön feltétel nélkül sem. A nullánál kisebb vagy a túl nagy sorszámot viszont külön kezelni kell.
"""
MISTAKES = [
    (
        "A szakasz utolsó szelvényét már a következő vevőnek adja: a feltétel `< 0` a `<= 0` helyett.",
        """
def nyertes(vasarlasok, sorszam):
    if sorszam < 1:
        return None
    for nev, db in vasarlasok.items():
        sorszam -= db
        if sorszam < 0:
            return nev
    return None

print(nyertes($vasarlasok, $sorszam))
""",
    ),
    (
        "A sorszámot a vevők sorszámának veszi, és nem számolja a szelvényeket.",
        """
def nyertes(vasarlasok, sorszam):
    nevek = list(vasarlasok)
    if 1 <= sorszam <= len(nevek):
        return nevek[sorszam - 1]
    return None

print(nyertes($vasarlasok, $sorszam))
""",
    ),
    (
        "A nem létező, 1-nél kisebb sorszámra is nyertest hirdet.",
        """
def nyertes(vasarlasok, sorszam):
    for nev, db in vasarlasok.items():
        sorszam -= db
        if sorszam <= 0:
            return nev
    return None

print(nyertes($vasarlasok, $sorszam))
""",
    ),
]

NAMES = ["Lili", "Marci", "Zsófi", "Bálint", "Hanna", "Gergő"]


def make(rng):
    names = rng.sample(NAMES, 4)
    counts = [rng.randint(2, 6), 0, rng.randint(1, 5), rng.randint(3, 7)]
    bought = dict(zip(names, counts))
    return {"vasarlasok": bought, "sorszam": rng.randint(counts[0] + 1, sum(counts))}


def cases(rng, v):
    bought = v["vasarlasok"]
    first = next(iter(bought.values()))
    total = sum(bought.values())
    numbers = [v["sorszam"], first, first + 1, 1, total, total + 1, 0]
    return [{"call": f"nyertes({bought!r}, {n})"} for n in numbers] + [{"call": "nyertes({}, 1)"}]
