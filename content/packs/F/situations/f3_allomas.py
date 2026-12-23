TITLE = "Miért üres az állomás kijelzője?"
CHAPTER = "F3"
OBJECTIVES = "F3.o2"

TASK = """
Egy terepasztal vasútállomásán kis kijelző mutatja az állomás nevét. A kijelző számok sorát várja, és csak akkor ír ki bármit, ha minden stimmel:

- az első szám megmondja, hány **bájt** a szöveg;
- utána a szöveg bájtjai jönnek, UTF-8 kódolással;
- a legvégén egy ellenőrző szám áll: a szöveg bájtjainak összege, 256-tal osztva a maradék.

Írj egy `uzenet(nev)` függvényt, amely ezt a listát adja vissza. Üres névre `[0, 0]` az eredmény. A név legfeljebb 100 karakter.

A program végén írd ki a listát erre: `$nev`
"""
SOLUTION = """
def uzenet(nev):
    adat = list(nev.encode("utf-8"))
    return [len(adat)] + adat + [sum(adat) % 256]


print(uzenet("$nev"))
"""
WHY = """
Minden a kódolással kezdődik. Ha a nevet egyszer bájtokká alakítod, a három rész ugyanabból a listából jön: a hossza, maga a lista és az összege.

Az ékezetes állomásnév a jó próba. Az angol betűs nevekre a hibás változat is működik, mert ott a karakterek száma és a kódpontok értéke megegyezik a bájtokéval.
"""
MISTAKES = [
    (
        "A hossznál a karaktereket számoltad meg, a kijelző viszont bájtokat vár. Az ékezetes betű kettő.",
        """
def uzenet(nev):
    adat = list(nev.encode("utf-8"))
    return [len(nev)] + adat + [sum(adat) % 256]


print(uzenet("$nev"))
""",
    ),
    (
        "A kódpontokat küldted el, nem a bájtokat. Az ő kódpontja 337, ez egyetlen bájtban nem is fér el.",
        """
def uzenet(nev):
    adat = [ord(karakter) for karakter in nev]
    return [len(adat)] + adat + [sum(adat) % 256]


print(uzenet("$nev"))
""",
    ),
    (
        "Az ellenőrző szám a teljes összeg lett, pedig a 256-tal vett maradék kell, hogy elférjen egy bájtban.",
        """
def uzenet(nev):
    adat = list(nev.encode("utf-8"))
    return [len(adat)] + adat + [sum(adat)]


print(uzenet("$nev"))
""",
    ),
]

STATIONS = ["Győr", "Fűzfő", "Pécs", "Szőny", "Kőbánya", "Őrbottyán", "Tűzkő", "Bükkösd", "Hűvös", "Csömödér"]


def make(rng):
    return {"nev": rng.choice(STATIONS)}


def cases(rng, v):
    names = [v["nev"], "Eger", "", "Kis Öböl 2", *rng.sample(STATIONS, 3)]
    return [{"call": f"uzenet({name!r})"} for name in names]
