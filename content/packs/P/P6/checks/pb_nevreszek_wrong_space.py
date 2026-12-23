def nevreszek(nev):
    hely = nev.find(" ")
    return nev[:hely], nev[hely:]


vezetek, kereszt = nevreszek("Kovács Anna")
print(kereszt, vezetek)
