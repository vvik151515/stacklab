ELFOGADHATO = 3


def visszatol(szoveg, eltolas):
    """A szöveg az eltolás visszafordítása után; csak a 26 angol betű változik."""
    kesz = ""
    for betu in szoveg:
        if "a" <= betu <= "z":
            betu = chr((ord(betu) - ord("a") - eltolas) % 26 + ord("a"))
        elif "A" <= betu <= "Z":
            betu = chr((ord(betu) - ord("A") - eltolas) % 26 + ord("A"))
        kesz += betu
    return kesz


def szavak(szoveg):
    """A különböző szavak, kisbetűvel, írásjelek nélkül."""
    return {szo.strip(".,!?") for szo in szoveg.lower().split()} - {""}


ismert = set()
sor = input("Olvasható levél (üres: vége): ")
while sor.strip():
    ismert |= szavak(sor)
    sor = input("Olvasható levél (üres: vége): ")

lapok = 0
megfejtve = 0
lap = input("Rejtjeles lap (üres: vége): ")
while lap.strip():
    lapok += 1
    pontok = [len(szavak(visszatol(lap, eltolas)) & ismert) for eltolas in range(26)]
    legjobb = ([k for k in range(26) if pontok[k] >= 3] or [0])[0]
    print()
    if pontok[legjobb] >= ELFOGADHATO:
        megfejtve += 1
        print("Eltolás:", legjobb)
        print("Üzenet:", visszatol(lap, legjobb))
    else:
        print("Eltolás: ismeretlen")
    lap = input("Rejtjeles lap (üres: vége): ")

print()
print(f"Megfejtve: {megfejtve}/{lapok}")
