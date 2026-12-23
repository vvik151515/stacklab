def azonosak(tagsag):
    egyutt = {}
    for nev in sorted(tagsag):
        egyutt.setdefault(tuple(sorted(set(tagsag[nev]))), []).append(nev)
    return list(egyutt.values())
