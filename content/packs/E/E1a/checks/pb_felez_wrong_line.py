def elcsuszas(utolso, rossz):
    for oldal in range(1, utolso + 1):
        if rossz(oldal):
            return oldal


print(elcsuszas(1000, lambda oldal: oldal in range(618, 1001)))
