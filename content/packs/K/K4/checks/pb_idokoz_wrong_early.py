def napidij(napok):
    return 400 if napok < 7 else 300


def dij(napok):
    return napok * napidij(napok)


def ajanlat(napok):
    return f"{napok} nap: {dij(napok)} Ft"


print(dij(3), "|", ajanlat(3))
