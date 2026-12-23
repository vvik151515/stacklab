TITLE = "Meddig ér a kovász?"
CHAPTER = "D3"
OBJECTIVES = "D3.o1"
KIND = "read"

TASK = """
Egy pékség programja kiszámolja, meddig kell állnia a kovásznak. Írd le pontosan, mit ír ki. Minden sornál döntsd el előbb, hogy időpont, időtartam vagy szám kerül-e a képernyőre: ettől függ az alakja.
"""
SOLUTION = """
from datetime import datetime, timedelta

kezdet = datetime($ev, $honap, $nap, $ora, 15)
tartam = timedelta(hours=$hossz, minutes=30)
vege = kezdet + tartam

print(vege.date())
print(tartam)
print(tartam.seconds // 3600)
print(tartam.total_seconds() / 3600)
print(vege - tartam == kezdet)
"""
WHY = """
- Az első sor időpontból készült nap. A hónap végén a Python átlép a következőbe, neked is ott kell folytatnod.
- A második időtartam. Egy napnál hosszabb, ezért a napok külön állnak: előbb a teljes nap, utána az, ami fölötte marad.
- A `seconds` csak a teljes napok **fölötti** részt adja, ezért az egész órák száma itt kisebb, mint amennyit a kovász valóban áll.
- A `total_seconds()` a teljes hosszból számol. Az osztás `/` jellel tizedes tört, ezért jelenik meg a `.5`.
- Ha egy időponthoz hozzáadsz egy időtartamot, majd le is vonod, oda jutsz vissza, ahonnan indultál.
"""
MISTAKES = [
    (
        "A teljes napokat is beleszámoltad a `seconds` értékébe. Abban csak a teljes napok fölötti rész van; a napok a `days` részben állnak.",
        """
from datetime import datetime, timedelta

kezdet = datetime($ev, $honap, $nap, $ora, 15)
tartam = timedelta(hours=$hossz, minutes=30)
vege = kezdet + tartam

print(vege.date())
print(tartam)
print($hossz)
print(tartam.total_seconds() / 3600)
print(True)
""",
    ),
    (
        "Az időtartam nem csak órákból áll: egy napnál hosszabb, ezért `1 day,` vagy `2 days,` kezdettel jelenik meg.",
        """
from datetime import datetime, timedelta

kezdet = datetime($ev, $honap, $nap, $ora, 15)
tartam = timedelta(hours=$hossz, minutes=30)
vege = kezdet + tartam

print(vege.date())
print("$hossz:30:00")
print(tartam.seconds // 3600)
print(tartam.total_seconds() / 3600)
print(True)
""",
    ),
    (
        "A vége nem azon a napon van. Számold végig: a kezdet órájához add hozzá a hosszt, és minden 24 óra egy újabb nap.",
        """
from datetime import datetime, timedelta

kezdet = datetime($ev, $honap, $nap, $ora, 15)
tartam = timedelta(hours=$hossz, minutes=30)

print(kezdet.date() + timedelta(days=tartam.days))
print(tartam)
print(tartam.seconds // 3600)
print(tartam.total_seconds() / 3600)
print(True)
""",
    ),
]


def make(rng):
    honap, utolso = rng.choice([(1, 31), (4, 30), (6, 30), (9, 30), (10, 31)])
    hossz = rng.choice([26, 27, 28, 29, 30, 31, 50, 51, 52])
    # a kezdet úgy esik, hogy a teljes napok fölötti rész is átlép az éjfélen
    ora = rng.randint(24 - hossz % 24, 22) if 24 - hossz % 24 < 22 else 22
    return {"ev": rng.choice([2026, 2027]), "honap": honap, "nap": utolso - rng.randint(0, 1), "ora": ora, "hossz": hossz}


def cases(rng, v):
    return [{}]
