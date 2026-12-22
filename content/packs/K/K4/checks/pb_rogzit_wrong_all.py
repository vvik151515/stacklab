def rogzit(f, bemenetek):
    return [(bemenet, f(bemenet)) for bemenet in bemenetek]


def elteresek(f, rogzitett):
    return [(bemenet, regi, f(bemenet)) for bemenet, regi in rogzitett]


regi = lambda szal: szal * 500
uj = lambda szal: szal * 500 if szal < 10 else szal * 450
print(elteresek(uj, rogzit(regi, [0, 1, 9, 10, 11])))
