TITLE = "Poggyászcímke a légitársaság előírása szerint"
CHAPTER = "F7"
OBJECTIVES = "F7.o3"

TASK = """
Egy légitársaság ezt az előírást küldte a poggyászcímkékről:

> **1.** A címkének pontosan 10 jelből KELL állnia.
> **2.** Az első két jel a légitársaság kódja: `$kod`. Ettől eltérni TILOS.
> **3.** A többi nyolc jel mindegyikének számjegynek KELL lennie.
> **4.** Az utolsó számjegy ellenőrző szám. Az előtte álló hét számjegy összegét el kell osztani ezzel: $oszto. A maradéknak KELL itt állnia.
> **5.** A harmadik jel AJÁNLOTTAN nem nulla.

Írj egy `cimke(szoveg)` függvényt. Adja vissza az **első** megsértett kötelező pont számát (`1`–`4`). Ha minden kötelező pont teljesül, de az ajánlás nem, adjon `5`-öt, különben `0`-t.

A program végén írd ki az eredményt erre a címkére: `"$cimke"`
"""
SOLUTION = """
def cimke(szoveg):
    if len(szoveg) != 10:
        return 1
    if not szoveg.startswith("$kod"):
        return 2
    szam = szoveg[2:]
    if not all(jel in "0123456789" for jel in szam):
        return 3
    if sum(int(jel) for jel in szam[:7]) % $oszto != int(szam[7]):
        return 4
    if szam[0] == "0":
        return 5
    return 0


print(cimke("$cimke"))
"""
WHY = """
Az előírás minden pontja egy feltétel lett, ugyanabban a sorrendben. Ez nem csak rendezettség: a 4. pont számolása csak akkor lehetséges, ha a 3. már teljesült, különben az `int` hibát adna.

Az ajánlás a kötelező pontok **után** áll. Ha előrébb kerül, egy hibás ellenőrző számú, nullával kezdődő címke „csak ajánlás” eredményt kapna, és a hiba rejtve maradna.

Az ellenőrző szám azért van a címkén, hogy egy elütött számjegy kiderüljön. A saját programod próbájához is ez a legjobb eset: egy jó címke, amelyben egyetlen számjegyet megváltoztatsz.
"""
MISTAKES = [
    (
        "Az ajánlást a kötelező pontok elé tette, így a hibás ellenőrző szám rejtve marad.",
        """
def cimke(szoveg):
    if len(szoveg) != 10:
        return 1
    if not szoveg.startswith("$kod"):
        return 2
    szam = szoveg[2:]
    if not all(jel in "0123456789" for jel in szam):
        return 3
    if szam[0] == "0":
        return 5
    if sum(int(jel) for jel in szam[:7]) % $oszto != int(szam[7]):
        return 4
    return 0

print(cimke("$cimke"))
""",
    ),
    (
        "Az ellenőrző számot is beleszámolja az összegbe.",
        """
def cimke(szoveg):
    if len(szoveg) != 10:
        return 1
    if not szoveg.startswith("$kod"):
        return 2
    szam = szoveg[2:]
    if not all(jel in "0123456789" for jel in szam):
        return 3
    if sum(int(jel) for jel in szam) % $oszto != int(szam[7]):
        return 4
    if szam[0] == "0":
        return 5
    return 0

print(cimke("$cimke"))
""",
    ),
    (
        "Az ajánlás megsértését nem jelzi, pedig a feladat külön értéket kér rá.",
        """
def cimke(szoveg):
    if len(szoveg) != 10:
        return 1
    if not szoveg.startswith("$kod"):
        return 2
    szam = szoveg[2:]
    if not all(jel in "0123456789" for jel in szam):
        return 3
    if sum(int(jel) for jel in szam[:7]) % $oszto != int(szam[7]):
        return 4
    return 0

print(cimke("$cimke"))
""",
    ),
]


def _label(rng, code, divisor, first=None):
    digits = [rng.randint(1, 9) if first is None else first] + [rng.randint(1, 8) for _ in range(6)]
    return code + "".join(str(d) for d in digits) + str(sum(digits) % divisor)


def make(rng):
    code = "".join(rng.sample("ABCDEFGHKLMNPRSTVZ", 2))
    divisor = rng.choice([7, 9])
    return {"kod": code, "oszto": divisor, "cimke": _label(rng, code, divisor)}


def cases(rng, v):
    code, divisor, good = v["kod"], v["oszto"], v["cimke"]
    zero = _label(rng, code, divisor, first=0)
    changed = lambda text: text[:-1] + str((int(text[-1]) + 1) % divisor)  # noqa: E731 - one short helper
    labels = [good, zero, changed(good), changed(zero), good[:-1], good.lower(), good[:5] + "x" + good[6:], "", good + "1"]
    return [{"call": f"cimke({text!r})"} for text in labels]
