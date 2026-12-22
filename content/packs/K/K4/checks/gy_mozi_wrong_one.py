folder.replace(
    "teszt_jegyek.py",
    '''    (["diák"] * 6, 9000),
''',
    '''    (["diák"] * 6, 9000),
    (["diák"] * 5, 7200),
''',
)
folder.replace(
    "teszt_jegyek.py",
    '''    (["diák"] * 5, 7200),
''',
    '''    (["diák"] * 5, 7200),
    (["felnőtt"] * 5 + ["nyugdíjas"], 12000),
''',
)
folder.replace(
    "jegyek.py",
    '''> 5''',
    '''>= 5''',
)
folder.replace(
    "jegyek.py",
    '''[:-1]''',
    '''[1:]''',
)
folder.commit("Javítás: a csoportkedvezmény")
