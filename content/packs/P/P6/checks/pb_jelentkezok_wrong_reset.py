while True:
    nevek = []
    nev = input("Név: ")
    if nev == "":
        break
    nevek.append(nev)

if len(nevek) == 0:
    print("Nincs jelentkező")
else:
    print("Jelentkezők:", len(nevek))
    print("Első:", nevek[0])
