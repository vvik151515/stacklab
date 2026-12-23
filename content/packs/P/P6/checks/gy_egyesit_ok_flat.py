def egyesit(*listak):
    minden = [nev for lista in listak for nev in lista]
    return [nev for hely, nev in enumerate(minden) if nev not in minden[:hely]]
