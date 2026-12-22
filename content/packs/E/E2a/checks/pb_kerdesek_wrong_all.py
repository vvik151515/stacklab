def kerdesek(valaszok, bemenetek):
    elterok = []
    for bemenet in bemenetek:
        eredmenyek = [valasz(bemenet) for valasz in valaszok]
        if all(eredmeny != eredmenyek[0] for eredmeny in eredmenyek):
            elterok.append(bemenet)
    return elterok


VALASZOK = [round, int, lambda atlag: int(atlag + 0.5)]
print(kerdesek(VALASZOK, [2.0, 2.4, 2.5, 2.6, 3.5]))
