def azonosak(tagsag):
    egyutt = {}
    for nev in sorted(tagsag):
        kulcs = "|".join(sorted(set(tagsag[nev])))
        egyutt.setdefault(kulcs, []).append(nev)
    return [nevek for nevek in egyutt.values() if len(nevek) > 1]
