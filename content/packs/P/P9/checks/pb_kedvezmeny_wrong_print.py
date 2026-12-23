def kedvezmenyes(ar, szazalek):
    if ar < 0 or not 0 <= szazalek <= 100:
        print("hibás adat", ar, szazalek)
    return ar * (100 - szazalek) / 100
