osszes = 0
with open("regi_export.txt", encoding="cp1250") as be, open("varosok.txt", "w", encoding="cp1250") as ki:
    for sor in be:
        varos, darab = sor.rstrip("\n").split(";")
        osszes += int(darab)
        ki.write(varos + "\n")
print("Összesen:", osszes)
