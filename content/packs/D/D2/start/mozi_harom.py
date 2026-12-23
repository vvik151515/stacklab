folder.write(
    "jegy.py",
    '''"""Mozijegyek ára."""

TELJES = 2400


def jegyar(kor):
    if kor < 6:
        return 0
    if kor < 18 or kor >= 65:
        return TELJES // 2
    return TELJES
''',
)
folder.write(
    "penztar.py",
    """from jegy import jegyar

print("Jegyek a mai vetítésre")
for kor in [5, 30]:
    print(kor, "évesen:", jegyar(kor), "Ft")
""",
)
folder.write(
    "teszt_jegy.py",
    """from jegy import jegyar

ESETEK = [(5, 0), (6, 1200), (17, 1200), (18, 2400), (64, 2400), (65, 1200)]

for kor, vart in ESETEK:
    kapott = jegyar(kor)
    assert kapott == vart, f"{kor} évesen {vart} kellene, de {kapott} lett"
print(len(ESETEK), "eset rendben")
""",
)
