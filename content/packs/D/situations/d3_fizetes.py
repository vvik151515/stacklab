TITLE = "Az utolsó munkanap"
CHAPTER = "D3"
OBJECTIVES = "D3.o5 D3.o1"
DESCRIBED = "mod:calendar"

TASK = """
Egy cég a hónap **utolsó munkanapján** utalja a fizetést. Munkanap a hétfőtől péntekig tartó öt nap; az ünnepekkel most nem foglalkozunk.

A hónap utolsó napjához találtál egy műveletet a `calendar` modul leírásában. Eddig nem használtuk:

> **calendar.monthrange(year, month)** Returns weekday of first day of the month and number of days in month, for the specified *year* and *month*.

Írj egy `fizetesnap(ev, honap)` függvényt, amely a fizetés napját `date` értékként adja vissza. A program végén írd ki a `fizetesnap($ev, $honap)` értékét.

Mielőtt felhasználnád a műveletet, próbáld ki egy hónapon, amelynek tudod a hosszát. Hány értéket ad, és melyik kell neked?
"""
SOLUTION = """
import calendar
from datetime import date, timedelta


def fizetesnap(ev, honap):
    napok = calendar.monthrange(ev, honap)[1]
    nap = date(ev, honap, napok)
    while nap.weekday() > 4:
        nap -= timedelta(days=1)
    return nap


print(fizetesnap($ev, $honap))
"""
WHY = """
A leírás egyetlen mondata két értéket ígér: *weekday of first day* **and** *number of days*. Az első a hónap első napjának sorszáma a héten, a második a hónap hossza. A feladathoz a második kell, az `[1]` indexű.

Hogy a hét napjait hányas számtól sorolja, azt a mondat nem árulja el, és itt nincs is rá szükség. Ha kellene, egy ismert hónapon kipróbálnád.

Innen már ismert eszközök jönnek: az utolsó napból visszalépünk, amíg hétvégére esik. Szombatról egyet, vasárnapról kettőt kell; a ciklus mindkettőt kezeli.
"""
MISTAKES = [
    (
        "A művelet első értékét használta. Az a hónap első napjának helye a héten, nem a hónap hossza.",
        """
import calendar
from datetime import date, timedelta


def fizetesnap(ev, honap):
    napok = calendar.monthrange(ev, honap)[0]
    nap = date(ev, honap, napok + 1)
    while nap.weekday() > 4:
        nap -= timedelta(days=1)
    return nap


print(fizetesnap($ev, $honap))
""",
    ),
    (
        "Hétvégénél mindig egy napot lép vissza. Ha a hónap vasárnappal végződik, a fizetés szombatra kerül.",
        """
import calendar
from datetime import date, timedelta


def fizetesnap(ev, honap):
    nap = date(ev, honap, calendar.monthrange(ev, honap)[1])
    if nap.weekday() > 4:
        nap -= timedelta(days=1)
    return nap


print(fizetesnap($ev, $honap))
""",
    ),
    (
        "A február mindig 28 napos lett. Szökőévben egy nappal korábban fizet.",
        """
from datetime import date, timedelta


def fizetesnap(ev, honap):
    hosszak = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    nap = date(ev, honap, hosszak[honap - 1])
    while nap.weekday() > 4:
        nap -= timedelta(days=1)
    return nap


print(fizetesnap($ev, $honap))
""",
    ),
]


def make(rng):
    return {"ev": rng.choice([2026, 2027]), "honap": rng.randint(1, 12)}


def cases(rng, v):
    months = [(v["ev"], v["honap"]), (2028, 2), (2026, 5), (2026, 2), (2027, 12), (rng.randint(2029, 2035), rng.randint(1, 12))]
    return [{"call": f"fizetesnap({ev}, {honap})"} for ev, honap in months]
