def eros(jelszo, nev):
    if len(jelszo) <= 12:
        return False
    if jelszo.isdecimal() or not any(jel.isdecimal() for jel in jelszo):
        return False
    return nev.lower() not in jelszo.lower()


def teszt(eros):
    esetek = [
        ("abcdefghijkl1", "Anna", True),
        ("abcdefghij1", "Anna", False),
        ("abcdefghijkl", "Anna", False),
        ("123456789012", "Anna", False),
        ("123456-789012", "Anna", True),
        ("2024-anna-jelszava", "Anna", False),
        ("2024-Anna-jelszava", "Anna", False),
    ]
    for jelszo, nev, vart in esetek:
        kapott = eros(jelszo, nev)
        assert kapott == vart, f"{jelszo!r}, {nev}: {vart} kellene, de {kapott} lett"


teszt(eros)
print("rendben")
