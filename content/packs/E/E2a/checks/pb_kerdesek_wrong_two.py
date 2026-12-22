def kerdesek(valaszok, bemenetek):
    elterok = []
    for bemenet in bemenetek:
        eredmenyek = [valasz(bemenet) for valasz in valaszok]
        if eredmenyek[0] != eredmenyek[-1]:
            elterok.append(bemenet)
    return elterok


VALASZOK = [round, int, lambda atlag: int(atlag + 0.5)]
print(kerdesek(VALASZOK, [2.0, 2.4, 2.5, 2.6, 3.5]))
