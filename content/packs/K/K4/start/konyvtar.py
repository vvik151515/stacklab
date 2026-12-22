folder.write(
    "dijak.py",
    '''"""Könyvtári késedelmi díj."""

NAPIDIJ = 50


def dij(napok):
    """A díj forintban; napok: hány nappal a határidő után hozták vissza."""
    if napok <= 0:
        return 0
    return napok * NAPIDIJ


def ertesito(nev, napok):
    """Egy sor az olvasónak."""
    if napok <= 0:
        return f"{nev}: nincs tartozás"
    return f"{nev}: {napok} nap késés, {napok * NAPIDIJ} Ft"
''',
)
folder.write(
    "program.py",
    '''from dijak import dij, ertesito

OLVASOK = {"Kiss Anna": 0, "Nagy Béla": 3, "Tóth Lili": 12}

for nev, napok in OLVASOK.items():
    print(ertesito(nev, napok))
print("összesen:", sum(dij(napok) for napok in OLVASOK.values()), "Ft")
''',
)
folder.write(
    "README.md",
    '''# Könyvtári díjak

Kiírja az olvasók késedelmi díját.

    python program.py
''',
)
folder.git("init", "-q")
folder.commit("Késedelmi díj és értesítő")
folder.write(
    "kovetelmeny.txt",
    '''Új szabályok a késedelmi díjhoz

1. Gyerekeknél a napi díj 20 Ft, mindenki másnál marad 50 Ft.
2. A díj senkinél nem lehet több 2000 Ft-nál.

A két függvény új alakja: dij(napok, gyerek=False) és
ertesito(nev, napok, gyerek=False). A régi hívások maradjanak érvényesek.
Az értesítő szövege nem változik, csak az összeg benne.
''',
)
folder.commit("Új szabályok a könyvtártól")
