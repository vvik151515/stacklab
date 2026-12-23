TITLE = "A középső érték"
CHAPTER = "D2"
OBJECTIVES = "D2.o3"
KIND = "debug"

TASK = """
Egy reakcióidő-mérő játék a **középső** eredményt mutatja: sorba rakja az értékeket, és azt adja meg, amelyik pontosan középen áll. Mindig páratlan sok mérés van. Bejelentés érkezett: „Ezekre a mérésekre $rossz jött ki, pedig $jo a középső: `$peldak`.”

1. Írj egy `esetek()` függvényt, amely párok listáját adja: a mérések listája és a helyes középső érték. Legyen köztük a bejelentett eset, egy olyan, amely a hibás programmal is jó volt, és egy egyetlen elemből álló lista.
2. Javítsd ki a `kozepso` függvényt. A kapott lista ne változzon meg.

Az ellenőrzés az eseteidet az eredeti, hibás függvényen és más hibás változatokon is kipróbálja.
"""
STARTER = """
def kozepso(ertekek):
    return ertekek[len(ertekek) // 2]


def esetek():
    return []


print(all(kozepso(ertekek) == vart for ertekek, vart in esetek()))
"""
SOLUTION = """
def kozepso(ertekek):
    rendben = sorted(ertekek)
    return rendben[len(rendben) // 2]


def esetek():
    return [([$peldak], $jo), ([4, 9, 1], 4), ([5], 5), ([2, 2, 8], 2)]


print(all(kozepso(ertekek) == vart for ertekek, vart in esetek()))
"""
WHY = """
Az eredeti program a lista közepét adja, sorba rakás **nélkül**. Ha a játékos eredményei éppen növekvő sorrendben jöttek, a válasz jó volt, ezért maradt sokáig észrevétlen.

A bejelentett eset kimutatja a hibát, de egy rossz javítás ellen kevés. A `[5]` a rövid listát őrzi, a háromelemű listák pedig azt a javítást fogják meg, amely mindig a harmadik helyről olvas, mert a bejelentésben éppen öt mérés volt.

A `sorted` új listát készít, a `sort` a hívó listáját rendezné át. A mérések eredeti sorrendje pedig másnak még kellhet.
"""
MISTAKES = [
    (
        "A függvény javítása jó, de a tesztek között csak a bejelentett eset van.",
        """
def kozepso(ertekek):
    rendben = sorted(ertekek)
    return rendben[len(rendben) // 2]


def esetek():
    return [([$peldak], $jo)]


print(all(kozepso(ertekek) == vart for ertekek, vart in esetek()))
""",
    ),
    (
        "A program javítása elmaradt.",
        """
def kozepso(ertekek):
    rendben = list(ertekek)
    return rendben[len(rendben) // 2]


def esetek():
    return [([$peldak], $jo), ([4, 9, 1], 4), ([5], 5), ([2, 2, 8], 2)]


print(all(kozepso(ertekek) == vart for ertekek, vart in esetek()))
""",
    ),
    (
        "A hívó listáját rendezi át.",
        """
def kozepso(ertekek):
    ertekek.sort()
    rendben = ertekek
    return rendben[len(rendben) // 2]


def esetek():
    return [([$peldak], $jo), ([4, 9, 1], 4), ([5], 5), ([2, 2, 8], 2)]


print(all(kozepso(ertekek) == vart for ertekek, vart in esetek()))
""",
    ),
]


def make(rng):
    values = sorted(rng.sample(range(180, 420), 5))
    right = values[2]
    while values[2] == right:
        rng.shuffle(values)
    return {"peldak": ", ".join(str(n) for n in values), "jo": right, "rossz": values[2]}


def cases(rng, v):
    values = [int(n) for n in v["peldak"].split(", ")]
    good = "sorted(e)[len(e) // 2]"
    bad = [
        "e[len(e) // 2]",
        "sorted(e)[2]",
        "e[0]",
        "min(e)",
        "max(e)",
        "sorted(e)[len(e) // 2 - 1]",
        "round(sum(e) / len(e))",
    ]
    calls = [f"kozepso({group!r})" for group in (values, [7], [3, 1, 2], [9, 9, 1], [5, 1, 4, 2, 3])]
    calls.append(f"(lambda e: (kozepso(e), e))({values!r})")
    calls += [f"all((lambda e: {f})(list(ertekek)) == vart for ertekek, vart in esetek())" for f in [good, *bad]]
    return [{"call": call} for call in calls]
