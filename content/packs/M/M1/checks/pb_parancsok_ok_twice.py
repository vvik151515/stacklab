def gyakori_parok(parancsok, hany):
    parok = list(zip(parancsok, parancsok[1:]))
    rangsor = sorted(set(parok))
    rangsor.sort(key=parok.count, reverse=True)
    return [(par, parok.count(par)) for par in rangsor[:hany]]
