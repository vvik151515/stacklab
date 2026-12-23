TITLE = "Minden sor eltér?"
CHAPTER = "P8"
OBJECTIVES = "P8.o2 P8.o5"
KIND = "debug"

TASK = """
Egy játékszerver két beállításfájlját hasonlítja össze a program, soronként. A jelentése szerint gyakran **minden** sor eltér, pedig szemre csak egy-kettőt módosítottak. A fájlok különböző gépekről jönnek, más-más szerkesztővel mentve.

Javítsd ki úgy, hogy a tárolás módja ne számítson: a sorvége jel, a fájl elején álló BOM és a sorok **végén** álló szóköz sem. A sor elején álló szóköz viszont valódi különbség. Ha az egyik fájl hosszabb, a hiányzó sort üres sornak kell tekinteni. A kiírás formája maradjon: `Eltérő sorok: [2, $n]`, az első sor száma 1.
"""
STARTER = r"""
from pathlib import Path

regi = Path("regi.txt").read_bytes().split(b"\n")
uj = Path("uj.txt").read_bytes().split(b"\n")
elter = []
for k in range(min(len(regi), len(uj))):
    if regi[k] != uj[k]:
        elter.append(k + 1)
print("Eltérő sorok:", elter)
"""
SOLUTION = """
def sorok(fajl):
    with open(fajl, encoding="utf-8-sig") as f:
        return [sor.rstrip() for sor in f]


regi = sorok("regi.txt")
uj = sorok("uj.txt")
hossz = max(len(regi), len(uj))
elter = []
for k in range(hossz):
    a = regi[k] if k < len(regi) else ""
    b = uj[k] if k < len(uj) else ""
    if a != b:
        elter.append(k + 1)
print("Eltérő sorok:", elter)
"""
WHY = r"""
Ha minden sor eltér, az ok ritkán a tartalom. A program bájtokat hasonlított össze, ezért a `\r\n` és a `\n` különbsége minden sorban megjelent. Szövegként, `utf-8-sig` kódolással olvasva a sorvége és a BOM eltűnik, a sorvégi szóközt az `rstrip` veszi le.

A `strip` túl sokat tenne: a sor eleji behúzást is eltüntetné, pedig az a leírás szerint számít. A két lista hosszát külön kell kezelni, mert a `zip` a rövidebbnél megáll, és a hozzáadott sorok észrevétlenek maradnának.
"""
MISTAKES = [
    (
        "A sorok elején álló szóközt is levágja, pedig az valódi különbség.",
        """
def sorok(fajl):
    with open(fajl, encoding="utf-8-sig") as f:
        return [sor.strip() for sor in f]


regi = sorok("regi.txt")
uj = sorok("uj.txt")
hossz = max(len(regi), len(uj))
elter = []
for k in range(hossz):
    a = regi[k] if k < len(regi) else ""
    b = uj[k] if k < len(uj) else ""
    if a != b:
        elter.append(k + 1)
print("Eltérő sorok:", elter)
""",
    ),
    (
        "A BOM miatt az első sort eltérőnek mutatja.",
        """
def sorok(fajl):
    with open(fajl, encoding="utf-8") as f:
        return [sor.rstrip() for sor in f]


regi = sorok("regi.txt")
uj = sorok("uj.txt")
hossz = max(len(regi), len(uj))
elter = []
for k in range(hossz):
    a = regi[k] if k < len(regi) else ""
    b = uj[k] if k < len(uj) else ""
    if a != b:
        elter.append(k + 1)
print("Eltérő sorok:", elter)
""",
    ),
    (
        "A hosszabb fájl többletsorai kimaradnak.",
        """
def sorok(fajl):
    with open(fajl, encoding="utf-8-sig") as f:
        return [sor.rstrip() for sor in f]


regi = sorok("regi.txt")
uj = sorok("uj.txt")
hossz = min(len(regi), len(uj))
elter = []
for k in range(hossz):
    a = regi[k] if k < len(regi) else ""
    b = uj[k] if k < len(uj) else ""
    if a != b:
        elter.append(k + 1)
print("Eltérő sorok:", elter)
""",
    ),
    (
        "Csak a sorvége jelet veszi le, a sorvégi szóköz még eltérésnek látszik.",
        r"""
def sorok(fajl):
    with open(fajl, encoding="utf-8-sig") as f:
        return [sor.rstrip("\n") for sor in f]


regi = sorok("regi.txt")
uj = sorok("uj.txt")
hossz = max(len(regi), len(uj))
elter = []
for k in range(hossz):
    a = regi[k] if k < len(regi) else ""
    b = uj[k] if k < len(uj) else ""
    if a != b:
        elter.append(k + 1)
print("Eltérő sorok:", elter)
""",
    ),
]


def make(rng):
    return {"n": rng.randint(4, 6)}


def cases(rng, v):
    base = ["nev=Vár", "port=25565", f"jatekosok={rng.randint(8, 40)}", "nehezseg=közepes", "  pvp=nem", "mentes=5"][
        : v["n"]
    ]
    changed = list(base)
    changed[1] = "port=25570"
    changed[-1] += "0"
    indented = [*base[:2], " " + base[2], *base[3:]]
    return [
        {"files": {"regi.txt": "\n".join(base) + "\n", "uj.txt": "\r\n".join(changed) + "\r\n"}},
        {
            "files": {"regi.txt": "\n".join(base) + "\n", "uj.txt": "\n".join(base) + "\n"},
            "encodings": {"uj.txt": "utf-8-sig"},
        },
        {"files": {"regi.txt": "\r\n".join(base) + "\r\n", "uj.txt": "\n".join([*indented, "uj=1"])}},
        {"files": {"regi.txt": " \n".join(base) + "\n", "uj.txt": "\n".join(base[:-1]) + "\n"}},
        {"files": {"regi.txt": "", "uj.txt": "a\n\nb\n"}},
    ]
