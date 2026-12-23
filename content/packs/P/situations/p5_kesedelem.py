TITLE = "Késedelmi díj a könyvtárban"
CHAPTER = "P5"
OBJECTIVES = "P5.o3 P5.o4"

TASK = """
Egy könyvtár naponta **$dij Ft** késedelmi díjat kér, de egy könyv után legfeljebb **$plafon Ft**-ot. A napokat egész számokkal jelölik: a 120. napig kikölcsönzött, a 123. napon visszahozott könyv 3 napot késett.

Írj két függvényt:

1. `keses(hatarido, visszahozva=None)`: visszaadja, hány napot késett a könyv; ha időben hozták vissza, akkor 0-t; ha a visszahozás napját nem adták meg, mert a könyv még kint van, akkor `None`-t.
2. `sor(cim, hatarido, visszahozva=None)`: visszaad egy kész sort. Három alakja van: `Dűne: kint van`, `Dűne: rendben` és `Dűne: 3 nap késés, $harom Ft`.

A `sor` a `keses` függvényt használja, ne számoljon kétszer. Az ellenőrzés mindkettőt meghívja, más értékekkel is.
"""
SOLUTION = """
def keses(hatarido, visszahozva=None):
    if visszahozva is None:
        return None
    if visszahozva <= hatarido:
        return 0
    return visszahozva - hatarido


def sor(cim, hatarido, visszahozva=None):
    napok = keses(hatarido, visszahozva)
    if napok is None:
        return f"{cim}: kint van"
    if napok == 0:
        return f"{cim}: rendben"
    dij = napok * $dij
    if dij > $plafon:
        dij = $plafon
    return f"{cim}: {napok} nap késés, {dij} Ft"


print(sor("Dűne", 120, 123))
print(sor("Dűne", 120))
"""
WHY = """
A `keses` háromféle választ ad, és a hívónak mindhármat meg kell tudnia különböztetni: nincs adat (`None`), nem késett (0), késett (pozitív szám). Ezért kell az `is None` vizsgálat: az `if not napok` a 0-t és a `None`-t egybemosná, és az időben visszahozott könyvre is azt írná, hogy kint van.

A díj korlátja a számítás után jön. A `sor` csak megfogalmaz: a napokat a másik függvénytől kapja.
"""
MISTAKES = [
    (
        "Az időben visszahozott könyvre is azt írod, hogy kint van. A 0 és a `None` is hamis; az `is None` különbözteti meg őket.",
        """
def keses(hatarido, visszahozva=None):
    if visszahozva is None:
        return None
    if visszahozva <= hatarido:
        return 0
    return visszahozva - hatarido


def sor(cim, hatarido, visszahozva=None):
    napok = keses(hatarido, visszahozva)
    if not napok:
        return f"{cim}: kint van"
    dij = napok * $dij
    if dij > $plafon:
        dij = $plafon
    return f"{cim}: {napok} nap késés, {dij} Ft"
""",
    ),
    (
        "A határidő előtt visszahozott könyvnél negatív napok jönnek ki. Ha nem késett, a `keses` 0-t adjon.",
        """
def keses(hatarido, visszahozva=None):
    if visszahozva is None:
        return None
    return visszahozva - hatarido


def sor(cim, hatarido, visszahozva=None):
    napok = keses(hatarido, visszahozva)
    if napok is None:
        return f"{cim}: kint van"
    if napok <= 0:
        return f"{cim}: rendben"
    dij = napok * $dij
    if dij > $plafon:
        dij = $plafon
    return f"{cim}: {napok} nap késés, {dij} Ft"
""",
    ),
    (
        "Hosszú késésnél a díj a megengedettnél több. A felső határt a szorzás után kell érvényesíteni.",
        """
def keses(hatarido, visszahozva=None):
    if visszahozva is None:
        return None
    if visszahozva <= hatarido:
        return 0
    return visszahozva - hatarido


def sor(cim, hatarido, visszahozva=None):
    napok = keses(hatarido, visszahozva)
    if napok is None:
        return f"{cim}: kint van"
    if napok == 0:
        return f"{cim}: rendben"
    return f"{cim}: {napok} nap késés, {napok * $dij} Ft"
""",
    ),
]


def make(rng):
    fee = rng.choice([20, 30, 40, 50, 60])
    return {"dij": fee, "plafon": fee * rng.randint(12, 30), "harom": 3 * fee}


def cases(rng, v):
    limit = v["plafon"] // v["dij"]
    day = rng.randint(40, 300)
    late = rng.randint(2, 9)
    calls = [
        f"sor('Dűne', {day}, {day + late})",
        f"sor('Dűne', {day})",
        f"sor('Az arany ember', {day}, {day})",
        f"sor('Abigél', {day}, visszahozva={day - rng.randint(1, 9)})",
        f"sor('Abigél', {day}, {day + limit + rng.randint(3, 20)})",
        f"sor('Abigél', {day}, {day + limit})",
        f"keses({day}, {day - 4})",
        f"keses({day})",
        f"keses({day}, {day + 1})",
    ]
    return [{"call": c} for c in calls]
