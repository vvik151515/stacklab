nevek = []
while True:
    nev = input("Név: ")
    nevek.append(nev)
    if nev == "":
        break

if len(nevek) == 0:
    print("Nincs jelentkező")
else:
    print("Jelentkezők:", len(nevek))
    print("Első:", nevek[0])
