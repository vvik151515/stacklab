def ar(ora):
    if ora < 12:
        return 1800
    if ora < 18:
        return 2400
    if ora >= 16 and ora < 18:
        return 2000
    return 1500
