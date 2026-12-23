def mezok(sor):
    reszek = sor.strip().split(";")
    ora, perc = int(reszek[1]), int(reszek[2])
    if not 0 <= ora <= 23 or not 0 <= perc <= 59:
        raise ValueError("nincs ilyen időpont")
    return reszek[0], ora, perc
