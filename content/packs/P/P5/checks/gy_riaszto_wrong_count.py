def lemezsor(nev, foglalt, meret, kuszob=90, figyelem=None):
    if meret == 0:
        return f"{nev}: nincs adat"
    szazalek = foglalt / meret * 100
    if szazalek >= kuszob:
        return f"{nev}: {szazalek:.1f}% RIASZTÁS"
    if figyelem is not None and szazalek >= figyelem:
        return f"{nev}: {szazalek:.1f}% FIGYELEM"
    return f"{nev}: {szazalek:.1f}%"


def riasztasok(*sorok):
    darab = 0
    for sor in sorok:
        if sor.endswith("RIASZTÁS"):
            darab += 1
        return darab
    return darab
