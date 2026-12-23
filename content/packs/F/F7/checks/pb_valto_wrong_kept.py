def visszajaro(osszeg, ermek):
    parok = []
    for erme in ermek:
        darab, _ = divmod(osszeg, erme)
        if darab > 0:
            parok.append((erme, darab))
    return parok
