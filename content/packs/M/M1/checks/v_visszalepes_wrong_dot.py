def tanit(mondatok, n):
    """Az előző n darab tuple-je -> {következő darab: hányszor}."""
    modell = {}
    for mondat in mondatok:
        darabok = ["<"] * n + mondat.split()
        for hely in range(n, len(darabok)):
            folytatasok = modell.setdefault(tuple(darabok[hely - n : hely]), {})
            folytatasok[darabok[hely]] = folytatasok.get(darabok[hely], 0) + 1
    return modell

def josol(ketto, egy, elozmeny):
    """Két szóból; ha az ismeretlen, egyből; ha az is, None."""
    folytatasok = ketto.get(tuple(elozmeny[-2:])) or egy.get(tuple(elozmeny[-1:]))
    return max(folytatasok, key=folytatasok.get) if folytatasok else None

def talalatok(ketto, egy, mondatok):
    """Hány darabot talál el a jóslás?"""
    db = 0
    for mondat in mondatok:
        darabok = ["<", "<", *mondat.split()]
        db += sum([josol(ketto, egy, darabok[:hely]) == darabok[hely] for hely in range(2, len(darabok) - 1)])
    return db

TANITO = [
    "a mentés sikeresen lefutott .", "a mentés hibával leállt .", "a webszerver sikeresen elindult .",
    "a webszerver hibával leállt .", "az adatbázis sikeresen elindult .", "az adatbázis lassan válaszol .",
    "éjjel az adatbázis sikeresen elindult .", "ma a webszerver hibával leállt .", "ma a mentés hibával leállt .",
]
FELRETETT = [
    "éjjel a mentés sikeresen lefutott .", "ma a webszerver sikeresen elindult .",
    "a levelező sikeresen elindult .", "éjjel a levelező hibával leállt .",
]
ketto, egy = tanit(TANITO, 2), tanit(TANITO, 1)
print("közösen:", talalatok(ketto, egy, FELRETETT))
print(josol(ketto, egy, ["a", "mentés", "sikeresen"]), josol(ketto, egy, ["a", "levelező", "sikeresen"]))
print(josol(ketto, egy, ["a", "levelező"]))
