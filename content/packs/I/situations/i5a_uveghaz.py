TITLE = "Mit üzen az üvegház?"
CHAPTER = "I5a"
OBJECTIVES = "I5a.o1"

TASK = """
Egy kertészet üvegházában az érzékelők angolul jelzik a bajt, a kertészek viszont magyar mondatot szeretnének. Írj egy `magyarul(uzenet)` függvényt. Az üzenetek alakja, és ami lesz belőlük:

- `"Sensor 4: value 130 is out of range (0 to 100)"` → `"4. érzékelő: lehetetlen érték (130)"`
- `"Sensor 2: missing value"` → `"2. érzékelő: nem küld adatot"`
- `"Sensor 7: expected a number, got 'wet'"` → `"7. érzékelő: szám helyett 'wet' jött"`
- minden más üzenetre `None`.

A program végén írd ki soronként az eredményt ezekre: `$uzenetek`
"""
SOLUTION = """
def magyarul(uzenet):
    ki, _, mi = uzenet.partition(": ")
    szam = ki.removeprefix("Sensor ")
    if mi.startswith("missing"):
        return f"{szam}. érzékelő: nem küld adatot"
    if "out of range" in mi:
        szavak = mi.split()
        ertek = szavak[szavak.index("value") + 1]
        return f"{szam}. érzékelő: lehetetlen érték ({ertek})"
    if " got " in mi:
        return f"{szam}. érzékelő: szám helyett {mi.partition(' got ')[2]} jött"
    return None


for uzenet in $uzenetek:
    print(magyarul(uzenet))
"""
WHY = """
Mind a három üzenet ugyanúgy épül fel: ki panaszkodik, kettőspont, mi a baja. Az első vágás után az érzékelő száma megvan, és elég a második felét vizsgálni.

A mondatfajtát az állandó szavak árulják el: *missing*, *out of range*, *got*. Az értékekre nem szabad építeni, mert azok minden üzenetben mások.

A `None` jelzi, hogy ismeretlen üzenet jött. Így a hívó dönthet, például megmutathatja az eredeti mondatot.
"""
MISTAKES = [
    (
        "Az érzékelő számának csak az első jegyét veszi.",
        """
def magyarul(uzenet):
    ki, _, mi = uzenet.partition(": ")
    szam = ki.removeprefix("Sensor ")[:1]
    if mi.startswith("missing"):
        return f"{szam}. érzékelő: nem küld adatot"
    if "out of range" in mi:
        szavak = mi.split()
        ertek = szavak[szavak.index("value") + 1]
        return f"{szam}. érzékelő: lehetetlen érték ({ertek})"
    if " got " in mi:
        return f"{szam}. érzékelő: szám helyett {mi.partition(' got ')[2]} jött"
    return None


for uzenet in $uzenetek:
    print(magyarul(uzenet))
""",
    ),
    (
        "A tartomány első számát írja ki a mért érték helyett.",
        """
def magyarul(uzenet):
    ki, _, mi = uzenet.partition(": ")
    szam = ki.removeprefix("Sensor ")
    if mi.startswith("missing"):
        return f"{szam}. érzékelő: nem küld adatot"
    if "out of range" in mi:
        ertek = mi.partition("(")[2].split()[0]
        return f"{szam}. érzékelő: lehetetlen érték ({ertek})"
    if " got " in mi:
        return f"{szam}. érzékelő: szám helyett {mi.partition(' got ')[2]} jött"
    return None


for uzenet in $uzenetek:
    print(magyarul(uzenet))
""",
    ),
    (
        "Az ismeretlen üzenetet hiányzó adatnak veszi.",
        """
def magyarul(uzenet):
    ki, _, mi = uzenet.partition(": ")
    szam = ki.removeprefix("Sensor ")
    if mi.startswith("missing"):
        return f"{szam}. érzékelő: nem küld adatot"
    if "out of range" in mi:
        szavak = mi.split()
        ertek = szavak[szavak.index("value") + 1]
        return f"{szam}. érzékelő: lehetetlen érték ({ertek})"
    if " got " in mi:
        return f"{szam}. érzékelő: szám helyett {mi.partition(' got ')[2]} jött"
    return f"{szam}. érzékelő: nem küld adatot"


for uzenet in $uzenetek:
    print(magyarul(uzenet))
""",
    ),
]

WORDS = ["wet", "dry", "n/a", "on", "error", "--"]


def messages(rng):
    a, b, c = rng.sample(range(1, 40), 3)
    return [
        f"Sensor {a}: value {rng.randint(101, 400)} is out of range (0 to 100)",
        f"Sensor {b}: missing value",
        f"Sensor {c}: expected a number, got '{rng.choice(WORDS)}'",
    ]


def make(rng):
    out = messages(rng)
    rng.shuffle(out)
    return {"uzenetek": out}


def cases(rng, v):
    extra = ["Sensor 12: value -5 is out of range (0 to 100)", "Sensor 3: battery is low", "Sensor 25: missing value"]
    return [{"call": f"magyarul({m!r})"} for m in [*v["uzenetek"], *messages(rng), *extra]]
