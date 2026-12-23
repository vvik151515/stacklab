TITLE = "Hol ugrott meg?"
CHAPTER = "E1a"
OBJECTIVES = "E1a.o2"

TASK = """
Egy léggömb műszere útközben magasságokat jegyzett fel. A `naplo` párok listája időrendben: időpont és magasság méterben. A grafikonon valahol lehetetlen ugrás van: két egymást követő mérés között a léggömb legfeljebb $legtobb métert emelkedhet vagy süllyedhet.

Írj egy `ugras(naplo, legtobb)` függvényt, amely az **első** olyan két szomszédos mérés időpontjait adja meg párként, amelyek között a változás több a megengedettnél. Ha nincs ilyen, az eredmény `None`.

A program végén írd ki az eredményt erre: `$naplo`
"""
SOLUTION = """
def ugras(naplo, legtobb):
    for i in range(1, len(naplo)):
        elozo, mostani = naplo[i - 1], naplo[i]
        if abs(mostani[1] - elozo[1]) > legtobb:
            return elozo[0], mostani[0]
    return None


print(ugras($naplo, $legtobb))
"""
WHY = """
A keresett hely két jó megfigyelés határa: az egyiknél még minden rendben, a következőnél már nem. Ezért kell **párt** visszaadni, nem egyetlen időpontot.

A süllyedés is lehet ugrás, ezért a különbség nagyságát nézzük, az `abs` segítségével.

Lehet, hogy az ugrás **utáni** érték a jó, és az előtte lévő romlott el. A program csak a helyet adja meg; hogy melyik oldal hibás, azt a két érték és a körülmények döntik el.
"""
MISTAKES = [
    (
        "Csak az emelkedést veszi észre.",
        """
def ugras(naplo, legtobb):
    for i in range(1, len(naplo)):
        elozo, mostani = naplo[i - 1], naplo[i]
        if mostani[1] - elozo[1] > legtobb:
            return elozo[0], mostani[0]
    return None


print(ugras($naplo, $legtobb))
""",
    ),
    (
        "Az utolsó ugrást adja meg, nem az elsőt.",
        """
def ugras(naplo, legtobb):
    talalat = None
    for i in range(1, len(naplo)):
        elozo, mostani = naplo[i - 1], naplo[i]
        if abs(mostani[1] - elozo[1]) > legtobb:
            talalat = elozo[0], mostani[0]
    return talalat


print(ugras($naplo, $legtobb))
""",
    ),
    (
        "Azt is ugrásnak veszi, ami éppen a megengedett legnagyobb változás.",
        """
def ugras(naplo, legtobb):
    for i in range(1, len(naplo)):
        elozo, mostani = naplo[i - 1], naplo[i]
        if abs(mostani[1] - elozo[1]) > legtobb - 1:
            return elozo[0], mostani[0]
    return None


print(ugras($naplo, $legtobb))
""",
    ),
]


def make(rng):
    limit = rng.choice([80, 100, 120, 150])
    height, log, jump = rng.randrange(300, 700, 10), [], rng.randint(2, 4)
    for i in range(6):
        log.append((f"9:{i}0", height))
        if i == jump:
            height -= limit + rng.randrange(60, 150, 10)
        else:
            height += rng.randrange(20, limit, 10)
    return {"legtobb": limit, "naplo": log}


def cases(rng, v):
    n = v["legtobb"]
    logs = [
        v["naplo"],
        [],
        [("a", 5)],
        [("a", 0), ("b", n), ("c", 0)],
        [("a", 0), ("b", n + 1), ("c", 0)],
        [("a", 900), ("b", 900 - n - 1), ("c", 900)],
        [("a", 0), ("b", 1), ("c", 2 + n), ("d", 3 + n)],
    ]
    return [{"call": f"ugras({log!r}, {n})"} for log in logs]
