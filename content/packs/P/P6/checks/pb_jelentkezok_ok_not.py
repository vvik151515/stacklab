nevek = []
nev = input("Név: ")
while nev != "":
    nevek.append(nev)
    nev = input("Név: ")
if not nevek:
    print("Nincs jelentkező")
else:
    print("Jelentkezők:", len(nevek))
    print("Első:", nevek[0])
