TITLE = "Eltévedve a menüben"
CHAPTER = "D1"
OBJECTIVES = "D1.o1"

TASK = """
Egy nagyothalló nagymama tévéjéhez súgót készítesz: a program a gombnyomásokból megmondja, melyik menüpontban áll éppen, hogy telefonon is segíteni lehessen.

Írj egy `hol_all(lepesek)` függvényt. A tévé a `Főmenü` pontból indul. A `lepesek` a megnyomott gombok listája: a `"vissza"` eggyel kijjebb visz, a `"kezdőlap"` bárhonnan a főmenübe, minden más egy menüpont neve, amelybe belép. A főmenüben a `"vissza"` nem csinál semmit. Az eredmény a teljes út, ` > ` jelekkel: `Főmenü > Kép > Fényerő`.

A program végén írd ki, hol áll a nagymama ezek után: `$lepesek`
"""
SOLUTION = """
def hol_all(lepesek):
    ut = ["Főmenü"]
    for gomb in lepesek:
        if gomb == "kezdőlap":
            ut = ["Főmenü"]
        elif gomb == "vissza":
            if len(ut) > 1:
                ut.pop()
        else:
            ut.append(gomb)
    return " > ".join(ut)


print(hol_all($lepesek))
"""
WHY = """
A menü ugyanolyan fa, mint a mappáké: a `vissza` a `..`, a menüpont neve a belépés, a `kezdőlap` pedig egy teljes útvonal, amely bárhonnan ugyanoda visz.

A hely egyetlen lista, amelynek a vége változik. Minden lépés onnan indul, ahová az előző vitt, ezért ugyanaz a gomb más helyen mást jelent.

A főmenünél a lista nem ürülhet ki. Enélkül a feltétel nélkül a következő belépés gyökér nélküli utat adna, vagy a `pop` hibával állna le.
"""
MISTAKES = [
    (
        "A vissza gomb a főmenüből is kilép, ezért az út eleje elveszik, vagy hiba lesz.",
        """
def hol_all(lepesek):
    ut = ["Főmenü"]
    for gomb in lepesek:
        if gomb == "kezdőlap":
            ut = ["Főmenü"]
        elif gomb == "vissza":
            ut = ut[:-1]
        else:
            ut.append(gomb)
    return " > ".join(ut)

print(hol_all($lepesek))
""",
    ),
    (
        "A kezdőlap gombot is menüpontnak veszi.",
        """
def hol_all(lepesek):
    ut = ["Főmenü"]
    for gomb in lepesek:
        if gomb == "vissza":
            if len(ut) > 1:
                ut.pop()
        else:
            ut.append(gomb)
    return " > ".join(ut)

print(hol_all($lepesek))
""",
    ),
]

PONTOK = ["Kép", "Hang", "Csatornák", "Hálózat", "Nyelv", "Időzítő"]
BELSO = ["Fényerő", "Hangerő", "Keresés", "Jelszó", "Feliratok", "Kikapcsolás"]


def make(rng):
    a, b = rng.sample(PONTOK, 2)
    x, y = rng.sample(BELSO, 2)
    return {"lepesek": [a, x, "vissza", "vissza", "vissza", b, y]}


def cases(rng, v):
    groups = [
        v["lepesek"],
        [],
        ["vissza"],
        ["Kép", "Fényerő", "kezdőlap"],
        ["Kép", "Fényerő", "kezdőlap", "Hang"],
        ["Hang", "vissza", "vissza", "Kép"],
        ["Nyelv", "Feliratok", "vissza"],
    ]
    return [{"call": f"hol_all({steps!r})"} for steps in groups]
