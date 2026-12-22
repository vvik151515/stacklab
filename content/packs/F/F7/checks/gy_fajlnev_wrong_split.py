def szetvag(fajlnev):
    reszek = fajlnev.split(".")
    if len(reszek) == 1 or reszek[0] == "":
        return fajlnev, ""
    return reszek[0], reszek[-1]
