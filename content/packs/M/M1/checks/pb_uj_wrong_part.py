def allapot(naplo, allitas):
    for mondat in naplo:
        if allitas.strip().lower() in mondat.lower():
            return "igazolt"
    return "nincs rá forrás"
