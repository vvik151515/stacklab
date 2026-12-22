def elcsuszas(utolso, rossz):
    jo_oldal, rossz_oldal = 1, utolso
    while rossz_oldal - jo_oldal > 2:
        kozep = (jo_oldal + rossz_oldal) // 2
        if rossz(kozep):
            rossz_oldal = kozep
        else:
            jo_oldal = kozep
    return rossz_oldal


print(elcsuszas(1000, lambda oldal: oldal in range(618, 1001)))
