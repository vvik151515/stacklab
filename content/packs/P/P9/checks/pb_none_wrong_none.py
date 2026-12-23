def mezok(sor):
    try:
        nap, ora, perc = sor.strip().split(";")
        ora, perc = int(ora), int(perc)
    except ValueError:
        return None
    if not 0 <= ora <= 23 or not 0 <= perc <= 59:
        raise ValueError("nincs ilyen időpont")
    return nap, ora, perc
