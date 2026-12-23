def csapatok(nevek, letszam):
    return [nevek[k : k + letszam] for k in range(0, len(nevek), letszam)]
