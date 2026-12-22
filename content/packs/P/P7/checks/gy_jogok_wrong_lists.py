def felulvizsgal(kell, van):
    """Felhasználó -> {"hiányzik": [...], "fölös": [...]}, csak ahol eltérés van."""
    eredmeny = {}
    for nev in sorted(set(kell).union(van)):
        szukseges = set(kell.get(nev, []))
        tenyleges = set(van.get(nev, []))
        if kell.get(nev, []) != van.get(nev, []):
            eredmeny[nev] = {
                "hiányzik": sorted(szukseges.difference(tenyleges)),
                "fölös": sorted(tenyleges.difference(szukseges)),
            }
    return eredmeny


kell = {"anna": ["vpn", "pénzügy"], "bela": ["vpn"], "dani": ["vpn"]}
van = {"anna": ["vpn", "admin"], "bela": ["vpn"], "csilla": ["vpn", "admin"]}
for nev, adat in felulvizsgal(kell, van).items():
    print(nev, adat)
