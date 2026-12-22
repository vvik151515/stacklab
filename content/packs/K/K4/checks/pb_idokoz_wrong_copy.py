def napidij(napok):
    return 400


def dij(napok):
    return napok * napidij(napok)


def ajanlat(napok):
    return f"{napok} nap: {napok * 400} Ft"


print(dij(3), "|", ajanlat(3))
