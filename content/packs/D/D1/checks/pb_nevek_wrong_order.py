FOGLALT = {"random.py", "math.py", "statistics.py"}


def gond(nev):
    if not nev.isascii():
        return "ékezet"
    if " " in nev:
        return "szóköz"
    return "foglalt" if nev in FOGLALT else "rendben"
