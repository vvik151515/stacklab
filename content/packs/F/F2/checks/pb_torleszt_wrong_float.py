def napok(tartozas, reszlet):
    nap = 0
    while tartozas > 0:
        tartozas = tartozas - reszlet
        nap += 1
    return nap
