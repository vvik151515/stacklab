TITLE = "Egy óra, amelyet senki nem parkolt"
CHAPTER = "D3"
OBJECTIVES = "D3.o4 D3.o1"
KIND = "debug"

TASK = """
Egy budapesti parkolóházban minden **megkezdett** óra $dij Ft. Egy vendég levele:

> Március 28-án este tizenegykor álltam be, és reggel ötkor mentem el. Hat órát számláztak, pedig csak ötöt voltam ott.

A pénztáros szerint a program jól számol, és tegnap is minden díj rendben volt. Mindkettőjüknek igaza lehet?

A `be` és a `ki` a falióra szerinti budapesti idő. Keresd meg az okot, és javítsd ki a programot úgy, hogy bármelyik évben, bármelyik éjszakán jó legyen. A kiírás alakja ne változzon.
"""
STARTER = """
import math
from datetime import datetime

be = "2026-03-28 23:00"
ki = "2026-03-29 05:00"

mettol = datetime.strptime(be, "%Y-%m-%d %H:%M")
meddig = datetime.strptime(ki, "%Y-%m-%d %H:%M")
orak = math.ceil((meddig - mettol).total_seconds() / 3600)
print(orak, "óra,", orak * $dij, "Ft")
"""
SOLUTION = """
import math
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

be = "2026-03-28 23:00"
ki = "2026-03-29 05:00"

itt = ZoneInfo("Europe/Budapest")
mettol = datetime.strptime(be, "%Y-%m-%d %H:%M").replace(tzinfo=itt).astimezone(timezone.utc)
meddig = datetime.strptime(ki, "%Y-%m-%d %H:%M").replace(tzinfo=itt).astimezone(timezone.utc)
orak = math.ceil((meddig - mettol).total_seconds() / 3600)
print(orak, "óra,", orak * $dij, "Ft")
"""
WHY = """
Igen, mindkettőjüknek igaza van. A program a falióra két állását vonta ki egymásból, és ez az év szinte minden napján az eltelt idő. Március utolsó vasárnapján viszont hajnali 2 után rögtön 3 óra következik, tehát a falióra hatot lépett, miközben öt óra telt el.

A javítás: mindkét időpontra ráírjuk a budapesti zónát, átszámoljuk világidőre, és a kivonás ott történik. A díj szabálya (`ceil`, felfelé kerekítés) nem változik.

Ősszel a hiba fordítva jelenik meg: olyankor a parkolóház egy órát ingyen ad, és erről senki nem ír levelet.
"""
MISTAKES = [
    (
        "Március 29-én levon egy órát, máskor nem. Ez csak a levélíró vendéget kárpótolja: ősszel és a következő években a program ugyanúgy hibás.",
        """
import math
from datetime import datetime

be = "2026-03-28 23:00"
ki = "2026-03-29 05:00"

mettol = datetime.strptime(be, "%Y-%m-%d %H:%M")
meddig = datetime.strptime(ki, "%Y-%m-%d %H:%M")
orak = math.ceil((meddig - mettol).total_seconds() / 3600)
if meddig.month == 3 and meddig.day == 29:
    orak -= 1
print(orak, "óra,", orak * $dij, "Ft")
""",
    ),
    (
        "Ráírta a zónát, de nem váltott világidőre. Két azonos zónájú időpontnál a kivonás továbbra is az óra állását nézi, ezért az eredmény nem változott.",
        """
import math
from datetime import datetime
from zoneinfo import ZoneInfo

be = "2026-03-28 23:00"
ki = "2026-03-29 05:00"

itt = ZoneInfo("Europe/Budapest")
mettol = datetime.strptime(be, "%Y-%m-%d %H:%M").replace(tzinfo=itt)
meddig = datetime.strptime(ki, "%Y-%m-%d %H:%M").replace(tzinfo=itt)
orak = math.ceil((meddig - mettol).total_seconds() / 3600)
print(orak, "óra,", orak * $dij, "Ft")
""",
    ),
    (
        "Lefelé kerekít. A levélíró díja most jó, mert ő egész órákat állt, de a megkezdett óra elveszett a számításból.",
        """
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

be = "2026-03-28 23:00"
ki = "2026-03-29 05:00"

itt = ZoneInfo("Europe/Budapest")
mettol = datetime.strptime(be, "%Y-%m-%d %H:%M").replace(tzinfo=itt).astimezone(timezone.utc)
meddig = datetime.strptime(ki, "%Y-%m-%d %H:%M").replace(tzinfo=itt).astimezone(timezone.utc)
orak = int((meddig - mettol).total_seconds() // 3600)
print(orak, "óra,", orak * $dij, "Ft")
""",
    ),
]


def make(rng):
    return {"dij": rng.choice([390, 420, 450, 480, 520, 560, 590, 620, 650, 690, 720, 750])}


def cases(rng, v):
    return [
        {"values": {}},
        {"values": {"be": f"2026-07-{rng.randint(10, 20)} 09:{rng.randint(10, 29)}", "ki": "2026-07-21 14:45"}},
        {"values": {"be": "2026-10-24 22:30", "ki": f"2026-10-25 07:{rng.randint(31, 59)}"}},
        {"values": {"be": "2027-03-27 20:00", "ki": f"2027-03-28 0{rng.randint(4, 9)}:10"}},
    ]
