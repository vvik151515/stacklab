def cserelendo(lanc, adat_mb, ora):
    kell = adat_mb / (ora * 3600)
    return [nev for nev in lanc if lanc[nev] <= kell]
