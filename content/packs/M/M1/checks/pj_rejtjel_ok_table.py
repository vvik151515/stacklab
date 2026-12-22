ABC = "abcdefghijklmnopqrstuvwxyz"


def tisztit(szoveg):
    for jel in ".,!?":
        szoveg = szoveg.replace(jel, " ")
    return set(szoveg.lower().split())


def fejt(lap, mennyi):
    tabla = {}
    for hely, betu in enumerate(ABC):
        tabla[betu] = ABC[hely - mennyi]
        tabla[betu.upper()] = ABC[hely - mennyi].upper()
    return "".join([tabla.get(k, k) for k in lap])


levelek = set()
while True:
    sor = input()
    if sor == "":
        break
    levelek.update(tisztit(sor))
jo = osszes = 0
while True:
    lap = input()
    if lap == "":
        break
    osszes += 1
    legtobb, hol = 0, 0
    for mennyi in range(26):
        kozos = len(levelek & tisztit(fejt(lap, mennyi)))
        if kozos > legtobb:
            legtobb, hol = kozos, mennyi
    if legtobb < 3:
        print("Eltolás: ismeretlen")
        continue
    jo += 1
    print("Eltolás:", hol)
    print("Üzenet:", fejt(lap, hol))
print(f"Megfejtve: {jo}/{osszes}")
