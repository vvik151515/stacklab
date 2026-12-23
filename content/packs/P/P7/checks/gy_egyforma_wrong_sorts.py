def azonosak(tagsag):
    egyutt = {}
    for nev in sorted(tagsag):
        tagsag[nev].sort()
        egyutt.setdefault(tuple(sorted(set(tagsag[nev]))), []).append(nev)
    return [nevek for nevek in egyutt.values() if len(nevek) > 1]
