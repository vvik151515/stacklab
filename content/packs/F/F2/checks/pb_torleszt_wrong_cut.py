def napok(tartozas, reszlet):
    hatralek = int(tartozas * 100)
    lepes = int(reszlet * 100)
    nap = 0
    while hatralek > 0:
        hatralek -= lepes
        nap += 1
    return nap
