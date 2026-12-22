def jo_alak(szoveg):
    torzs = szoveg.rstrip("!")
    ora, jel, perc = torzs.partition(":")
    return jel == ":" and all(len(r) == 2 and all(j in "0123456789" for j in r) for r in [ora, perc])


for proba in ["06:30", "06:30!", "6:30", "06:30!!"]:
    print(proba, jo_alak(proba))
