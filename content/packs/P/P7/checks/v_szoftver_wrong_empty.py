leltar = """pc01: openssl, putty, vedelem
pc02: vedelem
pc03: openssl
pc04:"""

def beolvas(szoveg):
    """Gép -> telepített szoftverek halmaza."""
    gepek = {}
    for sor in szoveg.split("\n"):
        nev, lista = sor.split(":", 1)
        gepek[nev.strip()] = {sz.strip() for sz in lista.split(",")}
    return gepek

def szoftverenkent(gepek):
    """Szoftver -> a gépek rendezett listája."""
    eredmeny = {}
    for nev in sorted(gepek):
        for szoftver in gepek[nev]:
            eredmeny.setdefault(szoftver, []).append(nev)
    return eredmeny

def hianyos(gepek, kotelezo):
    """Gép -> a hiányzó kötelező szoftverek, csak ahol hiányzik valami."""
    hiany = {nev: sorted(set(kotelezo).difference(van)) for nev, van in gepek.items()}
    return {nev: lista for nev, lista in hiany.items() if lista}

gepek = beolvas(leltar)
for szoftver, hol in sorted(szoftverenkent(gepek).items(), key=lambda par: (-len(par[1]), par[0])):
    print(f"{szoftver:<9}{len(hol)} gépen: {', '.join(hol)}")
for nev, lista in hianyos(gepek, ["vedelem"]).items():
    print(f"{nev}: hiányzik: {', '.join(lista)}")
