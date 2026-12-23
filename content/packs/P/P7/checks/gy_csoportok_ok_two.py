def felulvizsgal(kell, van):
    eredmeny = {}
    for nev in sorted(set(kell).union(van)):
        szukseges = set(kell.get(nev, []))
        tenyleges = set(van.get(nev, []))
        if szukseges != tenyleges:
            eredmeny[nev] = {
                "hiányzik": sorted(szukseges.difference(tenyleges)),
                "fölös": sorted(tenyleges.difference(szukseges)),
            }
    return eredmeny


def csoportonkent(elteres):
    csoportok = set()
    for adat in elteres.values():
        csoportok = csoportok.union(adat["hiányzik"], adat["fölös"])
    eredmeny = {}
    for csoport in csoportok:
        eredmeny[csoport] = {
            "felvenni": sorted([nev for nev in elteres if csoport in elteres[nev]["hiányzik"]]),
            "kivenni": sorted([nev for nev in elteres if csoport in elteres[nev]["fölös"]]),
        }
    return eredmeny
