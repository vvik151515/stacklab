TITLE = "Kérdőjeles levelek"
CHAPTER = "M1"
OBJECTIVES = "P4.o2 P6.o1 P7.o3 F3.o3 M1.o2"

TASK = """
Egy régi levelezés átmásolásakor minden ékezetes betű elveszett, és egy-egy kérdőjel került a helyére: a `késő` szóból `k?s?` lett. A veszteséget visszafordítani nem lehet, de ugyanattól az embertől vannak ép levelek is, tehát tudható, milyen szavakat használt, és milyen sorrendben.

A program előbb az ép leveleket kapja, soronként, üres sorig. Utána a sérült sorok jönnek, szintén üres sorig. Minden szó kisbetűs, írásjel nincs, és a szavakat egy szóköz választja el.

Minden sérült sorhoz egy kijavított sort kell kiírni, `JAVÍTVA: ` kezdettel. Egy kérdőjeles szó helyére olyan szó kerülhet, amely az ép levelekben szerepel, ugyanolyan hosszú, és a nem kérdőjeles betűi megegyeznek. Ha több ilyen szó van, az a jobb, amelyik az ép levelekben **gyakrabban állt közvetlenül az előző szó után**; az előző szónak már a kijavított alakja számít. Ha ez nem dönt (például mert a sor első szaváról van szó), a gyakoribb szó nyer, és ha az is egyforma, az, amelyik előbb fordult elő. Ha egyetlen szó sem illik, a sérült szó változatlan marad.

A legvégén ennyi álljon: `Pótolt szavak: 3, maradt: 1`.

Az első ép levél például ez: `$letter`
"""
SOLUTION = """
def illik(serult, szo):
    return len(serult) == len(szo) and all(a in ("?", b) for a, b in zip(serult, szo))


def javit(serult, elozo, darab, parok):
    jeloltek = [szo for szo in darab if illik(serult, szo)]
    if not jeloltek:
        return serult
    return max(jeloltek, key=lambda szo: (parok.get((elozo, szo), 0), darab[szo]))


darab = {}
parok = {}
sor = input("Ép levél: ")
while sor != "":
    szavak = sor.split()
    for szo in szavak:
        darab[szo] = darab.get(szo, 0) + 1
    for par in zip(szavak, szavak[1:]):
        parok[par] = parok.get(par, 0) + 1
    sor = input("Ép levél: ")

potolt = 0
maradt = 0
sor = input("Sérült sor: ")
while sor != "":
    kesz = []
    elozo = ""
    for szo in sor.split():
        if "?" in szo:
            szo = javit(szo, elozo, darab, parok)
            if "?" in szo:
                maradt += 1
            else:
                potolt += 1
        kesz.append(szo)
        elozo = szo
    print()
    print("JAVÍTVA:", " ".join(kesz))
    sor = input("Sérült sor: ")

print()
print(f"Pótolt szavak: {potolt}, maradt: {maradt}")
"""
WHY = """
A kérdőjelből nem derül ki, mi volt ott, ezért **máshonnan** kell tudás: az ép levelekből. Kétféle számlálás kell. Az egyik azt tudja, milyen szavak léteznek és milyen gyakran; a másik azt, melyik szó után melyik szokott jönni. Ez utóbbi egy szópármodell.

A választásnál két szempont van, fontossági sorrendben. Egy `(párok száma, darabszám)` tuple ezt egyetlen `max` hívással megoldja: a második szám csak akkor számít, ha az első egyenlő. Teljes egyenlőségnél a `max` az elsőt tartja meg, a szótár pedig az első előfordulás sorrendjét őrzi.

Az előző szónak a **javított** alakja kell, különben két egymás utáni sérült szónál a másodiknak nem volna mire támaszkodnia.

**Miről ismerhető fel legközelebb?** Ha hiányzó adatot kell pótolni, két kérdést tegyél fel: mi fér bele egyáltalán (kizárás), és ebből mi a legvalószínűbb a környezete alapján (rangsor). És jelezd, ha nincs jelölt: a pótolt adat mindig becslés, a kitalált adat viszont megtévesztés.
"""
HELP = [
    "Pótold kézzel: az ép levelekben „nagyon késő” és „nagyon kész” is volt. A sérült szó `k?s?`. Hány betűs? Melyik jöhet szóba? És mi történik, ha két azonos hosszúságú szó is illik?",
    "Két rész: az ép levelekből két számláló készül (szavak, illetve szomszédos szópárok); aztán minden sérült szóhoz jelölteket gyűjtesz, és közülük választasz. A jelöltek kiválasztását próbáld ki külön, néhány kézzel beírt szóval.",
    "Az illeszkedés: azonos hossz, és minden helyen kérdőjel vagy azonos betű (`zip`, `all`). A választáshoz a `max` kulcsa lehet tuple: előbb a pár darabszáma, utána a szóé. Az `elozo` változóba mindig a már kijavított szó kerüljön.",
]
_READ = """
def illik(s, w):
    return len(s) == len(w) and all(a in ("?", b) for a, b in zip(s, w))
darab, parok = {}, {}
sor = input()
while sor != "":
    t = sor.split()
    for w in t:
        darab[w] = darab.get(w, 0) + 1
    for p in zip(t, t[1:]):
        parok[p] = parok.get(p, 0) + 1
    sor = input()
jo = rossz = 0
sor = input()
while sor != "":
    kesz, elozo = [], ""
    for w in sor.split():
        eredeti = w
        if "?" in w:
            j = [x for x in darab if illik(w, x)]
            w = max(j, key=lambda x: (parok.get((elozo, x), 0), darab[x])) if j else w
            if j:
                jo += 1
            else:
                rossz += 1
        kesz.append(w)
        elozo = w
    print("JAVÍTVA:", " ".join(kesz))
    sor = input()
print(f"Pótolt szavak: {jo}, maradt: {rossz}")
"""
MISTAKES = [
    (
        "Mindig a leggyakoribb illő szót választja, az előző szót nem veszi figyelembe.",
        _READ.replace("(parok.get((elozo, x), 0), darab[x])", "darab[x]"),
    ),
    (
        "Az előző szónak a sérült alakját nézi, ezért két egymás utáni sérült szónál a második rosszul dől el.",
        _READ.replace("elozo = w\n    print", "elozo = eredeti\n    print"),
    ),
    (
        "Az első illő szót írja be, a gyakoriságot egyáltalán nem nézi.",
        _READ.replace("max(j, key=lambda x: (parok.get((elozo, x), 0), darab[x]))", "j[0]"),
    ),
    (
        "A szavak hosszát nem hasonlítja össze, ezért hosszabb szó is a sérült helyére kerülhet.",
        _READ.replace("len(s) == len(w) and all", "all"),
    ),
]


def make(rng):
    day = rng.choice(["hétfőn", "kedden", "szerdán", "csütörtökön", "pénteken"])
    one, two = rng.sample(["anna", "marci", "lili", "dani", "gergő", "hanna"], 2)
    return {"letter": f"{day} nagyon késő volt mire {one} és {two} hazaért"}


def _break(text):
    return "".join(["?" if c in "áéíóöőúüű" else c for c in text])


def cases(rng, v):
    letters = [
        v["letter"],
        "a kert most nagyon szép",
        "a körte is kész",
        "a kór ellen nincs szer",
        "a kör közepén ültünk",
        "a kör közepén tér van",
        "a tér túl nagy",
        "kék kór és kék kór és kék kór",
        "a tűr szót nem értem",
    ]
    hurt = [
        [_break("nagyon késő volt"), _break("a körte szép")],
        [_break("a kör közepén"), _break("kék kór"), _break("a kék kór")],
        [_break("a tér közepén")],
        [_break("új könyvet kértem"), "k?r"],
        [_break("nagyon tér"), "a mire volt"],
        [],
    ]
    out = [{"stdin": "\n".join([*letters, "", *h, ""]) + "\n"} for h in hurt]
    # csak a javított előző szó dönti el a másodikat
    chain = ["nagy őr és őr", "ő ült", "ő ült", "ő ült", "ő ült", "az úr áll", "az úr áll", "az őr ült ott", "az ár élt", "az ár élt", "az ár élt"]
    out.append({"stdin": "\n".join([*chain, "", "az ?r ?lt", "nagy ?r ?ll", "", ""]) + "\n"})
    return out
