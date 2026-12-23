TITLE = "Kész az átnézés?"
CHAPTER = "E2a"
OBJECTIVES = "E2a.o4"

TASK = """
Egy nyílt forrású játék csapata csak akkor vesz át idegen kódot, ha az átnézés jegyzete teljes. Egy jegyzet szótár, négy kulccsal: `"követelmények"` (nevek listája), `"próbák"` (szótár: követelmény → `"zöld"` vagy `"piros"`), `"döntés"` és `"indok"` (szövegek).

Írj egy `hianyzik(atnezes)` függvényt, amely a gondok listáját adja, ebben a sorrendben:

- `"nincs leírva a kérés"`, ha nincs egyetlen követelmény sem;
- `"nincs próba: <követelmény>"` minden olyan követelményre, amelyhez nem tartozik próba;
- `"piros próba mellett nem fogadható el"`, ha a döntés `"elfogadom"`, de van piros próba;
- `"nincs indok"`, ha az indok üres, vagy csak szóközökből áll.

A teljes jegyzetre üres lista jár. A program végén írd ki az eredményt erre: `$atnezes`
"""
SOLUTION = """
def hianyzik(atnezes):
    gondok = []
    if len(atnezes["követelmények"]) == 0:
        gondok.append("nincs leírva a kérés")
    for nev in atnezes["követelmények"]:
        if nev not in atnezes["próbák"]:
            gondok.append(f"nincs próba: {nev}")
    if atnezes["döntés"] == "elfogadom" and "piros" in atnezes["próbák"].values():
        gondok.append("piros próba mellett nem fogadható el")
    if not atnezes["indok"].strip():
        gondok.append("nincs indok")
    return gondok


print(hianyzik($atnezes))
"""
WHY = """
A jegyzet azért kell, hogy a döntés később is megindokolható legyen. Ami hiányzik belőle, arra egy hónap múlva már senki nem emlékszik.

A piros próba önmagában nem gond: a „javítom” és az „elvetem” mellett éppen az a bizonyíték. Csak az elfogadással fér össze rosszul.

Egy jegyzetnek több hiánya is lehet, ezért minden vizsgálat külön `if`.
"""
MISTAKES = [
    (
        "Minden piros próbát gondnak vesz, pedig a „javítom” mellett az a bizonyíték.",
        """
def hianyzik(atnezes):
    gondok = []
    if len(atnezes["követelmények"]) == 0:
        gondok.append("nincs leírva a kérés")
    for nev in atnezes["követelmények"]:
        if nev not in atnezes["próbák"]:
            gondok.append(f"nincs próba: {nev}")
    if "piros" in atnezes["próbák"].values():
        gondok.append("piros próba mellett nem fogadható el")
    if not atnezes["indok"].strip():
        gondok.append("nincs indok")
    return gondok


print(hianyzik($atnezes))
""",
    ),
    (
        "Az első gondnál megáll.",
        """
def hianyzik(atnezes):
    gondok = []
    if len(atnezes["követelmények"]) == 0:
        gondok.append("nincs leírva a kérés")
    for nev in atnezes["követelmények"]:
        if nev not in atnezes["próbák"]:
            gondok.append(f"nincs próba: {nev}")
    if atnezes["döntés"] == "elfogadom" and "piros" in atnezes["próbák"].values():
        gondok.append("piros próba mellett nem fogadható el")
    if not atnezes["indok"].strip():
        gondok.append("nincs indok")
    return gondok[:1]


print(hianyzik($atnezes))
""",
    ),
    (
        "A csupa szóközből álló indokot elfogadja.",
        """
def hianyzik(atnezes):
    gondok = []
    if len(atnezes["követelmények"]) == 0:
        gondok.append("nincs leírva a kérés")
    for nev in atnezes["követelmények"]:
        if nev not in atnezes["próbák"]:
            gondok.append(f"nincs próba: {nev}")
    if atnezes["döntés"] == "elfogadom" and "piros" in atnezes["próbák"].values():
        gondok.append("piros próba mellett nem fogadható el")
    if not atnezes["indok"]:
        gondok.append("nincs indok")
    return gondok


print(hianyzik($atnezes))
""",
    ),
]

NEEDS = ["üres lista", "sorrend", "határ", "ékezetek", "sebesség"]


def make(rng):
    needs = rng.sample(NEEDS, 3)
    tests = {needs[0]: "zöld", needs[1]: "piros"}
    if rng.random() < 0.5:
        tests[needs[2]] = "zöld"
    decision = rng.choice(["elfogadom", "javítom"])
    return {
        "atnezes": {
            "követelmények": needs,
            "próbák": tests,
            "döntés": decision,
            "indok": rng.choice(["", "érthető és rövid"]),
        }
    }


def cases(rng, v):
    def note(needs, tests, decision="elfogadom", reason="jó"):
        return {"követelmények": needs, "próbák": tests, "döntés": decision, "indok": reason}

    notes = [
        v["atnezes"],
        note(["a"], {"a": "zöld"}),
        note([], {}, "elvetem"),
        note(["a", "b", "c"], {"b": "zöld"}),
        note(["a"], {"a": "piros"}),
        note(["a"], {"a": "piros"}, "javítom"),
        note(["a"], {"a": "zöld"}, "elfogadom", "   "),
        note(["b", "a"], {}, "elvetem", ""),
    ]
    return [{"call": f"hianyzik({n!r})"} for n in notes]
