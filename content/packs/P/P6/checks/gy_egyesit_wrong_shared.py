def egyesit(*listak):
    if not listak:
        return []
    eredmeny = listak[0]
    for lista in listak[1:]:
        for nev in lista:
            if nev not in eredmeny:
                eredmeny.append(nev)
    return eredmeny
