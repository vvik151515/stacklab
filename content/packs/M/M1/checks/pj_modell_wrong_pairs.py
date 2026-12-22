import random

ZAROJEL = (".", "!", "?")
LEGHOSSZABB = 30


def darabol(szoveg):
    """Kisbetűs szavak; a négy írásjel önálló darab."""
    szoveg = szoveg.lower()
    for jel in ".,!?":
        szoveg = szoveg.replace(jel, f" {jel} ")
    return szoveg.split()


def tanit(mondatok):
    """Előző darab -> {következő darab: hányszor}. A mondatok kezdőjellel indulnak."""
    modell = {}
    for darabok in mondatok:
        for elozo, kovetkezo in zip(darabok, darabok[1:]):
            folytatasok = modell.setdefault(elozo, {})
            folytatasok[kovetkezo] = folytatasok.get(kovetkezo, 0) + 1
    return modell


def ir(modell):
    """Egy mondat kezdőjellel, legfeljebb LEGHOSSZABB darabbal."""
    darabok = ["<"]
    while darabok[-1] not in ZAROJEL and len(darabok) <= LEGHOSSZABB:
        folytatasok = modell[darabok[-1]]
        darabok += random.choices(list(folytatasok), weights=list(folytatasok.values()))
    return darabok


def folytatasok_szovege(modell, darab):
    """Például: sikeresen -> elindult 67% (2), lefutott 33% (1)"""
    folytatasok = modell.get(darab)
    if not folytatasok:
        return f"Nem tudom: {darab}"
    osszes = sum(folytatasok.values())
    sorrend = sorted(folytatasok, key=lambda d: -folytatasok[d])
    reszek = [f"{d} {100 * folytatasok[d] / osszes:.0f}% ({folytatasok[d]})" for d in sorrend]
    return f"{darab} -> {', '.join(reszek)}"


mondatok = []
sor = input("Mondat (üres: vége): ")
while sor.strip():
    darabok = ["<", *darabol(sor)]
    if darabok[-1] not in ZAROJEL:
        darabok.append(".")
    mondatok.append(darabok)
    sor = input("Mondat (üres: vége): ")

modell = tanit(mondatok)
szokincs = {darab for darabok in mondatok for darab in darabok[1:]}
print()
print("Mondatok:", len(mondatok))
print("Szókincs:", len(szokincs))
print("Szópárok:", sum([sum(folytatasok.values()) for folytatasok in modell.values()]))

keres = input("Kérés (üres: vége): ")
while keres.strip():
    print()
    reszek = keres.lower().split()
    if len(reszek) == 3 and reszek[0] in ("írj", "irj") and reszek[1].isdecimal() and reszek[2].isdecimal():
        random.seed(int(reszek[2]))
        if modell:
            for hanyadik in range(1, int(reszek[1]) + 1):
                uj = ir(modell)
                jelzes = "másolat" if uj in mondatok else "új"
                print(f"{hanyadik}. {' '.join(uj[1:])} [{jelzes}]")
    else:
        print(folytatasok_szovege(modell, darabol(keres)[-1]))
    keres = input("Kérés (üres: vége): ")
