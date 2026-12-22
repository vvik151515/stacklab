def _rows():
    values = [round(-3 + (d * 7 % 11 - 5) * 0.8 - abs(h - 14) * 0.5 + (d * h) % 3 * 0.3, 1) for d in range(30) for h in range(24)]
    values[17 * 24 + 5] = -999
    values[24 * 24 : 25 * 24] = [-999] * 24
    return ["    " + ", ".join(map(str, values[i : i + 24])) + "," for i in range(0, 720, 24)]


folder.write("meresek.py", "MERESEK = [\n" + "\n".join(_rows()) + "\n]")
folder.write(
    "allomas.py",
    '''"""Napi átlagok az óránkénti mérésekből."""


def napi_atlagok(meresek):
    atlagok = []
    for kezdet in range(0, len(meresek), 24):
        nap = meresek[kezdet : kezdet + 24]
        atlagok.append(round(sum(nap) / len(nap), 1))
    return atlagok
''',
)
folder.write(
    "kimutatas.py",
    '''from allomas import napi_atlagok
from meresek import MERESEK

for nap, atlag in enumerate(napi_atlagok(MERESEK), 1):
    print(f"{nap:2}. nap: {atlag}")
''',
)
folder.write(
    "bejelentes.txt",
    '''A januári kimutatásról (python kimutatas.py):

A 18. nap átlaga lehetetlenül hideg, a 25. napé pedig egyszerűen nevetséges.
A többi nap rendben van, kézzel is utánaszámoltam kettőnek.

Úgy beszéltük meg, hogy ha egy óráról nincs mérés, azt az órát kihagyjuk az
átlagból. Ha egy napról egyáltalán nincs mérés, a nap helyén None álljon.
''',
)
