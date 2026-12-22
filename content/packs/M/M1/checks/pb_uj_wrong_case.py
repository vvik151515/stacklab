def allapot(naplo, allitas):
    ismert = {mondat.strip().lower() for mondat in naplo}
    return "igazolt" if allitas.strip() in ismert else "nincs rá forrás"


naplo = ["A mentés hibával leállt.", "A webszerver elindult."]
print(allapot(naplo, "a webszerver elindult. "))
print(allapot(naplo, "A mentés elindult."))
