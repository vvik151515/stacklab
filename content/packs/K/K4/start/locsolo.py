folder.write(
    "locsolas.py",
    '''"""Melyik szobanövényt kell ma meglocsolni?"""

NOVENYEK = {"fikusz": 7, "páfrány": 3}


def mai(utoljara, ma):
    """Akiknek ma jár víz. utoljara: név -> az utolsó locsolás napja."""
    return sorted(nev for nev, napok in NOVENYEK.items() if ma - utoljara[nev] >= napok)


def kesesek(utoljara, ma):
    """Név -> hány napja vár."""
    return {
        nev: ma - utoljara[nev] - napok
        for nev, napok in NOVENYEK.items()
        if ma - utoljara[nev] > napok
    }
''',
)
folder.write(
    "program.py",
    '''from locsolas import kesesek, mai

UTOLJARA = {"fikusz": 40, "páfrány": 44}
MA = 48

print("Ma vizet kér:", ", ".join(mai(UTOLJARA, MA)) or "senki")
for nev, napok in kesesek(UTOLJARA, MA).items():
    print(f"{nev}: {napok} napja vár")
''',
)
folder.git("init", "-q")
folder.commit("Megmondja, ki kér ma vizet")
folder.write(
    "README.md",
    '''# Locsoló

Megmondja, melyik szobanövény kér ma vizet.

Indítás: python program.py
''',
)
folder.commit("Leírja az indítást")
folder.write(
    "locsolas.py",
    '''"""Melyik szobanövényt kell ma meglocsolni?"""

NOVENYEK = {"fikusz": 7, "páfrány": 3, "kaktusz": 14}


def mai(utoljara, ma):
    """Akiknek ma jár víz. utoljara: név -> az utolsó locsolás napja."""
    return sorted(nev for nev, napok in NOVENYEK.items() if ma - utoljara[nev] >= napok)


def kesesek(utoljara, ma):
    """Név -> hány napja vár."""
    return {
        nev: ma - utoljara[nev] - napok
        for nev, napok in NOVENYEK.items()
        if ma - utoljara[nev] > napok
    }
''',
)
folder.write(
    "program.py",
    '''from locsolas import kesesek, mai

UTOLJARA = {"fikusz": 40, "páfrány": 44, "kaktusz": 40}
MA = 48

print("Ma vizet kér:", ", ".join(mai(UTOLJARA, MA)) or "senki")
for nev, napok in kesesek(UTOLJARA, MA).items():
    print(f"{nev}: {napok} napja vár")
''',
)
folder.commit("Kaktusz a növények között")
