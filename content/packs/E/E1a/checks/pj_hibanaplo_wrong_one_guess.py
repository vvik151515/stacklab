folder.write(
    "hibanaplo.md",
    '''# Üres lista

## Tünet
Nincs adat, mégis minden rendben.

## Előidézés
Üres lista.

## Feltevések
- Nincs mérés. Elvetve.

## Ok
Nem különbözteti meg.

## Javítás
Teszt: `teszt_allapot.py`.''',
)
folder.write(
    "teszt_allapot.py",
    '''assert 1 + 1 == 2
''',
)
