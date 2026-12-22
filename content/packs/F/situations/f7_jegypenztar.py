TITLE = "Mit rendelt a pénztáros?"
CHAPTER = "F7"
OBJECTIVES = "F7.o1"
KIND = "read"

TASK = """
Egy jegypénztár programjának leírásában ez a fejléc áll:

> jegy(film, /, darab=1, *, kedvezmeny=0, szek="bárhol")

A függvény a fizetendő összeget adja vissza: a film árának és a darabszámnak a szorzatát, csökkentve a `kedvezmeny` százalékkal.

Olvasd el a programot, és írd le, mit ír ki. Ne futtasd.
"""
SOLUTION = """
AR = {"$film1": $ar1, "$film2": $ar2}


def jegy(film, /, darab=1, *, kedvezmeny=0, szek="bárhol"):
    return AR[film] * darab * (100 - kedvezmeny) // 100


print(jegy("$film1"))
print(jegy("$film2", $darab))
print(jegy("$film1", kedvezmeny=$kedv, darab=$tobb))
print(jegy("$film2", szek="szélső"))
"""
WHY = """
A fejlécből kell kiolvasni, melyik érték hová kerül:

- az első hívás csak a filmet adja meg, tehát egy darab, kedvezmény nélkül;
- a másodikban a szám a `darab`, mert az áll a második helyen;
- a harmadikban a nevek döntenek, ezért a sorrendjük nem számít;
- a negyedikben a `szek` nem változtat az áron, a többi alapértéken marad.

Aki a neveket átugorja, és csak a számok sorrendjét nézi, a harmadik sorban felcseréli a darabszámot és a kedvezményt.
"""
MISTAKES = [
    (
        "A név szerinti argumentumokat a leírt sorrendben, hely szerint olvasta, így a kedvezmény lett a darabszám.",
        """
AR = {"$film1": $ar1, "$film2": $ar2}

def jegy(film, darab=1, kedvezmeny=0):
    return AR[film] * darab * (100 - kedvezmeny) // 100

print(jegy("$film1"))
print(jegy("$film2", $darab))
print(jegy("$film1", $kedv, $tobb))
print(jegy("$film2"))
""",
    ),
    (
        "A második hívásban a számot kedvezménynek nézte, pedig az csak név szerint adható meg.",
        """
AR = {"$film1": $ar1, "$film2": $ar2}

def jegy(film, darab=1, kedvezmeny=0):
    return AR[film] * darab * (100 - kedvezmeny) // 100

print(jegy("$film1"))
print(jegy("$film2", 1, $darab))
print(jegy("$film1", kedvezmeny=$kedv, darab=$tobb))
print(jegy("$film2"))
""",
    ),
]


def make(rng):
    one, two = rng.sample(["Vihar", "Kaland", "Hazatérés", "Kísérlet", "Árnyék"], 2)
    prices = rng.sample([1800, 2000, 2200, 2400, 2600, 3000], 2)
    return {
        "film1": one,
        "film2": two,
        "ar1": prices[0],
        "ar2": prices[1],
        "darab": rng.choice([3, 4, 6]),
        "tobb": rng.choice([2, 5]),
        "kedv": rng.choice([10, 20, 25, 50]),
    }


def cases(rng, v):
    return [{}]
