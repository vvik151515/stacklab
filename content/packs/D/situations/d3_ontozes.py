TITLE = "Mikor indul újra a locsoló?"
CHAPTER = "D3"
OBJECTIVES = "D3.o4"

TASK = """
Egy üvegházban két locsoló van. Az egyik **minden nap ugyanakkor** indul, ahogy a falióra mutatja. A másik palántákat locsol, és pontosan **24 órával az előző indulás után** indul újra. Mindkettő Budapesten van.

Írj egy `kovetkezo(utolso, mod)` függvényt. Az `utolso` az előző indulás budapesti idő szerint, eltolás nélküli `datetime` érték. A `mod` vagy `"naponta"`, vagy `"24 óra"`. A függvény a következő indulást adja vissza szövegként, szintén budapesti idő szerint: `"2026-05-02 06:00"`.

Írás előtt válaszolj magadnak: melyik locsolónál számít a falióra, és melyiknél a stopper? Az év melyik két napján ad a kettő különböző választ? A program végén próbáld ki ezzel: `datetime(2026, $honap, $nap, $ora, $perc)`, mindkét móddal.
"""
STARTER = """
from datetime import datetime


def kovetkezo(utolso, mod):
    return "?"


print(kovetkezo(datetime(2026, $honap, $nap, $ora, $perc), "naponta"))
print(kovetkezo(datetime(2026, $honap, $nap, $ora, $perc), "24 óra"))
"""
SOLUTION = """
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

BUDAPEST = ZoneInfo("Europe/Budapest")


def kovetkezo(utolso, mod):
    if mod == "naponta":
        uj = utolso + timedelta(days=1)
    else:
        pillanat = utolso.replace(tzinfo=BUDAPEST).astimezone(timezone.utc)
        uj = (pillanat + timedelta(hours=24)).astimezone(BUDAPEST)
    return f"{uj:%Y-%m-%d %H:%M}"


print(kovetkezo(datetime(2026, $honap, $nap, $ora, $perc), "naponta"))
print(kovetkezo(datetime(2026, $honap, $nap, $ora, $perc), "24 óra"))
"""
WHY = """
A „naponta ugyanakkor” az óra **állására** kíváncsi: a dátum eggyel nő, az óra és a perc marad. Ehhez nem kell időzóna, elég az eltolás nélküli időpont.

A „24 óra múlva” az **eltelt** időre kíváncsi. Ezt világidőben kell számolni, mert ott nincs óraátállítás, és csak a kiíráshoz váltunk vissza budapesti időre.

Az évből 363 napon a két válasz azonos, ezért a hibás változat is jónak látszik. Tavasszal és ősszel egy-egy nap derül ki a különbség. Ezt a két napot egy tesztben ki lehet próbálni, nem kell megvárni.
"""
MISTAKES = [
    (
        "Mindkét módnál az óra állását növelte. Óraátállításkor a palánták 23 vagy 25 óra múlva kapnak vizet.",
        """
from datetime import datetime, timedelta


def kovetkezo(utolso, mod):
    return f"{utolso + timedelta(hours=24):%Y-%m-%d %H:%M}"


print(kovetkezo(datetime(2026, $honap, $nap, $ora, $perc), "naponta"))
print(kovetkezo(datetime(2026, $honap, $nap, $ora, $perc), "24 óra"))
""",
    ),
    (
        "A zónát ráírta, de az összeadást nem világidőben végezte. Azonos zónán belül a Python az óra állását lépteti, ezért ez ugyanaz, mintha zóna sem lenne.",
        """
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo


def kovetkezo(utolso, mod):
    helyi = utolso.replace(tzinfo=ZoneInfo("Europe/Budapest"))
    if mod == "naponta":
        uj = helyi + timedelta(days=1)
    else:
        uj = helyi + timedelta(hours=24)
    return f"{uj:%Y-%m-%d %H:%M}"


print(kovetkezo(datetime(2026, $honap, $nap, $ora, $perc), "naponta"))
print(kovetkezo(datetime(2026, $honap, $nap, $ora, $perc), "24 óra"))
""",
    ),
    (
        "Mindkét módnál világidőben számolt. Így a naponta induló locsoló az óraátállítás után egy órával máskor indul, mint amit a kertész vár.",
        """
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

BUDAPEST = ZoneInfo("Europe/Budapest")


def kovetkezo(utolso, mod):
    pillanat = utolso.replace(tzinfo=BUDAPEST).astimezone(timezone.utc)
    uj = (pillanat + timedelta(hours=24)).astimezone(BUDAPEST)
    return f"{uj:%Y-%m-%d %H:%M}"


print(kovetkezo(datetime(2026, $honap, $nap, $ora, $perc), "naponta"))
print(kovetkezo(datetime(2026, $honap, $nap, $ora, $perc), "24 óra"))
""",
    ),
]


def make(rng):
    honap, nap = rng.choice([(3, 28), (10, 24)])
    return {"honap": honap, "nap": nap, "ora": rng.randint(5, 21), "perc": rng.choice([0, 10, 20, 30, 40, 50])}


def cases(rng, v):
    ora, perc = rng.randint(5, 21), rng.randint(1, 59)
    out = []
    for honap, nap in ((3, 28), (10, 24), (7, 31), (12, 31)):
        for mod in ("naponta", "24 óra"):
            out.append({"call": f"kovetkezo(datetime(2026, {honap}, {nap}, {ora}, {perc}), {mod!r})"})
    return out
