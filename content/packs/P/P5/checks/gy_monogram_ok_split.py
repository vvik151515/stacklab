def monogram(nev):
    betuk = []
    for tag in nev.split():
        betuk.append(tag[0].upper() + ".")
    return " ".join(betuk)
