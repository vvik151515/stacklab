TITLE = "Mikor kell bevenni?"
CHAPTER = "D3"
OBJECTIVES = "D3.o1 D3.o2"

TASK = """
Egy gyógyszert $orankent óránként kell bevenni, összesen $db alkalommal. Az első adag idejét a beteg így írta fel: `$elso`. A program elején három adat van:

- `elso`: az első adag ideje, a fenti alakban;
- `orankent`: hány óra telik el két adag között;
- `db`: az adagok száma.

A program soronként írja ki az adagok idejét, a sorszámukkal, majd azt, hány **teljes** napig tart a kúra az első adagtól az utolsóig. Például 12 óránként bevett három adagnál:

```text
1. adag: 03.02. 08:00
2. adag: 03.02. 20:00
3. adag: 03.03. 08:00
Az elsőtől az utolsóig: 1 nap
```
"""
STARTER = """
elso = "$elso"
orankent = $orankent
db = $db
"""
SOLUTION = """
from datetime import datetime, timedelta

elso = "$elso"
orankent = $orankent
db = $db

kezdet = datetime.strptime(elso, "%Y. %m. %d. %H:%M")
for k in range(db):
    adag = kezdet + timedelta(hours=orankent) * k
    print(f"{k + 1}. adag: {adag:%m.%d. %H:%M}")
print("Az elsőtől az utolsóig:", (adag - kezdet).days, "nap")
"""
WHY = """
Három lépés: a szövegből időpont lesz, az időponthoz időtartamot adsz, az eredményt a kért alakban írod ki. A hónap végét, sőt a szökőnapot is a `timedelta` kezeli, neked nem kell a hónapok hosszával foglalkoznod.

Az adagok között egy távolság van, a `$db` adag között tehát eggyel kevesebb. Aki a kúra hosszát `$db * $orankent` órából számolja, egy adaggal tovább számol.

Az elsőtől az utolsóig eltelt idő is időtartam, a teljes napokat a `days` része adja.
"""
MISTAKES = [
    (
        "A kúra hosszába az utolsó adag utáni szünetet is beleszámolta. Az első és az utolsó adag között eggyel kevesebb szünet van, mint ahány adag.",
        """
from datetime import datetime, timedelta

elso = "$elso"
orankent = $orankent
db = $db

kezdet = datetime.strptime(elso, "%Y. %m. %d. %H:%M")
for k in range(db):
    adag = kezdet + timedelta(hours=orankent) * k
    print(f"{k + 1}. adag: {adag:%m.%d. %H:%M}")
print("Az elsőtől az utolsóig:", (timedelta(hours=orankent) * db).days, "nap")
""",
    ),
    (
        "A perc helyén a hónap száma áll: a kis `m` a hónap, a nagy `M` a perc. Ha az adag egész órára esik, a hiba feltűnő; ha nem, könnyű elnézni.",
        """
from datetime import datetime, timedelta

elso = "$elso"
orankent = $orankent
db = $db

kezdet = datetime.strptime(elso, "%Y. %m. %d. %H:%M")
for k in range(db):
    adag = kezdet + timedelta(hours=orankent) * k
    print(f"{k + 1}. adag: {adag:%m.%d. %H:%m}")
print("Az elsőtől az utolsóig:", (adag - kezdet).days, "nap")
""",
    ),
    (
        "Csak az órát számolta tovább, a nap és a hónap nem változik. Éjfél után már rossz napot ír.",
        """
from datetime import datetime

elso = "$elso"
orankent = $orankent
db = $db

kezdet = datetime.strptime(elso, "%Y. %m. %d. %H:%M")
for k in range(db):
    ora = (kezdet.hour + orankent * k) % 24
    print(f"{k + 1}. adag: {kezdet:%m.%d.} {ora:02}:{kezdet:%M}")
print("Az elsőtől az utolsóig:", orankent * (db - 1) // 24, "nap")
""",
    ),
]


def make(rng):
    honap, nap = rng.choice([(2, 27), (4, 29), (8, 30), (11, 29), (12, 30)])
    return {
        "elso": f"2026. {honap:02}. {nap:02}. {rng.randint(6, 22):02}:{rng.choice(['00', '15', '30', '45'])}",
        "orankent": rng.choice([6, 8, 12]),
        "db": rng.randint(5, 9),
    }


def cases(rng, v):
    return [
        {"values": {}},
        {"values": {"elso": "2028. 02. 28. 20:30", "orankent": 8, "db": 5}},
        {"values": {"elso": "2026. 12. 31. 18:05", "orankent": 6, "db": 3}},
        {"values": {"elso": f"2026. 05. 1{rng.randint(0, 9)}. 07:20", "orankent": 24, "db": 1}},
    ]
