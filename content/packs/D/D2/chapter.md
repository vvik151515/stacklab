---
id: D2
title: "Első saját tesztek: assert, határértékek, regresszió"
title_en: "Your first tests: assert, boundaries, regression"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Egy függvényhez assert utasításokkal tesztet írsz, és egy elbukott tesztből megmondod, mi volt az elvárás és mi lett helyette.", competency: software-testing}
  - {id: o2, text: "Egy leírásból kiválasztod a tesztelendő eseteket: egyet-egyet minden csoportból, és mindkét oldalt minden határon.", competency: software-testing}
  - {id: o3, text: "Hibajavítás előtt tesztet írsz, amely kimutatja a hibát, és a javítás után is megőrzöd.", competency: software-testing, own_work: true}
  - {id: o4, text: "Elrontott változatokkal megméred, mennyit ér egy tesztkészlet, és pótolod, ami hiányzik belőle.", competency: software-testing}
terms: [teszt, állítás, várt érték, értékcsoport, határérték, regresszió, regressziós teszt, tesztkészlet, elrontott változat, törékeny teszt]
exempt: {}
---

# Első saját tesztek: assert, határértékek, regresszió

Eddig minden feladatodnál ott volt a gomb: *Ellenőrzés*. Valaki más már kitalálta, mivel kell kipróbálni a programodat. A saját projektjeidben nincs ilyen gomb. Átírsz egy sort, elindítod, ránézel, jónak látszik, és három nap múlva derül ki, hogy közben elromlott valami, amihez hozzá sem nyúltál.

Ebben a fejezetben a gombot te készíted el. Kell hozzá egyetlen új szó, az `assert`, és egy sokkal nehezebb tudás: **mivel** érdemes kipróbálni egy programot. A végén azt is megméred, mennyit ér a saját teszted, mert egy gyenge teszt rosszabb is lehet a semminél: megnyugtat, amikor nem kellene.

:::prereq chapter=D1
A [12. fejezetből](chapter:D1): fájlok egy projektmappában, futtatás terminálból.

A korábbiakból a függvények (visszatérési értékkel), a listák és a szótárak kellenek, és az, hogy egy függvényt zárójel nélkül át lehet adni egy másiknak. Ezt a [6. fejezetben](chapter:P6) a `key=foglaltsag` írásmódnál láttad.
:::

## Amit eddig szemmel csináltál

Egy mozi jegyára: 6 éves kor alatt ingyenes, 18 alatt és 65-től 1200 forint, a többieknek 2400. Kész a függvény. Honnan tudod, hogy jó? Kiírod néhány értékre, és **fejben** összeveted azzal, aminek lennie kell. Ez már teszt, csak három baja van: minden módosítás után újra kellene csinálni, unalmas, és a századik szám fölött átsiklik a szem.

Mondd meg inkább a gépnek, mit vársz, és az összehasonlítást bízd rá:

```python id=ex1 level=1
def jegyar(kor):
    if kor < 6:
        return 0
    if kor < 18 or kor >= 65:
        return 1200
    return 2400

assert jegyar(4) == 0
assert jegyar(10) == 1200
assert jegyar(30) == 2400
print("minden rendben")
```

```output for=ex1
minden rendben
```

:::explain for=ex1
- L1-6: A vizsgált függvény a korból jegyárat számol. Hat év alatt ingyenes a belépés; a 18 év alattiak és a 65 évesek vagy idősebbek 1200, mindenki más 2400 forintot fizet.
- L8-10: Három állítás, mindhárom csoportra egy. Az első ezt mondja: „a 4 évesekre a `jegyar` 0-t ad”. Ha ez igaz, a program szó nélkül továbbmegy a következő sorra.
- L11: Idáig csak akkor jut el a program, ha mindhárom állítás igaz volt.
:::

A csend tehát jó hír. Most egy hibás változat: valaki `<` helyett `<=` jelet írt. Két állítás vizsgálja. Futtatás előtt mondd meg: melyik veszi észre a hibát, és miért nem veszi észre a másik?

```python id=ex2 level=1 expect=error
def jegyar(kor):
    if kor <= 6:
        return 0
    if kor < 18 or kor >= 65:
        return 1200
    return 2400

assert jegyar(30) == 2400
assert jegyar(6) == 1200, f"6 évesen 1200 kellene, de {jegyar(6)} lett"
print("minden rendben")
```

```output for=ex2
AssertionError: 6 évesen 1200 kellene, de 0 lett
```

:::explain for=ex2
- L1-3: A függvény majdnem ugyanaz, de az első feltételben `<` helyett `<=` áll. Emiatt a 6 évesek is az ingyenes ágba kerülnek, pedig nekik már fizetniük kellene.
- L4-6: A többi feltétel jó. Ezért a hibás függvény a legtöbb korra helyes árat ad, és kevés próbával könnyű jónak hinni.
- L8: Harminc évesen mindkét feltétel hamis, ezért 2400 az eredmény, ahogy kell. Ez az állítás igaz, de a hibáról semmit nem árul el, mert nem abba a csoportba tartozik, ahol a hiba van.
- L9: Hat évesen a függvény 0-t ad 1200 helyett, tehát az állítás hamis, és a program itt megáll. A vessző utáni szöveg a hibaüzenetbe kerül: mit vártál, és mit kaptál.
- L10: Ez a sor már nem fut le, ezért nem látod a „minden rendben” szöveget.
:::

:::concept id=fo-assert title="Az assert állítás" covers="assert"
**Milyen problémát old meg?** A kiírt eredményt valakinek el kell olvasnia. Az ember elfárad, a gép nem.

**Hogyan működik?** Az `assert feltétel` egy [[állítás]]: azt mondod a gépnek, hogy ennek itt igaznak **kell** lennie. Ha igaz, a program csendben továbbmegy. Ha hamis, `AssertionError` hibával megáll. A vessző után írt szöveg a hibaüzenet része lesz. A [[teszt]] ilyen állítások sora: meghívod a függvényt ismert bemenettel, és összehasonlítod az eredményt a [[várt érték|várt értékkel]].

**Miről ismered fel?** Átírtál egy sort, elindítod a programot, és **ránézéssel** döntöd el, jó-e. Ha ezt ugyanazzal a függvénnyel másodszor csinálod, írd le inkább, mit vártál. A teszt közben leírás is: megmutatja, mi jár 6 éves korban.

**Mire figyelj?** Ne tedd zárójelbe a kettőt együtt: az `assert (jegyar(6) == 1200, "szöveg")` egy kételemű tuple-t vizsgál, az pedig mindig igaz. És ne ezzel ellenőrizd a felhasználó által begépelt adatot: az `assert` a **program** hibáinak keresésére való, és ki is kapcsolható.
:::

:::claim id=c-assert
Az `assert` arra szolgál, hogy hibakereső állításokat helyezz el a programban.
:::

:::claim id=c-kikapcsol
Ha a Pythont a `-O` kapcsolóval indítják, az `assert` utasítások kimaradnak a programból.
:::

:::exercise id=pb-megall objective=o1 kind=predict ladder=try check=pb_megall
**Hol áll meg, és mit mond?** Egy bolt a végösszeget a legközelebbi tízesre kerekíti; a pontosan félúton lévőt felfelé. Az alábbi teszt egy hibás függvényt vizsgál.

```python runnable=false
def kerekit(ar):
    return ar // 10 * 10

for ar, vart in [(100, 100), (104, 100), (105, 110), (109, 110), (0, 0)]:
    kapott = kerekit(ar)
    print(ar)
    assert kapott == vart, f"{ar}: {vart} kellene, de {kapott} lett"
print("rendben")
```
:::

```python starter=pb-megall
# Hány számot ír ki a program, mielőtt megáll?
kiirt = "?"

# Mi áll az AssertionError: után? (a teljes szöveg)
uzenet = "?"

# A 109-es eset is hibás eredményt adna. Kiderül ez most? "igen" vagy "nem"
masik = "?"
```

```python solves=pb-megall
kiirt = 3
uzenet = "105: 110 kellene, de 100 lett"
masik = "nem"
```

:::hint for=pb-megall level=1
A `//` lefelé kerekít: a 104-ből 100 lesz, és ez véletlenül jó. Melyik az első szám, ahol a lefelé és a legközelebbi eltér?
:::

:::solution for=pb-megall
A 100 és a 104 átmegy, a 105 kiíródik, és utána áll meg a program: három szám. A függvény minden árat lefelé kerekít, ezért a 104 csak **véletlenül** jó.

A 109-ig el sem jut. Az `assert` az első hibánál megáll, a többi esetről semmit nem mond. Ha mindet látni akarod, ki kell íratni őket, ahogy a [4. példában](example:ex4) majd látod.
:::

A várt értéket mindig a **leírásból** vedd, és ne a program kimenetéből. Ha kiírod, mit ad a függvény, és azt másolod be várt értéknek, a teszt csak annyit állít: a program azt csinálja, amit csinál.

Ha egy teszt elbukik, két gyanúsított van: a függvény és maga a teszt. Előbb a leírást olvasd el újra, és csak utána nyúlj bármelyikhez.

Mostantól a tesztet is függvénybe tesszük, és a vizsgált függvényt **paraméterként** kapja meg. Így ugyanazt a tesztet több változaton is ki lehet próbálni:

:::exercise id=pb-honap objective="o1" kind=program ladder=try check=pb_honap
**Hány napos a hónap?** Valaki írt egy `napok(honap)` függvényt, amely az 1–12 számhoz megadja, hány napos a hónap egy **nem** szökőévben. Írj hozzá tesztet: a `teszt(napok)` hibával álljon meg, ha a kapott függvény rossz, és csendben fusson végig, ha jó.

Legyen benne legalább egy 31, egy 30 napos hónap és a február. Az ellenőrzés egy jó és több rossz `napok` függvényt is odaad a tesztednek: a jót át kell engednie, a rosszakat mind meg kell fognia. Köztük van egy olyan is, amelyik a legtöbb hónapra jó választ ad.
:::

```python starter=pb-honap
def teszt(napok):
    assert napok(1) == 31


def napok(honap):
    if honap == 2:
        return 28
    return 30 if honap in [4, 6, 9, 11] else 31


teszt(napok)
print("rendben")
```

```python solves=pb-honap
def teszt(napok):
    assert napok(1) == 31, f"január: 31 kellene, de {napok(1)} lett"
    assert napok(2) == 28, f"február: 28 kellene, de {napok(2)} lett"
    assert napok(4) == 30, f"április: 30 kellene, de {napok(4)} lett"
    assert napok(8) == 31, f"augusztus: 31 kellene, de {napok(8)} lett"
    assert napok(11) == 30, f"november: 30 kellene, de {napok(11)} lett"


def napok(honap):
    if honap == 2:
        return 28
    return 30 if honap in [4, 6, 9, 11] else 31


teszt(napok)
print("rendben")
```

:::hint for=pb-honap level=1
A `teszt` belsejében a `napok` név azt a függvényt jelenti, amelyet éppen kapott. Olyan hónapokat válassz, ahol valaki könnyen téved: hol törik meg a 31–30–31 váltakozás?
:::

:::solution for=pb-honap
Három állítás már sokat fog, de a váltakozás július és augusztus között megtörik: mindkettő 31 napos. Aki azt hiszi, hogy a páros hónapok mind 30 naposak, annak a programja januárra és áprilisra jót ad.

Ugyanezt a hibát a november is leleplezi, mert páratlan, mégis 30 napos. A jó tesztadat ott van, ahol a **hihető tévedések** eltérnek az igazságtól.
:::

## Mit érdemes tesztelni?

A `jegyar` minden életkorra ad valamit. Nem próbálod ki 0-tól 120-ig mindet, és nem is kell: a 30 és a 31 éves ugyanazon az ágon megy végig. Ha az egyik jó, a másik is az.

:::figure id=f-csoportok src=csoportok.svg alt="Számegyenes az életkorral, négy szakasszal: 0–5 ingyenes, 6–17 gyerekár 1200, 18–64 teljes ár 2400, 65-től 1200. Minden határ két oldalán pont jelöli a tesztelendő értékeket: 5 és 6, 17 és 18, 64 és 65. A szakaszok belsejében egy-egy halványabb pont áll."
Négy csoport, három határ. A tévedések gyakran éppen a határon vannak, ezért oda két pont kell.
:::

:::concept id=fo-hatar title="Értékcsoport és határérték"
**Milyen problémát old meg?** Mindent kipróbálni lehetetlen, vaktában válogatni pedig félrevezető: húsz jó eset sem ér semmit, ha mind ugyanabból a csoportból való.

**Hogyan működik?** Az [[értékcsoport]] olyan bemenetek halmaza, amelyekkel a leírás szerint **ugyanaz** történik. Mindegyikből elég egy. A [[határérték]] az a bemenet, ahol a csoport véget ér. Ott a két szomszédos érték kell: az utolsó, amelyik még beletartozik, és az első, amelyik már nem. Végül a különlegesek: üres lista, üres szöveg, nulla, egyetlen elem, két egyforma.

**Miről ismered fel?** A leírásban ilyen szavak állnak: „legalább”, „alatt”, „legfeljebb”, „-tól”, „ha nincs”. Mindegyik egy csoport szélét jelöli ki, legyen szó számról, szöveghosszról, dátumról vagy egy lista méretéről.

**Mire figyelj?** A csoportokat a **leírásból** olvasd ki, ne a kódból. Ha a kódból elfelejtettek egy ágat, a kód alapján készült tesztből is hiányozni fog.
:::

### Ha nem tudod, mivel kezdd

Üres tesztfájl előtt ülni ugyanolyan kényelmetlen, mint üres lap előtt. Ne a kódot nézd, és ne eseteken gondolkodj, hanem menj végig a **leírás szavain**. Mindegyik szó, amelyik választ, kér egy-két próbát:

| A leírás szava | Amire kérdez | Próbák |
| --- | --- | --- |
| „18 éves **kortól**”, „**legalább** 18” | a 18 már beletartozik? | 17 és 18 |
| „18 éves kor **alatt**” | a 18 még beletartozik? | 17 és 18 |
| „**legfeljebb** 40 cm” | a 40 még beletartozik? | 40 és 41 |
| „**ha nincs** menetrend” | mi történik üresen? | `[]`, `""` vagy 0 |
| „a **leghosszabb**”, „az **első**” | mi van, ha kettő egyforma? És ha nem az áll elöl? | holtverseny; keverten megadott lista |
| „**egymást követő** három nap” | baj, ha megszakad? | három nap, közte egy kihagyással |

Az első két sor próbái azonosak, csak a várt értékekre kell figyelni. Ha a leírás egy ilyen szónál nem egyértelmű, akkor nem a teszttel van baj: meg kell kérdezni, mit szeretnének.

Sok hasonló esethez nem kell sok `assert` sor. Tedd az eseteket táblázatba, és egyetlen ciklus végigmegy rajtuk:

```python id=ex3 level=2
ESETEK = [
    (0, 0), (5, 0),
    (6, 1200), (17, 1200),
    (18, 2400), (64, 2400),
    (65, 1200),
]

def teszt_jegyar(jegyar):
    for kor, vart in ESETEK:
        kapott = jegyar(kor)
        assert kapott == vart, f"{kor} évesen {vart} kellene, de {kapott} lett"

def jegyar(kor):
    if kor < 6:
        return 0
    if kor < 18 or kor >= 65:
        return 1200
    return 2400

teszt_jegyar(jegyar)
print(len(ESETEK), "eset rendben")
```

```output for=ex3
7 eset rendben
```

:::explain for=ex3
- L1-6: A táblázat minden sora egy csoport, minden pár egy eset: a kor és a hozzá várt ár. Csoportonként a legkisebb és a legnagyobb értéket vettük fel, mert a hibák a határokon szoktak lenni. A legidősebbeknek csak alsó határuk van.
- L8-10: A teszt paraméterként kapja meg a vizsgált függvényt, így bármelyik változatra ráereszthető. Minden esetnél egyszer hívja meg, és megjegyzi az eredményt, mert az üzenetben is szükség lesz rá.
- L11: Az üzenet megnevezi, **melyik** eset bukott el. Enélkül a táblázatban kellene keresgélni.
- L13-18: A vizsgált függvény.
- L20-21: Lefuttatjuk a tesztet. Ha a program a kiírásig eljut, mind a hét eset jó.
:::

:::exercise id=pb-esetek objective=o2 kind=design ladder=try check=pb_esetek
**Mit várunk, és hol?** Egy könyvtár szabálya: *a kölcsönzés 21 napig díjtalan. Utána minden további nap 50 forint, de a díj legfeljebb 3000 forint.* Még nincs egyetlen sor kód sem. Számold ki kézzel, milyen esetek kerüljenek a táblázatba.
:::

```python starter=pb-esetek
# Hány csoport van? (ahol a leírás szerint másképp kell számolni)
csoportok = "?"

# Az első határ két oldala: hány nap, és mennyi a díj?
meg_dijtalan = ("?", "?")
mar_dijas = ("?", "?")

# Melyik az a nap, amikor a díj először éri el a 3000 forintot?
plafon = "?"

# Mennyi a díj az azt követő napon?
utana = "?"
```

```python solves=pb-esetek
csoportok = 3
meg_dijtalan = (21, 0)
mar_dijas = (22, 50)
plafon = 81
utana = 3000
```

:::hint for=pb-esetek level=1
A 3000 forint hány napi díj? Ennyi nappal a 21. **után** jársz.
:::

:::solution for=pb-esetek
A csoportok: díjtalan, naponta nő, elérte a legtöbbet. A 3000 forint 60 napi díj, tehát a 21 + 60 = 81. napon áll be, és a 82. napon sem több.

A második határnál érdemes a 80. napot is felvenni (2950 forint). Az a program, amely 2500 forintnál vág, vagy amelyik elfelejti a felső határt, így biztosan lebukik.

Az öt számot a leírásból kaptad, kód nélkül. Ha a programod mást ad, van mit megbeszélni vele.
:::

Új eset felvétele mostantól egyetlen sor. Ennyibe kerül, ha legközelebb eszedbe jut valami.

:::exercise id=pb-hatarok objective="o2" kind=program ladder=try check=pb_hatarok
**Melyik értékeket próbáljam ki?** Írj egy `hatarok(kezdetek, legkisebb)` függvényt, amely egész számokra megadja a kipróbálandó értékeket. A `kezdetek` azoknak a számoknak a listája, amelyeknél új csoport **kezdődik** (a mozinál `[6, 18, 65]`), a `legkisebb` a legkisebb értelmes bemenet (ott 0).

Az eredmény növekvő lista, ismétlés nélkül: a legkisebb érték, továbbá minden kezdet és az előtte álló szám. Ami kisebb a legkisebb értelmes bemenetnél, az maradjon ki.
:::

```python starter=pb-hatarok
def hatarok(kezdetek, legkisebb):
    return []


print(hatarok([6, 18, 65], 0))
```

```python solves=pb-hatarok
def hatarok(kezdetek, legkisebb):
    ertekek = {legkisebb}
    for kezdet in kezdetek:
        ertekek.add(kezdet - 1)
        ertekek.add(kezdet)
    return sorted(ertek for ertek in ertekek if ertek >= legkisebb)


print(hatarok([6, 18, 65], 0))
```

:::hint for=pb-hatarok level=1
Az ismétlés elkerülésére halmaz való. Két szomszédos csoport is adhatja ugyanazt a számot: `[5, 6]` esetén az 5 egyszerre kezdet és „előtte álló”.
:::

:::solution for=pb-hatarok
Halmazba gyűjtve az ismétlés magától kiesik, a végén a szűrés és a rendezés következik.

Vedd észre, mit **nem** tud ez a függvény: a várt értékeket. Azt csak a leírásból lehet megtudni. A gép felsorolja, hová nézz, de hogy mit kell ott látni, azt neked kell megmondanod.
:::

## Teszt a hiba után

Egy filmklub honlapja kiírja a filmek hosszát. Hibajelentés érkezik: „A 65 perces film mellett ez áll: **1:5**.” Csábító, hogy azonnal megjavítsd. Előbb viszont írd le tesztként, amit a jelentés állít:

```python id=ex4 level=2
def regi(perc):
    return f"{perc // 60}:{perc % 60}"

def javitott(perc):
    return f"{perc // 60}:{perc % 60:02}"

ESETEK = [(65, "1:05"), (90, "1:30"), (120, "2:00")]
for nev, hossz in [("régi", regi), ("javított", javitott)]:
    for perc, vart in ESETEK:
        jel = "jó " if hossz(perc) == vart else "ROSSZ"
        print(nev, perc, jel, hossz(perc))
```

```output for=ex4
régi 65 ROSSZ 1:5
régi 90 jó  1:30
régi 120 ROSSZ 2:0
javított 65 jó  1:05
javított 90 jó  1:30
javított 120 jó  2:00
```

:::explain for=ex4
- L1-2: A bejelentett változat. A percet úgy írja ki, ahogy kijön: 5-nek, és nem 05-nek.
- L4-5: A javításban a `:02` legalább két jegyre egészíti ki a számot, nullával.
- L7: Három eset: a bejelentésben szereplő, egy olyan, amelyik eddig is jó volt, és egy rokona, a kerek óra.
- L8-11: Mindkét változatot minden eseten kipróbáljuk. Most nem `assert` dönt, hanem kiírjuk az eredményt, mert nem akarunk megállni az első hibánál: látni szeretnénk, melyik eset volt rossz a javítás előtt, és mi lett belőle utána.
:::

A régi változat két esetben is hibás. A rokon esetet (120 perc) senki nem jelentette, a teszt mégis megtalálta. A 90 perces azt őrzi, hogy a javítás ne rontsa el, ami eddig jó volt.

:::concept id=fo-regresszio title="Regressziós teszt"
**Milyen problémát old meg?** Ugyanaz a hiba vissza szokott jönni: valaki fél év múlva „egyszerűsíti” a sort, amelynek az okát már senki nem ismeri. Azt, hogy valami, ami működött, egy változtatás után elromlik, [[regresszió|regressziónak]] hívják.

**Hogyan működik?** Négy lépés, ebben a sorrendben.

1. Tesztet írsz a bejelentett esetre.
2. Lefuttatod a **hibás** programon, és megnézed, hogy elbukik, méghozzá azért, amiért vártad.
3. Javítasz.
4. Minden tesztet lefuttatsz, nem csak az újat.

Az így született teszt a [[regressziós teszt]], és örökre a többi között marad.

**Miről ismered fel?** Olyan hiba érkezett, amelyet **nem** a tesztjeid találtak meg. Ez azt jelenti, hogy lyuk volt közöttük, és most pontosan tudod, hol.

**Mire figyelj?** A 2. lépést könnyű kihagyni, pedig ez a bizonyíték. Az a teszt, amelyet sosem láttál elbukni, lehet, hogy sosem bukik el.
:::

:::claim id=c-regresszio
Ha egy próbálkozás hibát talál, érdemes automatikus tesztet is felvenni hozzá, hogy a hiba ne térhessen vissza.
:::

:::exercise id=pb-sorrend objective=o3 kind=design ladder=try check=pb_sorrend
**Milyen sorrendben?** Bejelentés érkezik: *„A naptár szerint február 30-án lesz a koncert.”* Négy lépés vár rád, rakd őket sorba. A lépések: `"javítás"`, `"új teszt"`, `"minden teszt"`, `"elbukik-e"`.
:::

```python starter=pb-sorrend
elso = "?"
masodik = "?"
harmadik = "?"
negyedik = "?"

# Az új teszt a hibás programon is zöld. Mit teszel?
# "javítok" / "újraolvasom a bejelentést" / "törlöm a tesztet"
zold = "?"
```

```python solves=pb-sorrend
elso = "új teszt"
masodik = "elbukik-e"
harmadik = "javítás"
negyedik = "minden teszt"
zold = "újraolvasom a bejelentést"
```

:::hint for=pb-sorrend level=1
Melyik lépés bizonyítja, hogy a teszted erről a hibáról szól? Az még a javítás előtt kell.
:::

:::solution for=pb-sorrend
Előbb a teszt, aztán a bizonyíték, hogy elbukik, utána a javítás, végül az összes teszt.

Ha az új teszt a hibás programon is zöld, akkor nem azt próbálja ki, amiről a bejelentés szól: más a dátum, más a bemenet, vagy félreértetted a panaszt. Aki ilyenkor javítani kezd, vaktában dolgozik.
:::

:::exercise id=pb-monogram objective="o3" kind=program ladder=try check=pb_monogram
**Bejelentett hiba.** Egy iskola programja monogramot készít: `monogram("Kiss Anna")` értéke `"KA"`. A bejelentés: *„Nagy  Béla nevénél leáll, valaki két szóközt írt be.”*

1. Írd meg a `teszt(monogram)` függvényt, amely kimutatja ezt a hibát, és azt is őrzi, ami eddig jó volt (két- és háromtagú név).
2. Csak ezután javítsd ki a `monogram` függvényt.
:::

```python starter=pb-monogram
def monogram(nev):
    return "".join(resz[0] for resz in nev.split(" "))


def teszt(monogram):
    pass


teszt(monogram)
print("rendben")
```

```python solves=pb-monogram
def monogram(nev):
    return "".join(resz[0] for resz in nev.split())


def teszt(monogram):
    esetek = [("Kiss Anna", "KA"), ("Kovács Éva Mária", "KÉM"), ("Nagy  Béla", "NB")]
    for nev, vart in esetek:
        kapott = monogram(nev)
        assert kapott == vart, f"{nev!r}: {vart} kellene, de {kapott} lett"


teszt(monogram)
print("rendben")
```

:::hint for=pb-monogram level=1
Futtasd a tesztedet a régi `monogram` függvénnyel. `IndexError` hibával kell leállnia: ez is elbukott teszt, bár nem az `assert` jelzett. Melyik darabnak nincs 0. karaktere?
:::

:::solution for=pb-monogram
A `split(" ")` két szóköz között egy **üres** szöveget is ad, annak pedig nincs első karaktere. Az üres `split()` bármennyi szóközt egyetlen elválasztónak vesz.

A háromtagú név a tesztben nem a hibáról szól, hanem a javításról: megfogja azt, aki a két szóköz kezelése közben véletlenül csak az első és az utolsó tagot tartaná meg.
:::

## Teszt külön fájlban

A saját projektedben a program és a tesztje két külön fájl: a programot átadod másnak, a teszt pedig melletted dolgozik. Egy mozi projektje így néz ki:

```terminal id=t1 level=2 start=mozi
> dir -Name
jegy.py
teszt_jegy.py
> Get-Content teszt_jegy.py -Encoding utf8
from jegy import jegyar

ESETEK = [(5, 0), (6, 1200), (17, 1200), (18, 2400), (64, 2400), (65, 1200)]

for kor, vart in ESETEK:
    kapott = jegyar(kor)
    assert kapott == vart, f"{kor} évesen {vart} kellene, de {kapott} lett"
print(len(ESETEK), "eset rendben")
> python teszt_jegy.py
6 eset rendben
```

:::explain for=t1
- L1: A `jegy.py` a kész függvényt tartalmazza, a `teszt_jegy.py` a tesztjét.
- L4: A tesztfájl tartalma. Az első sora a mellette lévő `jegy.py` fájlból veszi át a `jegyar` függvényt; a `.py` nem kell. Az ékezetek miatt kell az `-Encoding utf8`.
- L13: Csak a tesztet indítjuk el, az meghívja a másik fájl függvényét.
:::

Az `import` a saját fájljaiddal ugyanúgy működik, mint a `math` modullal: a Python abban a mappában is keres, ahol az elindított program van.

Most valaki átírja az idősek korhatárát 65-ről 62-re, és lefuttatja a tesztet:

```terminal id=t2 level=2 after=t1 start=mozi_hatvanketto
> python teszt_jegy.py
Traceback (most recent call last):
…
AssertionError: 64 évesen 2400 kellene, de 1200 lett
> $LASTEXITCODE
1
```

:::explain for=t2
- L1: A teszt elbukik, és megnevezi az esetet. Ha a korhatár szándékosan változott, a **leírás** is változott: ilyenkor a tesztet is át kell írni. Ha nem szándékos, most kiderült, még mielőtt bárki jegyet vett volna.
- L5: A program kilépési kódja. A 0 azt jelenti, hogy rendben lefutott, minden más hibát. Más programok ebből tudják meg, sikerült-e a teszt.
:::

### Mi történik az `import` sorában?

A mozi eddigi `jegy.py` fájljában egyetlen függvény volt. Egy valódi programban más is szokott lenni: állandó értékek, bekérés, kiírás. Valaki a függvény alá írta a mai ártáblát is:

```python runnable=false
TELJES = 2400

def jegyar(kor):
    if kor < 6:
        return 0
    if kor < 18 or kor >= 65:
        return TELJES // 2
    return TELJES

print("Jegyek a mai vetítésre")
for kor in [5, 30]:
    print(kor, "évesen:", jegyar(kor), "Ft")
```

A teszthez senki nem nyúlt. Az első sora most is csak a függvényt kéri: `from jegy import jegyar`. Tippeld meg, hány sort ír ki a teszt:

```terminal id=t3 level=2 start=mozi_foprogram
> python teszt_jegy.py
Jegyek a mai vetítésre
5 évesen: 0 Ft
30 évesen: 2400 Ft
6 eset rendben
```

:::explain for=t3
- L1: Három idegen sor jelenik meg, mielőtt a teszt a saját sorát kiírná. Az ártábla a `jegy.py` végéről való.
:::

Az `import` nem kivág egy függvényt a másik fájlból, hanem **lefuttatja az egész fájlt**, felülről lefelé, ahogy a `python jegy.py` parancs tenné. Másképp nem is tudná: a `def` is utasítás, a `jegyar` név attól jön létre, hogy ez a sor lefut. A `from … import` második fele csak annyit mond meg, hogy a futás után melyik nevet kéred át.

| A `jegy.py` sora | Mi történik importáláskor? | Mit lát belőle a tesztfájl? |
| --- | --- | --- |
| `TELJES = 2400` | létrejön az érték | semmit, mert ezt a nevet nem kérte; egy `print(TELJES)` itt `NameError` |
| `def jegyar(kor):` | létrejön a függvény, a belseje még nem fut | a `jegyar` nevet |
| `print(…)` és a `for` ciklus | lefut, most, azonnal | a kiírást a képernyőn |

Az első sorban van egy látszólagos ellentmondás. Ha a tesztfájl nem ismeri a `TELJES` nevet, hogyan számol vele a `jegyar`? Úgy, hogy a függvény mindig **annak a fájlnak** a neveit használja, amelyikben megírták. A tesztnek ezért nem kell tudnia, miből számol a függvény, csak azt, mit ad vissza.

Itt a három felesleges sor csak zavaró. Ha viszont a fájl végén `input` állna, a teszt minden futásnál megállna, és várna valakire, aki beírja a kort. Ha fájlt írna, a teszt is felülírná a fájlt. Ezért a programot szét szokás választani:

```terminal id=t4 level=2 start=mozi_harom
> dir -Name
jegy.py
penztar.py
teszt_jegy.py
> Get-Content penztar.py -Encoding utf8
from jegy import jegyar

print("Jegyek a mai vetítésre")
for kor in [5, 30]:
    print(kor, "évesen:", jegyar(kor), "Ft")
> python penztar.py
Jegyek a mai vetítésre
5 évesen: 0 Ft
30 évesen: 2400 Ft
> python teszt_jegy.py
6 eset rendben
```

:::explain for=t4
- L1: Három fájl lett. A `jegy.py` végéről eltűnt a kiírás, csak az állandó és a függvény maradt benne.
- L5: A `penztar.py` a főprogram. Ugyanúgy importálja a függvényt, mint a teszt.
- L11: Aki a programot használja, ezt indítja el.
- L15: Aki ellenőrzi, ezt. A két futás már nem zavarja egymást.
:::

Futtatás után a mappában megjelenik egy `__pycache__` nevű almappa is. Ebben a Python az importált fájl előkészített másolatát tartja, hogy legközelebb gyorsabban induljon. Törölheted, újra elkészül, és a [15. fejezet](chapter:O7a) `.gitignore` fájljában már benne is van.

:::concept id=fo-import title="Importálható fájl"
**Milyen problémát old meg?** Ugyanarra a függvényre két programnak is szüksége van: annak, amelyik használja, és annak, amelyik ellenőrzi. Másolat nem jó, mert a teszt akkor a másolatot vizsgálná.

**Hogyan működik?** Az `import` egyszer lefuttatja a másik fájlt, és utána átadja a kért nevet. A függvény a saját fájljának neveivel dolgozik tovább.

**Mire használjuk?** Kétféle fájl lesz: amelyiket **importálják** (csak függvények és állandó értékek), és amelyiket **elindítják** (bekérés, kiírás, fájlok). A teszt és a főprogram is a második fajtához tartozik.

**Miről ismered fel, hogy baj van?** A teszt olyasmit ír ki, amit nem a teszt kért, vagy megáll, és bemenetre vár.

**Mire figyelj?** Van megoldás arra is, hogy a kettő egy fájlban maradjon, azt a [34. fejezet](chapter:P12a) mutatja meg. Addig a két külön fájl a legegyszerűbb, és később is jó marad.
:::

:::exercise id=pb-import objective=o1 kind=predict ladder=try check=pb_import
**Ki szólalt meg?** Egy bolt két fájlja ugyanabban a mappában van. A `teszt_ar.py` indul el. Futtatás nélkül mondd meg, mi történik.

```text
# ar.py
print("betöltve")
AFA = 27

def brutto(netto):
    print("számolok")
    return netto * (100 + AFA) // 100
```

```text
# teszt_ar.py
from ar import brutto

print("teszt indul")
assert brutto(100) == 127
print("rendben")
```
:::

```python starter=pb-import
# Mi a legelső kiírt sor?
elso = "?"

# Hányszor jelenik meg a "számolok" szó?
hanyszor = "?"

# Hány sort ír ki a futás összesen?
osszesen = "?"

# Átmegy a teszt, pedig a teszt_ar.py nem importálta az AFA nevet? "igen" vagy "nem"
atmegy = "?"

# Ha a teszt_ar.py végére print(AFA) kerül, mi lesz az eredménye? "27" vagy "NameError"
afa = "?"
```

```python solves=pb-import
elso = "betöltve"
hanyszor = 1
osszesen = 4
atmegy = "igen"
afa = "NameError"
```

:::hint for=pb-import level=1
Játszd el a Pythont: a `teszt_ar.py` első sora az `import`. Ekkor menj át az `ar.py` fájlba, és haladj benne felülről lefelé. A `def` sornál csak megjegyzed a függvényt, a belsejét nem futtatod. A fájl végén visszatérsz a tesztbe, a második sorra.
:::

:::solution for=pb-import
A sorrend: `betöltve`, `teszt indul`, `számolok`, `rendben`. Az első még az `import` alatt jelenik meg. A `számolok` nem, mert a `def` csak elkészíti a függvényt; a belseje akkor fut, amikor az `assert` meghívja, egyetlen egyszer.

A függvény a **saját fájljában** keresi az `AFA` nevet, és ott megtalálja, ezért a teszt átmegy. A tesztfájlban viszont ilyen név nincs, tehát a `print(AFA)` már `NameError`.

Mit javítanál az `ar.py` fájlban? A `print("betöltve")` sort biztosan. A függvényben álló `print` is gyanús: minden hívásnál megszólal, és ha a program egyszer ezer árat számol, ezerszer. A függvény dolga itt az érték visszaadása.
:::

## Mennyit ér a teszted?

A teszt zöld. De mit bizonyít ez? Képzeld el, hogy a `teszt` függvényedből véletlenül kimaradt minden `assert`. Az is zöld lenne.

A tesztet úgy lehet próbára tenni, ahogy egy riasztót: **okozol egy bajt**, és megnézed, megszólal-e. Készítünk néhány szándékosan elrontott változatot, és kipróbáljuk rajtuk ugyanazokat az eseteket:

A legegyszerűbb elrontás egyetlen karakter. Itt az első `<` jelből lett `<=`, és két készletet próbálunk ki rajta:

```python id=ex8 level=2
def elrontott(kor):
    if kor <= 6:
        return 0
    if kor < 18 or kor >= 65:
        return 1200
    return 2400

def atment(esetek):
    for kor, vart in esetek:
        if elrontott(kor) != vart:
            return False
    return True

print("középről:", atment([(4, 0), (10, 1200), (30, 2400)]))
print("a határról:", atment([(5, 0), (6, 1200)]))
```

```output for=ex8
középről: True
a határról: False
```

:::explain for=ex8
- L1-6: A mozi függvénye, szándékosan elrontva: a 6 évesek is ingyen mennek be.
- L8-12: A hibás program akkor „ment át”, ha **minden** esetben a várt értéket adta. Az első eltérésnél már tudjuk, hogy nem, ezért ott a `return False`. Ha a ciklus végigért, nem volt eltérés.
- L14: A három középső érték egyike sem 6, ezért a hiba észrevétlen marad. Az `True` itt rossz hír.
- L15: Két eset, de a határ két oldaláról. A 6 éves lebuktatja.
:::

Kétféle készlet, ugyanaz a hiba. A három esetből álló nem ér semmit ellene, a kettőből álló azonnal megfogja.

Egyetlen elrontott változat azonban kevés. Az ilyen hibák nagy része úgy keletkezik, hogy egy határ odébb csúszik. Ha a határokat paraméterként adjuk át, egy hibás program leírásához három szám is elég, és egyszerre többet kipróbálhatunk:

```python id=ex5 level=2
def ar(kor, ingyen, gyerek, idos):
    if kor < ingyen:
        return 0
    if kor < gyerek or kor >= idos:
        return 1200
    return 2400

HIBASAK = {
    "6 évesen is ingyenes": (7, 18, 65),
    "18 évesen még gyerek": (6, 19, 65),
    "az idősek kimaradtak": (6, 18, 999),
    "nincs ingyenes jegy": (0, 18, 65),
}

def atmentek(esetek):
    nevek = []
    for nev, (ingyen, gyerek, idos) in HIBASAK.items():
        if all(ar(kor, ingyen, gyerek, idos) == vart for kor, vart in esetek):
            nevek.append(nev)
    return nevek

gyenge = [(4, 0), (10, 1200), (30, 2400)]
eros = [(0, 0), (5, 0), (6, 1200), (17, 1200), (18, 2400), (64, 2400), (65, 1200)]
print(len(gyenge), "eset, átengedve:", atmentek(gyenge))
print(len(eros), "eset, átengedve:", atmentek(eros))
```

```output for=ex5
3 eset, átengedve: ['6 évesen is ingyenes', '18 évesen még gyerek', 'az idősek kimaradtak']
7 eset, átengedve: []
```

:::explain for=ex5
- L1-6: Ugyanaz a függvény, csak a három határt kívülről kapja. A jó program a `(6, 18, 65)` hármas.
- L8-13: Négy elrontott program, mindegyik egy hihető tévedés. Az elsőnél a határ 7-re csúszott, ezért a 6 éves is ingyenes. A 999-es korhatárt senki nem éri el, így az idősek kedvezménye eltűnt.
- L15-20: Sorra vesszük a hibás programokat. Az `all` ugyanazt kérdezi, amit az előző példában a ciklus: **minden** eset a várt értéket adta-e. Ha igen, a hiba átcsúszott, és feljegyezzük a nevét.
- L22: A gyenge készlet három esete mind egy csoport közepéről való.
- L23: Az erős készlet hét esete a határok két oldaláról való.
- L24-25: Az üres lista a jó hír: egyetlen hibás program sem csúszott át.
:::

:::viz id=v-keszlet kind=caselab
```json
{"title": "Fogd meg mind a hetet", "unit": "éves", "first": 0, "last": 90, "rule": [[0, "gyerekfutam"], [14, "ifjúsági"], [18, "felnőtt"], [60, "szenior"]], "broken": [{"why": "A 14 évesek még a gyerekfutamban indulnak.", "steps": [[0, "gyerekfutam"], [15, "ifjúsági"], [18, "felnőtt"], [60, "szenior"]]}, {"why": "A 13 éveseket már az ifjúságiak közé teszi.", "steps": [[0, "gyerekfutam"], [13, "ifjúsági"], [18, "felnőtt"], [60, "szenior"]]}, {"why": "Szenior futam nem létezik benne.", "steps": [[0, "gyerekfutam"], [14, "ifjúsági"], [18, "felnőtt"]]}, {"why": "A 18 évesek még ifjúságiak.", "steps": [[0, "gyerekfutam"], [14, "ifjúsági"], [19, "felnőtt"], [60, "szenior"]]}, {"why": "A 17 évesek már felnőttek.", "steps": [[0, "gyerekfutam"], [14, "ifjúsági"], [17, "felnőtt"], [60, "szenior"]]}, {"why": "Csak 60 év fölött szenior, a 60 éves még nem az.", "steps": [[0, "gyerekfutam"], [14, "ifjúsági"], [18, "felnőtt"], [61, "szenior"]]}, {"why": "Az 59 éves már szenior.", "steps": [[0, "gyerekfutam"], [14, "ifjúsági"], [18, "felnőtt"], [59, "szenior"]]}]}
```
Egy futóverseny leírása: *14 éves kor alatt gyerekfutam, 14-től ifjúsági, 18-tól felnőtt, 60-tól szenior.* Hét hibás program rejtőzik az ábrában. Vegyél fel életkorokat, és add meg mellé, mi jár a leírás szerint. Próbáld ki előbb négy értékkel, csoportonként eggyel, aztán javíts a készleten. Hány eset kell mind a héthez?
:::

:::concept id=fo-ertek title="Elrontott változat"
**Milyen problémát old meg?** A zöld teszt kétféleképpen állhat elő: a program jó, vagy a teszt vak. Kívülről a kettő egyforma.

**Hogyan működik?** Az [[elrontott változat]] a program egy másolata, egyetlen szándékos hibával. Lefuttatod rajta a teljes [[tesztkészlet|tesztkészletet]]. Ha elbukik, a teszt megfogja az ilyen hibát. Ha átmegy, találtál egy lyukat, és azt is tudod, milyen eset hiányzik.

**Miről ismered fel?** Zöld minden, de sosem láttad pirosnak. Vagy a tesztet más írta, esetleg géppel készült. A legegyszerűbb próba: írj át egy `<` jelet `<=` jelre, futtasd a tesztet, aztán állítsd vissza.

**Mire figyelj?** Van olyan átírás, amely nem változtat a viselkedésen, például ahol az az érték sosem fordulhat elő. Ez nem a teszt hibája. És ha minden elrontott változatot megfogsz, az sem bizonyítja, hogy a program hibátlan: csak azt, hogy **ezeket** a hibákat nem tartalmazza.
:::

:::exercise id=pb-lyuk objective="o4" kind=program ladder=try check=pb_lyuk
**Melyik csúszik át?** Írj egy `atcsuszik(esetek, valtozatok)` függvényt. Az `esetek` párok listája (bemenet, várt érték), a `valtozatok` szótár: név → rossz függvény. Add vissza ábécérendben azoknak a változatoknak a nevét, amelyeket az esetek **nem** lepleznek le.
:::

```python starter=pb-lyuk
def atcsuszik(esetek, valtozatok):
    return []


ROSSZ = {"mindig páros": lambda n: True, "a nulla kimarad": lambda n: n % 2 == 0 and n != 0}
print(atcsuszik([(2, True), (3, False)], ROSSZ))
```

```python solves=pb-lyuk
def atcsuszik(esetek, valtozatok):
    nevek = []
    for nev, fuggveny in valtozatok.items():
        if all(fuggveny(be) == vart for be, vart in esetek):
            nevek.append(nev)
    return sorted(nevek)


ROSSZ = {"mindig páros": lambda n: True, "a nulla kimarad": lambda n: n % 2 == 0 and n != 0}
print(atcsuszik([(2, True), (3, False)], ROSSZ))
```

:::hint for=pb-lyuk level=1
Egy változat akkor csúszik át, ha **minden** esetnél a várt értéket adja. Mit ad az `all`, ha egyetlen eset sincs? Jó ez így?
:::

:::solution for=pb-lyuk
Az `all` üres sorozatra `True`, ezért esetek nélkül minden rossz változat átcsúszik. Ez pontosan így helyes: az üres teszt semmit nem fog meg.

A példában a hiányzó eset a `(0, True)`. A nulla az egész számoknál majdnem mindig külön figyelmet érdemel.
:::

:::exercise id=pb-odavissza objective="o1 o4" kind=program ladder=try recalls="F2.o1" check=pb_odavissza
**Oda és vissza.** Egy rajzprogram minden színt három számként tárol: vörös, zöld, kék, mindegyik 0 és 255 között. A fájlba hat tizenhatos jegyet ír, színenként kettőt, nagybetűvel: a `(255, 128, 0)` színből `"FF8000"` lesz. Az egyik irányt a `kodba(szin)`, a másikat a `vissza(kod)` végzi.

Írj hozzájuk egy `teszt(kodba, vissza)` függvényt. A kényelmes próba az oda-vissza út: `vissza(kodba(szin))` éppen az eredeti szín. Ehhez semmit nem kell kiszámolnod, bármilyen színt megadhatsz.

Csakhogy ez egyedül kevés. Mielőtt gépelsz, gondold végig: milyen tévedést követhet el **mindkét** függvény egyszerre, úgy, hogy az oda-vissza út mégis hibátlannak látszik? És melyik színnél bukik ki, ha valamelyik szám kódja csak egy jegyből áll?
:::

```python starter=pb-odavissza
def teszt(kodba, vissza):
    szin = (255, 128, 0)
    assert vissza(kodba(szin)) == szin


def kodba(szin):
    voros, zold, kek = szin
    return f"{voros:02X}{zold:02X}{kek:02X}"


def vissza(kod):
    return int(kod[0:2], 16), int(kod[2:4], 16), int(kod[4:6], 16)


teszt(kodba, vissza)
print("rendben")
```

```python solves=pb-odavissza
def teszt(kodba, vissza):
    kod = kodba((255, 128, 0))
    assert kod == "FF8000", f"(255, 128, 0): FF8000 kellene, de {kod} lett"
    for szin in [(0, 0, 0), (255, 255, 255), (1, 2, 3), (15, 16, 200)]:
        kapott = vissza(kodba(szin))
        assert kapott == szin, f"{szin}: oda-vissza {kapott} lett"


def kodba(szin):
    voros, zold, kek = szin
    return f"{voros:02X}{zold:02X}{kek:02X}"


def vissza(kod):
    return int(kod[0:2], 16), int(kod[2:4], 16), int(kod[4:6], 16)


teszt(kodba, vissza)
print("rendben")
```

:::hint for=pb-odavissza level=1
Képzeld el, hogy mindkét függvény szerzője a kék színt hitte elsőnek. Mit ad az oda-vissza út? Melyik az az adat a feladat szövegében, amelyik elárulja a tévedést?
:::

:::hint for=pb-odavissza level=2
Az átváltást a [9. fejezetben](chapter:F2) gyakoroltad. A 10 tizenhatosban `A`, egyetlen jegy, ezért nulla kell elé. Vegyél fel olyan színt, amelyben 16-nál kisebb szám is van, és legyen benne három **különböző** szám.
:::

:::solution for=pb-odavissza
Két külön kérdés van. Az oda-vissza út azt mutatja meg, hogy a két függvény **illik egymáshoz**. Azt, hogy a megbeszélt alakot írják-e, csak egy kívülről ismert pár dönti el, itt a `(255, 128, 0)` és az `"FF8000"`. Ha mindkét függvény tízes számrendszerben dolgozna, vagy mindkettő a kékkel kezdené, az oda-vissza út hibátlan volna, a fájlt mégsem értené egyetlen másik program sem.

A színek sem véletlenek. A `(0, 0, 0)` és a `(255, 255, 255)` a két széle, az `(1, 2, 3)` az elmaradt nullát fogja meg, a `(15, 16, 200)` pedig az egy- és a kétjegyű kód határán áll.

Ilyen páros a programokban sok van: mentés és betöltés, tömörítés és kibontás, titkosítás és visszafejtés. Mindegyiknél ez a kettő kell: néhány oda-vissza út, és mellé legalább egy ismert érték.
:::

## A gyakorlatban

:::practice id=pr-ellenorzok kind=enterprise
**Harmincegy észrevétlen hiba.** A StackLab feladatait programok ellenőrzik. Amikor az első hét fejezet elkészült, minden ellenőrző zöld volt. Egy külső átnézés mégis talált hibás megoldást, amelyet az ellenőrző elfogadott. Ekkor készült egy eszköz, amely a mintamegoldások összehasonlításait egyenként átírja (`>=` helyett `>`), és megnézi, bármelyik ellenőrzés elbukik-e. Az első futás eredménye: **69 elrontott változatból 31-et senki nem vett észre.** Aki tehát a határon tévedett, azt olvasta: minden rendben. Azóta új fejezet csak úgy készülhet el, ha az ellenőrzői minden ilyen átírást megfognak, vagy az eltérésről indoklás mondja meg, miért nem számít.
:::

:::practice id=pr-mentes kind=sysadmin
**A mentés, amely mindig sikerült.** Egy cégnél minden reggel e-mail jött: „a mentés sikeres”. A mentőprogram ellenőrzése azt nézte, létrejött-e a fájl. Amikor egy lemez elromlott, kiderült, hogy a fájl három hete üres. Az ellenőrzés nem hazudott, csak mást vizsgált, mint amire mindenki gondolt. A javítás is teszt lett: hetente egy véletlenül választott fájl visszaállítása egy próbagépre, és a tartalma összevetése az eredetivel.
:::

### Melyiket mikor?

:::alternatives id=alt-ellenorzes
| Módszer | Előny | Hátrány | Mikor válaszd |
| --- | --- | --- | --- |
| Kipróbálás kézzel | azonnal megy, a váratlant is észreveszed | nem ismételhető, fárasztó | új ötletnél, kinézetnél |
| `assert` külön tesztfájlban | nem kell hozzá semmi, másodpercek alatt lefut | az első hibánál megáll | kis projekt, tanulás |
| Tesztelő keretrendszer (`pytest`) | minden hibát egyszerre mutat, rendszerez | telepíteni és tanulni kell | nagyobb projektnél, a [46. fejezettől](chapter:P16a) |
| Átnézés más emberrel | a leírás félreértését is megtalálja | időbe kerül | fontos változtatásnál, a tesztek **mellett** |
:::

:::misconception id=m-bizonyit
**Tévhit:** Ha minden teszt zöld, a program hibátlan. **Valójában:** a kipróbált esetekben azt adta, amit vártál. **Miért fontos:** a ki nem próbált esetekről a teszt semmit nem mond, ezért számít, hogyan választod ki őket.
:::

:::misconception id=m-sok
**Tévhit:** Minél több a teszt, annál jobb. **Valójában:** ötven eset egyetlen csoportból kevesebbet ér, mint hét a határokról. **Miért fontos:** a fölösleges tesztet is karban kell tartani, és elrejti, hogy mi hiányzik.
:::

:::misconception id=m-belso
**Tévhit:** A tesztnek azt kell ellenőriznie, hogyan dolgozik belül a függvény. **Valójában:** azt, hogy adott bemenetre mi az eredmény. **Miért fontos:** a belső lépésekhez kötött teszt [[törékeny teszt|törékeny]]: egy ártalmatlan átírástól is elbukik, és egy idő után senki nem veszi komolyan.
:::

:::claim id=c-viselkedes
A teszt egy adott viselkedés eredményét nézi, és azt, hogy egyezik-e azzal, amit várunk.
:::

:::claim id=c-torekeny
Törékeny az a teszt, amely egy olyan, tőle független változtatástól is elbukik, amely nem okozott valódi hibát.
:::

## Feladatok

:::worked id=mo-busz
**A feladat** Egy buszmegálló kijelzője a következő járatot mutatja. A leírás: *a `kovetkezo(most, indulasok)` adja meg az első indulást, amely nem korábbi a mostani időnél. Ha ma már nem megy több busz, a legkorábbi holnapi indulást, ha pedig nincs menetrend, `None` értéket.* Az idők percek éjfél óta, a lista nincs rendezve.

**Terv** Most a teszt készül el **először**. Mondatról mondatra:

1. „nem korábbi”: ez határ, tehát kell egy eset, amikor pont most indul a busz.
2. „ma már nem megy több”: az utolsó utáni perc.
3. „nincs menetrend”: üres lista.
4. „a lista nincs rendezve”: az esetekben se legyen az, különben észre sem vesszük, ha a program erre számít.

Csak ezután jön a kód.

**Megvalósítás** A táblázat a leírásból született, egyetlen sor kód nélkül. Az első futtatáskor a függvény még nem létezett, a teszt tehát elbukott, ahogy kell:

```python id=ex6 level=3
def teszt(kovetkezo):
    rend = [600, 480, 540]
    esetek = [
        (500, rend, 540, "a legközelebbi, nem az első a listában"),
        (540, rend, 540, "ami most indul, az még elérhető"),
        (541, rend, 600, "egy perccel később már nem"),
        (601, rend, 480, "az utolsó után a holnapi első"),
        (0, [300], 300, "egyetlen járat"),
        (500, [], None, "nincs menetrend"),
    ]
    for most, indulasok, vart, miert in esetek:
        kapott = kovetkezo(most, indulasok)
        assert kapott == vart, f"{miert}: {vart} kellene, de {kapott} lett"

def kovetkezo(most, indulasok):
    if not indulasok:
        return None
    maiak = [ido for ido in indulasok if ido >= most]
    if maiak:
        return min(maiak)
    return min(indulasok)

teszt(kovetkezo)
print("rendben")
```

```output for=ex6
rendben
```

**Ellenőrzés** Elrontjuk: az `ido >= most` helyett `ido > most`. A teszt megáll: *ami most indul, az még elérhető: 540 kellene, de 600 lett*. A `min` helyett `maiak[0]`: *a legközelebbi, nem az első a listában*. Mindkét üzenet megnevezi az okot, nem csak a számot. Visszaállítjuk, a teszt zöld.
:::

:::explain for=ex6
- L1-2: A teszt a vizsgált függvényt kapja paraméterként. A menetrendet szándékosan összekevertük, mert a leírás nem ígéri, hogy rendezett.
- L3-10: Egy eset négy adatból áll: a két bemenet, a várt érték, és hogy **miért** van itt. Az okok együtt a leírás ellenőrző listáját adják: szokásos eset, a „most” határ két oldala, az utolsó járat utáni idő, az egyetlen járat és az üres lista.
- L11-13: Minden esetre egy hívás. Az üzenet az okkal kezdődik, ezért egy elbukott tesztből rögtön kiderül, a leírás melyik mondata sérült.
- L15: A függvény csak a teszt után készült el.
- L16-17: A leírás utolsó feltétele itt elsőként jön, mert üres listából nincs mit kiválasztani.
- L18: A „nem korábbi” fordítása `>=`: azok az indulások maradnak, amelyeket ma még el lehet érni.
- L19-20: Ha van ilyen, közülük a legkorábbi a válasz.
- L21: Ha a `maiak` üres, ma már nem megy busz, és a teljes menetrend legkisebb eleme a holnapi első járat.
- L23-24: Futtatjuk a tesztet. A csend helyett egy szót írunk ki, hogy tudjuk: tényleg lefutott.
:::

:::trace id=kt-busz for=ex6 watch="most, maiak" line=19 first="500 | [600, 540]"
A teszt hatszor hívja meg a függvényt, de az utolsó hívás nem jut el eddig a sorig. Mondd meg a másik ötnél, mely járatok maradnak a `maiak` listában. Melyiknél dönt a függvény utolsó sora?
:::

:::exercise id=gy-rekesz objective="o1 o2" kind=program ladder=guided check=gy_rekesz
**Csomagautomata, teszttel kezdve.** A leírás: *a `rekesz(cm)` a csomag magassága alapján választ: legfeljebb 10 cm-ig `"S"`, legfeljebb 20-ig `"M"`, legfeljebb 40-ig `"L"`. Ennél nagyobb csomag nem fér be: `None`. Nulla vagy negatív magasság is `None`.* A magasság egész szám.

1. Írd fel a csoportokat és a határokat. Hány határ van?
2. Írd meg a `teszt(rekesz)` függvényt táblázattal és érthető üzenettel. Futtasd: el kell buknia, mert a `rekesz` még üres.
3. Írd meg a `rekesz` függvényt, amíg a teszt zöld nem lesz.
4. Rontsd el szándékosan az egyik `<=` jelet. Megszólalt a teszt? Állítsd vissza.

Az ellenőrzés a függvényedet és a tesztedet is kipróbálja, az utóbbit nyolc hibás változaton.
:::

```python starter=gy-rekesz
def teszt(rekesz):
    esetek = [
        # (magasság, várt érték)
    ]


def rekesz(cm):
    return None


teszt(rekesz)
print("rendben")
```

```python solves=gy-rekesz
def teszt(rekesz):
    esetek = [
        (-1, None), (0, None), (1, "S"), (10, "S"), (11, "M"),
        (20, "M"), (21, "L"), (40, "L"), (41, None),
    ]
    for cm, vart in esetek:
        kapott = rekesz(cm)
        assert kapott == vart, f"{cm} cm: {vart} kellene, de {kapott} lett"


def rekesz(cm):
    if cm <= 0 or cm > 40:
        return None
    if cm <= 10:
        return "S"
    return "M" if cm <= 20 else "L"


teszt(rekesz)
print("rendben")
```

:::hint for=gy-rekesz level=1
Öt csoport van: túl kicsi, S, M, L, túl nagy. Köztük négy határ, mindegyiknek két oldala.
:::

:::hint for=gy-rekesz level=2
Az esetek: 0 és 1, 10 és 11, 20 és 21, 40 és 41. Egy negatív szám is jöhet. A ciklus ugyanaz, mint a mozijegynél.
:::

:::solution for=gy-rekesz
Négy határ, nyolc eset, és egy kilencedik a negatív számokra. Aki `elif` ágakkal írja, az sem téved: a teszt az eredményt nézi, nem a szerkezetet.

A 4. lépésnél látszik, miért kell a határ **mindkét** oldala. Ha csak a 10 szerepelne, a `cm < 10` hibát megfogná, de azt nem, aki 11-ig ad S rekeszt.
:::

:::exercise id=gy-rekesz-xl objective="o1 o2" kind=modify follows=gy-rekesz ladder=independent check=gy_rekesz_xl
**Megváltozott a leírás.** Az automatát kibővítették, az új szabály:

- 40 cm fölött, legfeljebb 60 cm-ig `"XL"` a rekesz; ami ennél nagyobb, arra továbbra is `None` a válasz;
- nulla vagy negatív magasságnál ne `None` legyen, hanem a `"hibás adat"` szöveg, hogy a kezelő tudja, nem a csomaggal van baj.

A többi változatlan. Itt a régi megoldás, a régi tesztjével. **Előbb a tesztet írd át**, futtasd, és nézd meg, melyik esetnél bukik el a régi függvény. Csak ezután nyúlj a `rekesz` függvényhez.

Az ellenőrzés azt is megnézi, hogy az új teszted megfogja-e a **régi** programot.
:::

```python starter=gy-rekesz-xl
def teszt(rekesz):
    esetek = [
        (-1, None), (0, None), (1, "S"), (10, "S"), (11, "M"),
        (20, "M"), (21, "L"), (40, "L"), (41, None),
    ]
    for cm, vart in esetek:
        kapott = rekesz(cm)
        assert kapott == vart, f"{cm} cm: {vart} kellene, de {kapott} lett"


def rekesz(cm):
    if cm <= 0 or cm > 40:
        return None
    if cm <= 10:
        return "S"
    return "M" if cm <= 20 else "L"


teszt(rekesz)
print("rendben")
```

```python solves=gy-rekesz-xl
def teszt(rekesz):
    esetek = [
        (-1, "hibás adat"), (0, "hibás adat"), (1, "S"), (10, "S"), (11, "M"),
        (20, "M"), (21, "L"), (40, "L"), (41, "XL"), (60, "XL"), (61, None),
    ]
    for cm, vart in esetek:
        kapott = rekesz(cm)
        assert kapott == vart, f"{cm} cm: {vart} kellene, de {kapott} lett"


def rekesz(cm):
    if cm <= 0:
        return "hibás adat"
    for hatar, betu in [(10, "S"), (20, "M"), (40, "L"), (60, "XL")]:
        if cm <= hatar:
            return betu
    return None


teszt(rekesz)
print("rendben")
```

:::hint for=gy-rekesz-xl level=1
Melyik régi esetek várt értéke változik, és melyik új határnak kell két oldal? Ami nem változott, az maradjon a tesztben: azt őrzi, hogy a bővítés közben semmi ne romoljon el.
:::

:::hint for=gy-rekesz-xl level=2
A negatív és a nulla magasság várt értéke más lett, a 41 már `"XL"`, és új eset a 60 meg a 61.
:::

:::solution for=gy-rekesz-xl
A tizenegy esetből kilenc régi, és hatnak a várt értéke sem változott. Éppen ez a hat védi meg a bővítést: ha az új ág beírása közben elrontod a 20-as határt, azonnal szól.

A mintamegoldás a sok `if` helyett táblázatból dolgozik, mert ötödik méretnél már csak egy párt kell beírni. Az `if` ágakkal bővített függvény is teljesen jó.

Aki előbb a függvényt írja át, és utána a régi tesztet futtatja, sorban három esetnél is megakad, és mindegyiknél külön kell eldöntenie, hiba-e vagy szándékos változás. Ezért volt előbb a teszt.
:::

:::exercise id=gy-szallitas objective="o1 o4" kind=debug ladder=independent check=gy_szallitas
**A megnyugtató teszt.** Egy webáruház szállítási díja: *10 000 forint alatti rendelésnél 1490 forint, 10 000 forinttól ingyenes. Törzsvásárlónak már 5000 forinttól ingyenes. Üres kosárra (0 forint) nem számolunk díjat: 0.*

Az alábbi `teszt` a rossz változatok többségét átengedi, a **jó** függvényt viszont megbuktatja. Javítsd ki: a jó `dij` függvényt engedje át, a hibásakat fogja meg. A `dij` függvényen ne változtass, az jó.
:::

```python starter=gy-szallitas
def teszt(dij):
    esetek = [
        (3000, False, 1490),
        (4000, False, 1490),
        (20000, False, 0),
        (30000, False, 0),
        (10000, False, 1490),
        (7000, True, 0),
    ]
    for osszeg, torzs, vart in esetek:
        assert dij(osszeg, torzs) == vart, "hiba"


def dij(osszeg, torzs):
    hatar = 5000 if torzs else 10000
    if osszeg == 0 or osszeg >= hatar:
        return 0
    return 1490


teszt(dij)
print("rendben")
```

```python solves=gy-szallitas
def teszt(dij):
    esetek = [
        (0, False, 0),
        (1, False, 1490),
        (7000, False, 1490),
        (9999, False, 1490),
        (10000, False, 0),
        (0, True, 0),
        (4999, True, 1490),
        (5000, True, 0),
    ]
    for osszeg, torzs, vart in esetek:
        kapott = dij(osszeg, torzs)
        assert kapott == vart, f"{osszeg} Ft, törzsvásárló: {torzs}: {vart} kellene, de {kapott} lett"


def dij(osszeg, torzs):
    hatar = 5000 if torzs else 10000
    if osszeg == 0 or osszeg >= hatar:
        return 0
    return 1490


teszt(dij)
print("rendben")
```

:::hint for=gy-szallitas level=1
Az elbukó eset a teszt hibája: olvasd el újra, mit jelent a „10 000 forinttól”. Az üzenet se csak annyi legyen, hogy „hiba”: ebből nem derül ki, melyik eset volt.
:::

:::hint for=gy-szallitas level=2
Mely csoportok és határok hiányoznak? Törzsvásárlónál 4999 és 5000, másnál 9999 és 10 000, mindkettőnél a 0. A 3000 és a 4000 ugyanaz a csoport.
:::

:::solution for=gy-szallitas
A teszt várt értéke volt téves: a „10 000 forinttól” a 10 000-et is tartalmazza. Az elbukott teszt tehát nem mindig a programot vádolja.

A készletben hat eset volt, de csak három csoportból, és egyetlen jó határérték nélkül. A javított készlet nyolc esete mind mást bizonyít. Az üres kosár azért alattomos, mert a szabály többi része szerint 1490 forint járna érte.
:::

:::exercise id=gy-terv objective=o2 kind=design ladder=independent check=gy_terv
**Egy délután, egy program.** Átvettél egy kis programot, amely egy teniszklub pályáit adja bérbe. Egyetlen tesztje sincs, és egy délutánod van. Mindegyikhez írd be, mit tennél: `"táblázat"` (esettáblázat, `assert`), `"szemmel"` (kézzel kipróbálom), `"paraméter"` (előbb átalakítom, hogy az érték paraméterként érkezzen, és csak utána tesztelem).
:::

```python starter=gy-terv
# dij(percek, tag): a bérleti díj, három árszinttel
a = "?"

# nyitva(): megnézi a gép óráját, és megmondja, nyitva van-e most a pálya
b = "?"

# a naptár színei és betűméretei
c = "?"

# sorsol(jatekosok): véletlen párosítás a bajnoksághoz
d = "?"

# atfed(foglalas1, foglalas2): ütközik-e két foglalás ideje
e = "?"

# Melyikkel kezded, ha csak egyre jut idő? Írd be a betűjét.
elso = "?"
```

```python solves=gy-terv
a = "táblázat"
b = "paraméter"
c = "szemmel"
d = "paraméter"
e = "táblázat"
elso = "a"
```

:::hint for=gy-terv level=1
Meg tudod-e mondani **előre**, mi lesz a helyes eredmény? Ha minden futásnál más, valami még kívülről hiányzik.
:::

:::hint for=gy-terv level=2
Az elsőnél azt mérlegeld, mi történik, ha hibás: ki veszi észre, mikor, és mennyibe kerül.
:::

:::solution for=gy-terv
A `dij` és az `atfed` ugyanarra a bemenetre mindig ugyanazt adja: ezekhez táblázat való, sok határral. A `nyitva` az órát, a `sorsol` a véletlent használja, ezért a várt értéket nem lehet leírni, amíg az idő (illetve a megkevert sorrend) nem paraméterként érkezik. A színekről a szem dönt gyorsabban.

Az elsőnél a `dij` mellett az szól, hogy a hibája pénzbe kerül, és **csendben** az: senki nem szól, ha kevesebbet fizetett. Az `atfed` is védhető választás volna, mert két csapat egy pályán kellemetlen, de az legalább azonnal kiderül. Az ellenőrzés mindkettőt elfogadja.
:::

:::exercise id=gy-uzemido objective="o1 o3" kind=debug ladder=independent check=gy_uzemido place=folder start=uzemido
**Hibajelentés a saját mappában.** Hozd létre a kiinduló mappát. Az `uzemido.py` egy szerver üzemidejét írja olvasható alakba, a `hibajelentes.txt` pedig két bejelentést tartalmaz.

1. Írj `teszt_uzemido.py` néven tesztet, amely mindkét bejelentett hibát kimutatja. Futtasd, és nézd meg, hogy elbukik.
2. Javítsd ki az `uzemido.py` fájlt, amíg a teszt hiba nélkül le nem fut.
3. A tesztben maradjon benne az is, ami eddig jó volt.

Az ellenőrzés a tesztedet a te javított programodon és az **eredeti**, hibás programon is lefuttatja: az elsőn sikerülnie kell, a másodikon el kell buknia.
:::

:::hint for=gy-uzemido level=1
A tesztfájl első sora: `from uzemido import olvashato`. A két fájl egymás mellett legyen. A hibajelentés mondataiból egy-egy bemenet és egy-egy várt érték olvasható ki.
:::

:::hint for=gy-uzemido level=2
Egy nap 86400 másodperc. A bejelentett esetek: `olvashato(86400)` és `olvashato(59)`. Hol használja a program a `>` jelet, és mit jelentene ott a `>=`? Mi történik, ha a napok, órák és percek száma is nulla?
:::

:::solution for=gy-uzemido
Az első hiba határhiba: a `nap > 1` feltétel kihagyja az egyetlen napot. A második különleges eset: ha minden rész nulla, a lista üres marad, és üres szöveg lesz belőle.

Ha a teszted csak a javított programon futott le, nem tudhatod, mit bizonyít. Ha a hibáson is láttad elbukni, akkor igen. Az eredeti fájlt a Gitből is vissza lehet hozni egy pillanatra; erre a [15. fejezet](chapter:O7a) `git restore --source` parancsa való.
:::

:::exercise id=gy-folosleges objective="o4" kind=program ladder=transfer check=gy_folosleges
**Melyik teszt a fölösleges?** Írj egy `folosleges(esetek, valtozatok)` függvényt, amely megmondja, mely eseteket lehetne **önmagukban** elhagyni úgy, hogy a készlet ugyanannyi rossz változatot leplezzen le, mint eddig. Az `esetek` párok listája (bemenet, várt érték), a `valtozatok` szótár: név → rossz függvény.

Az eredmény a fölösleges esetek listája, az eredeti sorrendben. Egy eset akkor nem fölösleges, ha van olyan változat, amelyet egyedül ő leplez le.
:::

```python starter=gy-folosleges
def folosleges(esetek, valtozatok):
    return []


ROSSZ = {"mindig páros": lambda n: True, "a nulla kimarad": lambda n: n % 2 == 0 and n != 0}
print(folosleges([(0, True), (2, True), (3, False)], ROSSZ))
```

```python solves=gy-folosleges
def folosleges(esetek, valtozatok):
    nelkulozhetetlen = set()
    for fuggveny in valtozatok.values():
        leleplezi = [i for i, (be, vart) in enumerate(esetek) if fuggveny(be) != vart]
        if len(leleplezi) == 1:
            nelkulozhetetlen.add(leleplezi[0])
    return [eset for i, eset in enumerate(esetek) if i not in nelkulozhetetlen]


ROSSZ = {"mindig páros": lambda n: True, "a nulla kimarad": lambda n: n % 2 == 0 and n != 0}
print(folosleges([(0, True), (2, True), (3, False)], ROSSZ))
```

```python solves=gy-folosleges alt="elhagyja az esetet, és megnézi, mi változik"
def leleplezett(esetek, valtozatok):
    nevek = set()
    for nev, fuggveny in valtozatok.items():
        if any(fuggveny(be) != vart for be, vart in esetek):
            nevek.add(nev)
    return nevek


def folosleges(esetek, valtozatok):
    mind = leleplezett(esetek, valtozatok)
    elhagyhato = []
    for i in range(len(esetek)):
        tobbi = esetek[:i] + esetek[i + 1 :]
        if leleplezett(tobbi, valtozatok) == mind:
            elhagyhato.append(esetek[i])
    return elhagyhato


ROSSZ = {"mindig páros": lambda n: True, "a nulla kimarad": lambda n: n % 2 == 0 and n != 0}
print(folosleges([(0, True), (2, True), (3, False)], ROSSZ))
```

:::hint for=gy-folosleges level=1
Fordítsd meg a kérdést: egy rossz változatot melyik esetek lepleznek le? Ha csak egyetlen ilyen van, az az eset nem hagyható el.
:::

:::hint for=gy-folosleges level=2
A nélkülözhetetlen esetek **sorszámát** gyűjtsd halmazba. Ha az esetet magát gyűjtenéd, két egyforma eset összekeveredne.
:::

:::solution for=gy-folosleges
A példában a `(2, True)` a fölösleges: mindkét rossz változat jót ad rá.

A két megoldás ugyanazt a kérdést két oldalról teszi fel. Az első minden rossz változathoz megkeresi az eseteket, amelyek leleplezik. A második szó szerint azt teszi, amit a feladat mond: elhagy egy esetet, és megnézi, romlott-e a készlet. Ez utóbbi hosszabb és lassabb, viszont könnyebb kitalálni, és könnyebb elhinni róla, hogy jó.

Két figyelmeztetés. Ha két eset ugyanazt a hibát fogja meg, egyenként mindkettő fölösleges, de **együtt** nem hagyhatók el. És a „fölösleges” csak a felsorolt rossz változatokhoz képest igaz: lehet, hogy olyan hibát fogna meg, amelyre senki nem gondolt. Az eredmény tehát kérdés, nem utasítás a törlésre.
:::

## Ellenőrző kérdések

:::check id=k-uzenet objective=o1
A teszt ezzel áll meg: `AssertionError: 17 évesen 1200 kellene, de 2400 lett`. Mit tudsz biztosan?

- [ ] A függvényben a 17-es határ hibás.
  Lehet, de az is lehet, hogy a teszt várt értéke téves.
- [x] A függvény 17-re 2400-at ad, a teszt pedig 1200-at vár.
  Az üzenet ennyit állít. Hogy melyiknek van igaza, azt a leírás dönti el.
- [ ] A többi eset rendben van.
  Csak az elbukott eset **előttiek** futottak le.
:::

:::solution for=k-uzenet
Eltérés van a program és az elvárás között.

A következő lépés nem a javítás, hanem a leírás: mennyi a jegy 17 évesen?
:::

:::check id=k-csend objective=o1
Elindítod a `teszt_jegy.py` fájlt, és semmit nem ír ki. Mi a helyes következtetés?

- [ ] Minden teszt sikeres.
  Lehet, de az is lehet, hogy egyetlen teszt sem futott le.
- [ ] A Python hibás.
  A csend magában nem hiba.
- [x] Nem derült ki. Előbb meg kell nézni, hogy a teszt valóban meghívódik-e.
  Gyakori hiba, hogy a tesztfüggvény elkészült, de senki nem hívja meg. Ezért érdemes a végén kiírni egy szót.
:::

:::solution for=k-csend
Nem tudni.

Egy `def teszt():` meghívás nélkül csak felkészülés. Írj a végére egy sort, amely csak sikeres futás után jelenik meg.
:::

:::check id=k-esetek objective=o2
Egy jelszó legalább 8, legfeljebb 64 karakteres lehet. Melyik készlet a legjobb?

- [ ] 10, 20, 30, 40, 50 és 60 karakteres jelszó
  Hat eset, egyetlen csoportból. Egyik határhiba sem derülne ki.
- [x] 7, 8, 64 és 65 karakteres jelszó
  Mindkét határ mindkét oldala.
- [ ] 8 és 64 karakteres jelszó
  Nem venné észre, ha a program a 7 vagy a 65 karaktereset is elfogadja.
:::

:::solution for=k-esetek
7, 8, 64, 65.

Ezek mellé az üres szöveg is kívánkozik, mert azt sok program külön ágon kezeli.
:::

:::check id=k-forras objective=o2
Honnan való a várt érték egy új tesztben?

- [ ] Kiíratom a függvény eredményét, és bemásolom.
  Így a teszt a hibát is helyesnek tekinti.
- [x] A leírásból, kézzel kiszámolva.
  A tesztnek a programtól független forrásra van szüksége.
- [ ] A kód feltételeiből.
  Ami a kódból kimaradt, az a tesztből is kimarad.
:::

:::solution for=k-forras
A leírásból.

Van kivétel: ha egy régi, bevált programot fogsz átírni, érdemes rögzíteni, mit ad **most**. Az ilyen teszt azt őrzi, hogy a viselkedés ne változzon, és nem azt, hogy jó.
:::

:::check id=k-sorrend objective=o3
Hibajelentés érkezett. Mi az első lépés, miután megértetted?

- [ ] Kijavítom, aztán tesztet írok rá.
  Az így írt tesztről nem derül ki, hogy a hibát valóban kimutatja-e.
- [x] Tesztet írok, és megnézem, hogy a mostani programon elbukik.
  Ez bizonyítja, hogy a teszt a bejelentett hibáról szól.
- [ ] Átnézem az összes régi tesztet.
  Azok nem találták meg; most egy újra van szükség.
:::

:::solution for=k-sorrend
Teszt, amely elbukik.

Ha nem bukik el, még nem értetted meg a hibát, és ezt jobb a javítás **előtt** megtudni.
:::

:::check id=k-megmarad objective=o3
Kijavítottad a hibát, a regressziós teszt zöld. Mi legyen a teszttel?

- [ ] Törölhető, a hiba megszűnt.
  A hiba visszatérhet egy későbbi átírásnál.
- [x] Marad a többi teszt között, és minden módosításkor lefut.
  Ez a dolga: ha a hiba visszajön, azonnal szól.
- [ ] Elég, ha a programban marad egy megjegyzés.
  A megjegyzést senki nem futtatja.
:::

:::solution for=k-megmarad
Marad.

Néhány év alatt a regressziós tesztekből összeáll a program valódi hibáinak listája. Ennél jobb leírást ritkán találsz arról, mi szokott elromlani.
:::

:::check id=k-vak objective=o4
Átírsz egy `<` jelet `<=` jelre a programban, és minden teszt zöld marad. Mit jelent ez?

- [ ] A program mindkét módon jó.
  Csak ritkán: ha az az érték sosem fordul elő.
- [x] Valószínűleg hiányzik egy eset éppen a határon.
  Az egyenlőség esetét egyetlen teszt sem próbálja ki.
- [ ] A tesztek rosszul futnak.
  Lefutottak, csak nem kérdeztek rá erre.
:::

:::solution for=k-vak
Lyuk a készletben.

Vedd fel a határértéket, nézd meg, hogy az átírt programon elbukik, aztán állítsd vissza a jelet.
:::

:::check id=k-szaz objective=o4
Egy készlet mind a tíz kipróbált elrontott változatot megfogta. Mit állíthatsz?

- [x] Ezt a tízféle hibát észrevenné.
  Ennyit mértél meg.
- [ ] A program hibátlan.
  A mérés a tesztről szólt, nem a programról.
- [ ] Minden lehetséges hibát megfog.
  Csak azokat ismered, amelyeket kitaláltál.
:::

:::solution for=k-szaz
Pontosan annyit, amennyit kipróbáltál.

Ez is több, mint amennyit egy zöld kimenetből meg lehet tudni.
:::

:::check id=k-valaszt-elso objective=o2 kind=choose
Holnap átadod a programodat egy ismerősödnek, és tíz perced maradt tesztelni. Mire fordítod?

- [ ] Minden függvényhez egy-egy átlagos eset
  Sok zöld sor, és egyetlen határhibát sem talál meg.
- [x] A pénzt számoló függvény határaira és az üres bemenetre
  Itt a legnagyobb a kár, és ezeken a helyeken a legvalószínűbb a hiba.
- [ ] Az üdvözlő szöveg minden változatára
  Ha elírás van benne, az ismerősöd rögtön szól, és semmi baj nem történt.
:::

:::solution for=k-valaszt-elso
A fontos függvény veszélyes helyeire.

Kevés időnél két kérdés rangsorol: mekkora baj, ha rossz, és mennyire feltűnő. A csendes és drága hiba kerül előre.
:::

:::check id=k-valaszt-piros objective="o1 o3" kind=choose
Bővítetted a programot, és egy régi teszt elbukott. Mit teszel először?

- [ ] Átírom a várt értéket arra, amit a program most ad
  Lehet, hogy éppen most hallgattattál el egy valódi hibát.
- [ ] Visszavonom a bővítést
  Korai: még nem tudod, melyik a rossz.
- [x] Megnézem a leírást: változott-e, minek kell történnie ebben az esetben
  Ha változott, a teszt elavult, és átírható. Ha nem, a bővítés rontott el valamit.
:::

:::solution for=k-valaszt-piros
Előbb a leírás.

A tesztet átírni szabad, de csak olyankor, amikor meg tudod mondani, melyik mondat változott a leírásban. Ha ilyen mondat nincs, a teszt éppen a dolgát végzi.
:::

## Vizsgafeladat

:::exam id=v-hoseg objective="o1 o2 o4" check=v_hoseg
**Hőségriasztás.** Egy város a napi középhőmérsékletek listájából dönt a riasztás fokáról. A leírás:

- **3. fok**: legalább három **egymást követő** napon legalább 27 fok;
- **2. fok**: legalább három egymást követő napon legalább 25 fok;
- **1. fok**: legalább egy napon legalább 25 fok;
- egyébként 0. Mindig a legmagasabb teljesülő fok számít. A lista üres is lehet.

Írd meg a `teszt(riasztas)` és a `riasztas(napok)` függvényt. Az ellenőrzés a függvényedet a saját eseteivel, a tesztedet egy jó és kilenc hibás változaton próbálja ki. Mind a kilencet meg kell fognia.

Szövegben válaszolj: melyik két eseted fogja meg a legtöbb hibát, és melyik hibát volt a legnehezebb kitalálni?
:::

:::solution for=v-hoseg
A leírás szavaiból: „legalább 27” és „legalább 25”: két határ. „Legalább három”: két, három és négy nap. „Egymást követő”: három meleg nap megszakítva. „Mindig a legmagasabb”: olyan lista, amelyre több fok is teljesül. És az üres lista.

```python id=ex7 level=3
def harom_egymas_utan(napok, hatar):
    sor = 0
    for fok in napok:
        if fok >= hatar:
            sor += 1
        else:
            sor = 0
        if sor == 3:
            return True
    return False

def riasztas(napok):
    """A hőségriasztás foka, 0-tól 3-ig."""
    if harom_egymas_utan(napok, 27):
        return 3
    if harom_egymas_utan(napok, 25):
        return 2
    if any(fok >= 25 for fok in napok):
        return 1
    return 0

def teszt(riasztas):
    esetek = [
        ([], 0, "üres lista"),
        ([24, 24, 24], 0, "minden nap a határ alatt"),
        ([20, 25, 20], 1, "egy nap éppen a határon"),
        ([25, 25, 20], 1, "csak két meleg nap"),
        ([25, 25, 20, 25], 1, "három meleg nap, de megszakítva"),
        ([25, 25, 25], 2, "három nap éppen a határon"),
        ([26, 26, 26, 26], 2, "négy nap is legalább három"),
        ([27, 27, 26], 2, "27 fok csak két napig"),
        ([27, 27, 27], 3, "három nap a felső határon"),
        ([20, 28, 28, 28, 20], 3, "a hőhullám a hét közepén"),
        ([30, 30, 20, 30], 1, "nagyon meleg, de megszakítva"),
    ]
    for napok, vart, miert in esetek:
        kapott = riasztas(napok)
        assert kapott == vart, f"{miert}: {vart} kellene, de {kapott} lett ({napok})"

teszt(riasztas)
print("rendben")
```

```output for=ex7
rendben
```

**A szöveges kérdés.** Egy jó válasz méréssel készül: elrontod a függvényt, és megszámolod, melyik eset szólalt meg. A fenti készletből a `[25, 25, 20, 25]` és a `[27, 27, 27]` a legjobb pár: ketten együtt hatot fognak meg a kilencből, mert az egyik az egymásutániságról, a másik a felső határról szól. Megérzésre sokan a `[25, 25, 25]` esetet választanák társnak; azzal csak négy jön ki. Nehéz kitalálni azt, aki az átlagot nézi a napok helyett: `[30, 30, 20, 30]` esetén az átlag 27,5.

**Értékelés.** A megoldás jó, ha a függvény minden esetben a leírás szerint dönt, a teszt a jó változatot átengedi, és mind a kilenc hibásat megfogja. Az üzenetek akkor jók, ha a program ismerete nélkül is érthető belőlük, melyik szabály sérült. A szöveges válasznál az számít, hogy **megmérted**, és nem az, hogy melyik két esetet nevezed meg.
:::

:::explain for=ex7
- L1-2: A „három egymást követő nap” vizsgálata kétszer kell, két különböző határral, ezért külön függvény lett belőle. A `sor` azt számolja, hány meleg nap van éppen egymás után.
- L3-7: Meleg napnál eggyel nő, más napnál elölről kezdődik. Ez a nullázás adja az „egymást követő” jelentését.
- L8-10: Ha elérte a hármat, megvan a válasz, nem kell továbbmenni. Ha a ciklus végigért, nem volt ilyen sorozat.
- L12-17: A legmagasabb fokkal kezdjük, így az első találat a helyes válasz. Fordított sorrendben egy 27 fokos hétre is 2 lenne az eredmény.
- L18-20: Végül azt nézzük, volt-e egyáltalán meleg nap. Üres listára az `any` hamis, ezért 0 az eredmény.
- L22-24: A teszt esetei három adatból állnak: a napok, a várt fok és az ok. Az első a különleges eset, az üres lista.
- L25-26: A 25 fokos határ két oldala.
- L27-30: A „legalább három egymást követő nap” próbái: kevés nap; elég nap, de megszakítva; pontosan három; négy.
- L31-32: Ugyanez a felső, 27 fokos határral: két nap még kevés, három már elég.
- L33-34: Két eset, amelyet könnyű kihagyni: a hőhullám a hét közepén van, illetve nagyon meleg napok, de megszakítva.
- L35-38: Minden esetre egy hívás. Az üzenetben egy mondatban áll az ok, a várt és a kapott érték, valamint a bemenet.
- L40-41: Futtatjuk a tesztet, és jelezzük, hogy lefutott.
:::

## A saját programod

:::project id=pj-tesztek builds_on="D1" check=pj_tesztek place=folder
**Teszt a műhely mindkét programjához.** Vedd elő azt a közös mappát, amelyben a [12. fejezet](chapter:D1) óta a két saját projekted él. Mindkettő kapjon tesztet.

Követelmények, projektmappánként:

- van egy fájl, amelyben **csak** függvények és állandó értékek vannak; importáláskor semmit nem kér be és semmit nem ír ki;
- van legalább egy `teszt_` kezdetű fájl, amely ebből importál, és hiba nélkül lefut;
- a tesztfájlokban legalább öt eset van; legyen köztük határ és különleges bemenet is;
- ha bármelyik importált függvény rossz értéket adna, a teszt elbukik. Az ellenőrzés ezt ki is próbálja: sorra olyanra cseréli az importált függvényeket, amelyek `None` értéket adnak vissza.

**Amit te döntesz el:** melyik függvény a legfontosabb a programodban, és mi az a három hiba, amelyet a legjobban szégyellnél. Ezekre írj tesztet először.

Ha a programod egyetlen, bekéréssel kezdődő fájl, most kell szétválasztani: a számolás kerül az egyik fájlba, a bekérés és a kiírás marad a másikban. Ez a feladat nehezebb fele, és utána mindkét rész egyszerűbb lesz.
:::

:::hint for=pj-tesztek level=1
Kezdd a szétválasztással, és közben ne változtass a működésen. Futtasd a főprogramot előtte és utána ugyanazzal a bemenettel: a kimenetnek egyeznie kell.
:::

:::hint for=pj-tesztek level=2
Ha egy függvény véletlenszerű vagy az aktuális időt nézi, nehéz tesztelni. A véletlent és az időt a főprogram adja át paraméterként; akkor a tesztben te mondod meg az értéküket.
:::

:::solution for=pj-tesztek
Nincs egyetlen jó megoldás. Egy figyelőnél például az `allapot.py` tartalmazza a `leghosszabb_kieses(meresek)` függvényt, a `figyelo.py` beolvas és kiír, a `teszt_allapot.py` pedig hat esetet próbál: nincs mérés, nincs kiesés, egy kiesés az elején, a végén, kettő egyforma hosszú, és végig leállt.

Kérdések önellenőrzéshez. Láttad mindegyik tesztet elbukni legalább egyszer? Ha átírsz egy `<` jelet, megszólal valamelyik? Egy hónap múlva a hibaüzenetből megértenéd, mi romlott el?
:::

:::summary
- Az `assert feltétel, üzenet` csendben továbbmegy, ha igaz, és megáll, ha nem.
- A várt érték a leírásból jön, sosem a program kimenetéből.
- Csoportonként egy eset, határonként kettő, és a különlegesek: üres, nulla, egyetlen elem.
- Hibajavításnál előbb a teszt, amely elbukik, aztán a javítás. A teszt utána is marad.
- Az `import` lefuttatja az egész másik fájlt. Amit importálsz, abban csak függvények és állandó értékek legyenek.
- Az elbukott teszt két gyanúsítottja a program és maga a teszt.
- Egy tesztkészlet értékét elrontott változatokkal lehet megmérni.
- Következik a [17. fejezet](chapter:E1a): mit tegyél, ha a teszt szólt, de nem látod, miért.
:::
