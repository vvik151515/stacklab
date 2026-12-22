TITLE = "A legkevesebb érme"
CHAPTER = "E2a"
OBJECTIVES = "E2a.o3"

TASK = """
Egy társasjáték pénztárában ilyen értékű érmék vannak: `$ermek`. Mindegyikből bármennyi van, és 1-es mindig akad közöttük.

A kérés ez volt: *„Add meg, legkevesebb hány érmével fizethető ki egy összeg.”* A kapott `kapott(osszeg, ermek)` függvény *„mindig a legnagyobb beleférő érmét veszi el, ezért az eredmény biztosan a legkevesebb”*.

Írj egy `ellenpelda(kapott, ermek, hatar)` függvényt, amely a legkisebb olyan összeget adja vissza 1 és `hatar` között (mindkettőt beleértve), amelyre a `kapott` **nem** a legkevesebb érmeszámot adja. Ha nincs ilyen, az eredmény `None`. A helyes érmeszámot neked kell kiszámolnod, más módszerrel.
"""
SOLUTION = """
def legkevesebb(hatar, ermek):
    darab = [0]
    for osszeg in range(1, hatar + 1):
        darab.append(1 + min([darab[osszeg - erme] for erme in ermek if erme <= osszeg]))
    return darab


def ellenpelda(kapott, ermek, hatar):
    darab = legkevesebb(hatar, ermek)
    for osszeg in range(1, hatar + 1):
        if kapott(osszeg, ermek) != darab[osszeg]:
            return osszeg
    return None


def kapott(osszeg, ermek):
    darab = 0
    for erme in sorted(ermek, reverse=True):
        darab += osszeg // erme
        osszeg %= erme
    return darab


print(ellenpelda(kapott, $ermek, $hatar))
"""
WHY = """
Az utolsó érme bármelyik lehet. Ha minden kisebb összegre tudjuk a legkevesebbet, a következő: 1 plusz a legjobb a maradékok közül. Ez a számolás minden lehetőséget megnéz, nem csak a legnagyobb érmével kezdődőt.

A „mindig a legnagyobbat” a valódi pénzeknél jó eredményt ad, ezért hihető. A játékpénznél nem: `[1, 3, 4]` érmékkel a 6 három érme helyett kettővel is kifizethető. A magyarázat „ezért” szava volt a gyenge pont.
"""
MISTAKES = [
    (
        "A saját számolása is a legnagyobb érmével kezd, ezért ugyanazt a hibát követi el, és semmit nem talál.",
        """
def legkevesebb(hatar, ermek):
    darab = [0]
    for osszeg in range(1, hatar + 1):
        darab.append(1 + darab[osszeg - max([erme for erme in ermek if erme <= osszeg])])
    return darab


def ellenpelda(kapott, ermek, hatar):
    darab = legkevesebb(hatar, ermek)
    for osszeg in range(1, hatar + 1):
        if kapott(osszeg, ermek) != darab[osszeg]:
            return osszeg
    return None


def kapott(osszeg, ermek):
    darab = 0
    for erme in sorted(ermek, reverse=True):
        darab += osszeg // erme
        osszeg %= erme
    return darab


print(ellenpelda(kapott, $ermek, $hatar))
""",
    ),
    (
        "A felső határt már nem vizsgálja meg.",
        """
def legkevesebb(hatar, ermek):
    darab = [0]
    for osszeg in range(1, hatar + 1):
        darab.append(1 + min([darab[osszeg - erme] for erme in ermek if erme <= osszeg]))
    return darab


def ellenpelda(kapott, ermek, hatar):
    darab = legkevesebb(hatar, ermek)
    for osszeg in range(1, hatar):
        if kapott(osszeg, ermek) != darab[osszeg]:
            return osszeg
    return None


def kapott(osszeg, ermek):
    darab = 0
    for erme in sorted(ermek, reverse=True):
        darab += osszeg // erme
        osszeg %= erme
    return darab


print(ellenpelda(kapott, $ermek, $hatar))
""",
    ),
    (
        "Csak azt veszi hibának, ha a kapott szám túl sok; a túl keveset elfogadja.",
        """
def legkevesebb(hatar, ermek):
    darab = [0]
    for osszeg in range(1, hatar + 1):
        darab.append(1 + min([darab[osszeg - erme] for erme in ermek if erme <= osszeg]))
    return darab


def ellenpelda(kapott, ermek, hatar):
    darab = legkevesebb(hatar, ermek)
    for osszeg in range(1, hatar + 1):
        if kapott(osszeg, ermek) > darab[osszeg]:
            return osszeg
    return None


def kapott(osszeg, ermek):
    darab = 0
    for erme in sorted(ermek, reverse=True):
        darab += osszeg // erme
        osszeg %= erme
    return darab


print(ellenpelda(kapott, $ermek, $hatar))
""",
    ),
]


def make(rng):
    return {"ermek": rng.choice([[1, 3, 4], [1, 5, 8], [1, 6, 10], [1, 7, 10], [1, 4, 9], [1, 6, 9], [1, 8, 11], [1, 5, 12], [1, 4, 6]]), "hatar": rng.randint(30, 60)}


def cases(rng, v):
    greedy = "(lambda o, e: (lambda n: n(n, o, sorted(e)))(lambda n, o, e: o // e[-1] + n(n, o % e[-1], e[:-1]) if e else 0))"
    return [
        {"call": f"ellenpelda({greedy}, {v['ermek']!r}, {v['hatar']})"},
        {"call": f"ellenpelda({greedy}, [1, 3, 4], 6)"},
        {"call": f"ellenpelda({greedy}, [4, 1, 3], 5)"},
        {"call": f"ellenpelda({greedy}, [1, 5, 10, 20], 60)"},
        {"call": "ellenpelda(lambda o, e: 1, [1, 2], 10)"},
        {"call": "ellenpelda(lambda o, e: o, [1, 2], 10)"},
        {"call": "ellenpelda(lambda o, e: o, [1], 10)"},
    ]
