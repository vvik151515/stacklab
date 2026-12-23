def nevreszek(nev):
    *elol, kereszt = nev.split()
    return " ".join(elol), kereszt


vezetek, kereszt = nevreszek("Kovács Anna")
print(kereszt, vezetek)
