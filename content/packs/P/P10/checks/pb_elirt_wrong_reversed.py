def ismeretlen(alap, sajat):
    utak = list(set(alap) - set(sajat))
    for kulcs in set(sajat) & set(alap):
        if isinstance(sajat[kulcs], dict) and isinstance(alap[kulcs], dict):
            for belso in set(sajat[kulcs]) - set(alap[kulcs]):
                utak.append(f"{kulcs}.{belso}")
    return sorted(utak)


ALAP = {"perc": 15, "alap": {"figyelem": 80, "kritikus": 90}}
print(ismeretlen(ALAP, {"prec": 5, "alap": {"kritkus": 95}}))
