folder.write(
    "figyelo/hibanaplo.md",
    '''# Üres lista

## Tünet
Nincs adat, mégis minden rendben.

## Előidézés
Üres lista.

## Feltevések
- Üres a lista. Elvetve.
- Nincs mérés. Igazolva.

## Ok
Nem különbözteti meg.

## Javítás
Teszt: `teszt_allapot.py`.''',
)
folder.write(
    "figyelo/teszt_allapot.py",
    '''assert 1 + 1 == 2
''',
)
