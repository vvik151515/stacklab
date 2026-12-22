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
