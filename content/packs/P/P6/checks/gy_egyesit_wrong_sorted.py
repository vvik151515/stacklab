def egyesit(*listak):
    eredmeny = []
    for lista in listak:
        for nev in lista:
            if nev not in eredmeny:
                eredmeny.append(nev)
    return sorted(eredmeny)
