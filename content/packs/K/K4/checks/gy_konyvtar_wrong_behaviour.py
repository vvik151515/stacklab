folder.write(
    "teszt_dijak.py",
    '''from dijak import dij, ertesito

for napok, vart in [(-1, 0), (0, 0), (1, 50), (12, 600)]:
    assert dij(napok) == vart, f"{napok} nap: {vart} kellene, de {dij(napok)} lett"
assert ertesito("Anna", 0) == "Anna: nincs tartozás"
assert ertesito("Anna", 3) == "Anna: 3 nap késés, 150 Ft"
''',
)
folder.commit("Jellemző teszt a díjakhoz")
folder.replace(
    "dijak.py",
    '''{napok * NAPIDIJ}''',
    '''{dij(napok)}''',
)
folder.replace(
    "dijak.py",
    '''    return napok * NAPIDIJ
''',
    '''    return min(napok * NAPIDIJ, 2000)
''',
)
folder.commit("Átalakítás: az értesítő a díjat a dij függvénytől kérdezi")
folder.write(
    "dijak.py",
    '''"""Könyvtári késedelmi díj."""

NAPIDIJ = 50
GYEREK_NAPIDIJ = 20
LEGFELJEBB = 2000


def dij(napok, gyerek=False):
    """A díj forintban; napok: hány nappal a határidő után hozták vissza."""
    if napok <= 0:
        return 0
    napi = GYEREK_NAPIDIJ if gyerek else NAPIDIJ
    return min(napok * napi, LEGFELJEBB)


def ertesito(nev, napok, gyerek=False):
    """Egy sor az olvasónak."""
    if napok <= 0:
        return f"{nev}: nincs tartozás"
    return f"{nev}: {napok} nap késés, {dij(napok, gyerek)} Ft"
''',
)
folder.write(
    "teszt_dijak.py",
    '''from dijak import dij, ertesito

for napok, vart in [(-1, 0), (0, 0), (1, 50), (12, 600), (39, 1950), (40, 2000), (60, 2000)]:
    assert dij(napok) == vart, f"{napok} nap: {vart} kellene, de {dij(napok)} lett"
assert ertesito("Anna", 0) == "Anna: nincs tartozás"
assert ertesito("Anna", 3) == "Anna: 3 nap késés, 150 Ft"
for napok, vart in [(0, 0), (3, 60), (99, 1980), (101, 2000)]:
    assert dij(napok, gyerek=True) == vart, f"{napok} nap, gyerek: {vart} kellene"
assert ertesito("Lili", 3, gyerek=True) == "Lili: 3 nap késés, 60 Ft"
''',
)
folder.commit("Gyerekeknek 20 Ft, és legfeljebb 2000 Ft")
