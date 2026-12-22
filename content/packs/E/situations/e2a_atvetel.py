TITLE = "Átvesszük vagy sem?"
CHAPTER = "E2a"
OBJECTIVES = "E2a.o4"

TASK = """
Egy önkéntes csapat minden kapott függvényhez átvételi jegyzetet vezet. Írj egy `dontes(kovetelmenyek, probak, ertjuk)` függvényt.

- `kovetelmenyek`: a leírás követelményeinek neve egy listában;
- `probak`: `(követelmény, várt, kapott)` hármasok listája, egy követelményhez több is tartozhat;
- `ertjuk`: `True`, ha a csapatban valaki minden sorát érti.

Az eredmény egy pár: a döntés szövege és az indokul szolgáló követelmények listája a `kovetelmenyek` sorrendjében. A szabályok ebben a sorrendben:

1. ha nem értjük: `("elvetjük", [])`;
2. ha a követelmények **több mint felénél** van hibás próba: `"elvetjük"` és a hibásak;
3. ha van hibás: `"javítjuk"` és a hibásak;
4. ha van követelmény, amelyhez egyetlen próba sem tartozik: `"még próbáljuk"` és ezek;
5. különben `("átvesszük", [])`.

Írd ki az eredményt erre: `$kovetelmenyek`, `$probak`, `True`.
"""
SOLUTION = """
def dontes(kovetelmenyek, probak, ertjuk):
    if not ertjuk:
        return "elvetjük", []
    hibas = [k for k in kovetelmenyek if any(nev == k and vart != kapott for nev, vart, kapott in probak)]
    if len(hibas) > len(kovetelmenyek) / 2:
        return "elvetjük", hibas
    if hibas:
        return "javítjuk", hibas
    kiprobalt = {nev for nev, vart, kapott in probak}
    hianyzik = [k for k in kovetelmenyek if k not in kiprobalt]
    if hianyzik:
        return "még próbáljuk", hianyzik
    return "átvesszük", []


print(dontes($kovetelmenyek, $probak, True))
"""
WHY = """
A negyedik szabály a legfontosabb. Ha egy követelményhez nincs próba, akkor hibás próba sincs, és a „nem találtunk hibát” könnyen átvételnek látszik. A két helyzetet külön kell választani: *kipróbáltuk és jó*, illetve *nem próbáltuk ki*.

Az indok minden döntés mellett ott van, és a kódról szól: megnevezi, melyik követelmény sérült vagy maradt ki.
"""
MISTAKES = [
    (
        "A ki nem próbált követelményt jónak veszi, és átveszi a függvényt.",
        """
def dontes(kovetelmenyek, probak, ertjuk):
    if not ertjuk:
        return "elvetjük", []
    hibas = [k for k in kovetelmenyek if any(nev == k and vart != kapott for nev, vart, kapott in probak)]
    if len(hibas) > len(kovetelmenyek) / 2:
        return "elvetjük", hibas
    if hibas:
        return "javítjuk", hibas
    kiprobalt = {nev for nev, vart, kapott in probak}
    hianyzik = [k for k in kovetelmenyek if k not in kiprobalt]
    return "átvesszük", []


print(dontes($kovetelmenyek, $probak, True))
""",
    ),
    (
        "Már akkor elveti, ha a követelmények pontosan a fele hibás.",
        """
def dontes(kovetelmenyek, probak, ertjuk):
    if not ertjuk:
        return "elvetjük", []
    hibas = [k for k in kovetelmenyek if any(nev == k and vart != kapott for nev, vart, kapott in probak)]
    if len(hibas) >= len(kovetelmenyek) / 2:
        return "elvetjük", hibas
    if hibas:
        return "javítjuk", hibas
    kiprobalt = {nev for nev, vart, kapott in probak}
    hianyzik = [k for k in kovetelmenyek if k not in kiprobalt]
    if hianyzik:
        return "még próbáljuk", hianyzik
    return "átvesszük", []


print(dontes($kovetelmenyek, $probak, True))
""",
    ),
    (
        "A hibás próbákat számolja, nem a hibás követelményeket: egy követelmény két rossz próbája kettőnek számít.",
        """
def dontes(kovetelmenyek, probak, ertjuk):
    if not ertjuk:
        return "elvetjük", []
    hibas = [nev for nev, vart, kapott in probak if vart != kapott]
    if len(hibas) > len(kovetelmenyek) / 2:
        return "elvetjük", hibas
    if hibas:
        return "javítjuk", hibas
    kiprobalt = {nev for nev, vart, kapott in probak}
    hianyzik = [k for k in kovetelmenyek if k not in kiprobalt]
    if hianyzik:
        return "még próbáljuk", hianyzik
    return "átvesszük", []


print(dontes($kovetelmenyek, $probak, True))
""",
    ),
]


def make(rng):
    names = rng.sample(["üres lista", "sorrend", "határ", "ismétlés", "kisbetű", "nulla"], 4)
    probes = [(n, i, i) for i, n in enumerate(names)] + [(names[0], 9, 9)]
    kind = rng.randint(0, 2)
    if kind == 0:
        probes[1] = (names[1], 1, 7)
        probes.append((names[1], 2, 0))
    elif kind == 1:
        probes = [p for p in probes if p[0] != names[2]]
    rng.shuffle(probes)
    return {"kovetelmenyek": names, "probak": probes}


def cases(rng, v):
    ab = ["a", "b"]
    rows = [
        (v["kovetelmenyek"], v["probak"], True),
        (v["kovetelmenyek"], v["probak"], False),
        (ab, [("a", 1, 2), ("a", 3, 4), ("b", 1, 1)], True),
        (ab, [("b", 1, 2), ("a", 3, 4)], True),
        (ab, [("a", 1, 1)], True),
        (ab, [("a", 1, 1), ("b", 0, 0)], True),
        (ab, [("b", 1, 2)], True),
        (["a", "b", "c"], [("c", 1, 1), ("c", 1, 5), ("a", 2, 3)], True),
    ]
    return [{"call": f"dontes({a!r}, {b!r}, {c})"} for a, b, c in rows]
