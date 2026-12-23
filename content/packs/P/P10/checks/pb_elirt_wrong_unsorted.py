def ismeretlen(alap, sajat):
    utak = []
    for kulcs, ertek in sajat.items():
        if kulcs not in alap:
            utak.append(kulcs)
        elif isinstance(ertek, dict) and isinstance(alap[kulcs], dict):
            for belso in ertek:
                if belso not in alap[kulcs]:
                    utak.append(f"{kulcs}.{belso}")
    return utak


ALAP = {"perc": 15, "alap": {"figyelem": 80, "kritikus": 90}}
print(ismeretlen(ALAP, {"prec": 5, "alap": {"kritkus": 95}}))
