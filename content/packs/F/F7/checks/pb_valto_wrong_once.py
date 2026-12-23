def visszajaro(osszeg, ermek):
    parok = []
    for erme in ermek:
        if osszeg >= erme:
            parok.append((erme, 1))
            osszeg -= erme
    return parok
