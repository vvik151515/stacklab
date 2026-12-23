TITLE = "Hány órát repültünk?"
CHAPTER = "D3"
OBJECTIVES = "D3.o3 D3.o4"

TASK = """
A repülőjegyen az indulás az indulási hely órája szerint áll, az érkezés az érkezési helyé szerint. A `jaratok.txt` egy sora: járat; indulás; az indulási hely időzónája; érkezés; az érkezési hely időzónája.

```text
$jarat;2026-$nap 10:15;Europe/Budapest;2026-$nap $erkezes;America/New_York
```

A program minden járathoz kiírja a valóban repült időt, ilyen alakban: `KL215: 9 óra 40 perc`. Éjszakai járatok is vannak, és olyanok is, amelyek óraátállításkor repülnek.
"""
SOLUTION = """
from datetime import datetime, timezone
from zoneinfo import ZoneInfo


def vilagido(szoveg, zona):
    helyi = datetime.strptime(szoveg, "%Y-%m-%d %H:%M").replace(tzinfo=ZoneInfo(zona))
    return helyi.astimezone(timezone.utc)


with open("jaratok.txt", encoding="utf-8") as f:
    for sor in f:
        jarat, indul, honnan, erkezik, hova = sor.strip().split(";")
        ido = vilagido(erkezik, hova) - vilagido(indul, honnan)
        percek = int(ido.total_seconds()) // 60
        print(f"{jarat}: {percek // 60} óra {percek % 60} perc")
"""
WHY = """
A két időpont két különböző óráról való, ezért előbb mindkettőt világidőre váltjuk, csak utána vonjuk ki. Ha a szabály egy függvényben áll, az indulásra és az érkezésre ugyanaz a két sor fut.

Van egy csendes csapda is. Két **azonos** zónájú időpont különbségénél a Python az órák állását hasonlítja össze, nem az eltelt időt. A legtöbb járatnál ez nem látszik, mert a két zóna különbözik. Egy belföldi járatnál, amely éppen az óraátállítás éjszakáján repül, egy óra a tévedés.
"""
MISTAKES = [
    (
        "A két óra állását vonta ki egymásból. New York és Budapest között ez hat órával kevesebb, sőt az időeltolódás akár el is tüntetheti a repülést.",
        """
from datetime import datetime

with open("jaratok.txt", encoding="utf-8") as f:
    for sor in f:
        jarat, indul, honnan, erkezik, hova = sor.strip().split(";")
        ido = datetime.strptime(erkezik, "%Y-%m-%d %H:%M") - datetime.strptime(indul, "%Y-%m-%d %H:%M")
        percek = int(ido.total_seconds()) // 60
        print(f"{jarat}: {percek // 60} óra {percek % 60} perc")
""",
    ),
    (
        "A zónát ráírta, de nem váltott világidőre. Két különböző zónánál ez jó, azonos zónánál az óraátállítás éjszakáján egy órát téved.",
        """
from datetime import datetime
from zoneinfo import ZoneInfo


def helyi(szoveg, zona):
    return datetime.strptime(szoveg, "%Y-%m-%d %H:%M").replace(tzinfo=ZoneInfo(zona))


with open("jaratok.txt", encoding="utf-8") as f:
    for sor in f:
        jarat, indul, honnan, erkezik, hova = sor.strip().split(";")
        percek = int((helyi(erkezik, hova) - helyi(indul, honnan)).total_seconds()) // 60
        print(f"{jarat}: {percek // 60} óra {percek % 60} perc")
""",
    ),
    (
        "A `seconds` csak a teljes napok fölötti részt adja. Egy napnál hosszabb útnál eltűnik belőle 24 óra.",
        """
from datetime import datetime, timezone
from zoneinfo import ZoneInfo


def vilagido(szoveg, zona):
    helyi = datetime.strptime(szoveg, "%Y-%m-%d %H:%M").replace(tzinfo=ZoneInfo(zona))
    return helyi.astimezone(timezone.utc)


with open("jaratok.txt", encoding="utf-8") as f:
    for sor in f:
        jarat, indul, honnan, erkezik, hova = sor.strip().split(";")
        percek = (vilagido(erkezik, hova) - vilagido(indul, honnan)).seconds // 60
        print(f"{jarat}: {percek // 60} óra {percek % 60} perc")
""",
    ),
]


def make(rng):
    return {
        "jarat": f"{rng.choice(['LH', 'BA', 'AF', 'KL', 'W6'])}{rng.randint(100, 999)}",
        "nap": f"0{rng.randint(5, 9)}-{rng.randint(10, 28)}",
        "erkezes": f"13:{rng.randint(20, 59)}",
    }


def cases(rng, v):
    ny, bp, tokyo = "America/New_York", "Europe/Budapest", "Asia/Tokyo"
    first = [f"{v['jarat']};2026-{v['nap']} 10:15;{bp};2026-{v['nap']} {v['erkezes']};{ny}", f"NY1;2026-07-04 18:{rng.randint(10, 59)};{ny};2026-07-05 08:30;{bp}"]
    second = [f"US{rng.randint(10, 99)};2026-03-07 23:30;{ny};2026-03-08 04:10;{ny}", f"US{rng.randint(10, 99)};2026-10-31 23:30;{ny};2026-11-01 03:10;{ny}"]
    third = [f"JP{rng.randint(10, 99)};2026-01-10 11:00;{bp};2026-01-11 07:{rng.randint(10, 59)};{tokyo}", f"JP7;2026-07-10 11:00;{tokyo};2026-07-10 16:20;{bp}"]
    fourth = [f"AU{rng.randint(10, 99)};2026-02-01 08:00;{bp};2026-02-02 21:30;Australia/Sydney", f"X1;2026-03-28 23:50;{bp};2026-03-29 03:20;Europe/Paris"]
    return [{"files": {"jaratok.txt": "\n".join(rows) + "\n"}} for rows in (first, second, third, fourth)]
