JELEK = ".,;:!?()"


def tisztit(szo):
    return szo.strip(JELEK).lower()


def ismeretlenek(sorok, ismert):
    darab = {}
    for sor in sorok:
        for szo in sor.split():
            hossz = len(szo)
            szo = tisztit(szo)
            if hossz >= 3 and szo not in ismert:
                darab[szo] = darab.get(szo, 0) + 1
    return darab


ismert = {szo.lower() for szo in input().split()}
sorok = []
sor = input()
while sor != "":
    sorok.append(sor)
    sor = input()

darab = ismeretlenek(sorok, ismert)
if not darab:
    print("No unknown words")
elif len(darab) == 1:
    print("1 unknown word")
else:
    print(len(darab), "unknown words")
for szo, db in sorted(darab.items(), key=lambda par: (-par[1], par[0]))[:10]:
    print(szo, db)
