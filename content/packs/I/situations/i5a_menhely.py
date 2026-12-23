TITLE = "Ki vár gazdára?"
CHAPTER = "I5a"
OBJECTIVES = "I5a.o4"

TASK = """
Egy állatmenhely honlapja angol mondattal köszönti a látogatót. Írj egy `tabla(kutya, cica)` függvényt a két darabszámhoz:

- `3, 2` → `"3 $kutya_tobb and 2 $cica_tobb are waiting for a home."`
- `1, 0` → `"1 $kutya_egy is waiting for a home."`
- `0, 4` → `"4 $cica_tobb are waiting for a home."`: amiből nincs, az kimarad
- `0, 0` → `"No animals are waiting today."`

Az ige akkor *is*, ha összesen egyetlen állat vár; különben *are*. A program végén írd ki az eredményt erre: `$kutya`, `$cica`
"""
SOLUTION = """
def resz(n, egy, tobb):
    if n == 1:
        return f"1 {egy}"
    return f"{n} {tobb}"


def tabla(kutya, cica):
    if kutya + cica == 0:
        return "No animals are waiting today."
    reszek = []
    if kutya:
        reszek.append(resz(kutya, "$kutya_egy", "$kutya_tobb"))
    if cica:
        reszek.append(resz(cica, "$cica_egy", "$cica_tobb"))
    ige = "is" if kutya + cica == 1 else "are"
    return f"{' and '.join(reszek)} {ige} waiting for a home."


print(tabla($kutya, $cica))
"""
WHY = """
Két külön döntés van a mondatban. A főnév alakja a **saját** darabszámától függ, az ige viszont az **összestől**: `1 dog and 1 cat are waiting`, mert ketten vannak.

A többes szám nem mindig egy *s*: a *puppy* többese *puppies*. Ezért kapja meg a `resz` függvény mindkét alakot, és nem fűz a végére semmit.

A nullás eset saját mondatot kapott. Ha a darabszámok listából jönnének, ugyanezt az `if not reszek` feltétel is eldönthetné.
"""
MISTAKES = [
    (
        "Az igét a kutyák száma alapján választja ki, nem az összes állat szerint.",
        """
def resz(n, egy, tobb):
    if n == 1:
        return f"1 {egy}"
    return f"{n} {tobb}"


def tabla(kutya, cica):
    if kutya + cica == 0:
        return "No animals are waiting today."
    reszek = []
    if kutya:
        reszek.append(resz(kutya, "$kutya_egy", "$kutya_tobb"))
    if cica:
        reszek.append(resz(cica, "$cica_egy", "$cica_tobb"))
    ige = "is" if kutya == 1 else "are"
    return f"{' and '.join(reszek)} {ige} waiting for a home."


print(tabla($kutya, $cica))
""",
    ),
    (
        "Azt is kiírja, amiből nincs egy sem.",
        """
def resz(n, egy, tobb):
    if n == 1:
        return f"1 {egy}"
    return f"{n} {tobb}"


def tabla(kutya, cica):
    if kutya + cica == 0:
        return "No animals are waiting today."
    reszek = []
    if True:
        reszek.append(resz(kutya, "$kutya_egy", "$kutya_tobb"))
    if True:
        reszek.append(resz(cica, "$cica_egy", "$cica_tobb"))
    ige = "is" if kutya + cica == 1 else "are"
    return f"{' and '.join(reszek)} {ige} waiting for a home."


print(tabla($kutya, $cica))
""",
    ),
    (
        "A többes számot mindig egy s betűvel képzi.",
        """
def resz(n, egy, tobb):
    if n == 1:
        return f"1 {egy}"
    return f"{n} {tobb}"


def tabla(kutya, cica):
    if kutya + cica == 0:
        return "No animals are waiting today."
    reszek = []
    if kutya:
        reszek.append(resz(kutya, "$kutya_egy", "$kutya_egy" + "s"))
    if cica:
        reszek.append(resz(cica, "$cica_egy", "$cica_egy" + "s"))
    ige = "is" if kutya + cica == 1 else "are"
    return f"{' and '.join(reszek)} {ige} waiting for a home."


print(tabla($kutya, $cica))
""",
    ),
]

DOGS = [("puppy", "puppies"), ("dog", "dogs")]
CATS = [("cat", "cats"), ("kitty", "kitties")]


def make(rng):
    dog, cat = rng.choice([(DOGS[0], CATS[0]), (DOGS[0], CATS[1]), (DOGS[1], CATS[1])])  # one is never a plain s
    return {
        "kutya_egy": dog[0],
        "kutya_tobb": dog[1],
        "cica_egy": cat[0],
        "cica_tobb": cat[1],
        "kutya": rng.randint(2, 30),
        "cica": rng.randint(2, 30),
    }


def cases(rng, v):
    pairs = [(v["kutya"], v["cica"]), (0, 0), (1, 0), (0, 1), (1, 1), (1, 5), (5, 1), (0, 4), (7, 0)]
    return [{"call": f"tabla({dogs}, {cats})"} for dogs, cats in pairs]
