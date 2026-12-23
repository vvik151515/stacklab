def kosarba(aru, kosar=None):
    if not kosar:
        kosar = []
    kosar.append(aru)
    return kosar


anna = kosarba("alma")
bela = kosarba("kenyér")
print("Béla:", bela)
