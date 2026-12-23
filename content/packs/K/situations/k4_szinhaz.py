TITLE = "Egy szerep, két színész"
CHAPTER = "K4"
OBJECTIVES = "K4.o2"

TASK = """
Egy színház programja a szereposztást szótárban tárolja: szerep → színész. Új követelmény: *„Egy szerepet többen is játszhatnak, előadásonként felváltva.”* A megtört feltételezés: egy szerephez egy név tartozik.

Két függvényt írj.

- `atalakit(regi)`: a régi szótárból új szótár, amelyben minden szerephez egy **lista** tartozik, egyelőre egyetlen névvel. A régi szótár ne változzon.
- `ki_jatszik(szereposztas, eloadas)`: az új formájú szótárból megadja, ki játszik az adott előadáson (szerep → színész). Az előadások számozása 1-től indul; az első előadáson a lista első színésze lép fel, és a lista végén elölről kezdődik.

A program végén írd ki az `atalakit` eredményét erre: `$regi`, aztán a `ki_jatszik($uj, $eloadas)` hívásét.
"""
SOLUTION = """
def atalakit(regi):
    uj = {}
    for szerep, szinesz in regi.items():
        uj[szerep] = [szinesz]
    return uj


def ki_jatszik(szereposztas, eloadas):
    este = {}
    for szerep, szineszek in szereposztas.items():
        este[szerep] = szineszek[(eloadas - 1) % len(szineszek)]
    return este


print(atalakit($regi))
print(ki_jatszik($uj, $eloadas))
"""
WHY = """
Az első függvény az átalakítás: az adatok formája változik, a tartalma nem. Ha a régi adatot átalakítod, és mindenkinél egyetlen név van, a `ki_jatszik` minden előadásra ugyanazt adja, mint eddig. Ez az ellenőrzése is.

A második már az új működés. A sorszám 1-től, a lista 0-tól számol, ezért kell az `eloadas - 1`; a maradék pedig körbevisz, akárhány színész van.
"""
MISTAKES = [
    (
        "A listát 1-től számolja, ezért az első előadáson a második színész lép fel.",
        """
def atalakit(regi):
    uj = {}
    for szerep, szinesz in regi.items():
        uj[szerep] = [szinesz]
    return uj


def ki_jatszik(szereposztas, eloadas):
    este = {}
    for szerep, szineszek in szereposztas.items():
        este[szerep] = szineszek[eloadas % len(szineszek)]
    return este


print(atalakit($regi))
print(ki_jatszik($uj, $eloadas))
""",
    ),
    (
        "A név betűiből készít listát, nem a névből.",
        """
def atalakit(regi):
    uj = {}
    for szerep, szinesz in regi.items():
        uj[szerep] = list(szinesz)
    return uj


def ki_jatszik(szereposztas, eloadas):
    este = {}
    for szerep, szineszek in szereposztas.items():
        este[szerep] = szineszek[(eloadas - 1) % len(szineszek)]
    return este


print(atalakit($regi))
print(ki_jatszik($uj, $eloadas))
""",
    ),
    (
        "Mindig a lista első színészét adja.",
        """
def atalakit(regi):
    uj = {}
    for szerep, szinesz in regi.items():
        uj[szerep] = [szinesz]
    return uj


def ki_jatszik(szereposztas, eloadas):
    este = {}
    for szerep, szineszek in szereposztas.items():
        este[szerep] = szineszek[0]
    return este


print(atalakit($regi))
print(ki_jatszik($uj, $eloadas))
""",
    ),
]

NAMES = ["Kata", "Dani", "Lili", "Marci", "Nóra", "Zoli", "Vera"]


def make(rng):
    names = rng.sample(NAMES, 6)
    return {
        "regi": {"király": names[0], "bolond": names[1]},
        "uj": {"király": [names[0], names[2]], "bolond": [names[1], names[3], names[4]], "őr": [names[5]]},
        "eloadas": rng.choice([2, 3, 4, 5, 6]),
    }


def cases(rng, v):
    calls = [f"atalakit({v['regi']!r})", "atalakit({})", f"ki_jatszik({v['uj']!r}, {v['eloadas']})"]
    calls += [f"ki_jatszik({v['uj']!r}, {n})" for n in (1, 2, 3, 4)]
    return [{"call": call} for call in [*calls, "ki_jatszik(atalakit({'a': 'Béla'}), 7)", "ki_jatszik({}, 1)"]]
