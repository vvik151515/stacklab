def cserelendo(lanc, adat_mb, ora):
    if adat_mb / min(lanc.values()) / 3600 <= ora:
        return []
    return [min(lanc, key=lambda nev: lanc[nev])]
