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
    eredmeny = {}
    for nev in sorted(elteres):
        for csoport in elteres[nev]["hiányzik"]:
            eredmeny.setdefault(csoport, {"felvenni": [], "kivenni": []})["kivenni"].append(nev)
        for csoport in elteres[nev]["fölös"]:
            eredmeny.setdefault(csoport, {"felvenni": [], "kivenni": []})["felvenni"].append(nev)
    return eredmeny
