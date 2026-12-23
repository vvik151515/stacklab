def mezok(sor):
    nap, ora, perc = sor.strip().split(";")
    return nap, int(ora), int(perc)
