TITLE = "Üzenet a kincsesládában"
CHAPTER = "F3"
OBJECTIVES = "F3.o2"

TASK = """
Egy kincskereső játék ládájában egy cédula van, rajta csupa 0 és 1. A játék szabálya: minden nyolcas csoport egy bájt, és a bájtok UTF-8 szöveget adnak. A cédula gyűrött, ezért a jelek között tetszőleges helyen szóköz lehet.

Írj egy `megfejt(jelek)` függvényt, amely a szöveget adja vissza. Ha a jelek száma nem osztható nyolccal, 0-n, 1-en és szóközön kívül más is van köztük, vagy a bájtok nem érvényes UTF-8 szöveget adnak, az eredmény `None`. Üres cédulára üres szöveg jár.

A program végén írd ki a megfejtést erre: `$jelek`
"""
SOLUTION = """
def megfejt(jelek):
    bitek = "".join(jelek.split())
    if len(bitek) % 8 != 0 or not all(jel in "01" for jel in bitek):
        return None
    adat = bytes([int(bitek[i : i + 8], 2) for i in range(0, len(bitek), 8)])
    szoveg = adat.decode("utf-8", errors="ignore")
    return szoveg if szoveg.encode("utf-8") == adat else None


print(megfejt("$jelek"))
"""
WHY = """
Három szint épül egymásra: bitekből bájt (8 jegy, kettes alap), bájtokból kódolt adat, abból szöveg. A szóközök helye nem számít, ezért előbb össze kell húzni a jeleket, és csak utána nyolcasával vágni.

A `chr` bájtonként csak ASCII-nál adna jó eredményt: az `ő` két bájtból áll, ezeket együtt kell dekódolni.
"""
MISTAKES = [
    (
        "Bájtonként chr-t használ, ezért az ékezetes betűkből két-két jel lesz.",
        """
def megfejt(jelek):
    bitek = "".join(jelek.split())
    if len(bitek) % 8 != 0 or not all(jel in "01" for jel in bitek):
        return None
    return "".join([chr(int(bitek[i : i + 8], 2)) for i in range(0, len(bitek), 8)])

print(megfejt("$jelek"))
""",
    ),
    (
        "A szóközöknél vágja a bájtokat, pedig azok helye véletlen.",
        """
def megfejt(jelek):
    csoportok = jelek.split()
    if any(len(csoport) != 8 for csoport in csoportok):
        return None
    adat = bytes([int(csoport, 2) for csoport in csoportok])
    return adat.decode("utf-8", errors="replace")

print(megfejt("$jelek"))
""",
    ),
    (
        "A hibás bájtokat csendben eldobja, és csonka szöveget ad None helyett.",
        """
def megfejt(jelek):
    bitek = "".join(jelek.split())
    if len(bitek) % 8 != 0 or not all(jel in "01" for jel in bitek):
        return None
    adat = bytes([int(bitek[i : i + 8], 2) for i in range(0, len(bitek), 8)])
    return adat.decode("utf-8", errors="ignore")

print(megfejt("$jelek"))
""",
    ),
]


def _bits(data, step):
    bits = "".join(f"{b:08b}" for b in data)
    return " ".join(bits[i : i + step] for i in range(0, len(bits), step))


def make(rng):
    word = rng.choice(["kút", "tető", "fűz", "híd"])
    return {"jelek": _bits(word.encode("utf-8"), rng.choice([5, 6, 7]))}


def cases(rng, v):
    notes = [
        v["jelek"],
        _bits("A régi hídnál, 5 €".encode(), rng.randint(5, 11)),
        _bits(b"Gyor", 8),
        _bits("ő".encode("cp1250"), 4),
        _bits("tető".encode()[:-1], 8),
        "0100 000",
        "0100000a",
        "",
    ]
    return [{"call": f"megfejt({n!r})"} for n in notes]
