TITLE = "Madárgyűrűk leolvasása"
CHAPTER = "F7"
OBJECTIVES = "F7.o3"

TASK = """
Madarászok telefonon küldik be a leolvasott gyűrűk kódját. Sok az elírás, ezért a program előbb az alakot ellenőrzi. Az előírás:

> ring = country number [ "/" sex ]
> country = 2ALPHA
> number = $keves*$sok DIGIT
> sex = "M" / "F"
>
> The country letters MUST be uppercase. Programs MUST accept the sex in lowercase, too.

A `$keves*$sok` jelentése: legalább $keves, legfeljebb $sok darab.

Írj egy `jo_gyuru(kod)` függvényt, amely `True`, ha a kód megfelel az előírásnak, különben `False`. Betűnek az angol ábécé betűi, számjegynek a `0`–`9` jelek számítanak.

A program végén írd ki az eredményt erre: `"$kod"`
"""
SOLUTION = """
BETUK = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def csak_ilyen(szoveg, jelek):
    return all(jel in jelek for jel in szoveg)


def jo_gyuru(kod):
    torzs, per, nem = kod.partition("/")
    if per and nem not in ("M", "F", "m", "f"):
        return False
    orszag, szam = torzs[:2], torzs[2:]
    if len(orszag) != 2 or not csak_ilyen(orszag, BETUK):
        return False
    return $keves <= len(szam) <= $sok and csak_ilyen(szam, "0123456789")


print(jo_gyuru("$kod"))
"""
WHY = """
Alulról felfelé olvasva az előírás négy egyszerű kérdés: két nagybetű, adott számú számjegy, és ha van perjel, utána pontosan egy betű.

Az elhagyható rész a legkényesebb. A `partition` középső eleme megmondja, volt-e perjel: ha volt, a nemet **kötelező** megadni, tehát a `HU12345/` hibás. Ha az üres szöveget is elfogadnád, a félig beírt kódok átcsúsznának.

A `"M"` a nyelvtanban önmagában is jelenti a kisbetűt; az ország betűit viszont az előírás mondata szigorítja. Ezért kell a nyelvtan mellett a mondatokat is elolvasni.
"""
MISTAKES = [
    (
        "Elfogadja a perjelet utána következő betű nélkül is.",
        """
def jo_gyuru(kod):
    torzs, per, nem = kod.partition("/")
    if nem not in ("", "M", "F", "m", "f"):
        return False
    if len(torzs) < 2 or not all(jel in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" for jel in torzs[:2]):
        return False
    szam = torzs[2:]
    return $keves <= len(szam) <= $sok and all(jel in "0123456789" for jel in szam)

print(jo_gyuru("$kod"))
""",
    ),
    (
        "A nemet csak nagybetűvel fogadja el.",
        """
def jo_gyuru(kod):
    torzs, per, nem = kod.partition("/")
    if per and nem not in ("M", "F"):
        return False
    if len(torzs) < 2 or not all(jel in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" for jel in torzs[:2]):
        return False
    szam = torzs[2:]
    return $keves <= len(szam) <= $sok and all(jel in "0123456789" for jel in szam)

print(jo_gyuru("$kod"))
""",
    ),
    (
        "A számjegyek számának nem nézi a felső határát.",
        """
def jo_gyuru(kod):
    torzs, per, nem = kod.partition("/")
    if per and nem not in ("M", "F", "m", "f"):
        return False
    if len(torzs) < 2 or not all(jel in "ABCDEFGHIJKLMNOPQRSTUVWXYZ" for jel in torzs[:2]):
        return False
    szam = torzs[2:]
    return len(szam) >= $keves and all(jel in "0123456789" for jel in szam)

print(jo_gyuru("$kod"))
""",
    ),
]


def make(rng):
    keves = rng.randint(3, 5)
    sok = keves + rng.randint(1, 2)
    szam = "".join(rng.choice("0123456789") for _ in range(rng.randint(keves, sok)))
    kod = rng.choice(["HU", "PL", "SK", "RO"]) + szam + rng.choice(["", "/M", "/f"])
    return {"keves": keves, "sok": sok, "kod": kod}


def cases(rng, v):
    few, many = v["keves"], v["sok"]
    codes = [
        v["kod"],
        "HU" + "7" * few,
        "HU" + "7" * many + "/m",
        "HU" + "7" * (few - 1),
        "HU" + "7" * (many + 1),
        "HU" + "7" * few + "/",
        "HU" + "7" * few + "/X",
        "HU" + "7" * few + "/MF",
        "hu" + "7" * few,
        "H" + "7" * few,
        "HUN" + "7" * few,
        "",
    ]
    return [{"call": f"jo_gyuru({code!r})"} for code in codes]
