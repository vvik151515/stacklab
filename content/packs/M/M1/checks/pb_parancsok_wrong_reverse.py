def gyakori_parok(parancsok, hany):
    darabszam = {}
    for par in zip(parancsok, parancsok[1:]):
        darabszam[par] = darabszam.get(par, 0) + 1
    return sorted(darabszam.items(), key=lambda elem: (elem[1], elem[0]), reverse=True)[:hany]
