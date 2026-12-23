def kedvezmenyes(ar, szazalek):
    if ar <= 0:
        raise ValueError(f"az ár legyen pozitív, ez jött: {ar}")
    if not 0 < szazalek < 100:
        raise ValueError(f"a kedvezmény 0 és 100 közé essen, ez jött: {szazalek}")
    return ar * (100 - szazalek) / 100
