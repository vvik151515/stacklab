def nevreszek(nev):
    vezetek, kereszt = nev.split(" ", 1)
    return vezetek, kereszt


vezetek, kereszt = nevreszek("Kovács Anna")
print(kereszt, vezetek)
