while True:
    szoveg = input("Hány fő fér be? ").strip()
    if szoveg.isdecimal() and int(szoveg) >= 1:
        ferohely = int(szoveg)
        break
    print("Legalább 1 legyen, számmal.")

bent = 0
legtobb = 0
elutasitva = 0

while True:
    sor = input("> ").strip()
    if not sor:
        break
    jel = sor[0]
    szam = sor[1:]
    if (jel != "+" and jel != "-") or not szam.isdecimal() or int(szam) == 0:
        print("Nem értem:", sor)
        continue
    letszam = int(szam)
    if jel == "+" and bent + letszam > ferohely:
        elutasitva += letszam
        bent = ferohely
        print(f"MEGTELT, szabad hely: {ferohely - bent}")
    elif jel == "-" and letszam > bent:
        print(f"HIBÁS ADAT, bent: {bent}")
    else:
        if jel == "+":
            bent += letszam
        else:
            bent -= letszam
        if bent > legtobb:
            legtobb = bent
        print(f"Bent: {bent}")

print("Legtöbben egyszerre:", legtobb)
print(f"Elutasítva: {elutasitva} fő")
print("Bent maradt:", bent)
