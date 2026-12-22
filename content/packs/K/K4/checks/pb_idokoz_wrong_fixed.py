def napidij(napok):
    return 400


def dij(napok):
    return napok * napidij(1)


def ajanlat(napok):
    return f"{napok} nap: {dij(napok)} Ft"


print(dij(3), "|", ajanlat(3))
