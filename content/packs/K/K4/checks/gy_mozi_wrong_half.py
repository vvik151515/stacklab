folder.replace(
    "teszt_jegyek.py",
    '''    (["diák"] * 6, 9000),
''',
    '''    (["diák"] * 6, 9000),
    (["diák"] * 5, 7200),
''',
)
folder.replace(
    "jegyek.py",
    '''> 5''',
    '''>= 5''',
)
folder.commit("Javítás: öt jegynél már jár a kedvezmény")
folder.replace(
    "teszt_jegyek.py",
    '''    (["diák"] * 6, 9000),
''',
    '''    (["diák"] * 6, 9000),
    (["nyugdíjas"] * 6, 7500),
''',
)
folder.replace(
    "jegyek.py",
    '''Mozijegyek ára''',
    '''A mozijegyek ára''',
)
folder.commit("Javítás: a legolcsóbb jegy marad ki, nem a legdrágább")
