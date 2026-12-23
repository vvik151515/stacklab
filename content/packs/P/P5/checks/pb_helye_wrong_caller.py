def helye(szoveg, jel):
    hely = szoveg.find(jel)
    if hely == -1:
        return None
    return hely + 1


szoveg = "web01"
hely = helye(szoveg, ".")
print("helye:", hely)
