TITLE = "Melyik fájl, melyik sor?"
CHAPTER = "D1"
OBJECTIVES = "D1.o2"

TASK = r"""
Egy iskolai szakkörben a tanár egy gombot szeretne: a diák bemásolja a hibaüzenetet, és a program megmondja, melyik fájl melyik sorát kell megnyitni.

Írj egy `hely(uzenet)` függvényt. Az üzenet egy szöveg, a sorait `\n` választja el.

- Ha van benne `File "…", line …` alakú sor, az eredmény egy tuple: a fájl neve (ami az idézőjelek között áll) és a sor száma egész számként. Ha több ilyen sor is van, az **utolsó** számít, mert a Python a hiba helyét írja legalulra. A szám után vessző és további szöveg is állhat.
- Ha nincs, a program el sem indult: az eredmény `None`.

A program végén írd ki, mit ad erre az üzenetre: `$uzenet`
"""
SOLUTION = """
def hely(uzenet):
    talalt = None
    for sor in uzenet.split("\\n"):
        if 'File "' in sor and '", line ' in sor:
            eleje, vege = sor.split('", line ')
            nev = eleje.split('File "')[1]
            szam = vege.split(",")[0]
            talalt = (nev, int(szam))
    return talalt


print(hely($uzenet))
"""
WHY = """
A hibaüzenet nem fal, hanem adat: rögzített alakja van, ezért program is el tudja olvasni. A fájl neve két idézőjel között áll, a sor száma a `line` szó után.

A ciklus minden találatnál felülírja a korábbit, így a végén magától az utolsó marad. Ez akkor számít, amikor az egyik függvény hívja a másikat: az üzenet a teljes hívási láncot felsorolja.

A `None` itt is külön válasz. Ha nincs ilyen sor, akkor a terminál vagy a fájlkeresés panaszkodik, és a program szövegében hiába keresnék a hibát.
"""
MISTAKES = [
    (
        "Az első ilyen sort adja vissza, nem az utolsót.",
        """
def hely(uzenet):
    for sor in uzenet.split("\\n"):
        if 'File "' in sor and '", line ' in sor:
            eleje, vege = sor.split('", line ')
            return eleje.split('File "')[1], int(vege.split(",")[0])
    return None

print(hely($uzenet))
""",
    ),
    (
        "A sor számát szövegként hagyja.",
        """
def hely(uzenet):
    talalt = None
    for sor in uzenet.split("\\n"):
        if 'File "' in sor and '", line ' in sor:
            eleje, vege = sor.split('", line ')
            talalt = (eleje.split('File "')[1], vege.split(",")[0])
    return talalt

print(hely($uzenet))
""",
    ),
]

FAJLOK = ["kviz.py", "naptar.py", "akasztofa.py", "receptek.py", "puska.py"]


def make(rng):
    a, b = rng.sample(FAJLOK, 2)
    m, n = rng.randint(3, 40), rng.randint(3, 40)
    sorok = [
        "Traceback (most recent call last):",
        f'  File "{a}", line {m}, in <module>',
        "    indul()",
        f'  File "{b}", line {n}, in indul',
        "    print(pont)",
        "NameError: name 'pont' is not defined",
    ]
    return {"uzenet": repr("\n".join(sorok))}


def cases(rng, v):
    one = '  File "leltar.py", line 7\n    print("kesz"\n         ^\nSyntaxError: \'(\' was never closed'
    two = '  File "a.py", line 12, in <module>\n  File "b.py", line 3, in szamol\nZeroDivisionError: division by zero'
    missing = "python: can't open file 'leltar.py': [Errno 2] No such file or directory"
    shell = "pyton : The term 'pyton' is not recognized as the name of a cmdlet"
    messages = [one, two, missing, shell, '  File "heti menu.py", line 104\nIndentationError: unexpected indent', ""]
    return [{"call": f"hely({v['uzenet']})"}] + [{"call": f"hely({text!r})"} for text in messages]
