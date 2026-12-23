def elojeles(ertek, bitek):
    if ertek > 2 ** (bitek - 1):
        return ertek - 2**bitek
    return ertek
