TITLE = "Mennyit várjon a kliens?"
CHAPTER = "P4"
OBJECTIVES = "P4.o1 P4.o5"

TASK = """
Ha egy szolgáltatás nem válaszol, a kliens újrapróbálja, de egyre ritkábban, hogy ne terhelje túl. Az első újrapróbálás előtt **$first másodpercet** vár, minden további előtt kétszer annyit, mint az előző előtt. Közben betart egy időkeretet: ha a következő várakozással az összes várakozás **túllépné** a keretet, feladja.

A program kérje be a keretet másodpercben (egész szám), és írja ki, hány újrapróbálás fér bele, és ezek előtt összesen mennyit vár.
"""
SOLUTION = """
keret = int(input("Időkeret (mp): "))
varakozas = $first
osszes = 0
probak = 0
while osszes + varakozas <= keret:
    osszes += varakozas
    varakozas *= 2
    probak += 1
print(f"Újrapróbálások: {probak}")
print(f"Összes várakozás: {osszes} mp")
"""
WHY = """
A döntést a várakozás **előtt** kell meghozni, ezért a feltétel azt nézi, belefér-e még a következő várakozás. Ha csak az eddigi összeget hasonlítaná a kerethez, az utolsó várakozás kilógna belőle.

A cikluson belül a sorrend is számít: előbb hozzáadod a mostani várakozást, és csak utána duplázod a következőhöz. Egy nyomkövető táblázat három oszloppal (várakozás, összes, próbák) gyorsan megmutatja, ha felcserélődtek.
"""
MISTAKES = [
    (
        "A feltétel csak az eddigi várakozást nézi, ezért az utolsó várakozás kilóg a keretből.",
        """
keret = int(input())
varakozas = $first
osszes = 0
probak = 0
while osszes < keret:
    osszes += varakozas
    varakozas *= 2
    probak += 1
print(f"Újrapróbálások: {probak}")
print(f"Összes várakozás: {osszes} mp")
""",
    ),
    (
        "A várakozás a hozzáadás előtt duplázódik, ezért az első várakozás máris kétszeres.",
        """
keret = int(input())
varakozas = $first
osszes = 0
probak = 0
while osszes + varakozas <= keret:
    varakozas *= 2
    osszes += varakozas
    probak += 1
print(f"Újrapróbálások: {probak}")
print(f"Összes várakozás: {osszes} mp")
""",
    ),
    (
        "A keretet pontosan kitöltő várakozás még belefér: csak a túllépés tilos, tehát `<=` kell.",
        """
keret = int(input())
varakozas = $first
osszes = 0
probak = 0
while osszes + varakozas < keret:
    osszes += varakozas
    varakozas *= 2
    probak += 1
print(f"Újrapróbálások: {probak}")
print(f"Összes várakozás: {osszes} mp")
""",
    ),
]


def make(rng):
    return {"first": rng.choice([1, 2, 3, 5])}


def cases(rng, v):
    n = v["first"]
    return [
        {"stdin": str(n * 20 + 1)},
        {"stdin": str(n * 7)},
        {"stdin": str(n * 15 - 1)},
        {"stdin": str(n - 1)},
        {"stdin": str(n * rng.randint(64, 120))},
    ]
