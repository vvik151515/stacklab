def azonosak(tagsag):
    eredmeny = []
    kesz = set()
    for nev in sorted(tagsag):
        if nev in kesz:
            continue
        tarsak = [masik for masik in sorted(tagsag) if set(tagsag[masik]) == set(tagsag[nev])]
        kesz.update(tarsak)
        if len(tarsak) > 1:
            eredmeny.append(tarsak)
    return eredmeny
