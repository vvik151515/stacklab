def azonosak(tagsag):
    egyutt = {}
    for nev in sorted(tagsag):
        egyutt.setdefault(tuple(sorted(tagsag[nev])), []).append(nev)
    return [nevek for nevek in egyutt.values() if len(nevek) > 1]
