def elojeles(ertek, bitek):
    if ertek >= 128:
        return ertek - 2**bitek
    return ertek
