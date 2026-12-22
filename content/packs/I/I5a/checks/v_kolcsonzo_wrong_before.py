def osszeg(orak, bicikli, tag=False):
    """A kölcsönzés ára forintban, vagy None, ha a darabszám nem megengedett."""
    if not 1 <= bicikli <= 6:
        return None
    ar = 900 * orak * bicikli
    levonas = 1000 if tag and not ar < 5000 else 0
    if orak >= 4:
        ar = ar * 80 // 100
    ar -= levonas
    return ar

print(osszeg(3, 1), osszeg(4, 1), osszeg(4, 2))
print(osszeg(4, 2, True), osszeg(2, 2, True), osszeg(0, 3, True))
print(osszeg(2, 6), osszeg(2, 7), osszeg(2, 0))
