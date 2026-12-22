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
    "teszt_ido.py",
    '''for a, b in [(1, 1), (2, 2), (0, 0)]:
    assert a == b
''',
)
