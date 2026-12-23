TITLE = "Hová vezet a tábla?"
CHAPTER = "F1"
OBJECTIVES = "F1.o1"
KIND = "read"

TASK = """
Egy társasjáték tábláján minden mező ad egy parancsot. A bábu a 0. mezőről indul, és mindig azt a parancsot hajtja végre, amelyiken éppen áll. A program ezt játssza el.

Olvasd el, és írd le, mit ír ki. Ne futtasd. Vezess papíron két oszlopot: hol áll a bábu, és hány pontja van.
"""
SOLUTION = """
tabla = [
    ("PONT", $a),
    ("HA_KEVES", 3),
    ("UGRAS", 4),
    ("PONT", $b),
    ("PONT", $c),
    ("VEGE", 0),
]
hely = 0
pont = 0
while True:
    parancs, szam = tabla[hely]
    hely += 1
    if parancs == "PONT":
        pont += szam
    elif parancs == "HA_KEVES" and pont < $hatar:
        hely = szam
    elif parancs == "UGRAS":
        hely = szam
    elif parancs == "VEGE":
        break
    print(hely, pont)
print("Pont:", pont)
"""
WHY = """
A `hely` ugyanazt teszi, mint a processzorban az utasításszámláló: megmondja, melyik mező jön. Minden lépésben rögtön eggyel nő, tehát kiíráskor már a **következő** mezőre mutat. Ha a parancs ugrás, ezt a számot írja felül.

A `HA_KEVES` csak akkor ugrik, ha kevés a pont. Különben nem történik semmi, és a következő mező jön, amely mindenképpen átugorja a 3. mezőt. Így lesz a kétféle ugrásból elágazás: vagy a 3., vagy rögtön a 4. mező következik.
"""
MISTAKES = [
    (
        "A feltételes ugrást mindig végrehajtotta, pedig az csak kevés pontnál érvényes, máskor pedig a következő mező jön (vagy fordítva).",
        """
tabla = [("PONT", $a), ("HA_KEVES", 3), ("UGRAS", 4), ("PONT", $b), ("PONT", $c), ("VEGE", 0)]
hely = 0
pont = 0
while True:
    parancs, szam = tabla[hely]
    hely += 1
    if parancs == "PONT":
        pont += szam
    elif parancs == "HA_KEVES" and pont >= $hatar:
        hely = szam
    elif parancs == "UGRAS":
        hely = szam
    elif parancs == "VEGE":
        break
    print(hely, pont)
print("Pont:", pont)
""",
    ),
    (
        "A kiírt hely az éppen végrehajtott mező száma lett, pedig a számláló addigra már továbblépett.",
        """
tabla = [("PONT", $a), ("HA_KEVES", 3), ("UGRAS", 4), ("PONT", $b), ("PONT", $c), ("VEGE", 0)]
hely = 0
pont = 0
while True:
    parancs, szam = tabla[hely]
    itt = hely
    hely += 1
    if parancs == "PONT":
        pont += szam
    elif parancs == "HA_KEVES" and pont < $hatar:
        hely = szam
    elif parancs == "UGRAS":
        hely = szam
    elif parancs == "VEGE":
        break
    print(itt, pont)
print("Pont:", pont)
""",
    ),
    (
        "Egyik ugrást sem hajtotta végre: sorban ment végig a mezőkön.",
        """
tabla = [("PONT", $a), ("HA_KEVES", 3), ("UGRAS", 4), ("PONT", $b), ("PONT", $c), ("VEGE", 0)]
pont = 0
for hely, (parancs, szam) in enumerate(tabla):
    if parancs == "PONT":
        pont += szam
    if parancs != "VEGE":
        print(hely + 1, pont)
print("Pont:", pont)
""",
    ),
]


def make(rng):
    limit = rng.randint(4, 9)
    return {
        "a": rng.choice([limit - 2, limit - 1, limit, limit + 2]),
        "b": rng.randint(5, 20),
        "c": rng.randint(2, 9),
        "hatar": limit,
    }


def cases(rng, v):
    return [{}]
