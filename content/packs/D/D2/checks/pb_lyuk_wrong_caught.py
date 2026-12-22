def atcsuszik(esetek, valtozatok):
    nevek = []
    for nev, fuggveny in valtozatok.items():
        if not all(fuggveny(be) == vart for be, vart in esetek):
            nevek.append(nev)
    return sorted(nevek)


ROSSZ = {"mindig páros": lambda n: True, "a nulla kimarad": lambda n: n % 2 == 0 and n != 0}
print(atcsuszik([(2, True), (3, False)], ROSSZ))
