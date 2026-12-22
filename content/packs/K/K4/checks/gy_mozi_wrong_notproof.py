folder.replace(
    "teszt_jegyek.py",
    '''    (["diák"] * 6, 9000),
''',
    '''    (["diák"] * 6, 9000),
    (["diák"] * 4, 7200),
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
    '''    (["diák"] * 4, 7200),
''',
    '''    (["diák"] * 4, 7200),
    (["felnőtt"] * 5 + ["nyugdíjas"], 12000),
''',
)
folder.replace(
    "jegyek.py",
    '''[:-1]''',
    '''[1:]''',
)
folder.commit("Javítás: a legolcsóbb jegy marad ki, nem a legdrágább")
folder.replace(
    "teszt_jegyek.py",
    '''    (["diák"] * 6, 9000),
''',
    '''    (["diák"] * 6, 9000),
    (["diák"] * 5, 7200),
''',
)
folder.commit("Még egy eset")
