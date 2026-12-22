def elfogad(valaszok):
    esetek = [
        (0, 500, 0),
        (1, 500, 500),
        (3, 500, 1500),
        (4, 500, 1500),
        (5, 500, 2000),
        (7, 500, 3000),
        (8, 500, 3000),
        (12, 490, 4410),
    ]
    jok = []
    for nev, fizetendo in valaszok.items():
        eredmenyek = [fizetendo(szal, ar) for szal, ar, vart in esetek]
        if eredmenyek == [vart for szal, ar, vart in esetek]:
            jok.append(nev)
    return jok


VALASZOK = {
    "első": lambda szal, ar: szal * ar - (ar if szal >= 4 else 0),
    "második": lambda szal, ar: (szal - szal // 4) * ar,
    "harmadik": lambda szal, ar: szal * ar * 0.75,
}
print(elfogad(VALASZOK))
