def kedvezmenyes(ar, szazalek):
    if ar < 0 or not 0 <= szazalek <= 100:
        raise ValueError("hibás adat")
    return ar * (100 - szazalek) / 100
