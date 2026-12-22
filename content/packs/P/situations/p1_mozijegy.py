TITLE = "Mit ír ki a mozipénztár programja?"
CHAPTER = "P1"
OBJECTIVES = "P1.o1 P1.o3"
KIND = "read"

TASK = """
Egy mozipénztár programja jegyek árát számolja. Olvasd végig soronként, és írd le pontosan, mit ír ki. Papíron nyugodtan vezesd, melyik változó értéke éppen mennyi.
"""
SOLUTION = """
ar = $ar
darab = $darab
osszeg = ar * darab
print("Jegyek:", darab)
print("ar * darab")
print("Fizetendő:", osszeg)
darab = darab + $plusz
print("Jegyek:", darab)
print("Fizetendő:", osszeg)
print("Újraszámolva:", ar * darab)
"""
WHY = """
Két helyen könnyű tévedni.

- Az `osszeg` értéke az értékadás pillanatában dőlt el. Attól, hogy a `darab` később nagyobb lett, az `osszeg` nem számolódik újra: a második „Fizetendő” sor ugyanaz, mint az első. Az új összeget csak az utolsó sor számolja ki.
- A `print("ar * darab")` szöveget kap, mert idézőjelben áll. A Python betűről betűre kiírja, nem számol vele.
"""
MISTAKES = [
    (
        "A második „Fizetendő” sorban már az új összeg áll. Az `osszeg` viszont nem követi a `darab` változását: a kiszámolt számot tárolja, nem a képletet.",
        """
ar = $ar
darab = $darab
print("Jegyek:", darab)
print("ar * darab")
print("Fizetendő:", ar * darab)
darab = darab + $plusz
print("Jegyek:", darab)
print("Fizetendő:", ar * darab)
print("Újraszámolva:", ar * darab)
""",
    ),
    (
        "A `print(\"ar * darab\")` sorhoz számot írtál. Ami idézőjelben áll, az szöveg: a program kiírja, nem számolja ki.",
        """
ar = $ar
darab = $darab
osszeg = ar * darab
print("Jegyek:", darab)
print(ar * darab)
print("Fizetendő:", osszeg)
darab = darab + $plusz
print("Jegyek:", darab)
print("Fizetendő:", osszeg)
print("Újraszámolva:", ar * darab)
""",
    ),
    (
        "A `darab` a program közepén megváltozik: a `darab = darab + $plusz` a régi értékhez ad hozzá, és az eredményt teszi vissza ugyanabba a változóba.",
        """
ar = $ar
darab = $darab
osszeg = ar * darab
print("Jegyek:", darab)
print("ar * darab")
print("Fizetendő:", osszeg)
print("Jegyek:", darab)
print("Fizetendő:", osszeg)
print("Újraszámolva:", ar * darab)
""",
    ),
]


def make(rng):
    return {"ar": rng.randrange(1500, 3001, 100), "darab": rng.randint(2, 6), "plusz": rng.randint(1, 4)}


def cases(rng, v):
    return [{}]
