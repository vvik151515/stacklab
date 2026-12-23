def helye(szoveg, jel):
    hely = szoveg.find(jel) + 1
    if hely == -1:
        return None
    return hely


szoveg = "web01"
hely = helye(szoveg, ".")
if hely is None:
    print("nincs benne")
else:
    print("helye:", hely)
