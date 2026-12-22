TITLE = "Honnan jön ez a beállítás?"
CHAPTER = "D1"
OBJECTIVES = "D1.o4"

TASK = """
Egy telefonos alkalmazás a beállításait több helyen keresi: előbb a felhasználó saját beállításai között, aztán a cég által küldöttek között, végül a gyári értékeknél. Mindig **az első hely** számít, ahol a beállítás szerepel. Az ügyfél panaszkodik: hiába változtat egy értéken, nem történik semmi.

Írj egy `honnan(helyek, nev)` függvényt. A `helyek` párok listája a keresés sorrendjében: a hely neve és egy szótár (beállítás → érték). A visszatérési érték egy pár: az érvényes érték szövege és azoknak a **további** helyeknek a listája, ahol a beállítás szintén szerepel, de hiába. A szöveg alakja `"<hely>: <érték>"`; ha a beállítás sehol sincs, `"nincs beállítva"`.

A program végén írd ki az eredményt a `$nev` beállításra, ezekkel a helyekkel: `$helyek`
"""
SOLUTION = """
def honnan(helyek, nev):
    talalatok = [(hely, ertekek[nev]) for hely, ertekek in helyek if nev in ertekek]
    if not talalatok:
        return "nincs beállítva", []
    hely, ertek = talalatok[0]
    return f"{hely}: {ertek}", [masik for masik, _ in talalatok[1:]]


print(honnan($helyek, "$nev"))
"""
WHY = """
Ez ugyanaz a szabály, mint a `PATH` keresése: rendezett helyek, és az **első találat nyer**. A panasz magyarázata is ugyanaz, mint a „hiába telepítettem az új Pythont” esetben: a változtatás megtörtént, csak egy olyan helyen, amelyet megelőz egy másik.

Ezért ér többet a válasz, ha az érték mellett a **forrása** is ott van, és a hatástalan helyek is látszanak. Az érték önmagában csak azt mondja meg, mi történik, azt nem, hogy miért.

A keresésnél a `nev in ertekek` kell, és nem az érték igazsága: a `0`, a `False` és az üres szöveg is érvényes beállítás.
"""
MISTAKES = [
    (
        "Az utolsó találatot veszi érvényesnek, pedig a sorrendben az első nyer.",
        """
def honnan(helyek, nev):
    talalatok = [(hely, ertekek[nev]) for hely, ertekek in helyek if nev in ertekek]
    if not talalatok:
        return "nincs beállítva", []
    hely, ertek = talalatok[-1]
    return f"{hely}: {ertek}", [masik for masik, _ in talalatok[:-1]]

print(honnan($helyek, "$nev"))
""",
    ),
    (
        "A 0 értéket hiányzónak nézi, mert az érték igazságát vizsgálja, nem azt, hogy szerepel-e.",
        """
def honnan(helyek, nev):
    talalatok = [(hely, ertekek[nev]) for hely, ertekek in helyek if ertekek.get(nev)]
    if not talalatok:
        return "nincs beállítva", []
    hely, ertek = talalatok[0]
    return f"{hely}: {ertek}", [masik for masik, _ in talalatok[1:]]

print(honnan($helyek, "$nev"))
""",
    ),
    (
        "A hatástalan helyek közé az érvényeset is beleírja.",
        """
def honnan(helyek, nev):
    talalatok = [(hely, ertekek[nev]) for hely, ertekek in helyek if nev in ertekek]
    if not talalatok:
        return "nincs beállítva", []
    hely, ertek = talalatok[0]
    return f"{hely}: {ertek}", [masik for masik, _ in talalatok]

print(honnan($helyek, "$nev"))
""",
    ),
]


def make(rng):
    name, other = rng.sample(["hangero", "fenyero", "betumeret", "frissites", "rezges"], 2)
    low, high, base = rng.sample(range(1, 60), 3)
    return {
        "nev": name,
        "helyek": [("saját", {other: high}), ("céges", {name: 0, other: low}), ("gyári", {name: base, other: base})],
    }


def cases(rng, v):
    calls = [
        (v["helyek"], v["nev"]),
        ([("a", {"x": 5}), ("b", {"x": 6}), ("c", {"x": 7})], "x"),
        ([("a", {}), ("b", {"y": 1}), ("c", {"x": 7})], "x"),
        ([("a", {"y": 1})], "x"),
        ([("a", {"x": 0}), ("b", {"x": 0})], "x"),
        ([], "x"),
    ]
    return [{"call": f"honnan({a!r}, {b!r})"} for a, b in calls]
