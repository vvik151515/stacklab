def foglaltsag(foglalt, meret):
    if meret == 0:
        return None
    return foglalt / meret * 100


def lemezsor(nev, foglalt, meret, kuszob=90):
    szazalek = foglaltsag(foglalt, meret)
    if szazalek is None:
        return f"{nev}: nincs adat"
    if szazalek > kuszob:
        return f"{nev}: {szazalek:.1f}% RIASZTÁS"
    return f"{nev}: {szazalek:.1f}%"


print(lemezsor("/", 365, 500))
print(lemezsor("/var", 95, 100))
print(lemezsor("/mnt/usb", 0, 0))
