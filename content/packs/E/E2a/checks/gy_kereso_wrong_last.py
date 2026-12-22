def keres(kapott, jo, general, probak):
    darab, legkisebb = 0, None
    for i in range(probak):
        bemenet = general(i)
        if kapott(list(bemenet)) != jo(list(bemenet)):
            darab += 1
            if legkisebb is None or len(bemenet) <= len(legkisebb):
                legkisebb = bemenet
    return darab, legkisebb


kapott = lambda szamok: sum(sorted(set(szamok))[-2:])
jo = lambda szamok: sum(sorted(szamok)[-2:])
print(keres(kapott, jo, lambda i: [i % 3, 5, i % 5][: 2 + i % 2], 30))
