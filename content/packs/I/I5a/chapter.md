---
id: I5a
title: "Műszaki angol I: hibaüzenetek és dokumentáció"
title_en: "Technical English I: error messages and documentation"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Egy angol hibaüzenetből pontosan megmondod, ki mit várt, mit kapott helyette, és hol.", competency: english-technical}
  - {id: o2, text: "A határokat és feltételeket kifejező szavakat (at least, at most, up to, unless, otherwise, if omitted) pontosan kódra fordítod.", competency: english-technical}
  - {id: o3, text: "Egy angol leírás mondataiból megmondod, mit tesz a program különleges esetben: mit hagy ki, mit ad vissza, mit hagy változatlanul.", competency: english-technical}
  - {id: o4, text: "Rövid, pontos angol mondatot írsz: üzenetet helyes egyes és többes számmal, hibajelentést és nevet.", competency: english-technical}
terms: [hibaüzenet, operandus, literál, inkluzív, exkluzív, alapértelmezés, szenvedő szerkezet, főnévlánc, hibajelentés]
exempt: {}
---

# Műszaki angol I: hibaüzenetek és dokumentáció

A műszaki angol nem irodalmi angol. Kevés szóból, rövid mondatokból és néhány tucat visszatérő fordulatból áll. Ezért gyorsan tanulható, akkor is, ha a nyelvtanból nem vagy erős. Egy dolgot viszont nem bocsát meg: a **pontatlan** olvasást. Az *up to 5* és a *fewer than 5* között egyetlen darab a különbség, és a programod éppen ott fog elromlani.

Ebben a fejezetben nem szólistát magolsz. Angol mondatokból írsz programot, és az ellenőrzés megmutatja, pontosan értetted-e.

:::prereq chapter=F7
A [13. fejezetből](chapter:F7): a szignatúra olvasása, a `partition` művelet, a MUST és a SHOULD különbsége, és az a szokás, hogy a leírást egy kísérlet követi.
:::

## A hibaüzenet egy mondat

Aki megijed egy hibától, becsukja az ablakot. Pedig a [[hibaüzenet]] segíteni akar: megmondja, mi történt. Nézzünk meg hatot:

```terminal id=t1 level=1
> python -c "int('12a')"
…
ValueError: invalid literal for int() with base 10: '12a'
> python -c "'ár: ' + 1490"
…
TypeError: can only concatenate str (not "int") to str
> python -c "[3, 5][2]"
…
IndexError: list index out of range
> python -c "max(3, 'a')"
…
TypeError: '>' not supported between instances of 'str' and 'int'
> python -c "round()"
…
TypeError: round() missing required argument 'number' (pos 1)
> python -c "print(ar)"
…
NameError: name 'ar' is not defined
```

:::explain for=t1
- L1: *Érvénytelen számleírás az int() számára, tízes alapon: '12a'.* A `12a` nem szám.
- L4: *Szöveghez csak szöveget lehet hozzáfűzni (és nem int típust).* Az összeadás két oldala nem illik össze.
- L7: *A lista indexe a tartományon kívül esik.* Két elem van, a harmadikat kértük.
- L10: *A '>' nem támogatott 'str' és 'int' között.* A `max` belül összehasonlít, ezért panaszkodik a `>` jelre, pedig te nem írtál ilyet.
- L13: *Hiányzik a kötelező 'number' argumentum (1. hely).*
- L16: *Az 'ar' név nincs meghatározva.* Elgépelés, vagy a változó később készülne el.
:::

Mindegyik utolsó sora ugyanúgy épül fel: **a hiba fajtája**, kettőspont, **mi történt**. Elölről hátrafelé haladva egyre részletesebb.

:::claim id=c-utolso
A hibaüzenet utolsó sora mondja meg, mi történt.
:::

Két fajtát sokan összekevernek, pedig a leírásuk pontosan elválasztja őket:

| Fajta | Az eredeti leírás | Magyarul | Példa |
| --- | --- | --- | --- |
| `TypeError` | *applied to an object of inappropriate type* | nem megfelelő **típusra** alkalmazták | `len(5)` |
| `ValueError` | *has the right type but an inappropriate value* | jó típus, de nem megfelelő **érték** | `int("12a")` |

:::claim id=c-value
`ValueError` akkor keletkezik, ha az argumentum típusa jó, de az értéke nem megfelelő.
:::

A részletek ugyanabból a kevés szóból állnak. Ezeket érdemes megjegyezni, mert száz üzenetből kilencvenben szerepelnek:

| Szó | Jelentés | Így találkozol vele |
| --- | --- | --- |
| expected … got … | várt … kapott … | *expected 2 arguments, got 3* |
| missing | hiányzó | *missing required argument* |
| required | kötelező | *required argument 'number'* |
| unexpected | váratlan, nem várt | *unexpected keyword argument* |
| invalid | érvénytelen | *invalid syntax* |
| not supported | nem támogatott | *not supported between instances of* |
| out of range | tartományon kívüli | *list index out of range* |
| not defined | nincs meghatározva | *name 'ar' is not defined* |
| was never closed | nem lett lezárva | *'(' was never closed* |
| no such file | nincs ilyen fájl | *No such file or directory* |

:::concept id=fo-uzenet title="Ki, mit várt, mit kapott?"
**Milyen problémát old meg?** Egy szóról szóra lefordított üzenet gyakran értelmetlen. A program viszont mindig ugyanazokra a kérdésekre felel, csak ki kell keresni a válaszokat.

**Hogyan működik?** Négy kérdést teszel fel. **Milyen fajta?** A kettőspont előtti szó. **Ki panaszkodik?** A függvény vagy művelet neve az üzenetben. **Mit várt?** Az *expected*, *required*, *must be* után. **Mit kapott?** A *got*, *not* vagy az idézőjelek között. Nem mindig van meg mind a négy.

**Miről ismered fel?** Ha hibát látsz, ne a teljes üzenetet fordítsd: keresd meg ezt a négy választ. Ugyanez segít a keresésnél is. A keresőbe az állandó részt írd be (`list index out of range`), a saját neveidet ne, mert azokkal csak te találkoztál.

**Mire figyelj?** Az üzenet azt mondja meg, **hol akadt el** a gép, és nem azt, hol követted el a hibát. A `print(ar)` sora lehet jó is, ha a változó nevét három sorral feljebb gépelted el. Két szakszó sokszor előkerül: az [[operandus]] egy művelet egyik oldala, a [[literál]] pedig a kódba közvetlenül beírt érték, például `12` vagy `"alma"`.
:::

:::viz id=v-uzenet kind=parts
```json
{"title": "Szedd részekre az üzenetet", "roles": ["fajta", "ki panaszkodik", "mit várt", "mit kapott"], "items": [{"parts": [["TypeError", "fajta"], [":"], ["divmod", "ki panaszkodik"], ["expected 2 arguments", "mit várt"], [","], ["got 3", "mit kapott"]], "why": "A divmod két argumentumot várt, és hármat kapott. Az expected és a got a két legjobb kapaszkodó."}, {"parts": [["ValueError", "fajta"], [": invalid literal for"], ["int()", "ki panaszkodik"], ["with base 10", "mit várt"], [":"], ["'12a'", "mit kapott"]], "why": "Az int tízes alapú számot várt. Hogy mit kapott, azt idézőjelben, a végén mutatja."}, {"parts": [["AttributeError", "fajta"], [":"], ["'list' object", "mit kapott"], ["has no attribute"], ["'uper'", "mit várt"]], "why": "Ezt a fajtát eddig nem láttad, mégis érthető: a pont után olyan nevet írtál, amely a listának nincs. A kapott adat egy lista, a várt pedig valami, aminek van uper nevű művelete. A függvény neve itt nem szerepel."}]}
```
Az első két üzenetet ismerős függvények írták. A harmadik fajtája új: a négy kérdés arra is működik.
:::

Mivel az üzenetek szabályosak, egy program is fel tudja bontani őket:

```python id=ex1 level=1
UZENETEK = [
    "TypeError: sorted expected 1 argument, got 2",
    "IndexError: list index out of range",
    "ValueError: invalid literal for int() with base 10: '12a'",
]
for sor in UZENETEK:
    fajta, _, reszletek = sor.partition(": ")
    varatlan = " got " in reszletek
    print(f"{fajta:<12}| {reszletek} | várt és kapott: {varatlan}")
```

```output for=ex1
TypeError   | sorted expected 1 argument, got 2 | várt és kapott: True
IndexError  | list index out of range | várt és kapott: False
ValueError  | invalid literal for int() with base 10: '12a' | várt és kapott: False
```

:::explain for=ex1
- L1-5: Három valódi üzenet utolsó sora.
- L6-7: Soronként az **első** kettőspontnál vágunk: elöl a hiba fajtája áll, utána a részletek. A harmadik üzenetben több kettőspont is van, ezért nem jó a sima `split`.
- L8: A *got* szó jelzi, hogy az üzenet a vártat hasonlítja össze a kapottal. A két szóköz miatt a *forgot* szó nem téveszti meg.
- L9: A fajta 12 betű szélesen, utána a részletek.
:::

:::exercise id=pb-fajta objective=o1 kind=predict ladder=try check=pb_fajta
**Rossz típus vagy rossz érték?** Mind az öt hívás hibát ad. Döntsd el futtatás nélkül: `"TypeError"` vagy `"ValueError"`.
:::

```python starter=pb-fajta
# int("3,5")
a = "?"

# len(35)
b = "?"

# "ár: " + 35
c = "?"

# [10, 20].index(30)
d = "?"

# round("3.7")
e = "?"
```

```python solves=pb-fajta
a = "ValueError"
b = "TypeError"
c = "TypeError"
d = "ValueError"
e = "TypeError"
```

:::hint for=pb-fajta level=1
Mindegyiknél ezt kérdezd: *ilyen fajta* adattal egyáltalán dolgozik ez a függvény? Ha nem, `TypeError`. Ha igen, csak ezzel az egy értékkel nem boldogul, `ValueError`.
:::

:::solution for=pb-fajta
Az `int` szöveget is elfogad, csak éppen a `3,5` vesszővel nem szám: rossz **érték**. A `len` számmal soha nem működik, a `+` szöveg és szám között sem: rossz **típus**. Az `index` bármilyen elemet kereshet, a 30 egyszerűen nincs ott: `ValueError`.

Az utolsó a legcsalókább. A `"3.7"` számnak látszik, de szöveg, és a `round` szöveget nem kerekít. Ha itt `ValueError` volna, a `round("3.8")` sem segítene; `TypeError` esetén viszont tudod, mit kell tenni: előbb számmá alakítani.
:::

:::exercise id=pb-hany objective="o1" kind=program ladder=try check=pb_hany
**Mennyivel több?** Írj egy `elteres(uzenet)` függvényt az ilyen üzenetekhez: `"divmod expected 2 arguments, got 3"`. Adja meg, mennyivel tér el a kapott argumentumok száma a várttól: a példánál `1`, a `"divmod expected 2 arguments, got 1"` üzenetnél `-1`.

Az *expected* szó után mindig a várt, a *got* után a kapott darabszám áll. Az *argument* szó egynél egyes számban van.
:::

```python starter=pb-hany
def elteres(uzenet):
    szavak = uzenet.split()
    return 0


print(elteres("divmod expected 2 arguments, got 3"))
print(elteres("sorted expected 1 argument, got 4"))
```

```python solves=pb-hany
def elteres(uzenet):
    szavak = uzenet.split()
    vart = int(szavak[szavak.index("expected") + 1])
    kapott = int(szavak[szavak.index("got") + 1])
    return kapott - vart


print(elteres("divmod expected 2 arguments, got 3"))
print(elteres("sorted expected 1 argument, got 4"))
```

:::hint for=pb-hany level=1
A lista `index` művelete megmondja, hányadik helyen áll egy szó. A szám közvetlenül utána következik.
:::

:::solution for=pb-hany
Megkeressük a két kulcsszót, és a rákövetkező számot vesszük.

Aki az üzenet harmadik szavát veszi, az csak addig jár jól, amíg a függvény neve egyetlen szó. A kulcsszóhoz igazodni biztosabb.
:::

## Határok: egyetlen darab a különbség

Egy leírásban ez áll: *The name must be at least 3 and at most 20 characters long.* Magyarul: legalább 3 és legfeljebb 20 betű. A 3 és a 20 tehát **jó**. A határokat kifejező szavak:

| Angol | Magyar | Kódban, ha `n` a vizsgált szám |
| --- | --- | --- |
| at least 3 · 3 or more · no fewer than 3 | legalább 3 | `n >= 3` |
| at most 20 · up to 20 · no more than 20 | legfeljebb 20 | `n <= 20` |
| more than 3 · greater than 3 · exceeds 3 | több mint 3 | `n > 3` |
| fewer than 20 · less than 20 · below 20 | kevesebb mint 20 | `n < 20` |
| from 3 to 20 inclusive | 3-tól 20-ig, a határokkal együtt | `3 <= n <= 20` |
| between 3 and 20 exclusive | 3 és 20 között, a határok nélkül | `3 < n < 20` |

:::figure id=f-hatar src=hatar.svg alt="Számegyenes 1-től 7-ig, négy sorban. At least 3: a 3-tól jobbra minden, a 3 is benne van. More than 3: a 4-től jobbra, a 3 nincs benne. Up to 5: az 5-ig balra minden, az 5 is. Fewer than 5: a 4-ig, az 5 nincs benne. A teli kör a benne lévő, az üres kör a kimaradó határ."
A teli kör beletartozik, az üres nem. A négy fordulat csak a határnál különbözik.
:::

:::concept id=fo-hatar title="Határok szavakban: inclusive, exclusive"
**Milyen problémát old meg?** A programok hibái a határokon gyűlnek össze. Ha a leírás szavát rosszul érted, a kód minden közbülső értékre jó lesz, és csak a szélén hibázik.

**Hogyan működik?** Két kérdés dönti el. Melyik irány: *least, more, exceed, minimum* felfelé nyitott; *most, fewer, less, up to, maximum* lefelé. És a határ **benne van-e**: az *at least*, az *at most* és az *up to* esetén igen, a *more than*, a *less than* és a *below* esetén nem. Ha a szerző biztosra akar menni, kiírja: *inclusive* ([[inkluzív]], a határral együtt) vagy *exclusive* ([[exkluzív]], a határ nélkül).

**Miről ismered fel?** Számot látsz egy leírásban, és mellette egy apró szót: jelszóhossz, életkor, fájlméret, időkorlát. Fordítsd le `<=` vagy `<` jelre, és írd mellé magát a határértéket próbaesetnek.

**Mire figyelj?** A puszta *between 1 and 10* és az *until Friday* nem egyértelmű: az angol anyanyelvűek is vitatkoznak rajta. Ha fontos, nézz példát, próbáld ki, vagy kérdezz rá. A saját leírásodban pedig ne használd *inclusive* nélkül.
:::

:::viz id=v-hatar kind=numberline
```json
{"title": "Melyik számot engedi meg a mondat?", "first": 1, "last": 10, "items": [{"text": "You can invite at least 3 people.", "test": "n >= 3", "why": "At least: legalább. A 3 is jó, fölfelé nincs határ."}, {"text": "Orders of more than 3 items are free.", "test": "n > 3", "why": "More than: több mint. A 3 már nem elég."}, {"text": "Up to 5 files can be uploaded, but no fewer than 2.", "test": "2 <= n <= 5", "why": "Az up to 5 az ötöt, a no fewer than 2 a kettőt is megengedi. A no fewer than kettős tagadás: nem kevesebb, vagyis legalább."}, {"text": "Fewer than 8 seats are left, and the number is odd.", "test": "n < 8 and n % 2 == 1", "why": "Fewer than 8: hét az utolsó jó. Odd: páratlan, a párja az even."}, {"text": "The fee is not charged unless you stay longer than 6 days. Which days are free?", "test": "not n > 6", "why": "Unless: kivéve, ha. Hat napig nincs díj, a hetediktől van. A kódban a not n > 6 ugyanaz, mint az n <= 6."}]}
```
Öt mondat, a végére egyre nehezebbek. Az utolsó kettőben olyan szó is van, amelyről még nem volt szó: próbáld kitalálni, és nézd meg a magyarázatot.
:::

A Python `range` leírása jó példa az exkluzív határra: *The given end point is never part of the generated sequence.* A megadott végpont soha nincs benne:

```python id=ex2 level=1
print(list(range(3, 6)))
nev = "Bo"
print(len(nev) >= 3, len(nev) <= 20)
for hossz in [2, 3, 20, 21]:
    print(hossz, 3 <= hossz <= 20)
```

```output for=ex2
[3, 4, 5]
False True
2 False
3 True
20 True
21 False
```

:::explain for=ex2
- L1: A 6 a végpont, ezért nincs a listában.
- L2-3: A „Bo” két betű. *At least 3*: nem teljesül. *At most 20*: teljesül.
- L4-5: A négy legfontosabb próbaeset: a két határ, és közvetlenül mellettük egy-egy rossz érték. A 3 és a 20 jó, a 2 és a 21 nem.
:::

:::claim id=c-range
A `range` megadott végpontja soha nem része a sorozatnak.
:::

:::exercise id=pb-jelszo objective="o2" kind=debug ladder=try check=pb_jelszo
**Rosszul fordított határ.** A szolgáltatás leírása: *“A password must be at least 8 and fewer than 64 characters long. It must contain more than one digit.”* Valaki így írta meg. Két feltétele rossz; javítsd ki őket.
:::

```python starter=pb-jelszo
def jo_jelszo(jelszo):
    szamok = sum(1 for jel in jelszo if jel in "0123456789")
    return 8 <= len(jelszo) <= 64 and szamok >= 1


print(jo_jelszo("tavasz2027"))
print(jo_jelszo("tavaszi7szel"))
```

```python solves=pb-jelszo
def jo_jelszo(jelszo):
    szamok = sum(1 for jel in jelszo if jel in "0123456789")
    return 8 <= len(jelszo) < 64 and szamok > 1


print(jo_jelszo("tavasz2027"))
print(jo_jelszo("tavaszi7szel"))
```

:::hint for=pb-jelszo level=1
*Fewer than 64*: a 64 még jó, vagy már nem? *More than one*: egy elég?
:::

:::solution for=pb-jelszo
A *fewer than 64* szigorú: 63 az utolsó jó hossz. A *more than one* legalább kettőt jelent.

Az *at least 8* jól volt lefordítva. Egy ilyen hibát csak a határokon lehet észrevenni: a 20 betűs, három számjegyet tartalmazó jelszó a hibás programmal is jó eredményt ad.
:::

## Feltételek: unless, otherwise, if omitted

Három mondat egy webáruház leírásából:

> *Delivery is free for orders of 20 000 Ft or more, **unless** the parcel weighs more than 30 kg. **Otherwise** the fee is 1 490 Ft. **If** the weight **is omitted**, it **defaults to** 1 kg.*

- ***unless*** = kivéve, ha. Ami utána áll, az **kikapcsolja** az előtte lévő szabályt.
- ***otherwise*** = minden más esetben. Az előző feltétel ellentéte, vagyis az `else` ág.
- ***if … is omitted*** = ha elhagyják, ha nem adják meg.
- ***defaults to*** = az [[alapértelmezés|alapértelmezése]] … . Ez a függvény fejlécébe kerül.

```python id=ex3 level=2
def szallitas(osszeg, suly=1):
    """A szállítási díj forintban."""
    eleg_nagy = osszeg >= 20_000
    tul_nehez = suly > 30
    if eleg_nagy and not tul_nehez:
        return 0
    return 1490

print(szallitas(20_000))
print(szallitas(20_000, 30), szallitas(20_000, 31))
print(szallitas(19_999))
```

```output for=ex3
0
0 1490
1490
```

:::explain for=ex3
- L1-2: *If omitted, it defaults to 1 kg*: az alapérték a fejlécbe kerül.
- L3: A főmondat feltétele. Az *or more* miatt `>=`.
- L4: A kivétel, külön névvel. A *more than* miatt `>`.
- L5-6: Az *unless* a kivétel **tagadása**, `and not` alakban. Így a sor ugyanabban a sorrendben olvasható, mint a mondat.
- L7: Az *otherwise* minden más esetet jelent, ezért ahhoz már nem kell feltétel.
- L9: Pontosan a határon, alapértelmezett súllyal.
- L10: A *more than 30* miatt a 30 kg még ingyenes, a 31 nem.
- L11: Egy forinttal a határ alatt.
:::

Készen kapott programban ezt gyakran egyetlen sorban látod, és az `unless` tagadása más alakban is előfordul. Mind a kettő jó, de ezt ne hidd el: csak négyféle eset van, mindet megnézhetjük:

```python id=ex8 level=2
for osszeg in (20_000, 19_999):
    for suly in (30, 31):
        mondat_szerint = osszeg >= 20_000 and not suly > 30
        atforditva = osszeg >= 20_000 and suly <= 30
        elrontva = osszeg >= 20_000 and not suly >= 30
        print(osszeg, suly, mondat_szerint, atforditva, elrontva)
```

```output for=ex8
20000 30 True True False
20000 31 False False False
19999 30 False False False
19999 31 False False False
```

:::explain for=ex8
- L1-2: Két szempont, mindkettőnél a határ jó és rossz oldala. Összesen négy eset.
- L3: Az `and not` alak: előbb kiszámolja a `suly > 30` értékét, azt fordítja meg a `not`, és csak utána jön az `and`.
- L4: Ugyanez tagadás nélkül. A „nem több mint 30” ugyanaz, mint a „legfeljebb 30”: a `>` ellentéte a `<=`, és nem a `<`.
- L5: A tipikus hiba. Itt a 30 kg is kivételnek számít, pedig a mondat szerint még ingyenes.
- L6: Az első sorban látszik a különbség, a másik háromban nem. Aki nem próbálja ki a pontos határt, nem veszi észre.
:::

:::concept id=fo-feltetel title="A mondat feltételei"
**Milyen problémát old meg?** Egy szabályban a kivétel a fontos. Aki az *unless* szót átugorja, éppen az ellenkezőjét programozza annak, amit a szerző akart.

**Hogyan működik?** Három lépés: megkeresed a **főmondatot** (mi történik), a **feltételt** (mikor), és a **kivételt** (mikor mégsem). Az *if* és a *when* feltétel, az *only if* kizárólagos feltétel („csak akkor, ha”), az *unless* kivétel, az *otherwise* a maradék. A *regardless of* azt mondja: attól függetlenül, tehát az a szempont **nem** számít. Az *either … or* az egyik vagy a másik, a *both … and* mindkettő.

**Miről ismered fel?** Üzleti szabályban, kapcsoló leírásában, licencben feltételes mondatot látsz. Ha hosszú, írd le magyarul „ha … akkor … kivéve …” alakban, és csak utána kódold.

**Mire figyelj?** Az *unless* tagadás, tehát a *not unless* már két tagadás. És az *and* meg az *or* a hétköznapi mondatban csúszós: a *“free for students and pensioners”* a kódban `or`, hiszen senkinek nem kell egyszerre diáknak és nyugdíjasnak lennie.
:::

:::viz id=v-mondat kind=parts
```json
{"title": "Mi történik, mikor, és mikor mégsem?", "roles": ["mi történik", "feltétel", "kivétel", "alapérték"], "items": [{"parts": [["A reminder is sent", "mi történik"], ["if the book is late", "feltétel"], [","], ["unless the reader has already returned it", "kivétel"], ["."]], "why": "Kódban: if keso and not visszahozta. A mondat végén álló kivétel erősebb, mint a feltétel."}, {"parts": [["Unless a size is given", "kivétel"], [","], ["the picture is saved", "mi történik"], ["in 800 pixels", "alapérték"], ["."]], "why": "A kivétel elöl is állhat. A 800 képpont az, ami akkor érvényes, ha nem adsz meg méretet, vagyis az alapérték."}, {"parts": [["Only if both parents agree", "feltétel"], ["is the photo published", "mi történik"], [";"], ["the default is private", "alapérték"], ["."]], "why": "Az only if kizárólagos: ha nem egyeznek bele mindketten, nem jelenik meg. A both miatt a kódban and kell."}]}
```
Mindegyik mondatnál először a főmondatot keresd meg: **mi történik**. Ami marad, az mondja meg, mikor.
:::

:::exercise id=pb-belepo objective="o2" kind=program ladder=try check=pb_belepo
**Belépő az uszodába.** Írd meg az `ar(kor, tag=False)` függvényt ebből a leírásból:

> *Admission is 2 400 Ft. Children under 6 are free, regardless of membership. Members pay 1 800 Ft, unless they are 65 or older; in that case they pay 900 Ft.*
:::

```python starter=pb-belepo
def ar(kor, tag=False):
    return 2400


print(ar(30), ar(30, True), ar(5), ar(65, True))
```

```python solves=pb-belepo
def ar(kor, tag=False):
    if kor < 6:
        return 0
    if tag and kor >= 65:
        return 900
    if tag:
        return 1800
    return 2400


print(ar(30), ar(30, True), ar(5), ar(65, True))
```

:::hint for=pb-belepo level=1
Kezdd azzal a szabállyal, amelyik minden mást felülír (*regardless of*). A 900 forintos ár kire vonatkozik: minden idősre, vagy csak a tagokra?
:::

:::solution for=pb-belepo
Az *under 6* szigorú, a *65 or older* a határt is tartalmazza. Az *in that case they pay* a **tagokra** vonatkozik: egy 70 éves, aki nem tag, teljes árat fizet.

Az utolsó mondat *they* szava dönt. Névmásnál mindig nézd meg, kire utal vissza.
:::

## A leírások mondatai

A dokumentáció szereti elrejteni, ki cselekszik: *An empty list is returned. Duplicates are ignored.* Ez a [[szenvedő szerkezet]]: „egy üres lista visszaadásra kerül”, vagyis magyarul egyszerűen „üres listát ad vissza”, „az ismétlődéseket kihagyja”. A cselekvő mindig a leírt függvény.

| Fordulat | Mit tesz a program? |
| --- | --- |
| *X is returned* · *returns X* | az X a visszatérési érték |
| *X is ignored* · *X is skipped* | X-et kihagyja, hibát nem jelez |
| *X is raised* · *raises X* | X hibával leáll |
| *is left unchanged* · *is unaffected* | nem nyúl hozzá |
| *in place* | az eredetit módosítja, nem másolatot készít |
| *a copy of* · *a new list* | újat ad, az eredeti marad |
| *truncated* · *rounded down* | levágja, lefelé kerekíti |
| *instead* | az előző helyett, vagyis azt **nem** teszi |
| *deprecated* | még működik, de új programban ne használd |

A másik nehézség a [[főnévlánc]]: *request timeout value*. Három főnév egymás után, összekötő szó nélkül. **Jobbról balra** kell olvasni: *value* (érték), minek az értéke? *timeout* (időkorlát), minek az időkorlátja? *request* (kérés). Tehát: a kérés időkorlátjának értéke.

:::concept id=fo-leiras title="Tömör mondatok olvasása"
**Milyen problémát old meg?** Egy leírás minden szava számít, és ami nincs benne, az is. Regényként olvasva a lényeg elsikkad.

**Hogyan működik?** Mondatonként egy kérdés: **melyik esetről** szól, és **mi történik** akkor? Az ige megmondja a cselekvést (*returns, raises, ignores, strips, splits*), az alanya a tárgyat. A főnévláncnál az **utolsó** szó a lényeg: a *file name extension* egy kiterjesztés, nem egy fájl.

**Miről ismered fel?** Egy leírásban rövid, egymás utáni kijelentéseket látsz, cselekvő nélkül. Írd sorba az eseteket, és kész a próbaesetek listája. Ha egy eset hiányzik belőle (mi van üres bemenetnél?), megtaláltad, amit kísérlettel kell kideríteni.

**Mire figyelj?** Van néhány hamis barát. Az *actual* tényleges, nem aktuális. Az *eventually* végül, nem esetleg. A *default* itt nem mulasztás, hanem alapérték. A *library* könyvtár, de programkönyvtár; a mappa neve *directory* vagy *folder*.
:::

:::exercise id=pb-eset objective=o3 kind=design ladder=try check=pb_eset
**Mi történik ezzel az adattal?** Egy címjegyzék-program leírásából öt mondat. Mindegyikhez írd be: `"kihagyja"`, `"leáll hibával"`, `"mást tesz a helyére"` vagy `"nem nyúl hozzá"`.
:::

```python starter=pb-eset
# Entries without a phone number are skipped.
telefon_nelkul = "?"

# If the name is missing, the e-mail address is used instead.
nev_nelkul = "?"

# An error is raised if the file is empty.
ures_fajl = "?"

# Notes are left unchanged.
jegyzet = "?"

# Duplicate entries are silently ignored.
ismetlodo = "?"
```

```python solves=pb-eset
telefon_nelkul = "kihagyja"
nev_nelkul = "mást tesz a helyére"
ures_fajl = "leáll hibával"
jegyzet = "nem nyúl hozzá"
ismetlodo = "kihagyja"
```

:::hint for=pb-eset level=1
Mindegyik mondatban egyetlen szó dönt: *skipped, instead, raised, unchanged, ignored*. A fenti táblázatban mind szerepel.
:::

:::solution for=pb-eset
A *skipped* és az *ignored* egyformán kihagyást jelent, hiba nélkül. A *silently* (csendben) azt hangsúlyozza, hogy üzenet sem lesz: ha a végén kevesebb a név, mint vártad, erre a mondatra gondolj.

A *left unchanged* nem kihagyás: a jegyzet ott van az eredményben, csak ugyanolyan. A két eset könnyen összemosódik, pedig az egyiknél elvész az adat, a másiknál nem.
:::

:::exercise id=pb-lanc objective=o3 kind=design ladder=try check=pb_lanc
**Jobbról balra.** Három főnévlánc valódi beállításokból. Mi az a dolog, **amiről** szó van? A felsorolt lehetőségek egyikét írd be.
:::

```python starter=pb-lanc
# error log file size limit      "hiba" / "fájl" / "méret" / "korlát"
elso = "?"

# user session cookie            "felhasználó" / "munkamenet" / "süti"
masodik = "?"

# backup folder name             "mentés" / "mappa" / "név"
harmadik = "?"
```

```python solves=pb-lanc
elso = "korlát"
masodik = "süti"
harmadik = "név"
```

:::hint for=pb-lanc level=1
Takard le a lánc elejét, és csak az utolsó szót olvasd. Utána lépkedj balra, és mindig kérdezd meg: minek a …?
:::

:::solution for=pb-lanc
Az első egy **korlát**: a hibanapló-fájl méretének a felső határa. A második egy **süti**, amely a felhasználó munkamenetét azonosítja. A harmadik egy **név**: a mentési mappáé.

Ezért várnak a beállítások más-más értéket: a korláthoz szám kell, a névhez szöveg. Aki a lánc elején áll meg, „hibanaplót” ír oda, ahová számot kellene.
:::

Mennyi szó kell ehhez? Számoljuk meg. A következő tíz sort a hivatalos leírásokból ismerős fordulatokból állítottuk össze:

```python id=ex4 level=2
from collections import Counter

SZOVEG = """
Returns a copy of the string with leading characters removed.
If the separator is not found, an empty string is returned.
Returns a new list. The original list is left unchanged.
Raises an error if the list is empty.
If the argument is omitted, the default value is used instead.
The default value is an empty string.
Returns the first item of the list that is not empty.
The argument must be a string or a number.
Leading and trailing spaces are ignored.
Returns the number of characters in the string.
"""
szavak = [szo.strip(".,").lower() for szo in SZOVEG.split()]
gyakorisag = Counter(szavak).most_common()
print(len(szavak), "szó,", len(gyakorisag), "különböző")

for hany in (5, 10, 15, 20):
    lefedve = 0
    for szo, darab in gyakorisag[:hany]:
        lefedve += darab
    print(f"a leggyakoribb {hany} szó: {100 * lefedve / len(szavak):.0f}%")

print([szo for szo, darab in gyakorisag[:12]])
```

```output for=ex4
91 szó, 44 különböző
a leggyakoribb 5 szó: 36%
a leggyakoribb 10 szó: 55%
a leggyakoribb 15 szó: 66%
a leggyakoribb 20 szó: 74%
['the', 'is', 'string', 'returns', 'a', 'empty', 'list', 'of', 'if', 'an', 'leading', 'characters']
```

:::explain for=ex4
- L1: A megszámoló szótár a [7. fejezetből](chapter:P7).
- L3-14: Tíz sor, leírásokra jellemző fordulatokkal.
- L15-16: A szavakat írásjelek nélkül, kisbetűvel számoljuk meg, különben a *The* és a *the* két szó lenne. A `most_common` párokat ad, a leggyakoribbal kezdve.
- L17: Az összes szó és a különbözők száma.
- L19-22: Négy kérdés: ha csak az első 5, 10, 15 vagy 20 szót ismernéd, hány helyen ismernél fel valamit a szövegben? Ehhez összeadjuk a darabszámaikat.
- L23: A részt elosztjuk az összes szóval, és egész százalékra kerekítve írjuk ki.
- L25: A tizenkét leggyakoribb szó: ezeket érdemes először megtanulni.
:::

Húsz szó ismeretével a szöveg közel háromnegyedét felismered. Ez nem jelenti azt, hogy ennyi elég is: éppen a ritka szavakban van a lényeg (*unchanged*, *instead*). Azt viszont megmutatja, hogy a gyakoriakat gyorsan be lehet gyakorolni, és utána már csak a mondat egyetlen fontos szavára kell figyelni.

### Leírástól a programig: öt lépés

Eddig külön gyakoroltad a határokat, a feltételeket és a tömör mondatokat. Egy valódi leírásban mind együtt jön, és ilyenkor könnyű valamit átugrani. Ezért érdemes mindig ugyanazon az öt lépésen végigmenni, és csak utána kódot írni:

1. **Bontsd.** Mondatonként egy sor, a saját szavaiddal. Egy mondatban két szabály is lehet, akkor az két sor.
2. **Párosítsd.** Mindegyik sorhoz két válasz kell: melyik esetről szól, és mi történik akkor?
3. **Jelöld a határt.** Minden szám mellé írd oda a jelet (`<=` vagy `<`), és azt, hogy maga a szám melyik oldalra esik.
4. **Keresd a hiányzót.** Mi van üres bemenetnél vagy nullánál? Mi van, ha két szabály egyszerre érvényes? Amire a leírás nem felel, azt kérdezd meg, próbáld ki, vagy legalább írd fel.
5. **Készíts próbát.** Minden szabályhoz legalább egyet, a várt eredménnyel együtt.

A sorrend számít. A várt eredményt a **leírásból** kell kiszámolni, amíg a program nincs kész. Ha a kész programból olvasod le, akkor a hibáját is helyesnek fogadod el.

A következő példában végignézzük mind az ötöt.

:::worked id=mo-leiras
**A feladat** Egy csevegőprogram leírásában ez áll a megjelenített nevekről: *“Returns a cleaned copy of the display name. Runs of spaces are replaced by a single space. Leading and trailing spaces are removed. Names longer than 12 characters are truncated, and the last character is replaced by a period. If the result would be empty, 'Guest' is returned instead.”* Írjuk meg.

**Terv** Az öt lépés ezen a leíráson:

1. **Bontsd.** Öt mondat, de hat szabály, mert a negyedik mondatban kettő van: a levágás és a pont.
2. **Párosítsd.** A lenti táblázat minden sora egy eset és a teendő.
3. **Jelöld a határt.** Egy szám van, a 12. A *longer than* szigorú: `> 12`, tehát a 12 betűs név még marad.
4. **Keresd a hiányzót.** A leírás szóközökről beszél, tabulátorról nem. A mi megoldásunk azt is eltünteti majd. Itt ez nem baj, de tudunk róla.
5. **Készíts próbát.** Öt név lesz: többszörös szóköz, jóval hosszabb név, pontosan 13 betű, pontosan 12 betű, csupa szóköz.

| A leírásban | Melyik eset? | Mi történik? |
| --- | --- | --- |
| *a cleaned copy* | mindig | új szöveget ad, az eredetihez nem nyúl |
| *runs of spaces* | több szóköz egymás után | egy marad; a *run* itt sorozat, nem futás |
| *leading and trailing spaces* | szóköz az elején vagy a végén | eltűnik |
| *truncated* | 12-nél hosszabb név | levágja 12-re |
| *the last character is replaced* | ugyanekkor | **a tizenkettedik** betű helyén áll a pont |
| *would be empty … instead* | ha üres **lenne** | helyette `Guest` |

**Megvalósítás** A szóközökről szóló két sort a `split` és a `join` együtt elvégzi, mert a `split()` argumentum nélkül a szélső szóközöket is eldobja:

```python id=ex5 level=3
def megjelenitett(nev):
    """A megjelenített név tisztított másolata."""
    tiszta = " ".join(nev.split())
    if len(tiszta) > 12:
        tiszta = tiszta[:11] + "."
    if tiszta == "":
        return "Guest"
    return tiszta

for nev in ["  Kovács   Anna ", "Szabó Bertalan", "Nagy Bence 12", "Nagy Bence 1", "   "]:
    print(repr(megjelenitett(nev)))
```

```output for=ex5
'Kovács Anna'
'Szabó Berta.'
'Nagy Bence .'
'Nagy Bence 1'
'Guest'
```

**Ellenőrzés** Mind az öt próba azt adja, amit a terv szerint vártunk. A 12 betűs név változatlan, a 13 betűsből 12 jel lett, a ponttal együtt. Ha a *replaced* helyett *followed by a period* állna, 13 jel volna az eredmény. Egyetlen ige dönti el.
:::

:::explain for=ex5
- L1-2: Egy név érkezik, és a leírás első mondata lett a docstring.
- L3: A 2. és a 3. mondat egyszerre: a `split` a szélekről és a szavak közül is eltünteti a fölösleges szóközöket, a `join` egyet tesz vissza.
- L4-5: A *longer than 12* szigorú: a 12 betűs név még jó. A hosszabból tizenegy betű marad, és a tizenkettedik helyre pont kerül.
- L6-7: *If the result would be empty*: az eredményt kell nézni, nem a bemenetet, ezért ez a vizsgálat a tisztítás után áll. Az *instead* azt jelenti, az üres név helyett.
- L8: Minden más esetben a tisztított név az eredmény.
- L10-11: Öt próba, a leírás mondatai szerint. A `repr` idézőjelei miatt a szóközök is látszanak.
:::

:::exercise id=pb-probak objective="o2 o3" kind=design ladder=try check=pb_probak recalls="P3.o5"
**Próbák, még a program előtt.** Egy könyvtár késedelmi díját egy `dij(napok)` függvény számolja majd, amelyet valaki más ír meg. A leírása:

> *Loans are free for up to 14 days. Longer loans cost 500 Ft, or 2 000 Ft if they last more than 30 days.*

A te dolgod a próbák listája. Egy próba egy pár: hány napig volt kint a könyv, és mennyi a várt díj. **Legfeljebb öt** próbát adhatsz meg, és olyanokat válassz, amelyek a lehető legtöbb hibát megfogják. Az ellenőrzés több hibás programot is végigfuttat rajtuk: mindegyiknek el kell buknia legalább egyen.
:::

```python starter=pb-probak
# (napok száma, várt díj forintban)
probak = [
    (10, 0),
]
```

```python solves=pb-probak
# (napok száma, várt díj forintban)
probak = [
    (14, 0),
    (15, 500),
    (30, 500),
    (31, 2000),
]
```

:::hint for=pb-probak level=1
Menj végig az első három lépésen. Hány eset van, és melyik két szám választja el őket egymástól? Mindegyiknél döntsd el, maga a szám melyik esethez tartozik.
:::

:::hint for=pb-probak level=2
Aki `<` jelet ír a `<=` helyett, annak a programja szinte minden napra jól számol. Egyetlen napra nem. A [3. fejezetben](chapter:P3) egy küszöböt mindig ugyanazokkal a számokkal próbáltunk ki.
:::

:::solution for=pb-probak
Négy próba elég: a két határ, mindkettőnek a két oldala. A 14 még ingyenes (*up to*), a 15 már nem; a 30 még 500 forint, a 31 már 2000 (*more than*).

Miért nem segít a 10, a 20 és a 40? Mert azok a sávok közepén vannak, ott a rosszul írt feltétel is jó választ ad. Egy próba annyit ér, ahány hibás programot ki tud szűrni. Erre a [16. fejezet](chapter:D2) egy egész módszert épít.
:::

## Ha neked kell írni

Angolul írni könnyebb, mint gondolnád, mert a jó műszaki mondat **rövid**. Kijelentő mondat, jelen idő, egy gondolat.

:::claim id=c-jelenido
A Google fejlesztői stílusútmutatója az általános működés leírásához jelen időt ajánl.
:::

:::concept id=fo-iras title="Üzenet, név, hibajelentés"
**Milyen problémát old meg?** A programod üzeneteit, a neveit és a hibajelentéseidet más is olvassa. Egy félreérthető mondat miatt visszakérdeznek, vagy nem segítenek.

**Hogyan működik?** Három formát érdemes begyakorolni. **Üzenet:** mi történt, és mennyi: *3 files copied*. A többes szám *s* végződést kap, és nemcsak a sok, hanem a **nulla** is többes: *0 files*. **Név a kódban:** a függvény ige (`read_file`, `is_empty`), a változó főnév (`file_count`). **Hibajelentés:** a [[hibajelentés]] három része *Steps to reproduce* (hogyan idézhető elő), *Expected* (mit vártál), *Actual* (mi történt).

**Miről ismered fel?** Más is olvasni fogja, amit írsz: egy kolléga, a program felhasználója, vagy fél év múlva te. A Gitben is ez vár, a következő fejezetben: ott a változtatás leírása felszólító módú, *Fix the total*, és nem *Fixed the total*.

**Mire figyelj?** Magyar mondatot ne fordíts szóról szóra. Írj rövidebbet. A *does not work* semmit sem mond; a *prints 0 instead of 3* mindent.
:::

:::claim id=c-felszolito
A Git projekt azt kéri, hogy a változtatás leírása felszólító módban készüljön.
:::

```python id=ex6 level=3
def darab(n, egy, tobb=None):
    """Szám és főnév, helyes számban: 1 file, 2 files."""
    if tobb is None:
        tobb = egy + "s"
    if n == 1:
        return f"{n} {egy}"
    return f"{n} {tobb}"

for n in [0, 1, 2]:
    print(darab(n, "file"), "copied")
print(darab(3, "entry", "entries"), "skipped")
```

```output for=ex6
0 files copied
1 file copied
2 files copied
3 entries skipped
```

:::explain for=ex6
- L1-2: A `tobb` elhagyható, mert a legtöbb szó egyszerűen *s* végződést kap.
- L3-4: Ha nem adtak meg többes alakot, itt készül el. Az alapérték azért `None`, mert függ az első szótól, és azt a fejlécben még nem ismerjük.
- L5-7: Pontosan egynél egyes szám, minden másnál többes. A feltétel nem `n > 1`: akkor a nulla rossz ágra kerülne.
- L9-10: A három eset, amelyet mindig ki kell próbálni. Az angolban a nulla is többes számú.
- L11: Az *entry* többes száma *entries*, ezt külön meg kell adni.
:::

:::exercise id=pb-uzenet objective="o4" kind=program ladder=try check=pb_uzenet
**Értesítés helyes angolsággal.** Írj egy `ertesites(uj)` függvényt, amely az új üzenetek számából mondatot készít:

- `0` → `"You have no new messages."`
- `1` → `"You have 1 new message."`
- `5` → `"You have 5 new messages."`
- 99 fölött → `"You have more than 99 new messages."`
:::

```python starter=pb-uzenet
def ertesites(uj):
    return f"You have {uj} new messages."


for uj in [0, 1, 5, 99, 100]:
    print(ertesites(uj))
```

```python solves=pb-uzenet
def ertesites(uj):
    if uj == 0:
        mennyi = "no"
    elif uj > 99:
        mennyi = "more than 99"
    else:
        mennyi = str(uj)
    return f"You have {mennyi} new message{'' if uj == 1 else 's'}."


for uj in [0, 1, 5, 99, 100]:
    print(ertesites(uj))
```

:::hint for=pb-uzenet level=1
Két külön kérdés: mi áll a szám helyén, és kell-e *s* a *message* végére. Válaszd szét őket.
:::

:::solution for=pb-uzenet
A mennyiséget és a végződést külön dönti el a program, így nem kell négyszer leírni a mondatot.

A *more than 99* igaz állítás a 100-ra, a 99-re viszont nem, ezért a feltétel `> 99`.
:::

:::exercise id=pb-bejelent objective=o4 kind=design ladder=try check=pb_bejelent
**Hibajelentés darabokból.** Egy számológép-alkalmazás hibájáról öt mondat készült. Melyik hová való? `"Steps to reproduce"`, `"Expected"`, `"Actual"` vagy `"nem kell bele"`.
:::

```python starter=pb-bejelent
# The result is 0.30000000000000004.
a = "?"

# Type 0.1 + 0.2 and press Enter.
b = "?"

# I have been using this app for years and I am very disappointed.
c = "?"

# The result is 0.3.
d = "?"

# Open the app and choose the scientific view.
e = "?"
```

```python solves=pb-bejelent
a = "Actual"
b = "Steps to reproduce"
c = "nem kell bele"
d = "Expected"
e = "Steps to reproduce"
```

:::hint for=pb-bejelent level=1
Kérdezd meg mindegyiknél: ez olyasmi, amit **tennem** kell, amit **várnék**, vagy ami **történt**?
:::

:::solution for=pb-bejelent
A lépések felszólító módúak: *Open…*, *Type…*. A két eredmény kijelentő mondat, és csak onnan tudod, melyik a tényleges, hogy az egyik furcsa. Ezért kell a két címszó: nélkülük a fejlesztő nem tudná, melyiket tartod jónak.

Az *actual* itt „tényleges”, nem „aktuális”. A csalódottság érthető, de nem segít megtalálni a hibát. (Ezt a hibát egyébként te már ismered: az [1. fejezetben](chapter:P1) láttad, miért nem pontos a `0.1 + 0.2`.)
:::

## A gyakorlatban

:::practice id=pr-kereses kind=sysadmin
**Keresés egy naplóüzenetre.** A mentés éjjel leállt, a naplóban ez áll: `ERROR: destination '\\mentes\nas2' unreachable: permission denied`. Aki az egészet beírja a keresőbe, nem talál semmit, mert a gép neve csak nála szerepel. Az állandó rész, a *destination unreachable permission denied*, viszont ezreknél. És már az olvasás is eldönti, merre induljon: *unreachable* (nem elérhető) még hálózati hiba is lehetne, de a *permission denied* (hozzáférés megtagadva) jogosultságot jelent. A gép megvan, csak nem enged be.
:::

:::practice id=pr-szerzodes kind=enterprise
**Egy szó a szolgáltatási szerződésben.** Egy tárhelyszolgáltató ígérete: *“Backups are kept for up to 30 days.”* Az ügyfél úgy érti, 30 napig megvan minden mentés. A mondat ennél kevesebbet ígér: **legfeljebb** 30 napig. Egy hét után is törölhetik, és nem szegték meg a szavukat. Az *at least 30 days* volna az, amire az ügyfél gondolt. Ilyen mondatnál mindig azt kérdezd: melyik legrosszabb eset fér még bele?
:::

### Melyiket mikor?

:::alternatives id=alt-forditas
| Módszer | Előny | Hátrány | Mikor válaszd |
| --- | --- | --- | --- |
| Saját olvasás, szótárral | megmarad, és egyre gyorsabb | az elején lassú | rövid leírásnál, hibaüzenetnél |
| Gépi fordító | gyors áttekintés | a műszaki szót is lefordítja; a határok pontatlanok lehetnek | hosszú szöveg első átfutására |
| AI-magyarázat | rákérdezhetsz a nehéz mondatra | magabiztosan is tévedhet | egy-egy mondathoz; a határt az eredetiben ellenőrizd |
| Magyar leírás keresése | könnyen érthető | kevés van, gyakran elavult | az alapfogalmakhoz |
:::

:::misconception id=m-szintem
**Tévhit:** Amíg nem tudok jól angolul, nem érdemes dokumentációt olvasnom. **Valójában:** a műszaki szöveg szűk szókincsű, és éppen az olvasásától leszel jobb benne. **Miért fontos:** aki halogatja, mindig valaki más, sokszor hibás fordítására szorul.
:::

:::misconception id=m-lenyeg
**Tévhit:** Elég nagyjából érteni. **Valójában:** az *up to 5* és a *fewer than 5* nagyjából ugyanaz, a program mégis hibás lesz. **Miért fontos:** egy leírásban a kis szavak hordozzák a pontos jelentést: *least, most, only, unless, instead*.
:::

:::misconception id=m-szep
**Tévhit:** A jó angol mondat hosszú és választékos. **Valójában:** a műszaki szövegben a rövid a jó. **Miért fontos:** a rövid mondatban kevesebbet lehet hibázni, és más nem anyanyelvűek is megértik.
:::

## Feladatok

:::exercise id=gy-parkolo objective="o2 o3" kind=program ladder=guided check=gy_parkolo
**Parkolási díj angol szabályzatból.** Írd meg a `dij(perc, elektromos=False)` függvényt:

> *The first 30 minutes are free. After that, every started hour costs 600 Ft; the free period is not charged. The total does not exceed 4 200 Ft. Electric cars pay half the total, unless they stay longer than 6 hours.*

1. **Bontsd, párosítsd.** Írd le magyarul, soronként: melyik eset, mi történik? Az *every started hour* jelentése: minden **megkezdett** óra.
2. **Jelöld a határt.** A 30 perc melyik oldalra esik? Hány perc az *unless* határa, és az melyik oldalhoz tartozik?
3. **Keresd a hiányzót.** Az elektromos autó a korlát előtti vagy a korlát utáni összeg felét fizeti? A leírás egyetlen szóval felel rá.
4. **Készíts próbát.** Írd le a várt díjat 30, 31, 90 és 91 percre, még a kód előtt.
5. Írd meg a függvényt az elektromos autók nélkül, és próbáld ki a négy értéket. Aztán add hozzá az utolsó mondatot.

A díj mindig egész forint.
:::

```python starter=gy-parkolo
def dij(perc, elektromos=False):
    return 0


for perc in [30, 31, 90, 91, 600]:
    print(perc, dij(perc), dij(perc, True))
```

```python solves=gy-parkolo
def dij(perc, elektromos=False):
    if perc <= 30:
        return 0
    fizetos = perc - 30
    orak = (fizetos + 59) // 60
    osszesen = min(600 * orak, 4200)
    if elektromos and not perc > 360:
        return osszesen // 2
    return osszesen


for perc in [30, 31, 90, 91, 600]:
    print(perc, dij(perc), dij(perc, True))
```

:::hint for=gy-parkolo level=1
Az ingyenes 30 percet le kell vonni (*the free period is not charged*), és a maradékból a megkezdett órák számítanak. 31 percnél egyetlen perc marad: az egy megkezdett óra.
:::

:::hint for=gy-parkolo level=2
Felfelé kerekítés egész számokkal: `(x + 59) // 60`. Próbáld ki 60-nal és 61-gyel. A *does not exceed 4 200* legfeljebb 4200, erre a `min` való. A 6 óra 360 perc; a *longer than* szigorú, tehát 360 percnél még jár a fél ár.
:::

:::solution for=gy-parkolo
Mondatonként: `<= 30` ingyenes; a maradék percekből felfelé kerekített órák; `min` a felső határhoz; a felezés a **végösszegre** vonatkozik (*half the total*), tehát a korlát után jön.

A felfelé kerekítés képlete három értéken érthető meg. A `//` lefelé kerekít, ezért előbb hozzáadunk 59-et: 1 percből `60 // 60 = 1`, 60 percből `119 // 60 = 1`, 61 percből `120 // 60 = 2`. Egyetlen megkezdett perc is átlendíti a következő órába.

Tipikus hibák: a 30 perc is fizetős lesz; 90 percnél két óra jön ki, mert nem vonták le az ingyenes részt; a felezés a korlát elé kerül, és a drága parkolásnál rossz összeget ad.
:::

:::exercise id=gy-tarifa objective="o2 o3" kind=modify follows=gy-parkolo ladder=independent check=gy_tarifa
**Márciustól új szabályzat.** A parkoló üzemeltetője módosította a díjat, és csak a változásokat küldte el:

> *As of March, the first 60 minutes are free on weekends. The maximum is raised to 4 800 Ft, except on weekends, when it remains unchanged. Electric cars still pay half the total, but they no longer lose this discount after 6 hours. Everything else stays the same.*

Alakítsd át a kész programot: `dij(perc, elektromos=False, hetvege=False)`. A régi hívások, a harmadik argumentum nélkül, hétköznapot jelentenek.

Írd le előbb, melyik régi sort érinti a levél, és melyiket nem. Mit jelent a *still*, a *no longer* és a *remains unchanged*?
:::

```python starter=gy-tarifa
def dij(perc, elektromos=False):
    if perc <= 30:
        return 0
    fizetos = perc - 30
    orak = (fizetos + 59) // 60
    osszesen = min(600 * orak, 4200)
    if elektromos and not perc > 360:
        return osszesen // 2
    return osszesen


for perc in [30, 31, 60, 90, 600]:
    print(perc, dij(perc), dij(perc, True))
```

```python solves=gy-tarifa
def dij(perc, elektromos=False, hetvege=False):
    ingyenes = 60 if hetvege else 30
    legtobb = 4200 if hetvege else 4800
    if perc <= ingyenes:
        return 0
    fizetos = perc - ingyenes
    orak = (fizetos + 59) // 60
    osszesen = min(600 * orak, legtobb)
    if elektromos:
        return osszesen // 2
    return osszesen


for perc in [30, 31, 60, 90, 600]:
    print(perc, dij(perc), dij(perc, False, True), dij(perc, True))
```

:::hint for=gy-tarifa level=1
A hétvége két számot változtat meg: az ingyenes perceket és a legnagyobb díjat. Mindkettőnek adj nevet, és döntsd el őket a függvény elején.
:::

:::hint for=gy-tarifa level=2
*Still*: továbbra is. *No longer*: többé már nem. *Remains unchanged*: marad, ami volt, vagyis hétvégén 4200. Az elektromos kivétel tehát eltűnik.
:::

:::solution for=gy-tarifa
Két érték függ a hétvégétől, ezért elöl nevet kapnak, és a számítás többi sora nem tud a hétvégéről. Ha minden sorba külön `if hetvege` kerülne, a következő levélnél mindegyiket újra át kellene nézni.

Tipikus félreértések: a hétvégi maximum is 4800 lesz (*except on weekends*); a hétvégi 60 perc csak a határt tolja el, de a levonásban 30 marad; és az elektromos autó 6 óra után még mindig teljes árat fizet (*no longer lose*).

A módosító levelet nehezebb olvasni, mint egy teljes szabályzatot, mert ami nem szerepel benne, az is számít: *everything else stays the same*.
:::

:::exercise id=gy-foglalas objective="o2 o3" kind=debug ladder=independent check=gy_foglalas
**Foglalás, amely néha rossz.** Egy társasjáték-klub asztalfoglaló programja nem azt teszi, amit a leírása ígér. Három mondat van, mindhárom megvalósítása hibás. A leírás a helyes:

> *Returns the names of the groups that can be seated. Groups of more than six are skipped. A group is seated only if at least one seat remains free afterwards. If no group can be seated, None is returned instead of an empty list.*

A csoportok érkezési sorrendben jönnek, és aki nem fér el, az kimarad; a következő kisebb csoport még leülhet.
:::

```python starter=gy-foglalas
def ultet(csoportok, helyek):
    leultek = []
    for nev, letszam in csoportok:
        if letszam >= 6:
            continue
        if letszam <= helyek:
            leultek.append(nev)
            helyek -= letszam
    return leultek


print(ultet([("Kék", 6), ("Zöld", 4), ("Piros", 3)], 11))
print(ultet([("Kék", 4)], 4))
```

```python solves=gy-foglalas
def ultet(csoportok, helyek):
    leultek = []
    for nev, letszam in csoportok:
        if letszam > 6:
            continue
        if helyek - letszam >= 1:
            leultek.append(nev)
            helyek -= letszam
    return leultek or None


print(ultet([("Kék", 6), ("Zöld", 4), ("Piros", 3)], 11))
print(ultet([("Kék", 4)], 4))
```

:::hint for=gy-foglalas level=1
Vedd elő mondatonként a leírást, és keresd meg hozzá a sort. *More than six*: a hatos csoport leülhet? *Afterwards*: mi után?
:::

:::hint for=gy-foglalas level=2
Az *at least one seat remains free afterwards* azt jelenti: miután leültek, még marad legalább egy hely. Ez nem ugyanaz, mint hogy elférnek.
:::

:::solution for=gy-foglalas
Három eltérés: a `>= 6` helyett `> 6`; a „elfér” helyett „elfér, és marad is egy hely”; az üres lista helyett `None`.

Az utolsó azért nem részletkérdés, mert a hívó programja az `is None` feltételre készült. A leírás ígéret: aki használja, arra épít.
:::

:::exercise id=gy-naplo objective="o1 o3" kind=program ladder=independent check=gy_naplo recalls="P7.o3 P6.o4"
**Mi a leggyakoribb baj?** Egy fejlesztői fórum a beküldött hibák utolsó soraiból szeretné látni, mi okozza a legtöbb gondot. Írj egy `osszegez(sorok)` függvényt. A leírása:

> *Returns a list of (kind, count) pairs, most frequent first. Kinds with equal counts are sorted alphabetically. The kind is the text before the first colon. Lines without a colon, and lines whose kind does not end in "Error", are ignored. Leading spaces are ignored as well.*
:::

```python starter=gy-naplo
SOROK = [
    "TypeError: can only concatenate str (not \"int\") to str",
    "  NameError: name 'ar' is not defined",
    "File \"bolt.py\", line 3: see above",
    "NameError: name 'osszeg' is not defined",
    "KeyError",
]


def osszegez(sorok):
    return []


print(osszegez(SOROK))
```

```python solves=gy-naplo
SOROK = [
    "TypeError: can only concatenate str (not \"int\") to str",
    "  NameError: name 'ar' is not defined",
    "File \"bolt.py\", line 3: see above",
    "NameError: name 'osszeg' is not defined",
    "KeyError",
]


def osszegez(sorok):
    darab = {}
    for sor in sorok:
        fajta, jel, _ = sor.strip().partition(":")
        if jel and fajta.endswith("Error"):
            darab[fajta] = darab.get(fajta, 0) + 1
    return sorted(darab.items(), key=lambda par: (-par[1], par[0]))


print(osszegez(SOROK))
```

```python solves=gy-naplo alt="Counter, és két rendezés egymás után"
from collections import Counter

SOROK = [
    "TypeError: can only concatenate str (not \"int\") to str",
    "  NameError: name 'ar' is not defined",
    "File \"bolt.py\", line 3: see above",
    "NameError: name 'osszeg' is not defined",
    "KeyError",
]


def hibafajtak(sorok):
    fajtak = []
    for sor in sorok:
        fajta, jel, _ = sor.strip().partition(":")
        if jel and fajta.endswith("Error"):
            fajtak.append(fajta)
    return fajtak


def osszegez(sorok):
    beturendben = sorted(Counter(hibafajtak(sorok)).items())
    return sorted(beturendben, key=lambda par: par[1], reverse=True)


print(osszegez(SOROK))
```

:::hint for=gy-naplo level=1
A leírás öt mondatából négy szabály lesz. Az *ignored* azt jelenti: kimarad, hiba nélkül. A `partition` középső eleme megmondja, volt-e kettőspont.
:::

:::hint for=gy-naplo level=2
Két ismerős feladat van egymás után. Fajtánként számolni a [7. fejezetben](chapter:P7) tanultál, két szempont szerint rendezni a [6. fejezetben](chapter:P6). Az azonos darabszámúak betűrendben állnak, a darabszám pedig csökken: a rendezés kulcsa `(-darab, név)`.
:::

:::solution for=gy-naplo
Előbb a szóközök, aztán az első kettőspont, végül a két kizáró szabály. A `"KeyError"` sorban nincs kettőspont, ezért kimarad, noha hibanév.

A rendezés kulcsa a `("NameError", 2)` párból `(-2, "NameError")` párt készít. A mínusz miatt a nagyobb darabszám kerül előre, egyenlőségnél pedig a név dönt. A másik megoldás kétszer rendez: előbb betűrendbe, aztán darabszám szerint. A Python rendezése az egyenlők sorrendjén nem változtat, ezért a betűrend megmarad. Az első rövidebb, a második könnyebben magyarázható.

Az *as well* azt jelenti: szintén. Az utolsó mondat tehát egy további szabály, nem a korábbi ismétlése.
:::

:::exercise id=gy-automata objective="o2 o3" kind=design ladder=independent check=gy_automata
**Csomagautomata.** Mielőtt a program elkészül, a szabályzatból tervet kell készíteni:

> *Parcels over 20 kg are not accepted. If no locker is free, the parcel is taken to the nearest shop instead. Parcels are kept for up to 3 days. On the last day a reminder is sent, unless the parcel has already been collected.*

A `nap` azt jelenti, hányadik napja van bent a csomag; az érkezés napja az első. Minden kérdésnél a felsorolt lehetőségek egyikét írd be.
:::

```python starter=gy-automata
# Melyik vizsgálat az első?  "súly" / "szabad rekesz" / "napok"
elso = "?"

# Mikor NEM veszi át?  "suly > 20" / "suly >= 20"
elutasit = "?"

# Nincs szabad rekesz. Mi lesz a csomaggal?  "elutasítja" / "a boltba viszi" / "vár"
tele = "?"

# Mikor megy az emlékeztető?  "nap == 3 and not atvette" / "nap <= 3 and not atvette" / "nap == 3 or not atvette"
emlekezteto = "?"

# Mit nem mond meg a szabályzat, pedig a programnak tudnia kell?
#   "mennyi a legnagyobb súly" / "mi lesz a csomaggal a 4. napon" / "mikor küld emlékeztetőt"
hianyzik = "?"
```

```python solves=gy-automata
elso = "súly"
elutasit = "suly > 20"
tele = "a boltba viszi"
emlekezteto = "nap == 3 and not atvette"
hianyzik = "mi lesz a csomaggal a 4. napon"
```

:::hint for=gy-automata level=1
Olyan csomagnak, amelyet úgysem vesznek át, van értelme rekeszt keresni? És mit cserél le az *instead*?
:::

:::hint for=gy-automata level=2
*Up to 3 days*: a harmadik nap még benne van, ez a *last day*. Az *unless* az `and not` alakkal fordítható le.
:::

:::solution for=gy-automata
A súly az első, mert egy elutasított csomagnál a többi kérdés értelmetlen. Az *over 20* szigorú, a 20 kg még jó. Az *instead* csere: a csomag nem vész el, máshová kerül.

Az emlékeztető feltétele a mondat pontos fordítása: a harmadik napon, **kivéve**, ha már átvették. Az `or` változat minden át nem vett csomagért minden nap küldene üzenetet.

Az utolsó kérdés a legértékesebb. A leírás hallgat arról, mi történik a negyedik napon. Ezt nem a programozónak kell kitalálnia: meg kell kérdezni. Jobb a terv készítésekor, mint amikor az első csomag már ott ragadt.
:::

:::exercise id=gy-jelentes objective="o4 o2" kind=program ladder=transfer check=gy_jelentes
**Összefoglaló angolul.** Egy fényképmásoló program a végén egyetlen angol mondatban foglalja össze, mi történt. Írj egy `jelentes(masolt, kihagyott, hibas)` függvényt. Az első kettő darabszám, a `hibas` a hibás fájlok nevének listája.

- Mindig kiírja a másoltakat: `"3 photos copied."`, `"1 photo copied."`, `"No photos copied."`
- Ha volt kihagyott, új mondat: `"2 photos skipped."`, `"1 photo skipped."`
- Ha volt hibás, új mondat a nevekkel: `"1 photo failed: a.jpg."`, `"3 photos failed: a.jpg, b.jpg and c.jpg."`
- **Legfeljebb három** név jelenik meg; ha több van, így folytatódik: `"5 photos failed: a.jpg, b.jpg, c.jpg and 2 more."`

A mondatok között egy szóköz van.
:::

```python starter=gy-jelentes
def jelentes(masolt, kihagyott, hibas):
    return ""


print(jelentes(3, 0, []))
print(jelentes(0, 1, ["a.jpg", "b.jpg"]))
print(jelentes(12, 2, ["a.jpg", "b.jpg", "c.jpg", "d.jpg"]))
```

```python solves=gy-jelentes
def fenykep(n):
    if n == 0:
        return "No photos"
    if n == 1:
        return "1 photo"
    return f"{n} photos"


def felsorol(nevek):
    if len(nevek) > 3:
        return f"{', '.join(nevek[:3])} and {len(nevek) - 3} more"
    if len(nevek) == 1:
        return nevek[0]
    return f"{', '.join(nevek[:-1])} and {nevek[-1]}"


def jelentes(masolt, kihagyott, hibas):
    mondatok = [f"{fenykep(masolt)} copied."]
    if kihagyott:
        mondatok.append(f"{fenykep(kihagyott)} skipped.")
    if hibas:
        mondatok.append(f"{fenykep(len(hibas))} failed: {felsorol(hibas)}.")
    return " ".join(mondatok)


print(jelentes(3, 0, []))
print(jelentes(0, 1, ["a.jpg", "b.jpg"]))
print(jelentes(12, 2, ["a.jpg", "b.jpg", "c.jpg", "d.jpg"]))
```

:::hint for=gy-jelentes level=1
Két visszatérő rész van: a darabszám a főnévvel, és a nevek felsorolása. Mindkettőből külön függvény lehet, így a három mondat egyszerű marad.
:::

:::hint for=gy-jelentes level=2
Felsorolásnál három eset: egy név, két vagy három név (*and* az utolsó előtt), és több mint három. A mondatokat gyűjtsd listába, és a végén fűzd össze.
:::

:::solution for=gy-jelentes
A `fenykep` dönti el a számot és a végződést, a `felsorol` a neveket. A fő függvény csak azt mondja meg, melyik mondat kell.

Tipikus hibák: `1 photos`, `0 photos` a `No photos` helyett, pontosan három névnél megjelenő `and 0 more`, és a felesleges vessző az *and* előtt. Az utóbbi angolul nem hibás, de a feladat a vessző nélküli alakot kéri.
:::

## Ellenőrző kérdések

:::check id=k-got objective=o1
Mit jelent ez: `TypeError: greet() missing 1 required positional argument: 'name'`?

- [ ] A `name` változónak nincs értéke.
  Az `is not defined` jelentené ezt.
- [x] A `greet` hívásakor nem adtad meg a kötelező `name` argumentumot.
  *Missing*: hiányzik; *required*: kötelező; *positional*: hely szerinti.
- [ ] Eggyel több argumentumot adtál a kelleténél.
  Az üzenet hiányról szól, nem többletről.
:::

:::solution for=k-got
Hiányzik egy kötelező argumentum.

A négy kérdéssel: fajta: `TypeError`; ki: `greet()`; mit várt: a `name` argumentumot; mit kapott: semmit a helyén.
:::

:::check id=k-tipus objective=o1
Melyik hívás ad `ValueError` hibát, ha a leírás szerint *has the right type but an inappropriate value*?

- [ ] `len(12)`
  Itt a típus rossz: egy számnak nincs hossza. `TypeError`.
- [x] `int("tizenkettő")`
  Szöveget kapott, az jó típus, de ebből a szövegből nem lesz szám.
- [ ] `"12" + 3`
  Szöveg és szám összeadása: `TypeError`.
:::

:::solution for=k-tipus
Az `int("tizenkettő")`.

A típus megfelel, az érték nem. Ez a különbség segít keresni: `TypeError` esetén azt nézd, **mi** került a változóba, `ValueError` esetén azt, hogy **milyen**.
:::

:::check id=k-upto objective=o2
*“You can invite up to 10 people.”* Hány embert hívhatsz meg?

- [ ] Legfeljebb 9-et
  Ez *fewer than 10* volna.
- [x] Legfeljebb 10-et
  Az *up to* a határt is tartalmazza.
- [ ] Legalább 10-et
  Ez *at least 10* volna.
:::

:::solution for=k-upto
Legfeljebb tízet, a tízet is beleértve.

A kódban: `letszam <= 10`.
:::

:::check id=k-unless objective=o2
*“The file is overwritten unless it is read-only.”* Mi történik egy írásvédett (*read-only*) fájllal?

- [ ] Felülírja.
  Az *unless* éppen ezt az esetet veszi ki.
- [x] Nem írja felül.
  Az *unless* kivétel: ha a feltétel igaz, a főmondat nem teljesül.
- [ ] Csak akkor írja felül, ha írásvédett.
  Ez *only if* volna, éppen az ellenkezője.
:::

:::solution for=k-unless
Nem írja felül.

Kódban: `if not irasvedett: felulir()`. Az *unless* helyére képzeld azt, hogy „kivéve, ha”.
:::

:::check id=k-helyben objective=o3
Egy leírás: *“Sorts the items in place. Empty items are ignored.”* Mit tudsz meg belőle?

- [ ] Új, rendezett listát ad, üres elemek nélkül.
  Az *in place* az eredeti módosítását jelenti.
- [x] Az eredeti listát rendezi, és az üres elemekkel nem foglalkozik.
  Hogy az üresek hol maradnak, azt a leírás nem mondja meg: ezt ki kell próbálni.
- [ ] Hibát ad, ha üres elem van a listában.
  Ez *raises an error* volna; az *ignored* hiba nélküli kihagyás.
:::

:::solution for=k-helyben
Az eredetit rendezi, az üreseket figyelmen kívül hagyja.

A leírás hiányos: nem derül ki, hogy az üres elemek a lista végére kerülnek, vagy a helyükön maradnak. Aki ezt észreveszi, tudja, mi legyen az első kísérlete.
:::

:::check id=k-lanc objective=o3
Mi a *maximum upload file size*?

- [ ] A legnagyobb feltöltött fájl
  A lánc utolsó szava a *size*, tehát méretről van szó.
- [ ] A feltöltés legnagyobb sebessége
  A sebesség *speed* volna.
- [x] A feltölthető fájl legnagyobb mérete
  Jobbról balra: méret, a fájlé, a feltöltésé, a legnagyobb.
:::

:::solution for=k-lanc
A feltölthető fájl legnagyobb megengedett mérete.

A főnévlánc végén áll, amiről szó van; az elején lévő szavak azt szűkítik.
:::

:::check id=k-jelentes objective=o4
Melyik hibajelentésből lehet elindulni?

- [ ] *The program is bad, please fix it fast!!!*
  Nem derül ki, mi történt.
- [ ] *I think there is a problem with the numbers sometimes.*
  Melyik számokkal, mikor, és mi a probléma?
- [x] *Enter 0 as the price. Expected: "free". Actual: the program stops with ZeroDivisionError.*
  Megismételhető lépés, várt és tényleges eredmény.
:::

:::solution for=k-jelentes
A harmadik.

Rövid, egyszerű angol, mégis minden benne van. A nyelvtani szépség kevésbé számít, mint a három rész megléte.
:::

:::check id=k-tobbes objective=o4
Egy program ezt írja ki: `0 file deleted.` Mi a helyes?

- [x] `0 files deleted.` vagy `No files deleted.`
  A nulla után többes szám áll.
- [ ] Így jó, mert a nulla nem több egynél.
  Az angolban csak az egy kap egyes számot.
- [ ] `0 file's deleted.`
  Az aposztróf birtoklást jelöl, nem többes számot.
:::

:::solution for=k-tobbes
Többes szám.

A programban ezért a feltétel `n == 1`, és nem `n > 1`: az utóbbi a nullánál hibázna.
:::

:::check id=k-valaszt-hatar objective="o4 o2" kind=choose
Angol leírást írsz a saját függvényedhez: a hangerő 0 és 10 közötti egész szám lehet, és mindkét szélső érték jó. Melyik mondat a legjobb?

- [ ] *The volume must be between 0 and 10.*
  Az olvasó nem tudja, a 0 és a 10 benne van-e. Lesz, aki kipróbálja, és lesz, aki rosszul tippel.
- [x] *The volume must be a whole number from 0 to 10, inclusive.*
  A határ, a fajta és a két szélső érték is egyértelmű.
- [ ] *The volume should be normal, not too high.*
  Ebből nem lehet programot írni.
:::

:::solution for=k-valaszt-hatar
A második.

Olvasás közben te is az *inclusive* szót kerested. Íráskor ugyanezt add meg másnak. A *must* is szándékos: nem ajánlás, hanem követelmény.
:::

:::check id=k-valaszt-uzenet objective=o4 kind=choose
A programod nem találja a megadott képet. Mit írjon ki?

- [ ] *Error!*
  Mi a hiba? Mit tegyen, aki olvassa?
- [ ] *An unexpected problem has unfortunately occurred while the requested operation was being executed.*
  Hosszú, udvarias, és semmit sem mond.
- [x] *File not found: tabor.jpg*
  Mi történt, és mivel. Aki olvassa, tudja, melyik nevet nézze meg.
:::

:::solution for=k-valaszt-uzenet
A harmadik.

Ugyanaz a felépítés, mint a Python üzeneteinél: fajta, kettőspont, részlet. Ha tudod, mit várt a program, azt is írd mellé, ahogy az *expected … got …* teszi.
:::

## Vizsgafeladat

:::exam id=v-kolcsonzo objective="o2 o3" check=v_kolcsonzo
**Kerékpárkölcsönző angol szabályzata.** Írd meg az `osszeg(orak, bicikli, tag=False)` függvényt:

> *The price is 900 Ft per hour per bicycle. Rentals of 4 hours or more get a 20% discount. Members get a further 1 000 Ft off, unless the price is below 5 000 Ft after the discount. Up to 6 bicycles can be rented at once; for more, or for fewer than one, None is returned. If hours is zero, the price is 0. The price is never negative.*

Az eredmény egész forint; a kedvezményes árnál az egész osztás megfelel.

Szövegben válaszolj: van-e olyan bemenet, amelynél az utolsó mondat (*never negative*) valóban számít? Indokold.
:::

:::solution for=v-kolcsonzo
A szabályzat sorrendje a kód sorrendje: előbb a kizárás, aztán az alapár, a kedvezmény, végül a tagok levonása.

```python id=ex7 level=3
def osszeg(orak, bicikli, tag=False):
    """A kölcsönzés ára forintban, vagy None, ha a darabszám nem megengedett."""
    if not 1 <= bicikli <= 6:
        return None
    ar = 900 * orak * bicikli
    if orak >= 4:
        ar = ar * 80 // 100
    if tag and not ar < 5000:
        ar -= 1000
    return ar

print(osszeg(3, 1), osszeg(4, 1), osszeg(4, 2))
print(osszeg(4, 2, True), osszeg(2, 2, True), osszeg(0, 3, True))
print(osszeg(2, 6), osszeg(2, 7), osszeg(2, 0))
```

```output for=ex7
2700 2880 5760
4760 3600 0
10800 None None
```

**A szöveges kérdés.** Nincs ilyen. Az 1000 forintos levonás csak akkor jár, ha az ár legalább 5000 forint, így legfeljebb 4000-re csökken. Az utolsó mondat tehát a többi szabályból következik. Attól még hasznos: ha valaki később módosítja a levonást, a mondat megmondja, mit nem szabad elrontani.

**Értékelés.** A megoldás jó, ha a *4 hours or more* a négyet is tartalmazza, a *below 5 000* az 5000-et nem, a határ a kedvezmény **utáni** árra vonatkozik, és a hét kerékpár `None`. A szöveges válasz akkor teljes, ha a legkisebb lehetséges árat is megnevezi.
:::

:::explain for=ex7
- L1-2: A tagság elhagyható, az alapérték szerint nem tag. A docstring a különleges esetet, a `None`-t is említi.
- L3-4: *Up to 6*: a hat még jó. *Fewer than one*: a nulla már nem. A kizárás elöl áll, így utána már csak érvényes darabszámmal kell számolni.
- L5: Alapár: óra és darab szerint. Nulla óránál magától nulla lesz.
- L6-7: *4 hours or more*: a négy óra már beletartozik. A húsz százalék kedvezményt egész osztással számoljuk, így egész forint marad.
- L8-9: *Unless … below 5 000*: a tagadás ugyanúgy van kiírva, ahogy a mondatban. A határ a kedvezmény utáni árra vonatkozik, ezért ez a lépés a második helyen áll.
- L10: Az ár egész forintban.
- L12: A négyórás határ két oldala, és két kerékpár.
- L13: Tagok: a határ fölött, a határ alatt, és nulla óra.
- L14: Hat, hét és nulla kerékpár.
:::

## A saját programod

:::project id=pj-szotar builds_on="P7 F7" check=pj_szotar
**A saját szószedeted.** Írj programot, amely megmutatja, egy angol szövegből melyik szavakat érdemes megtanulnod. A leírása angol, ahogy a valóságban is lenne:

> *The first input line contains the words you already know, separated by spaces. The following lines are the text, up to the first empty line. The program prints how many unknown words the text contains, then at most ten of them, most frequent first; words with equal counts are listed alphabetically. Case is ignored. The characters `. , ; : ! ? ( )` at the edges of a word are not part of it. Words shorter than three letters are skipped.*

A kimenet alakja:

```
3 unknown words
separator 2
found 1
omitted 1
```

Egy ismeretlen szónál `1 unknown word`, ha nincs ilyen, `No unknown words`.

**Amit te döntesz el:** hogyan bontod függvényekre, és milyen sorrendben hajtod végre a szabályokat. Ha kész, másold be egy valódi leírás néhány mondatát.
:::

```python solves=pj-szotar
JELEK = ".,;:!?()"


def tisztit(szo):
    return szo.strip(JELEK).lower()


def ismeretlenek(sorok, ismert):
    darab = {}
    for sor in sorok:
        for szo in sor.split():
            szo = tisztit(szo)
            if len(szo) >= 3 and szo not in ismert:
                darab[szo] = darab.get(szo, 0) + 1
    return darab


ismert = {szo.lower() for szo in input().split()}
sorok = []
sor = input()
while sor != "":
    sorok.append(sor)
    sor = input()

darab = ismeretlenek(sorok, ismert)
if not darab:
    print("No unknown words")
elif len(darab) == 1:
    print("1 unknown word")
else:
    print(len(darab), "unknown words")
for szo, db in sorted(darab.items(), key=lambda par: (-par[1], par[0]))[:10]:
    print(szo, db)
```

:::hint for=pj-szotar level=1
Írd le magyarul mondatonként a szabályokat. Egy a sorrendről szól: előbb le kell venni az írásjeleket, és csak utána lehet megnézni a szó hosszát.
:::

:::hint for=pj-szotar level=2
Lépések: ismert szavak halmaza; sorok olvasása az üresig; szavak tisztítása; szűrés; számlálás szótárban; rendezés `(-darab, szó)` szerint; kiírás. Az első sor az **összes** ismeretlen szó számát mondja, nem a kiírtakét.
:::

:::solution for=pj-szotar
Egy lehetséges felbontás:

- `tisztit(szo)`: írásjelek a széleken, kisbetű;
- `ismeretlenek(szoveg, ismert)`: szótár, szó → darab;
- a főprogram: beolvasás, rendezés, kiírás.

Három pont, ahol a leírás dönt: az *at most ten* tíz sort enged, de a fejlécben az összes szó száma áll; az *up to the first empty line* miatt az üres sor utáni szöveg nem számít; a *shorter than three* miatt a hárombetűsek maradnak.

Ezzel a programmal minden új témánál megnézheted, mely szavak fognak visszatérni, mielőtt nekilátsz az olvasásnak.
:::

:::summary
- A hibaüzenet utolsó sora: a hiba fajtája, kettőspont, részletek. Kérdezd meg: ki panaszkodik, mit várt, mit kapott?
- Az *at least*, az *at most* és az *up to* a határt is tartalmazza; a *more than*, a *fewer than* és a *below* nem.
- Az *unless* kivétel, az *otherwise* a maradék eset, az *if omitted* alapérték, az *instead* csere.
- Leírásból program öt lépésben: bontsd, párosítsd (eset és teendő), jelöld a határt, keresd a hiányzót, készíts próbát. Csak ezután jön a kód.
- Írni röviden, jelen időben, egy gondolattal: *3 files copied*, *Expected*, *Actual*.
- Következik a [15. fejezet](chapter:O7a): a Git, amely megőrzi a projektjeid minden állapotát.
:::
