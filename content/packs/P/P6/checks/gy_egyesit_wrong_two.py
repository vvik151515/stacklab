def egyesit(egyik=(), masik=()):
    eredmeny = []
    for lista in (egyik, masik):
        for nev in lista:
            if nev not in eredmeny:
                eredmeny.append(nev)
    return eredmeny
