def visszajaro(osszeg, ermek):
    parok = []
    for erme in ermek:
        darab = 0
        while osszeg >= erme:
            osszeg -= erme
            darab += 1
        if darab:
            parok.append((erme, darab))
    return parok
