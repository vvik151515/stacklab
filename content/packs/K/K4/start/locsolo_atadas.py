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
folder.write(
    "teszt_locsolas.py",
    '''from locsolas import kesesek, mai

ESETEK = [
    (100, 102, [], {}),
    (100, 103, ["páfrány"], {}),
    (100, 106, ["páfrány"], {"páfrány": 3}),
    (100, 107, ["fikusz", "páfrány"], {"páfrány": 4}),
    (100, 113, ["fikusz", "páfrány"], {"fikusz": 6, "páfrány": 10}),
    (100, 114, ["fikusz", "kaktusz", "páfrány"], {"fikusz": 7, "páfrány": 11}),
]

for nap, ma, vart_mai, vart_keses in ESETEK:
    utoljara = {"fikusz": nap, "páfrány": nap, "kaktusz": nap}
    kapott = mai(utoljara, ma)
    assert kapott == vart_mai, f"{nap} -> {ma}: {vart_mai} kellene, de {kapott} lett"
    kapott = kesesek(utoljara, ma)
    assert kapott == vart_keses, f"{nap} -> {ma}: {vart_keses} kellene, de {kapott} lett"
print("rendben")
''',
)
folder.commit("Jellemző teszt a mostani működéshez")
folder.replace(
    "locsolas.py",
    '''def mai(utoljara, ma):
    """Akiknek ma jár víz. utoljara: név -> az utolsó locsolás napja."""
    return sorted(nev for nev, napok in NOVENYEK.items() if ma - utoljara[nev] >= napok)
''',
    '''def idokoz(nev, ma):
    """Hány naponta kell víz; ma: az év hányadik napja."""
    return NOVENYEK[nev]


def mai(utoljara, ma):
    """Akiknek ma jár víz. utoljara: név -> az utolsó locsolás napja."""
    return sorted(nev for nev in NOVENYEK if ma - utoljara[nev] >= idokoz(nev, ma))
''',
)
folder.replace(
    "locsolas.py",
    '''        nev: ma - utoljara[nev] - napok
        for nev, napok in NOVENYEK.items()
        if ma - utoljara[nev] > napok
''',
    '''        nev: ma - utoljara[nev] - idokoz(nev, ma)
        for nev in NOVENYEK
        if ma - utoljara[nev] > idokoz(nev, ma)
''',
)
folder.commit("Átalakítás: az időköz egy helyen dől el")
folder.replace(
    "teszt_locsolas.py",
    '''    (100, 114, ["fikusz", "kaktusz", "páfrány"], {"fikusz": 7, "páfrány": 11}),
''',
    '''    (100, 114, ["fikusz", "kaktusz", "páfrány"], {"fikusz": 7, "páfrány": 11}),
    (10, 15, [], {}),
    (10, 16, ["páfrány"], {}),
    (56, 59, [], {}),
    (57, 60, ["páfrány"], {}),
''',
)
folder.replace(
    "locsolas.py",
    '''    return NOVENYEK[nev]
''',
    '''    tel = ma <= 59 or ma >= 335
    return NOVENYEK[nev] * 2 if tel else NOVENYEK[nev]
''',
)
folder.commit("Télen kétszer akkora az időköz")
folder.replace(
    "teszt_locsolas.py",
    '''    (57, 60, ["páfrány"], {}),
''',
    '''    (57, 60, ["páfrány"], {}),
    (340, 10, ["fikusz", "kaktusz", "páfrány"], {"fikusz": 21, "páfrány": 29, "kaktusz": 7}),
''',
)
folder.replace(
    "locsolas.py",
    '''def mai(utoljara''',
    '''def eltelt(utolso, ma):
    """Hány nap telt el; az év végén újrakezdődik a számozás."""
    return (ma - utolso) % 365


def mai(utoljara''',
)
folder.replace(
    "locsolas.py",
    '''if ma - utoljara[nev] >= idokoz''',
    '''if eltelt(utoljara[nev], ma) >= idokoz''',
)
folder.replace(
    "locsolas.py",
    '''nev: ma - utoljara[nev] - idokoz''',
    '''nev: eltelt(utoljara[nev], ma) - idokoz''',
)
folder.replace(
    "locsolas.py",
    '''if ma - utoljara[nev] > idokoz''',
    '''if eltelt(utoljara[nev], ma) > idokoz''',
)
folder.commit("Javítás: év elején is jól számolja az eltelt napokat")
folder.write(
    "README.md",
    '''# Locsoló

Megmondja, melyik szobanövény kér ma vizet. Télen (december 1. és
február 28. között) kétszer akkora időközzel számol.

    python program.py

Az utolsó locsolások a `program.py` elején vannak, az év hányadik
napjaként. A tesztek:

    python teszt_locsolas.py

Ismert korlát: szökőévben február 28. után egy napot téved.
''',
)
folder.commit("A README leírja a tesztet és az ismert korlátot")
