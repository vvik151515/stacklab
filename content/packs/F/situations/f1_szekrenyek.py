TITLE = "Kétszer kiadott szekrény"
CHAPTER = "F1"
OBJECTIVES = "F1.o4"

TASK = """
Egy uszodában minden csoport a saját számozását használja: mindegyiknek van 1-es, 2-es, 3-as szekrénye. A pénztáros füzetében áll, hogy ezek valójában melyik szekrények a folyosón. A csoportok nem látják egymás számait, és nem is kell.

Baj csak akkor van, ha a pénztáros ugyanazt a valódi szekrényt két csoportnak is kiadta. Írj egy `utkozesek(fuzet)` függvényt. A `fuzet` szótár: csoport → szótár (saját szám → valódi szekrény). Az eredmény azoknak a **valódi** szekrényeknek a növekvő sorrendű listája, amelyek egynél több csoportnál szerepelnek. Egy csoporton belül nincs ismétlődés.

A program végén írd ki az eredményt erre: `$fuzet`
"""
SOLUTION = """
def utkozesek(fuzet):
    hanyszor = {}
    for szekrenyek in fuzet.values():
        for valodi in szekrenyek.values():
            hanyszor[valodi] = hanyszor.get(valodi, 0) + 1
    return sorted(valodi for valodi, db in hanyszor.items() if db > 1)


print(utkozesek($fuzet))
"""
WHY = """
A saját számok egyezése természetes: minden csoportnál van 1-es. Ami számít, az a füzet jobb oldala, a valódi szekrény. Ezért az értékeket kell összeszámolni az összes csoportnál, és azt keresni, ami többször fordul elő.

Az operációs rendszer laptáblái ugyanígy működnek: két folyamatnak lehet ugyanaz a címe, amíg a tábla különböző helyre vezeti őket. Ha két tábla ugyanarra a keretre mutatna, a két program egymás adatait írná felül.
"""
MISTAKES = [
    (
        "A csoportok **saját** számait hasonlítottad össze. Azok egyezhetnek, mindenkinek van 1-es szekrénye.",
        """
def utkozesek(fuzet):
    hanyszor = {}
    for szekrenyek in fuzet.values():
        for sajat in szekrenyek:
            hanyszor[sajat] = hanyszor.get(sajat, 0) + 1
    return sorted(sajat for sajat, db in hanyszor.items() if db > 1)


print(utkozesek($fuzet))
""",
    ),
    (
        "Csak akkor vetted észre, ha ugyanaz a saját szám vezetett ugyanoda; más-más saját számmal is lehet közös a szekrény.",
        """
def utkozesek(fuzet):
    hanyszor = {}
    for szekrenyek in fuzet.values():
        for par in szekrenyek.items():
            hanyszor[par] = hanyszor.get(par, 0) + 1
    return sorted(valodi for (sajat, valodi), db in hanyszor.items() if db > 1)


print(utkozesek($fuzet))
""",
    ),
    (
        "Ami három csoportnál is szerepel, többször került a listára.",
        """
def utkozesek(fuzet):
    latott = []
    kozos = []
    for szekrenyek in fuzet.values():
        for valodi in szekrenyek.values():
            if valodi in latott:
                kozos.append(valodi)
            latott.append(valodi)
    return sorted(kozos)


print(utkozesek($fuzet))
""",
    ),
]


def make(rng):
    real = rng.sample(range(10, 60), 7)
    return {
        "fuzet": {
            "úszók": {1: real[0], 2: real[1], 3: real[2]},
            "búvárok": {1: real[3], 2: real[0], 3: real[4]},
            "pólósok": {1: real[5], 2: real[6], 3: real[3], 4: real[0]},
        }
    }


def cases(rng, v):
    n = rng.randint(20, 80)
    groups = [
        v["fuzet"],
        {"a": {1: n, 2: n + 1}, "b": {1: n + 2, 2: n + 3}},
        {"a": {1: n}, "b": {1: n}},
        {"a": {1: n + 5, 2: n}, "b": {1: n, 2: n + 5}, "c": {3: n + 9}},
        {},
    ]
    return [{"call": f"utkozesek({g})"} for g in groups]
