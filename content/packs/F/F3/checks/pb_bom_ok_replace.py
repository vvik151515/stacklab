def van_oszlop(adat, nev):
    return nev in adat.decode("utf-8").replace("\ufeff", "").split(";")
