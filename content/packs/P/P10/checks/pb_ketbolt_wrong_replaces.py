ALAP = {"penznem": "Ft", "ar": {"kedvezmeny": 0, "kerekites": 5}}


def beallitas(sajat):
    kesz = dict(ALAP)
    for kulcs, ertek in sajat.items():
        if isinstance(ertek, dict):
            kesz[kulcs] = dict(ertek)
        else:
            kesz[kulcs] = ertek
    return kesz


gyor = beallitas({"ar": {"kedvezmeny": 10}})
pecs = beallitas({})
print("Győr:", gyor["ar"]["kedvezmeny"], "%")
print("Pécs:", pecs["ar"]["kedvezmeny"], "%")
