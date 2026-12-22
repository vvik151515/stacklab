TITLE = "Ki ügyel a következő hetekben?"
CHAPTER = "P6"
OBJECTIVES = "P6.o1 P6.o2"

TASK = """
Egy csapat hetente váltja egymást az ügyeletben, a névsor sorrendjében; az utolsó után újra az első következik. Előfordul, hogy valaki szabadságon van: őt a beosztás átugorja, és a soron következő ügyel helyette.

Írj egy `beosztas(nevsor, hetek, szabadsagon)` függvényt, amely a következő `hetek` számú hét ügyeleteseinek listáját adja vissza. A `szabadsagon` a teljes időszakban távol lévők listája. Ha senki sem ügyelhet, üres lista az eredmény. A `nevsor` nem változhat meg.

A program végén írd ki a **$hetek hetes** beosztást erre a névsorra: $nevek, ahol **$tavol** van szabadságon.
"""
SOLUTION = """
def beosztas(nevsor, hetek, szabadsagon):
    elerhetok = [nev for nev in nevsor if nev not in szabadsagon]
    if not elerhetok:
        return []
    return [elerhetok[het % len(elerhetok)] for het in range(hetek)]


print(beosztas($lista, $hetek, ["$tavol"]))
"""
WHY = """
A feladat két lépésre esik szét. Előbb egy új lista készül azokból, akik elérhetők; így a névsor változatlan marad, és a bejárás közbeni törlés csapdája is elmarad. Utána a körbeforgást a maradékos osztás adja: a `het % len(elerhetok)` az utolsó index után újra 0-t ad.

Az üres listát külön kell kezelni, mert a nullával vett maradék `ZeroDivisionError` volna.
"""
MISTAKES = [
    (
        "A szabadságon lévő neve is bekerül a beosztásba.",
        """
def beosztas(nevsor, hetek, szabadsagon):
    return [nevsor[het % len(nevsor)] for het in range(hetek)] if nevsor else []

print(beosztas($lista, $hetek, ["$tavol"]))
""",
    ),
    (
        "A névsor végén a beosztás abbamarad, pedig újra az első következne.",
        """
def beosztas(nevsor, hetek, szabadsagon):
    elerhetok = [nev for nev in nevsor if nev not in szabadsagon]
    return elerhetok[:hetek]

print(beosztas($lista, $hetek, ["$tavol"]))
""",
    ),
    (
        "A távol lévő hete kimarad, nem a soron következő kapja meg, ezért kevesebb hét van a listában.",
        """
def beosztas(nevsor, hetek, szabadsagon):
    eredmeny = []
    for het in range(hetek):
        nev = nevsor[het % len(nevsor)]
        if nev not in szabadsagon:
            eredmeny.append(nev)
    return eredmeny

print(beosztas($lista, $hetek, ["$tavol"]))
""",
    ),
    (
        "A névsorból bejárás közben törölsz: két egymás melletti távollévő közül az egyik bent marad.",
        """
def beosztas(nevsor, hetek, szabadsagon):
    for nev in nevsor:
        if nev in szabadsagon:
            nevsor.remove(nev)
    if not nevsor:
        return []
    return [nevsor[het % len(nevsor)] for het in range(hetek)]

print(beosztas($lista, $hetek, ["$tavol"]))
""",
    ),
]


def make(rng):
    names = rng.sample(["Anna", "Bence", "Csilla", "Dani", "Emma", "Feri", "Gabi", "Hugó"], 4)
    return {"lista": names, "nevek": ", ".join(names), "tavol": names[rng.randint(0, 2)], "hetek": rng.randint(6, 9)}


def cases(rng, v):
    names = v["lista"]
    calls = [
        f"beosztas({names}, {v['hetek']}, ['{v['tavol']}'])",
        f"beosztas({names}, {rng.randint(5, 10)}, [])",
        f"beosztas({names}, {rng.randint(5, 9)}, {names[1:3]})",
        f"beosztas({names}, 2, ['{names[0]}'])",
        f"beosztas(['{names[0]}'], 3, ['{names[0]}'])",
        f"beosztas({names[:2]}, 0, [])",
    ]
    return [{"call": c} for c in calls]
