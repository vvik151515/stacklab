TITLE = "Áramszünet írás közben"
CHAPTER = "P10"
OBJECTIVES = "P10.o6 P10.o4"
KIND = "read"

TASK = """
Egy sorompó minden áthaladást egy-egy sorba ír, JSON Lines formátumban. Az utolsó sor írása közben elment az áram. A `sorok` listában a napló négy sora áll. Olvasd végig a programot, és írd le pontosan, mit ír ki.
"""
SOLUTION = """
import json

sorok = [
    '{"rendszam": "$r1", "perc": $a}',
    '{"rendszam": "$r2", "perc": $b}',
    '{"rendszam": "$r1", "perc": $c}',
    '{"rendszam": "$r2", "pe',
]

percek = {}
for szam, sor in enumerate(sorok, start=1):
    try:
        esemeny = json.loads(sor)
    except json.JSONDecodeError:
        print("sérült:", szam)
        continue
    percek[esemeny["rendszam"]] = percek.get(esemeny["rendszam"], 0) + esemeny["perc"]
print(percek)
try:
    print(len(json.loads("".join(sorok))))
except json.JSONDecodeError:
    print("egyben nem megy")
"""
WHY = """
Minden sor önálló JSON, ezért soronként külön értelmezhető. A negyedik sor félbemaradt, az értelmező ott szól, de az első három már megvan: `$r1` két áthaladása összeadódik, `$r2` egyetlen sora számít.

Az utolsó rész az egész szöveget egyben próbálja beolvasni. Az első sor végén a JSON véget ér, és utána még jön valami, ezért ez akkor is elbukna, ha az utolsó sor ép volna. A JSON Lines fájl **egésze** nem JSON.

Ha a napló egyetlen nagy JSON-lista lenne, a félbemaradt vég miatt az első három esemény sem volna olvasható.
"""
MISTAKES = [
    (
        "A sérült sornál befejezted a feldolgozást, vagy semmit nem írtál ki az előzőkből. A `continue` csak azt az egy sort hagyja ki, és a többi már megvan.",
        """
import json

sorok = [
    '{"rendszam": "$r1", "perc": $a}',
    '{"rendszam": "$r2", "perc": $b}',
    '{"rendszam": "$r1", "perc": $c}',
    '{"rendszam": "$r2", "pe',
]

percek = {}
for szam, sor in enumerate(sorok, start=1):
    try:
        esemeny = json.loads(sor)
    except json.JSONDecodeError:
        print("sérült:", szam)
        continue
    percek[esemeny["rendszam"]] = percek.get(esemeny["rendszam"], 0) + esemeny["perc"]
print({})
try:
    print(len(json.loads("".join(sorok))))
except json.JSONDecodeError:
    print("egyben nem megy")
""",
    ),
    (
        "Az utolsó blokknál a négy sort számoltad meg. Több egymás utáni JSON-érték együtt nem szabályos JSON.",
        """
import json

sorok = [
    '{"rendszam": "$r1", "perc": $a}',
    '{"rendszam": "$r2", "perc": $b}',
    '{"rendszam": "$r1", "perc": $c}',
    '{"rendszam": "$r2", "pe',
]

percek = {}
for szam, sor in enumerate(sorok, start=1):
    try:
        esemeny = json.loads(sor)
    except json.JSONDecodeError:
        print("sérült:", szam)
        continue
    percek[esemeny["rendszam"]] = percek.get(esemeny["rendszam"], 0) + esemeny["perc"]
print(percek)
print(4)
""",
    ),
    (
        "A `$r1` két áthaladásából csak az utolsót tartottad meg. A `get(…, 0) +` az eddigihez adja az újat.",
        """
import json

sorok = [
    '{"rendszam": "$r1", "perc": $a}',
    '{"rendszam": "$r2", "perc": $b}',
    '{"rendszam": "$r1", "perc": $c}',
    '{"rendszam": "$r2", "pe',
]

percek = {}
for szam, sor in enumerate(sorok, start=1):
    try:
        esemeny = json.loads(sor)
    except json.JSONDecodeError:
        print("sérült:", szam)
        continue
    percek[esemeny["rendszam"]] = esemeny["perc"]
print(percek)
try:
    print(len(json.loads("".join(sorok))))
except json.JSONDecodeError:
    print("egyben nem megy")
""",
    ),
]


def make(rng):
    r1, r2 = rng.sample(["AB123", "KLM45", "XYZ99", "GH777"], 2)
    a, b, c = rng.sample(range(3, 60), 3)
    return {"r1": r1, "r2": r2, "a": a, "b": b, "c": c}


def cases(rng, v):
    return [{}]
