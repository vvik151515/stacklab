def ismeretlen(alap, sajat):
    utak = list(set(sajat) - set(alap))
    for kulcs in set(sajat) & set(alap):
        if isinstance(alap[kulcs], dict):
            for belso in set(sajat[kulcs]) - set(alap[kulcs]):
                utak.append(f"{kulcs}.{belso}")
    return sorted(utak)


ALAP = {"perc": 15, "alap": {"figyelem": 80, "kritikus": 90}}
print(ismeretlen(ALAP, {"prec": 5, "alap": {"kritkus": 95}}))
