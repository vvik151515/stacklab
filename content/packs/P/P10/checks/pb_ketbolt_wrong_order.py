ALAP = {"penznem": "Ft", "ar": {"kedvezmeny": 0, "kerekites": 5}}


def beallitas(sajat):
    kesz = dict(ALAP)
    for kulcs, ertek in sajat.items():
        if isinstance(ertek, dict):
            kesz[kulcs].update(ertek)
        else:
            kesz[kulcs] = ertek
    return kesz


pecs = beallitas({})
gyor = beallitas({"ar": {"kedvezmeny": 10}})
print("Győr:", gyor["ar"]["kedvezmeny"], "%")
print("Pécs:", pecs["ar"]["kedvezmeny"], "%")
