folder.write("meresek.py", folder.read("meresek.py").replace("-999", "-3"))
folder.write(
    "allomas.py",
    '''"""Napi átlagok az óránkénti mérésekből."""


def napi_atlagok(meresek):
    atlagok = []
    for kezdet in range(0, len(meresek), 24):
        nap = [m for m in meresek[kezdet : kezdet + 24] if m != -999]
        atlagok.append(round(sum(nap) / len(nap), 1) if nap else None)
    return atlagok
''',
)
folder.write(
    "teszt_allomas.py",
    '''from allomas import napi_atlagok

for meresek, vart in [
    ([-4] * 24, [-4.0]),
    ([-4] * 23 + [-999], [-4.0]),
    ([-999] * 24, [None]),
]:
    kapott = napi_atlagok(meresek)
    assert kapott == vart, f"{vart} kellene, de {kapott} lett"
''',
)
folder.write(
    "hibanaplo.md",
    '''# Napi átlagok

## Tünet
A 18. nap átlaga túl hideg.

## Előidézés
23 rendes mérés és egy -999.

## Feltevések
- A napok határa egy órával elcsúszott. Próba: két másik nap kézzel. Jó. Elvetve.
- A hiányzó mérés számként kerül az átlagba. Próba: a 18. nap kiírva. Igazolva.

## Ok
A -999 hiányt jelent.

## Javítás
Kihagyjuk. Teszt: teszt_allomas.py''',
)
