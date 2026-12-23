TITLE = "Öntözőrendszer"
CHAPTER = "P10"
OBJECTIVES = "P10.o5 P10.o4"

TASK = """
Egy öntözőrendszer programjának ezek a beépített értékei: `perc` = $perc, `eso_hatar` = $eso, és a `napok` listája `["hétfő", "csütörtök"]`. A kertész az `ontozo.toml` fájlban írhatja felül őket. A fájl nem kötelező.

Írj programot, amely:

- először kiírja az ismeretlen beállításokat ábécérendben: `Ismeretlen beállítás: prec`, de ettől nem áll le;
- ha a `perc` nem egész szám, vagy nem 1 és 120 közé esik, leáll: `ontozo.toml, perc: 1 és 120 közötti egész szám kell`;
- végül egyetlen sorban kiírja az érvényes beállítást: `$perc perc, $eso mm eső alatt, hétfő, csütörtök`.
"""
SOLUTION = """
import tomllib

beallitas = {"perc": $perc, "eso_hatar": $eso, "napok": ["hétfő", "csütörtök"]}
try:
    with open("ontozo.toml", "rb") as f:
        sajat = tomllib.load(f)
except FileNotFoundError:
    sajat = {}

for kulcs in sorted(set(sajat) - set(beallitas)):
    print("Ismeretlen beállítás:", kulcs)
beallitas.update(sajat)

perc = beallitas["perc"]
if not isinstance(perc, int) or isinstance(perc, bool) or not 1 <= perc <= 120:
    raise SystemExit("ontozo.toml, perc: 1 és 120 közötti egész szám kell")
print(f"{perc} perc, {beallitas['eso_hatar']} mm eső alatt, {', '.join(beallitas['napok'])}")
"""
WHY = """
A sorrend mindig ugyanaz: beépített értékek, rájuk a fájl, és utána az ellenőrzés. Az összehasonlítást **még az összerakás előtt** kell elvégezni, mert utána az ismeretlen kulcsok is bekerülnek a szótárba, és már nem látszik, honnan jöttek.

Az ismeretlen kulcsnál van mivel folytatni: az alapértékkel. A rossz percnél nincs: a kertész mást akart, mint amit beírt, és ezt nem lehet kitalálni.
"""
MISTAKES = [
    (
        "Az ismeretlen kulcsokat az összerakás után kereste. Addigra bekerültek a beállítások közé, így mindegyik ismertnek látszik.",
        """
import tomllib

beallitas = {"perc": $perc, "eso_hatar": $eso, "napok": ["hétfő", "csütörtök"]}
try:
    with open("ontozo.toml", "rb") as f:
        sajat = tomllib.load(f)
except FileNotFoundError:
    sajat = {}

beallitas.update(sajat)
for kulcs in sorted(set(sajat) - set(beallitas)):
    print("Ismeretlen beállítás:", kulcs)

perc = beallitas["perc"]
if not isinstance(perc, int) or isinstance(perc, bool) or not 1 <= perc <= 120:
    raise SystemExit("ontozo.toml, perc: 1 és 120 közötti egész szám kell")
print(f"{perc} perc, {beallitas['eso_hatar']} mm eső alatt, {', '.join(beallitas['napok'])}")
""",
    ),
    (
        "Rossz percnél csendben az alapértéket használja. A kertész azt hiszi, a saját beállítása működik.",
        """
import tomllib

beallitas = {"perc": $perc, "eso_hatar": $eso, "napok": ["hétfő", "csütörtök"]}
try:
    with open("ontozo.toml", "rb") as f:
        sajat = tomllib.load(f)
except FileNotFoundError:
    sajat = {}

for kulcs in sorted(set(sajat) - set(beallitas)):
    print("Ismeretlen beállítás:", kulcs)
beallitas.update(sajat)

perc = beallitas["perc"]
if not isinstance(perc, int) or isinstance(perc, bool) or not 1 <= perc <= 120:
    perc = $perc
print(f"{perc} perc, {beallitas['eso_hatar']} mm eső alatt, {', '.join(beallitas['napok'])}")
""",
    ),
    (
        "Hiányzó fájlnál megáll, pedig az nem kötelező: a beépített értékekkel mennie kell.",
        """
import tomllib

beallitas = {"perc": $perc, "eso_hatar": $eso, "napok": ["hétfő", "csütörtök"]}
try:
    with open("ontozo.toml", "rb") as f:
        sajat = tomllib.load(f)
except FileNotFoundError:
    raise SystemExit("Nincs ontozo.toml.")

for kulcs in sorted(set(sajat) - set(beallitas)):
    print("Ismeretlen beállítás:", kulcs)
beallitas.update(sajat)

perc = beallitas["perc"]
if not isinstance(perc, int) or isinstance(perc, bool) or not 1 <= perc <= 120:
    raise SystemExit("ontozo.toml, perc: 1 és 120 közötti egész szám kell")
print(f"{perc} perc, {beallitas['eso_hatar']} mm eső alatt, {', '.join(beallitas['napok'])}")
""",
    ),
    (
        "A fordított különbséget veszi: azokat a beállításokat írja ki, amelyeket a kertész **nem** adott meg.",
        """
import tomllib

beallitas = {"perc": $perc, "eso_hatar": $eso, "napok": ["hétfő", "csütörtök"]}
try:
    with open("ontozo.toml", "rb") as f:
        sajat = tomllib.load(f)
except FileNotFoundError:
    sajat = {}

for kulcs in sorted(set(beallitas) - set(sajat)):
    print("Ismeretlen beállítás:", kulcs)
beallitas.update(sajat)

perc = beallitas["perc"]
if not isinstance(perc, int) or isinstance(perc, bool) or not 1 <= perc <= 120:
    raise SystemExit("ontozo.toml, perc: 1 és 120 közötti egész szám kell")
print(f"{perc} perc, {beallitas['eso_hatar']} mm eső alatt, {', '.join(beallitas['napok'])}")
""",
    ),
]


def make(rng):
    return {"perc": rng.randint(3, 11) * 5, "eso": rng.randint(2, 12)}


def cases(rng, v):
    own = f"# nyári beállítás\nperc = {rng.randint(10, 60)}\nnapok = ['kedd']\n"
    typo = f"prec = {rng.randint(10, 60)}\neso_hatar = {rng.randint(13, 30)}\nZene = true\n"
    files = [
        {"ontozo.toml": own},
        {},
        {"ontozo.toml": typo},
        {"ontozo.toml": "perc = 0\n"},
        {"ontozo.toml": "perc = '20'\nnapp = 1\n"},
        {"ontozo.toml": "perc = 120\n"},
        {"ontozo.toml": "perc = true\n"},
    ]
    return [{"files": given} for given in files]
