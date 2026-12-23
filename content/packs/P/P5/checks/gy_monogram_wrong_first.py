def monogram(nev):
    nev = nev.strip()
    if not nev:
        return ""
    hely = nev.find(" ")
    if hely == -1:
        return nev[0].upper() + "."
    return nev[0].upper() + ". " + nev[hely:].strip()[0].upper() + "."
