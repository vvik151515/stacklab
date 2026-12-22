TITLE = "Igaz vagy hamis? Az ügyfélhívó összehasonlításai"
CHAPTER = "P3"
OBJECTIVES = "P3.o1"
KIND = "read"

TASK = """
Egy ügyfélhívó rendszerben a sorszám hol számként, hol szövegként érkezik, a várakozási időt pedig órában mérik. A program néhány összehasonlítás eredményét írja ki. Olvasd végig, és írd le soronként, mi jelenik meg.
"""
SOLUTION = """
hivott = $hivott
kovetkezo = $kovetkezo
print(hivott $rel kovetkezo)
print("$hivott" $rel "$kovetkezo")
print(hivott $egy "$hivott")
print($also <= kovetkezo < hivott)

varakozas = 0.1 + 0.2
print(varakozas $tort 0.3)
print(abs(varakozas - 0.3) $tures 0.001)
"""
WHY = """
Soronként:

1. Két számot hasonlít össze: $hivott a nagyobb, $kovetkezo a kisebb.
2. Két szöveget: a Python az első karaktereket veti össze, és az `"1"` előrébb van, mint a `"$kovetkezo"`. Szövegként tehát a `"$hivott"` a „kisebb”, éppen fordítva, mint számként.
3. Egy szám és egy szöveg soha nem egyenlő, akkor sem, ha ugyanúgy néz ki.
4. A lánc két feltétel egyszerre: `$also <= kovetkezo` és `kovetkezo < hivott`. Csak akkor igaz, ha mindkettő az.
5. A `0.1 + 0.2` kettes számrendszerben nem pontosan `0.3`, hanem egy hajszállal több, ezért a kettő nem egyenlő.
6. Tört számoknál azt érdemes kérdezni, elég közel vannak-e egymáshoz. A különbség itt jóval kisebb, mint `0.001`.
"""
MISTAKES = [
    (
        "A második sorban két szöveg áll, mert idézőjelben vannak. A szövegeket a Python karakterenként hasonlítja össze, nem a számértékük szerint.",
        """
hivott = $hivott
kovetkezo = $kovetkezo
print(hivott $rel kovetkezo)
print(hivott $rel kovetkezo)
print(hivott $egy "$hivott")
print($also <= kovetkezo < hivott)

varakozas = 0.1 + 0.2
print(varakozas $tort 0.3)
print(abs(varakozas - 0.3) $tures 0.001)
""",
    ),
    (
        "A harmadik sor egy számot egy szöveggel vet össze. Hiába néznek ki egyformán, a típusuk más, ezért nem egyenlők.",
        """
hivott = $hivott
kovetkezo = $kovetkezo
print(hivott $rel kovetkezo)
print("$hivott" $rel "$kovetkezo")
print(hivott $egy $hivott)
print($also <= kovetkezo < hivott)

varakozas = 0.1 + 0.2
print(varakozas $tort 0.3)
print(abs(varakozas - 0.3) $tures 0.001)
""",
    ),
    (
        "A `0.1 + 0.2` a gépben nem pontosan `0.3`. Tört számoknál a különbség nagyságát kell vizsgálni, nem az egyenlőséget.",
        """
hivott = $hivott
kovetkezo = $kovetkezo
print(hivott $rel kovetkezo)
print("$hivott" $rel "$kovetkezo")
print(hivott $egy "$hivott")
print($also <= kovetkezo < hivott)

varakozas = 0.1 + 0.2
print(3 $tort 3)
print(abs(varakozas - 0.3) $tures 0.001)
""",
    ),
]


def make(rng):
    following = rng.randint(2, 9)
    return {
        "hivott": rng.randint(10, 19),
        "kovetkezo": following,
        "also": following + rng.choice([-1, 0, 1]),
        "rel": rng.choice(["<", ">"]),
        "egy": rng.choice(["==", "!="]),
        "tort": rng.choice(["==", "!="]),
        "tures": rng.choice(["<", ">"]),
    }


def cases(rng, v):
    return [{}]
