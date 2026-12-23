FOGLALT = {"random.py", "math.py", "statistics.py"}


def gond(nev):
    if " " in nev:
        return "szóköz"
    if nev in FOGLALT:
        return "foglalt"
    for karakter in nev:
        if ord(karakter) >= 128:
            return "ékezet"
        return "rendben"
