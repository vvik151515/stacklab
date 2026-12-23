def visszajaro(osszeg, ermek):
    parok = []
    for erme in ermek:
        darab, osszeg = divmod(osszeg, erme)
        parok.append((erme, darab))
    return parok
