def folosleges(esetek, valtozatok):
    nelkulozhetetlen = set()
    for fuggveny in valtozatok.values():
        leleplezi = [i for i, (be, vart) in enumerate(esetek) if fuggveny(be) != vart]
        if len(leleplezi) == 1:
            nelkulozhetetlen.add(leleplezi[0])
    return list({eset: 0 for i, eset in enumerate(esetek) if i not in nelkulozhetetlen})


ROSSZ = {"mindig páros": lambda n: True, "a nulla kimarad": lambda n: n % 2 == 0 and n != 0}
print(folosleges([(0, True), (2, True), (3, False)], ROSSZ))
