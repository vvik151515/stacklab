TITLE = "Rend a letöltések között"
CHAPTER = "P8"
OBJECTIVES = "P8.o4 P8.o6"

TASK = """
A `bejovo` mappában összevissza gyűlnek a jegyzetek. A fájlnév első része, az első `_` jelig, a téma: a `${t1}_lista.txt` témája `$t1`. Aláhúzás nélküli névnél a téma a teljes név, kiterjesztés nélkül.

Készíts minden `.txt` fájlról **másolatot** a `rendezett/<téma>/` mappába, változatlan névvel és tartalommal. A témák mappái még nem léteznek. Az eredeti maradjon a helyén. Fájlnév szerint rendezve írd ki, mi történt: `${t1}_lista.txt -> $t1`, a más kiterjesztésűeknél pedig: `kep.jpg kimaradt`.
"""
SOLUTION = """
from pathlib import Path

mappa = Path("bejovo")
for ut in sorted(mappa.iterdir()):
    tema = ut.stem.split("_")[0]
    if ut.suffix == ".txt":
        cel = Path("rendezett") / tema
        cel.mkdir(parents=True, exist_ok=True)
        (cel / ut.name).write_text(ut.read_text(encoding="utf-8"), encoding="utf-8")
        print(ut.name, "->", tema)
    else:
        print(ut.name, "kimaradt")
"""
WHY = """
A név részeit a `Path` adja: `suffix` a kiterjesztés, `stem` a név nélküle, `name` az egész. Mindhárom attribútum, zárójel nélkül. Az új helyet a `/` rakja össze.

A `write_text` a hiányzó mappát nem hozza létre, ezért előbb `mkdir` kell. A `parents=True` a `rendezett` mappát is elkészíti, az `exist_ok=True` pedig azért szükséges, mert egy témához több fájl is tartozhat.
"""
MISTAKES = [
    (
        "A témát a kiterjesztéssel együtt veszi, ezért az aláhúzás nélküli névből `terv.txt` nevű mappa lesz.",
        """
from pathlib import Path

mappa = Path("bejovo")
for ut in sorted(mappa.iterdir()):
    tema = ut.name.split("_")[0]
    if ut.suffix == ".txt":
        cel = Path("rendezett") / tema
        cel.mkdir(parents=True, exist_ok=True)
        (cel / ut.name).write_text(ut.read_text(encoding="utf-8"), encoding="utf-8")
        print(ut.name, "->", tema)
    else:
        print(ut.name, "kimaradt")
""",
    ),
    (
        "Minden fájlt közvetlenül a `rendezett` mappába tesz, téma nélkül.",
        """
from pathlib import Path

mappa = Path("bejovo")
for ut in sorted(mappa.iterdir()):
    tema = ut.stem.split("_")[0]
    if ut.suffix == ".txt":
        cel = Path("rendezett")
        cel.mkdir(parents=True, exist_ok=True)
        (cel / ut.name).write_text(ut.read_text(encoding="utf-8"), encoding="utf-8")
        print(ut.name, "->", tema)
    else:
        print(ut.name, "kimaradt")
""",
    ),
    (
        "Az eredetit is eltünteti a tartalmával: másolás után üresre írja.",
        """
from pathlib import Path

mappa = Path("bejovo")
for ut in sorted(mappa.iterdir()):
    tema = ut.stem.split("_")[0]
    if ut.suffix == ".txt":
        cel = Path("rendezett") / tema
        cel.mkdir(parents=True, exist_ok=True)
        (cel / ut.name).write_text(ut.read_text(encoding="utf-8"), encoding="utf-8")
        ut.write_text("", encoding="utf-8")
        print(ut.name, "->", tema)
    else:
        print(ut.name, "kimaradt")
""",
    ),
    (
        "Az utolsó aláhúzásig tartó részt veszi témának.",
        """
from pathlib import Path

mappa = Path("bejovo")
for ut in sorted(mappa.iterdir()):
    tema = ut.stem.rpartition("_")[0] or ut.stem
    if ut.suffix == ".txt":
        cel = Path("rendezett") / tema
        cel.mkdir(parents=True, exist_ok=True)
        (cel / ut.name).write_text(ut.read_text(encoding="utf-8"), encoding="utf-8")
        print(ut.name, "->", tema)
    else:
        print(ut.name, "kimaradt")
""",
    ),
]


def make(rng):
    t1, t2 = rng.sample(["munka", "suli", "kert", "sport", "utazas"], 2)
    return {"t1": t1, "t2": t2}


def cases(rng, v):
    a, b = v["t1"], v["t2"]

    def note():
        return "\n".join(rng.sample(["alma", "Géza 15:00", "3 db csavar", "fizetni!", "őszi terv"], 2)) + "\n"

    return [
        {
            "files": {
                f"bejovo/{a}_lista.txt": note(),
                f"bejovo/{b}_nagy_terv.txt": note(),
                f"bejovo/{a}_uj.txt": note(),
                "bejovo/kep.jpg": "x\n",
            }
        },
        {"files": {"bejovo/terv.txt": note(), f"bejovo/{b}_1.txt": note()}},
        {"files": {f"bejovo/{a}_adat.csv": "1;2\n", f"bejovo/{a}_x_y.txt": note()}},
        {"files": {f"bejovo/{b}.txt": note(), f"bejovo/{b}_2.txt": note(), "rendezett/regi.txt": "marad\n"}},
    ]
