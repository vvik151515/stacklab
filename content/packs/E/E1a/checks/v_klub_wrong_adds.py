def eredmeny(sorok):
    """(film, összpont) párok, a győztes elöl."""
    pontok = {}
    for sor in sorok:
        nev, film, pont = sor.split(";")
        kulcs = nev.strip().lower(), film.strip()
        pontok[kulcs] = pontok.get(kulcs, 0) + int(pont)
    ossz = {}
    for (nev, film), pont in pontok.items():
        ossz[film] = ossz.get(film, 0) + pont
    return sorted(ossz.items(), key=lambda par: (-par[1], par[0]))

print(eredmeny(["Anna;Macskafogó;5", "Péter;Liliomfi;4", "Anna;Macskafogó;2", "péter;Liliomfi;2"]))
