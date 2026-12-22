def rogzit(f, bemenetek):
    return [(bemenet, f(bemenet)) for bemenet in bemenetek]


def elteresek(f, rogzitett):
    return [(bemenet, f(bemenet), regi) for bemenet, regi in rogzitett if f(bemenet) != regi]


regi = lambda szal: szal * 500
uj = lambda szal: szal * 500 if szal < 10 else szal * 450
print(elteresek(uj, rogzit(regi, [0, 1, 9, 10, 11])))
