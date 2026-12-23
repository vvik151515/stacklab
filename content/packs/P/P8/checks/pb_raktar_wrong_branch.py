gyor = 0
pecs = 0
szeged = 0
with open("keszlet.txt", encoding="utf-8") as f:
    for sor in f:
        raktar, darab = sor.rstrip("\n").split(";")
        if raktar == "Győr":
            gyor += int(darab)
        elif raktar == "Pécs":
            pecs += int(darab)
        elif raktar == "Szeged":
            szeged += int(darab)
print("Győr:", gyor)
print("Pécs:", pecs)
if szeged:
    print("Szeged:", szeged)
print("Összesen:", gyor + pecs + szeged)
