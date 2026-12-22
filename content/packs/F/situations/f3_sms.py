TITLE = "Mennyibe kerül egy ékezet?"
CHAPTER = "F3"
OBJECTIVES = "F3.o1"

TASK = """
Egy fogorvosi rendelő SMS-ben emlékezteti a betegeket. A szolgáltató szabálya: ha az üzenet **minden** karaktere ASCII, egy SMS-be **160** karakter fér. Ha akár egyetlen más karakter is van benne, akkor csak **70**. A hosszabb üzenet több SMS-ként megy ki, és mindegyikért fizetni kell. Az üres üzenetért nem.

Írj egy `koltseg(uzenetek, ar)` függvényt, amely az üzenetek teljes árát adja forintban. Az `uzenetek` szövegek listája, az `ar` egyetlen SMS ára.

A program végén írd ki az árat ezekre: `$uzenetek`, **$ar** forintos SMS-árral.
"""
SOLUTION = """
import math


def koltseg(uzenetek, ar):
    darab = 0
    for uzenet in uzenetek:
        ascii_e = all(ord(karakter) < 128 for karakter in uzenet)
        darab += math.ceil(len(uzenet) / (160 if ascii_e else 70))
    return darab * ar


print(koltseg($uzenetek, $ar))
"""
WHY = """
Az ASCII pontosan a 0 és 127 közötti kódpontokat jelenti, ezért a döntéshez karakterenként egy `ord` elég. Egyetlen ékezetes betű az **egész** üzenetet átviszi a drágább csoportba, tehát üzenetenként kell dönteni, nem karakterenként.

A darabszám felfelé kerekül: a 161. karakter már új SMS. A szabály itt karakterben számol, nem bájtban; ezt mindig a leírás dönti el.
"""
MISTAKES = [
    (
        "Bájtban méri a hosszt, pedig a szabály karakterben adja meg.",
        """
import math

def koltseg(uzenetek, ar):
    darab = 0
    for uzenet in uzenetek:
        ascii_e = all(ord(k) < 128 for k in uzenet)
        darab += math.ceil(len(uzenet.encode("utf-8")) / (160 if ascii_e else 70))
    return darab * ar

print(koltseg($uzenetek, $ar))
""",
    ),
    (
        "Minden üzenetet 160 karakteresnek számol, az ékezeteseket is.",
        """
import math

def koltseg(uzenetek, ar):
    return sum([math.ceil(len(uzenet) / 160) for uzenet in uzenetek]) * ar

print(koltseg($uzenetek, $ar))
""",
    ),
    (
        "Az összes üzenetet egybefűzve számolja, pedig külön SMS-ek.",
        """
import math

def koltseg(uzenetek, ar):
    egyben = "".join(uzenetek)
    ascii_e = all(ord(k) < 128 for k in egyben)
    return math.ceil(len(egyben) / (160 if ascii_e else 70)) * ar

print(koltseg($uzenetek, $ar))
""",
    ),
]


def make(rng):
    hour = rng.randint(8, 16)
    plain = f"Emlekezteto: holnap {hour} orakor varjuk a rendeloben. Ha nem tud eljonni, kerjuk, jelezze telefonon."
    accented = f"Emlékeztető: holnap {hour} órakor várjuk a rendelőben. Ha nem tud eljönni, kérjük, jelezze telefonon."
    return {"uzenetek": [plain, accented], "ar": rng.choice([25, 30, 40])}


def cases(rng, v):
    n = rng.randint(1, 69)
    calls = [
        f"koltseg({v['uzenetek']!r}, {v['ar']})",
        "koltseg(['a' * 160, 'a' * 161], 10)",
        "koltseg(['ő' * 70, 'a' * 70 + 'ő'], 10)",
        f"koltseg(['é' * {n}, 'e' * {n}], 30)",
        "koltseg(['', 'ok', 'rendben', 'holnap'], 25)",
        "koltseg([], 25)",
    ]
    return [{"call": c} for c in calls]
