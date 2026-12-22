def hova(itt, ut):
    """Az útvonal célja, az aktuális mappából nézve."""
    mappak = itt.split("/")
    for resz in ut.split("/"):
        if resz == "..":
            mappak.pop()
        elif resz != ".":
            mappak.append(resz)
    return "/".join(mappak)

def terminal(fajlok, itt, sorok):
    """A parancsok válaszai, sorban."""
    valaszok = []
    for sor in sorok:
        szavak = sor.split()
        parancs = szavak[0]
        cel = hova(itt, szavak[-1])
        if parancs == "pwd":
            valaszok.append(itt)
        elif parancs == "cd" and any(fajl.startswith(cel + "/") for fajl in fajlok):
            itt = cel
            valaszok.append(itt)
        elif parancs == "cd":
            valaszok.append(f"nincs ilyen mappa: {cel}")
        elif parancs == "python" and cel in fajlok:
            valaszok.append(f"fut: {cel}")
        elif parancs == "python":
            valaszok.append(f"nincs ilyen fájl: {cel}")
        else:
            valaszok.append(f"ismeretlen parancs: {parancs}")
    return valaszok

FAJLOK = {"munka/bolt/ar.py", "munka/bolt/regi/ar.py", "munka/leiras.md"}
for valasz in terminal(FAJLOK, "munka", ["python ar.py", "cd bolt", "python ar.py", "cd ../polc", "pwd", "pyton ar.py"]):
    print(valasz)
