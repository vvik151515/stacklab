TITLE = "A leírás, amely elavult"
CHAPTER = "K4"
OBJECTIVES = "K4.o4"

TASK = """
Egy projekt README-jében minden parancs külön sorban, `python ` kezdettel áll, a leírása pedig `#` után, például: `python program.py  # a mai lista`. A programok közben átneveződtek, és újak is lettek.

Írj egy `elavult(sorok, fajlok)` függvényt. A `sorok` a README sorainak listája, a `fajlok` a mappában lévő fájlok neve egy listában. Az eredmény két lista egy párban:

1. azok a programok, amelyeket a README indítana, de nincsenek meg (a README sorrendjében, mindegyik egyszer);
2. azok a `.py` fájlok, amelyekről a README **egyetlen parancsa** sem szól (ábécérendben).

Írd ki az eredményt ezekre a sorokra: `$sorok`, és ezekre a fájlokra: `$fajlok`.
"""
SOLUTION = """
def elavult(sorok, fajlok):
    leirt = []
    for sor in sorok:
        szavak = sor.split("#")[0].split()
        if len(szavak) >= 2 and szavak[0] == "python" and szavak[1] not in leirt:
            leirt.append(szavak[1])
    hianyzo = [nev for nev in leirt if nev not in fajlok]
    leiratlan = sorted(nev for nev in fajlok if nev.endswith(".py") and nev not in leirt)
    return hianyzo, leiratlan


print(elavult($sorok, $fajlok))
"""
WHY = """
A két irány két különböző hiba. Az első miatt a leírás szerint haladó ember azonnal elakad. A második miatt nem tudja meg, hogy valami létezik.

A megjegyzést még a szavakra bontás előtt kell levágni, különben a `# python regi.py volt` sor is parancsnak látszana. A leírást tehát ugyanúgy pontosan kell olvasni, ahogy a gép olvasná.
"""
MISTAKES = [
    (
        "A megjegyzésben említett programot is leírtnak veszi.",
        """
def elavult(sorok, fajlok):
    leirt = []
    for sor in sorok:
        szavak = sor.replace("#", " ").split()
        for szo in szavak:
            if szo.endswith(".py") and "python" in szavak and szo not in leirt:
                leirt.append(szo)
    hianyzo = [nev for nev in leirt if nev not in fajlok]
    leiratlan = sorted(nev for nev in fajlok if nev.endswith(".py") and nev not in leirt)
    return hianyzo, leiratlan


print(elavult($sorok, $fajlok))
""",
    ),
    (
        "Ugyanazt a hiányzó programot többször is felsorolja.",
        """
def elavult(sorok, fajlok):
    leirt = []
    for sor in sorok:
        szavak = sor.split("#")[0].split()
        if len(szavak) >= 2 and szavak[0] == "python":
            leirt.append(szavak[1])
    hianyzo = [nev for nev in leirt if nev not in fajlok]
    leiratlan = sorted(nev for nev in fajlok if nev.endswith(".py") and nev not in leirt)
    return hianyzo, leiratlan


print(elavult($sorok, $fajlok))
""",
    ),
    (
        "A nem Python-fájlokat is számon kéri a leírástól.",
        """
def elavult(sorok, fajlok):
    leirt = []
    for sor in sorok:
        szavak = sor.split("#")[0].split()
        if len(szavak) >= 2 and szavak[0] == "python" and szavak[1] not in leirt:
            leirt.append(szavak[1])
    hianyzo = [nev for nev in leirt if nev not in fajlok]
    leiratlan = sorted(nev for nev in fajlok if nev not in leirt)
    return hianyzo, leiratlan


print(elavult($sorok, $fajlok))
""",
    ),
]


def make(rng):
    old, new, other = rng.sample(["lista", "jelentes", "beolvas", "naptar", "atlag", "export"], 3)
    lines = [f"python {old}.py  # a mai lista", f"python {other}.py"]
    return {"sorok": lines, "fajlok": ["README.md", f"{new}.py", f"{other}.py"]}


def cases(rng, v):
    rows = [
        (v["sorok"], v["fajlok"]),
        (["# python regi.py volt", "python uj.py # régen python regi.py", ""], ["uj.py", "regi.py", "adat.txt"]),
        (["  python a.py --napok 3", "python a.py", "python b.py"], ["c.py"]),
        (["pythonnal indul: a.py", "python"], ["a.py", "B.py"]),
        ([], []),
        (["python teszt.py"], ["teszt.py", "jegyzet.md"]),
    ]
    return [{"call": f"elavult({a!r}, {b!r})"} for a, b in rows]
