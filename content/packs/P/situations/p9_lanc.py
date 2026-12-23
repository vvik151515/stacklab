TITLE = "Merre megy tovább?"
CHAPTER = "P9"
OBJECTIVES = "P9.o1 P9.o3"
KIND = "read"

TASK = """
Egy program három mérési listát dolgoz fel. Az egyik üres, egy másikban hibás érték van. Írd le pontosan, mit ír ki a program. Figyeld, melyik függvényben keletkezik a kivétel, és hol találkozik először olyan `except` ággal, amelyik illik rá.
"""
SOLUTION = """
def ertek(szoveg):
    szam = int(szoveg)
    print("jó:", szam)
    return szam


def atlag(szovegek):
    try:
        osszeg = 0
        for szoveg in szovegek:
            osszeg += ertek(szoveg)
        return osszeg / len(szovegek)
    except ZeroDivisionError:
        print("üres lista")
        return 0
    finally:
        print("lista vége")


for lista in [["$a", "$b"], [], ["$c", "$hibas", "$a"]]:
    try:
        print("átlag:", atlag(lista))
    except ValueError:
        print("ez a lista kimarad")
"""
WHY = """
- Az első listánál nincs hiba. A `finally` a `return` ellenére is lefut, ezért a `lista vége` az átlag sora **előtt** jelenik meg.
- Az üres listánál az osztás bukik el. Ezt az `atlag` maga elkapja, és 0 értéket ad vissza.
- A harmadiknál az `ertek` függvényben `ValueError` keletkezik. Az `atlag` ága `ZeroDivisionError`, nem illik rá, ezért a kivétel továbbmegy a főprogramig. Útközben a `finally` lefut, a lista maradékát viszont már senki nem nézi meg.
"""
MISTAKES = [
    (
        "A hibás értékű listánál kimaradt a `lista vége`. A `finally` akkor is lefut, ha a kivétel továbbmegy.",
        """
def ertek(szoveg):
    szam = int(szoveg)
    print("jó:", szam)
    return szam


def atlag(szovegek):
    try:
        osszeg = 0
        for szoveg in szovegek:
            osszeg += ertek(szoveg)
        eredmeny = osszeg / len(szovegek)
        print("lista vége")
        return eredmeny
    except ZeroDivisionError:
        print("üres lista")
        print("lista vége")
        return 0


for lista in [["$a", "$b"], [], ["$c", "$hibas", "$a"]]:
    try:
        print("átlag:", atlag(lista))
    except ValueError:
        print("ez a lista kimarad")
""",
    ),
    (
        "A hibás érték után is folytattad a listát. A kivétel félbeszakítja a függvényt, a hátralévő elemek kimaradnak.",
        """
def ertek(szoveg):
    szam = int(szoveg)
    print("jó:", szam)
    return szam


def atlag(szovegek):
    try:
        osszeg = 0
        for szoveg in szovegek:
            if szoveg.isdecimal():
                osszeg += ertek(szoveg)
        if not "".join(szovegek).isdecimal() and szovegek:
            int("x")
        return osszeg / len(szovegek)
    except ZeroDivisionError:
        print("üres lista")
        return 0
    finally:
        print("lista vége")


for lista in [["$a", "$b"], [], ["$c", "$hibas", "$a"]]:
    try:
        print("átlag:", atlag(lista))
    except ValueError:
        print("ez a lista kimarad")
""",
    ),
    (
        "Az átlag sorát a `lista vége` elé írtad. A `print` csak akkor tud kiírni, amikor a függvény már visszatért, a `finally` pedig a visszatérés előtt fut le.",
        """
def ertek(szoveg):
    szam = int(szoveg)
    print("jó:", szam)
    return szam


def atlag(szovegek):
    try:
        osszeg = 0
        for szoveg in szovegek:
            osszeg += ertek(szoveg)
        return osszeg / len(szovegek)
    except ZeroDivisionError:
        print("üres lista")
        return 0


for lista in [["$a", "$b"], [], ["$c", "$hibas", "$a"]]:
    try:
        print("átlag:", atlag(lista))
        print("lista vége")
    except ValueError:
        print("lista vége")
        print("ez a lista kimarad")
""",
    ),
]


def make(rng):
    a = rng.randint(2, 9)
    return {
        "a": a,
        "b": a + 2 * rng.randint(1, 9),
        "c": rng.randint(20, 60),
        "hibas": rng.choice(["-", "n/a", "5,5", "??"]),
    }


def cases(rng, v):
    return [{}]
