TITLE = "Melyik javítás bizonyított?"
CHAPTER = "K4"
OBJECTIVES = "K4.o3"

TASK = """
Egy csapat minden javításnál felírta a tesztesetet és a két programváltozatot. Írj egy `igazolt(javitasok)` függvényt, amely megmondja, melyik javításhoz van valódi bizonyíték.

Minden javítás egy négyes: `(név, esetek, régi, új)`. Az `esetek` `(bemenet, várt)` párok listája, a `régi` és az `új` a javítás előtti és utáni függvény. Egy javítás akkor igazolt, ha a régi függvény **legalább egy** eseten elbukik, az új pedig **mindegyiken** átmegy.

Az eredmény az igazolt javítások nevének listája, az eredeti sorrendben. Próbáld ki ezzel:

`[("felár", $esetek, lambda n: n * $szorzo, lambda n: n * $szorzo + $felar)]`
"""
SOLUTION = """
def igazolt(javitasok):
    nevek = []
    for nev, esetek, regi, uj in javitasok:
        regi_jo = all(regi(bemenet) == vart for bemenet, vart in esetek)
        uj_jo = all(uj(bemenet) == vart for bemenet, vart in esetek)
        if uj_jo and not regi_jo:
            nevek.append(nev)
    return nevek


print(igazolt([("felár", $esetek, lambda n: n * $szorzo, lambda n: n * $szorzo + $felar)]))
"""
WHY = """
Két különböző kérdés van. A réginél az számít, hogy **valamelyik** eset megfogja-e; az újnál az, hogy **egyik sem** bukik el. Az „elbukik legalább egyen” ugyanaz, mint a „nem megy át mindenen”: `not all(…)`.

Üres esetlistára az `all` igaz, tehát a régi is „átmegy”. Ez helyes: teszteset nélkül nincs bizonyíték.
"""
MISTAKES = [
    (
        "Csak az új változatot nézi, így az is igazolt, amit a régi program is tudott.",
        """
def igazolt(javitasok):
    nevek = []
    for nev, esetek, regi, uj in javitasok:
        regi_jo = all(regi(bemenet) == vart for bemenet, vart in esetek)
        uj_jo = all(uj(bemenet) == vart for bemenet, vart in esetek)
        if uj_jo:
            nevek.append(nev)
    return nevek


print(igazolt([("felár", $esetek, lambda n: n * $szorzo, lambda n: n * $szorzo + $felar)]))
""",
    ),
    (
        "Azt várja, hogy a régi minden eseten elbukjon.",
        """
def igazolt(javitasok):
    nevek = []
    for nev, esetek, regi, uj in javitasok:
        regi_jo = any(regi(bemenet) == vart for bemenet, vart in esetek)
        uj_jo = all(uj(bemenet) == vart for bemenet, vart in esetek)
        if uj_jo and not regi_jo:
            nevek.append(nev)
    return nevek


print(igazolt([("felár", $esetek, lambda n: n * $szorzo, lambda n: n * $szorzo + $felar)]))
""",
    ),
    (
        "Megelégszik azzal, ha az új legalább egy eseten jó.",
        """
def igazolt(javitasok):
    nevek = []
    for nev, esetek, regi, uj in javitasok:
        regi_jo = all(regi(bemenet) == vart for bemenet, vart in esetek)
        uj_jo = any(uj(bemenet) == vart for bemenet, vart in esetek)
        if uj_jo and not regi_jo:
            nevek.append(nev)
    return nevek


print(igazolt([("felár", $esetek, lambda n: n * $szorzo, lambda n: n * $szorzo + $felar)]))
""",
    ),
]


def make(rng):
    k, extra = rng.randint(2, 9), rng.randint(1, 5)
    inputs = rng.sample(range(1, 20), 3)
    return {"szorzo": k, "felar": extra, "esetek": [(n, n * k + extra) for n in inputs]}


def cases(rng, v):
    old, new = f"lambda n: n * {v['szorzo']}", f"lambda n: n * {v['szorzo']} + {v['felar']}"
    e = v["esetek"]
    one = [(0, 0), (-2, 2)]
    rows = [
        f"[('a', {e!r}, {old}, {new})]",
        f"[('a', {e!r}, {new}, {new}), ('b', {e!r}, {old}, {new}), ('c', {e!r}, {old}, {old})]",
        f"[('a', {one!r}, lambda n: n, abs)]",
        f"[('a', {one!r}, lambda n: n, lambda n: -n), ('b', {one!r}, lambda n: 7, lambda n: 0)]",
        "[('a', [], lambda n: 1, lambda n: 2)]",
        "[]",
    ]
    return [{"call": f"igazolt({r})"} for r in rows]
