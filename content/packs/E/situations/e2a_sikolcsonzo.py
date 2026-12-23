TITLE = "Hol buknak el?"
CHAPTER = "E2a"
OBJECTIVES = "E2a.o3"

TASK = """
Egy sípálya kölcsönzője minden **megkezdett** órát számol: 60 perc egy óra, 61 perc már kettő, 0 perc nulla. Több kapott megoldás is van, és egy biztosan jó, de lassú.

Írj egy `cafolatok(valaszok, jo, probak)` függvényt. A `valaszok` szótár: név → függvény, a `jo` a megbízható függvény, a `probak` számok listája. Az eredmény párok listája névsorban: a megcáfolt megoldás neve, és a **legkisebb** próba, amelyre rosszat ad. Amelyiket egyik próba sem cáfolja, az maradjon ki.

A program végén próbáld ki a `VALASZOK` három megoldását ezekkel a percekkel: `$probak`. A megbízható függvény legyen `lambda perc: -(-perc // 60)`.
"""
SOLUTION = """
def cafolatok(valaszok, jo, probak):
    lista = []
    for nev in sorted(valaszok):
        valasz = valaszok[nev]
        rosszak = [proba for proba in probak if valasz(proba) != jo(proba)]
        if rosszak:
            lista.append((nev, min(rosszak)))
    return lista


VALASZOK = {
    "A": lambda perc: perc // 60 + 1,
    "B": lambda perc: (perc + 59) // 60,
    "C": lambda perc: round(perc / 60),
}
print(cafolatok(VALASZOK, lambda perc: -(-perc // 60), $probak))
"""
WHY = """
A legkisebb ellenpélda a leghasznosabb: fejben utána lehet számolni, és gyakran rámutat a hiba okára. Az A a 0-nál vagy a pontosan kerek óránál téved, a C ott, ahol a maradék fél óránál kevesebb.

Ami kimarad az eredményből, arról csak annyit tudsz, hogy **ezek** a próbák nem cáfolták. Kerek óra nélküli próbákkal az A is hibátlannak látszana.

A próbák nincsenek sorba rakva, ezért nem az első eltérés a legkisebb.
"""
MISTAKES = [
    (
        "Az első eltérést adja meg, nem a legkisebbet.",
        """
def cafolatok(valaszok, jo, probak):
    lista = []
    for nev in sorted(valaszok):
        valasz = valaszok[nev]
        rosszak = [proba for proba in probak if valasz(proba) != jo(proba)]
        if rosszak:
            lista.append((nev, rosszak[0]))
    return lista


VALASZOK = {
    "A": lambda perc: perc // 60 + 1,
    "B": lambda perc: (perc + 59) // 60,
    "C": lambda perc: round(perc / 60),
}
print(cafolatok(VALASZOK, lambda perc: -(-perc // 60), $probak))
""",
    ),
    (
        "A megoldásokat a megadás sorrendjében sorolja fel.",
        """
def cafolatok(valaszok, jo, probak):
    lista = []
    for nev in valaszok:
        valasz = valaszok[nev]
        rosszak = [proba for proba in probak if valasz(proba) != jo(proba)]
        if rosszak:
            lista.append((nev, min(rosszak)))
    return lista


VALASZOK = {
    "A": lambda perc: perc // 60 + 1,
    "B": lambda perc: (perc + 59) // 60,
    "C": lambda perc: round(perc / 60),
}
print(cafolatok(VALASZOK, lambda perc: -(-perc // 60), $probak))
""",
    ),
    (
        "Azokat is felsorolja, amelyeket semmi nem cáfolt.",
        """
def cafolatok(valaszok, jo, probak):
    lista = []
    for nev in sorted(valaszok):
        valasz = valaszok[nev]
        rosszak = [proba for proba in probak if valasz(proba) != jo(proba)]
        lista.append((nev, min(rosszak, default=None)))
    return lista


VALASZOK = {
    "A": lambda perc: perc // 60 + 1,
    "B": lambda perc: (perc + 59) // 60,
    "C": lambda perc: round(perc / 60),
}
print(cafolatok(VALASZOK, lambda perc: -(-perc // 60), $probak))
""",
    ),
]


def make(rng):
    times = [60 * rng.randint(1, 4), 60 * rng.randint(1, 4) + rng.randint(1, 25), rng.randint(130, 170), 0]
    times.append(60 * rng.randint(5, 7) + rng.randint(1, 25))
    rng.shuffle(times)
    return {"probak": times}


def cases(rng, v):
    good = "lambda n: -(-n // 60)"
    answers = "{'z': lambda n: n // 60 + 1, 'm': lambda n: (n + 59) // 60, 'b': lambda n: round(n / 60)}"
    groups = [v["probak"], [], [61], [60], [180, 120, 65], [59, 119], [200, 60, 61, 0]]
    return [{"call": f"cafolatok({answers}, {good}, {group!r})"} for group in groups]
