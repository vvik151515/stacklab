folder.write(
    "hibanaplo.md",
    '''# Az eredménylista rossz sorrendje

## Tünet
A 9:58-as Béla a 10:02-es Anna mögött áll a listában.

## Előidézés
Két futó elég hozzá: "10:02" és "9:58". Mindig jelentkezik.

## Feltevések
- A lista csökkenő sorrendbe áll. Próba: 10:02 és 11:40. Eredmény: jó a sorrend. Elvetve.
- Az idők szövegként rendeződnek. Próba: 9:58 és 10:02. Eredmény: felcserélve. Igazolva.

## Ok
A szűrés után az idő még szöveg, és a "9" nagyobb, mint az "1".

## Javítás
Rendezés másodpercek szerint. Teszt: teszt_verseny.py, a két futóval.
''',
)
