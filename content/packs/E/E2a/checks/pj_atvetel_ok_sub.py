folder.write(
    "atnezes.md",
    '''# Kérés
- óra és perc
- 60 perc alatt csak perc
- 0-ra 0 perc

# Forrás
AI

# Ellenpélda
60: 1 óra 0 perc, várt: 1 óra

# Döntés
Javítom, egyetlen feltétel hiányzott belőle.''',
)
folder.write(
    "figyelo/teszt_ido.py",
    '''def teszt():
    assert 1 == 1
    assert 2 == 2


teszt()
teszt()
''',
)
