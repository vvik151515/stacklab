TITLE = "Mit ír ki a dobozoló program?"
CHAPTER = "P5"
OBJECTIVES = "P5.o2 P5.o5"
KIND = "read"

TASK = """
Egy csomagküldő programjában ugyanaz a név a függvényen belül és kívül is szerepel, és a program véletlenszámot is használ. Olvasd végig, vezesd két külön keretben a változókat, és írd le pontosan, mit ír ki.
"""
SOLUTION = """
import math
import random

meret = $size


def dobozok(darab, meret=$other):
    darab = darab + $extra
    return math.ceil(darab / meret)


def teli(darab):
    return math.floor(darab / meret)


darab = $count
print(dobozok(darab))
print(dobozok(darab, meret))
print(teli(darab))
print(darab)

random.seed(darab)
elso = random.randint(1, 1000)
random.seed(darab)
print(elso == random.randint(1, 1000))
"""
WHY = """
- A `dobozok` függvényben a `darab` helyi név. Hiába nő meg benne, a főprogram `darab` változója ugyanannyi marad.
- Az első hívásban a `meret` az alapértéke, a másodikban a globális `meret` értéke, mert azt adtuk át.
- A `teli` függvénynek nincs `meret` paramétere, ezért a globálisat olvassa.
- A `ceil` felfelé, a `floor` lefelé kerekít.
- Ugyanazzal a maggal a véletlenszám-sorozat ugyanúgy indul, ezért a két szám megegyezik.
"""
MISTAKES = [
    (
        "A `darab` értékét a függvény után is nagyobbnak vetted. A függvényben helyi név kapott új értéket, a főprogramé nem változott.",
        """
import math

meret = $size
darab = $count + $extra
print(math.ceil(darab / $other))
print(math.ceil((darab + $extra) / meret))
print(math.floor((darab + $extra) / meret))
print(darab + $extra)
print(True)
""",
    ),
    (
        "Az első hívásnál a globális `meret` értékével számoltál. Ha az argumentum hiányzik, a paraméter az alapértékét kapja.",
        """
import math

meret = $size
darab = $count
print(math.ceil((darab + $extra) / meret))
print(math.ceil((darab + $extra) / meret))
print(math.floor(darab / meret))
print(darab)
print(True)
""",
    ),
    (
        "A két véletlenszámot különbözőnek vetted. Ugyanaz a mag ugyanazt a sorozatot indítja újra.",
        """
import math

meret = $size
darab = $count
print(math.ceil((darab + $extra) / $other))
print(math.ceil((darab + $extra) / meret))
print(math.floor(darab / meret))
print(darab)
print(False)
""",
    ),
]


def make(rng):
    while True:
        size, other = rng.sample([4, 5, 6, 8, 10, 12], 2)
        count, extra = rng.randint(31, 89), rng.randint(3, 9)
        total = count + extra
        ways = {-(-total // other), -(-total // size), count // size}
        if len(ways) == 3 and total % size and total % other and count % size:
            return {"size": size, "other": other, "count": count, "extra": extra}


def cases(rng, v):
    return [{}]
