TITLE = "Hány licenccsomagot kell venni?"
CHAPTER = "P5"
OBJECTIVES = "P5.o3 P5.o5"

TASK = """
Egy szoftver licenceit csomagban árulják. Egy csomag szokásosan **$csomag felhasználóra** szól, de egyes szállítóknál más a mérete. Töredék csomag nincs.

Írj egy `csomagok(felhasznalok, meret=$csomag, tartalek=0)` függvényt, amely visszaadja, hány csomagot kell megvenni. A `tartalek` azt mondja meg, hány leendő felhasználóval kell még számolni. Ha a felhasználók és a tartalék összege 0, akkor 0 csomag kell.

A program végén írd ki, hány csomag kell **$fo felhasználóhoz**. Az ellenőrzés más létszámmal, csomagmérettel és tartalékkal is meghívja a függvényt, kulcsszavas argumentumokkal is.
"""
SOLUTION = """
import math


def csomagok(felhasznalok, meret=$csomag, tartalek=0):
    return math.ceil((felhasznalok + tartalek) / meret)


print(csomagok($fo))
"""
WHY = """
A megkezdett csomagot is teljes áron kell megvenni, ezért felfelé kerekítünk: erre való a `math.ceil`. A `round` a kis maradékot lefelé kerekítené, a `//` mindig lefelé: mindkettőnél lenne, akinek nem jut licenc.

A `// meret + 1` csak majdnem jó: ha a létszám pontosan kitölti a csomagokat, eggyel többet ad. Kerekítési feladatnál ezért mindig próbáld ki a pontosan kijövő esetet is.
"""
MISTAKES = [
    (
        "A `//` lefelé kerekít, ezért az utolsó, megkezdett csomag hiányzik.",
        """
def csomagok(felhasznalok, meret=$csomag, tartalek=0):
    return (felhasznalok + tartalek) // meret

print(csomagok($fo))
""",
    ),
    (
        "A `round` a kis maradékot lefelé kerekíti, így nem jut mindenkinek licenc.",
        """
def csomagok(felhasznalok, meret=$csomag, tartalek=0):
    return round((felhasznalok + tartalek) / meret)

print(csomagok($fo))
""",
    ),
    (
        "Ha a létszám pontosan kitölti a csomagokat, a `+ 1` eggyel többet vesz a kelleténél.",
        """
def csomagok(felhasznalok, meret=$csomag, tartalek=0):
    return (felhasznalok + tartalek) // meret + 1

print(csomagok($fo))
""",
    ),
    (
        "A csomag mérete be van égetve, a `meret` paraméternek nincs hatása.",
        """
import math

def csomagok(felhasznalok, meret=$csomag, tartalek=0):
    return math.ceil((felhasznalok + tartalek) / $csomag)

print(csomagok($fo))
""",
    ),
    (
        "A tartalék nem számít bele a létszámba.",
        """
import math

def csomagok(felhasznalok, meret=$csomag, tartalek=0):
    return math.ceil(felhasznalok / meret)

print(csomagok($fo))
""",
    ),
]


def make(rng):
    size = rng.choice([10, 20, 25, 50])
    return {"csomag": size, "fo": size * rng.randint(3, 9) + rng.randint(1, 3)}


def cases(rng, v):
    size = v["csomag"]
    other = rng.choice([4, 5, 8])  # smaller than any usual size, so a fixed size shows
    calls = [
        f"csomagok({v['fo']})",
        f"csomagok({size * rng.randint(2, 8)})",
        "csomagok(0)",
        "csomagok(1)",
        f"csomagok({other * 4 + 1}, meret={other})",
        f"csomagok({size * 3}, tartalek={rng.randint(1, 4)})",
        f"csomagok({other * 2 - 1}, {other}, 2)",
    ]
    return [{"call": c} for c in calls]
