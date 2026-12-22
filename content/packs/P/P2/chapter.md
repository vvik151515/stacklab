---
id: P2
title: "Típusok, szövegek, bemenet és átalakítás"
title_en: "Types, text, input and conversion"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Megállapítod egy érték típusát, és szöveget számmá, számot szöveggé alakítasz, tudva, mikor ad hibát az átalakítás.", competency: python}
  - {id: o2, text: "A felhasználótól adatot kérsz be az input() függvénnyel, és a beolvasott szöveget számításhoz előkészíted.", competency: python}
  - {id: o3, text: "Egy szövegből indexeléssel és szeleteléssel részeket vágsz ki, például egy naplósorból a dátumot és az időt.", competency: python}
  - {id: o4, text: "Szövegmetódusokkal megtisztítasz, átalakítasz és keresel egy szövegben (strip, lower, replace, find, count és társaik).", competency: python}
  - {id: o5, text: "F-stringgel formázott, igazított kimenetet írsz, megadott tizedesjegyekkel és ezres tagolással.", competency: python}
terms: [beépített függvény, típusátalakítás, bemenet, index, szeletelés, metódus, megváltoztathatatlan, f-string, formátumleíró, kulcsszavas argumentum, abszolút érték]
exempt: {}
---

# Típusok, szövegek, bemenet és átalakítás

Az [1. fejezet](chapter:P1) programja mindig ugyanazokkal a számokkal dolgozott, mert azok a kódban álltak. Egy hasznos eszköz viszont kérdez: melyik szerverről van szó, mekkora a lemez, mennyi foglalt. A felhasználó válasza mindig szövegként érkezik, ezért ez a fejezet a szövegekről szól:

- hogyan lesz a szövegből szám, és miért nem magától;
- hogyan vágsz ki egy részt egy szövegből, például egy naplósorból a dátumot;
- hogyan tisztítod meg, alakítod át és keresel benne;
- hogyan írsz szép, igazított kimenetet.

A fejezet végén a szervermonitor kérdez, és formázott jelentést ír.

:::prereq chapter=P1
Az [1. fejezetből](chapter:P1) ezekre lesz szükség:

- A program utasításai fentről lefelé futnak, és csak az jelenik meg, amit `print`-tel kiírsz. A `print` több értéket vesszővel elválasztva, szóközzel tagolva ír ki.
- Az első három típus az `int` (egész szám), a `float` (tört szám, tizedesponttal) és a `str` (szöveg, idézőjelben). A `42 + 1` az `43`, a `"42" + "1"` az `"421"`.
- Az operátorok: `+ - * /`, `//` (egészosztás), `%` (maradék), `**` (hatványozás). Az `/` mindig `float`-ot ad.
- A változó egy név, amely egy értékre mutat; az értékadás (`szabad = meret - foglalt`) előbb kiszámolja a jobb oldalt. A `+=` a régi értékhez ad hozzá.
- A `round(x, 1)` egy tizedesre kerekít. A GB tízes (1000³), a GiB kettes (1024³) alapú.
- A hibaüzenetet alulról olvasd: az utolsó sor a fajtája és az oka, fölötte a sor száma.
:::

## Milyen típusú ez az érték?

Az [1. fejezetben](chapter:P1) láttad, hogy a `42` és a `"42"` kiírva ugyanúgy néz ki, mégis másként viselkedik. A `type` megmondja, melyik típusú egy érték. A `type` egy [[beépített függvény]]: a Python magától ismeri, és a nevét zárójel követi, benne azzal az értékkel, amelyen dolgoznia kell. Ilyen volt már a `print` és a `round` is.

```python id=ex1 level=1
print(type(42))
print(type(3.5))
print(type("42"))
print(type(8 / 2))
```

```output for=ex1
<class 'int'>
<class 'float'>
<class 'str'>
<class 'float'>
```

:::explain for=ex1
- L1: A `type(42)` eredménye az `int` típus; a `print` `<class 'int'>` alakban írja ki. A „class” itt típust jelent.
- L2: A tizedespont miatt `float`.
- L3: Az idézőjel miatt `str`, akármi áll benne.
- L4: A `type` egy kifejezés eredményét is megmondja: az osztás mindig `float`, ezért a `4.0` típusa `float`.
:::

:::concept id=fo-type covers="bi:type" title="A típus lekérdezése: type"
**Milyen problémát old meg?** Egy érték kiírt alakjából nem mindig látszik a típusa: a `42` és a `"42"` ugyanúgy jelenik meg. Ha egy számítás furcsán viselkedik (például `"42" + "1"` eredménye `421`), az első kérdés az, hogy milyen típusú értékekkel dolgozik.

**Hogyan működik?** A `type(érték)` visszaadja az érték típusát. Kiírva `<class 'int'>`, `<class 'float'>` vagy `<class 'str'>` alakú. A típust az érték hordozza, nem a változó: ugyanaz a név egyszer egy számra, később egy szövegre is mutathat.

**Mire használjuk?** Hibakeresésre: egy gyanús változó elé teszel egy `print(type(valtozo))` sort, és megnézed, valóban szám-e. A felhasználótól beolvasott értékeknél ez különösen gyakori kérdés, ahogy a fejezet következő része mutatja.

**Mire figyelj?** A `type` vizsgálat, nem átalakítás: a típust megmondja, de nem változtatja meg. Az átalakításra az `int`, a `float` és a `str` való.
:::

## Átalakítás típusok között

Ha egy szöveg számjegyekből áll, számolni csak akkor lehet vele, ha előbb számmá alakítod. Ez a [[típusátalakítás]]. Az `int`, a `float` és a `str` nemcsak a típusok neve, hanem egyben az átalakítás eszköze is: az `int("42")` a `"42"` szövegből a `42` egész számot készíti el.

```python id=ex2 level=1
print(int("42") + 1)
print(float("3.5") * 2)
print(str(73.0) + " %")
print(int(3.9), int(-3.9))
print(float(5))
print(int(" 42 "))
```

```output for=ex2
43
7.0
73.0 %
3 -3
5.0
42
```

:::explain for=ex2
- L1: A `"42"` szövegből az `int` egész számot csinál, ehhez már hozzá lehet adni 1-et.
- L2: A `float` tört számot csinál a szövegből; a kétszerese `7.0`.
- L3: A `str` fordítva dolgozik: a `73.0` számból a `"73.0"` szöveget csinálja, amelyet egy másik szöveghez lehet illeszteni.
- L4: Tört számból az `int` levágja a tört részt, nem kerekít: a 3,9-ből 3 lesz, a −3,9-ből −3 (a nulla felé). Kerekítéshez a `round` való.
- L5: Egész számból `float` is lehet.
- L6: A szöveg két szélén álló szóközök nem zavarják az `int`-et.
:::

Mi történik, ha a szöveg nem egy szám leírása?

```python id=ex3 level=2 expect=error
foglalt = int("365 GB")
```

```output for=ex3
ValueError: invalid literal for int() with base 10: '365 GB'
```

:::explain for=ex3
- L1: Az `int` csak olyan szöveget fogad el, amely egy egész számot ír le. A `"365 GB"` végén álló mértékegység miatt nem tudja átalakítani, ezért `ValueError` (értékhiba) hibával megáll. Az üzenet idézi a hibás szöveget, így látszik, mi volt benne. Ugyanígy hibát ad az `int("3.5")` és a `float("3,5")` is: az egyikben tizedespont van, ami egész számban nem lehet, a másikban vessző, amit a Python nem ismer tizedesjelként.
:::

:::concept id=fo-atalakitas covers="bi:int bi:float bi:str" title="Átalakítás: int, float, str"
**Milyen problémát old meg?** Az adatok gyakran szövegként érkeznek: a felhasználó begépeli, egy fájlban áll, egy parancs kimenetében jelenik meg. A szövegből számot kell csinálni, hogy számolni lehessen vele, a számból pedig szöveget, hogy egy üzenetbe illeszthető legyen. A Python ezt nem csinálja meg magától, mert nem tudhatja, mit szeretnél: a `"42" + 1` lehetne 43 vagy `"421"` is.

**Hogyan működik?** Az `int(x)` egész számot, a `float(x)` tört számot, a `str(x)` szöveget készít az `x`-ből, és az eredeti érték változatlan marad. Szövegből az `int` csak egész szám leírását fogadja el (előjellel és a széleken szóközzel); a `float` a tizedespontos és a tudományos alakot is (`"1e3"` az `1000.0`). Tört számból az `int` a nulla felé vágja le a tört részt. Ha a szöveg nem alakítható át, `ValueError` hibát kapsz.

**Mire használjuk?** A felhasználói bemenet és a beolvasott adat feldolgozására: egy portszám (`int("8080")`), egy terhelési érték (`float("0.75")`), egy mért méret. A `str` a kiíráshoz kell, ha egy számot szöveghez akarsz illeszteni; ezt a fejezet végén az f-string kényelmesebben megoldja.

**Mire figyelj?** A mértékegységet és a számjegyek közötti szóközt előbb el kell távolítani, a magyar tizedesvesszőt pedig pontra kell cserélni (erre a szövegmetódusok valók, lent). A csere és a törlés nem ugyanaz: a `"3,5"`-ből pontra cserélve `3.5` lesz, a vesszőt törölve viszont `35`, hibaüzenet nélkül. Az `int(3.9)` 3, nem 4: ha kerekíteni akarsz, a `round` kell. Ha nem biztos, hogy a szöveg szám, az átalakítás leállíthatja a programot; ennek az elkerülését a [21. fejezet](chapter:P9) (kivételek) tanítja.
:::

:::claim id=c-int-truncate
Az `int` tört számot a nulla felé vágva alakít egész számmá, szöveget pedig akkor, ha egy egész szám leírása.
:::

:::exercise id=pb-szam objective="o1" kind=debug ladder=try check=pb_szam
**A következő port.** A portszám szövegként érkezett. A program a következő portot akarja kiírni, de `80801` lesz belőle. Javítsd úgy, hogy `8081`-et írjon ki. Az első sort ne változtasd meg.
:::

```python starter=pb-szam
port = "8080"
print(port + "1")
```

```python solves=pb-szam
port = "8080"
print(int(port) + 1)
```

:::hint for=pb-szam level=1
Előbb számot kell csinálni a szövegből, csak utána lehet hozzáadni egyet. Az az egy is szám legyen, ne szöveg.
:::

:::solution for=pb-szam
`print(int(port) + 1)`: az `int(port)` a `8080` szám, ehhez a `+` már számként ad hozzá egyet.

Az `int(port + "1")` is lefut, de a `80801` szám lesz belőle: ott előbb összeillesztettük a két szöveget, és csak utána alakítottuk át. A sorrend számít.
:::

## Bemenet a felhasználótól: input

Az `input` a [[bemenet]] eszköze: kiír egy kérdést, megvárja, amíg a felhasználó begépel valamit és Entert nyom, és a begépelt szöveget adja vissza. A StackLabban a kódblokk alatt megjelenik egy **Bemenet** mező: amit oda írsz, azt kapja meg a program, soronként egy választ. A beírt szöveg a kimenetben nem látszik, csak a kérdések, mert a StackLab nem gépel, hanem előre átadja a válaszokat. Egy terminálban a kurzor a kérdés után vár, és a begépelt szöveg ott jelenik meg.

```python id=ex4 level=2
meret = input("A lemez mérete (GB): ")
foglalt = input("Foglalt hely (GB): ")
print(type(meret))
szazalek = int(foglalt) / int(meret) * 100
print("Foglaltság:", szazalek, "%")
```

```stdin for=ex4
500
365
```

```output for=ex4
A lemez mérete (GB): Foglalt hely (GB): <class 'str'>
Foglaltság: 73.0 %
```

:::explain for=ex4
- L1: Az `input` kiírja a kérdést (sortörés nélkül, hogy a válasz mellé kerüljön), és megvárja a választ. A begépelt `500` szövegként kerül a `meret` változóba.
- L2: A második kérdés és válasz: `"365"`.
- L3: A típus `str`, akkor is, ha számjegyeket gépeltek be. Ezért kell az átalakítás.
- L4: Számolás előtt mindkét szöveget egész számmá alakítjuk: 365 / 500 · 100 = 73,0.
- L5: Az eredmény kiírása. A kimenet első sorában a két kérdés egymás mellett áll, mert a válaszokat (és az Enter sortörését) a kimenet nem tartalmazza.
:::

:::figure id=f-bemenet src=bemenet-atalakitas.svg alt="Négy doboz balról jobbra, nyilakkal. Billentyűzet: 5 0 0 és Enter. input(): az 500 szöveg, típusa str. int(): az 500 szám, típusa int. Számolás: 365 / 500 * 100. Alul egy kódsor, amely a beolvasást és az átalakítást egy sorba írja."
A bemenet útja. Az `input` mindig szöveget ad; számolni csak az átalakítás után lehet. A két lépés egy sorba is írható: a belső zárójel számolódik ki előbb.
:::

:::concept id=fo-input covers="bi:input" title="Bemenet: input"
**Milyen problémát old meg?** Egy program, amely csak a kódba írt számokkal dolgozik, minden új adatnál átírást igényel. Az `input` lehetővé teszi, hogy ugyanaz a program más-más adattal fusson: a felhasználó mondja meg, melyik szerverről, mekkora lemezről van szó.

**Hogyan működik?** Az `input("kérdés")` kiírja a kérdést sortörés nélkül, megvárja az Entert, és a begépelt sort szövegként adja vissza, a végéről levágva a sortörést. A visszaadott érték **mindig** `str`. Ha számra van szükség, át kell alakítani: `meret = int(input("Méret: "))`. Itt belülről kifelé számolódik: előbb az `input` kéri be a szöveget, aztán az `int` alakítja számmá.

**Mire használjuk?** Kis, interaktív segédeszközökhöz: egy átváltó, egy kalkulátor, egy szkript, amely a futás elején megkérdezi a célszervert. A valódi automatizálásban az adatok inkább parancssori paraméterből ([36. fejezet](chapter:P13a)) vagy fájlból ([20. fejezet](chapter:P8)) jönnek, mert egy ütemezett feladat mellett nem ül senki, aki gépelne.

**Mire figyelj?** A kérdés végére tegyél szóközt (`"Méret: "`), különben a válasz a kettősponthoz tapad. A felhasználó bármit begépelhet; ha számot vársz, és szöveget kapsz, az `int` `ValueError` hibát ad. A begépelt szöveg széleire került szóközöket érdemes levágni, erre a `strip` való.
:::

:::claim id=c-input-str
Az `input` szöveget olvas a bemenetről, és levágja a végéről a sortörést; a kérdést sortörés nélkül írja ki.
:::

:::exercise id=pb-bemenet objective="o2" kind=program ladder=try check=pb_bemenet
**Mennyi hely kell a mentéseknek?** Írj egy négysoros programot. Kérdezze meg, hány gép van, aztán azt, hogy gépenként hány GB a mentés (mindkettő egész szám), és írja ki az összeget `Összesen: 600 GB` alakban.
:::

```python starter=pb-bemenet
# 1. Hány gép van?

# 2. Hány GB egy gép mentése?

# 3. Szorozd össze, és írd ki:
```

```python solves=pb-bemenet
gepek = int(input("Gépek száma: "))
gb = int(input("Mentés gépenként (GB): "))
osszesen = gepek * gb
print("Összesen:", osszesen, "GB")
```

:::hint for=pb-bemenet level=1
Az `input` szöveget ad, ezért mindkét választ `int`-tel alakítsd át: `gepek = int(input("Gépek száma: "))`. A kiíráshoz a `print` vesszővel elválasztva kapja a szöveget, a számot és a mértékegységet.
:::

:::solution for=pb-bemenet
A két beolvasó sor egyforma szerkezetű: `int(input("kérdés "))`. Utána jön a szorzás és a kiírás.

Ha az `int` kimarad, a szorzás `TypeError` hibát ad, mert két szöveget nem lehet összeszorozni. Ha csak az egyik marad szöveg, nincs hiba, de az eredmény furcsa: a `12 * "50"` tizenkétszer egymás után írja az 50-et.
:::

## A szöveg mint karaktersorozat: index és szelet

Egy szöveg karakterek sorozata, és minden karakternek van egy sorszáma, az [[index]]. A számozás **0-tól** indul: az első karakter indexe 0, a másodiké 1. Hátulról is lehet számolni negatív indexszel: az utolsó karakter a −1. A `len` megmondja a szöveg hosszát, vagyis a karakterek számát. A [[szeletelés]] egy összefüggő részt vág ki: a `sor[11:19]` a 11. indextől a 19. előttiig tartó részt adja.

A naplósorok az eleje felé rögzített szerkezetűek, ezért a részeik indexszel kivághatók:

```python id=ex5 level=2
sor = "2026-12-22 03:14:07 ERROR disk full"
print(len(sor))
print(sor[0], sor[5], sor[-1])
print(sor[:10])
print(sor[11:19])
print(sor[20:25])
print(sor[-9:])
```

:::prediction id=pred-szelet objective=o3 for=ex5 lines=2
Mielőtt futtatod: mit ír ki az első két sor? Számold meg a karaktereket a szóközökkel együtt, és ne felejtsd, hogy az index 0-tól indul.
:::

```output for=ex5
35
2 1 l
2026-12-22
03:14:07
ERROR
disk full
```

:::explain for=ex5
- L1: Egy naplósor: dátum, idő, szint és üzenet, szóközzel elválasztva.
- L2: A `len` a karakterek száma, a szóközöket is beleértve: 10 + 1 + 8 + 1 + 5 + 1 + 9 = 35.
- L3: A `sor[0]` az első karakter (`2`), a `sor[5]` a hatodik (`1`, a hónap első jegye), a `sor[-1]` az utolsó (`l`).
- L4: A `[:10]` az elejétől a 10. index előttiig: a dátum. Ha a kezdő index elmarad, 0-t jelent.
- L5: A `[11:19]` az idő: a 11. indextől (a dátum utáni szóköz után) a 19. előttiig.
- L6: A `[20:25]` a szint. Ez csak azért jó, mert az `ERROR` öt betű; a `WARN` négy, ott ez a szelet egy szóközzel több lenne. A fejezet kidolgozott feladata ezt oldja meg.
- L7: A `[-9:]` az utolsó kilenc karakter, a záró index elhagyása a szöveg végét jelenti.
:::

:::figure id=f-index src=szoveg-index.svg alt="A web01.lan szöveg kilenc karaktere egymás mellett dobozokban. Fölöttük az indexek 0-tól 8-ig, alattuk a negatív indexek −9-től −1-ig. Az első öt dobozt egy kék zárójel fogja át: nev[0:5] vagy nev[:5] adja a web01-et. Az utolsó hármat egy narancs zárójel: nev[6:] vagy nev[-3:] adja a lan-t."
Az indexek és a szelet. A szelet tartalmazza a kezdő indexen álló karaktert, a zárón állót nem, ezért a `[0:5]` pontosan öt karakter.
:::

:::concept id=fo-index covers="bi:len index slice" title="Hossz, index és szelet: len, s[i], s[i:j]"
**Milyen problémát old meg?** Egy szövegnek gyakran csak egy része kell: egy naplósorból a dátum, egy fájlnévből a kiterjesztés, egy gépnévből a rövid név. A szelet ezt a részt adja meg anélkül, hogy a szöveget betűnként kellene feldolgozni.

**Hogyan működik?** A `s[i]` az `i` indexű karakter, 0-tól számolva; a negatív index a végéről számol (`s[-1]` az utolsó). A `s[i:j]` az `i`-től a `j` előttiig tartó rész, így a hossza `j - i`. Az elhagyott `i` a szöveg elejét, az elhagyott `j` a végét jelenti. A `len(s)` a karakterek száma. Ha egy index a szövegen kívülre mutat, a `s[i]` `IndexError` hibát ad, a szelet viszont csendben csak a meglévő részt adja.

**Mire használjuk?** Rögzített szerkezetű szövegek feldolgozására: naplósorok időbélyege, fix szélességű riportok oszlopai, azonosítók előtagja (`"srv-0042"[4:]` az `"0042"`). A `len` ellenőrzésre is jó: egy jelszó, egy azonosító vagy egy mező hossza.

**Mire figyelj?** Az index 0-tól indul, ezért az ötödik karakter a `s[4]`. A szelet záró indexe nincs benne a szeletben. A rögzített indexek csak addig működnek, amíg a szöveg szerkezete valóban rögzített. Ha egy mező hossza változhat, a pozíciót keresni kell (`find`, lent).
:::

:::claim id=c-slice
A `s[i:j]` szelet azokat az elemeket tartalmazza, amelyek `k` indexére `i <= k < j`; a negatív index a sorozat végétől számít.
:::

:::claim id=c-index-zero
A sorozat `s[i]` eleme az `i`-edik elem, 0-tól számolva.
:::

:::exercise id=pb-szelet objective="o3" kind=program ladder=try check=pb_szelet
**Dátum a fájlnévből.** A mentések neve mindig ugyanúgy épül fel: hat betű, kötőjel, a dátum, pont és egy hárombetűs kiterjesztés. Írd be a két szelet határait úgy, hogy a kimenet `2026-12-22` és `log` legyen.
:::

```python starter=pb-szelet
fajl = "mentes-2026-12-22.log"
datum = fajl[0:0]
kiterjesztes = fajl[0:0]
print(datum)
print(kiterjesztes)
```

```python solves=pb-szelet
fajl = "mentes-2026-12-22.log"
datum = fajl[7:17]
kiterjesztes = fajl[-3:]
print(datum)
print(kiterjesztes)
```

:::hint for=pb-szelet level=1
Számozd meg a karaktereket 0-tól: az `m` a 0., a kötőjel a 6. A dátum tíz karakter, tehát a záró index a kezdőnél tízzel nagyobb. A kiterjesztéshez hátulról könnyebb számolni.
:::

:::solution for=pb-szelet
`fajl[7:17]` és `fajl[-3:]`.

A dátum a 7. indexen kezdődik, és 7 + 10 = 17 a záró index, amely már nincs benne. Ha `[6:16]` lett volna, a kimenet elején megjelenik a kötőjel: az ilyen eggyel elcsúszott határ a szeletelés leggyakoribb hibája.
:::

## Szövegmetódusok: tisztítás és átalakítás

A [[metódus]] olyan függvény, amely egy adott értékhez tartozik, és ponttal kapcsolódik hozzá: `nev.strip()`. A szövegeknek sok metódusa van. Az első csoport megtisztítja és átalakítja a szöveget. A Python szövegei [[megváltoztathatatlan|megváltoztathatatlanok]]: egy metódus soha nem írja át az eredetit. Amelyik átalakít (például a `strip`), új szöveget ad vissza, és azt el kell tárolni. Amelyik kérdez, mást ad: a `find` egész számot, az `isdecimal` igaz vagy hamis értéket.

```python id=ex6 level=2
nev = "  Web01.Example.COM \n"
print(repr(nev))
tiszta = nev.strip().lower()
print(repr(tiszta))
print(tiszta.upper())
print(tiszta.replace(".example.com", ""))
print(repr(nev))
```

```output for=ex6
'  Web01.Example.COM \n'
'web01.example.com'
WEB01.EXAMPLE.COM
web01
'  Web01.Example.COM \n'
```

:::explain for=ex6
- L1: Egy gépnév, ahogy egy felhasználó begépelheti vagy egy fájlból érkezhet: szóközökkel a szélein, vegyes kis- és nagybetűvel, a végén sortöréssel (`\n`).
- L2: A `repr` a szöveget úgy mutatja, ahogy a kódba kellene írni: idézőjelben, a láthatatlan karakterekkel együtt. Így látszik a két szóköz és a `\n`.
- L3: A `strip()` levágja a széleken álló szóközöket és sortöréseket, a `lower()` kisbetűssé alakít. A két metódus egymás után köthető: a `strip()` eredményén hívjuk a `lower()`-t.
- L4: A tiszta név: `'web01.example.com'`.
- L5: Az `upper()` nagybetűssé alakít.
- L6: A `replace(régi, új)` minden előfordulást lecserél; üres szövegre cserélve törli a tartományt.
- L7: Az eredeti `nev` változatlan: a metódusok új szöveget adtak, az eredetit nem írták át.
:::

:::concept id=fo-tisztitas covers="meth:upper meth:lower meth:strip meth:replace" title="Tisztítás és átalakítás: strip, lower, upper, replace"
**Milyen problémát old meg?** A valódi adat rendetlen: a felhasználó szóközt üt a válasz elé, a gépnevek hol kis-, hol nagybetűsek, egy fájl soraiban ott a sortörés, egy számban a mértékegység. Összehasonlítás és átalakítás előtt az adatot egységes alakra kell hozni, különben a `"Web01"` és a `"web01 "` két különböző névnek számít.

**Hogyan működik?** A `strip()` a két szélről levágja a szóközt, a tabulátort és a sortörést (a `lstrip()` és az `rstrip()` csak az egyik oldalról). A `lower()` és az `upper()` kis-, illetve nagybetűssé alakít. A `replace(régi, új)` minden előfordulást lecserél. Mindegyik új szöveget ad vissza, ezért az eredményt el kell tárolni (`nev = nev.strip()`), vagy rögtön tovább kell vele dolgozni. A metódusok láncolhatók: `nev.strip().lower()`.

**Mire használjuk?** Felhasználói bemenet és beolvasott sorok előkészítésére: `int(valasz.strip())`, gépnevek egységesítése (`lower()`), mértékegység eltávolítása (`"365 GB".replace(" GB", "")`), a magyar tizedesvessző cseréje (`"3,5".replace(",", ".")`), mielőtt a `float` megkapja.

**Mire figyelj?** A `nev.strip()` önmagában nem változtat semmit a `nev` változón; ha az eredményt nem tárolod el, elveszik. A `replace` minden előfordulást cserél, nem csak az elsőt: a `"10.0.0.1".replace(".", ",")` mindhárom pontot lecseréli. A `strip()` csak a széleken dolgozik, a szöveg közepén álló szóközöket nem bántja.
:::

:::claim id=c-immutable
A szöveg megváltoztathatatlan sorozat: létrehozása után nem változik; a szövegmetódusok (például az `upper`) új szöveget adnak vissza.
:::

:::exercise id=pb-vesszo objective="o1 o4" kind=program ladder=try check=pb_vesszo
**Magyarul írt szám.** A felhasználó ezt gépelte be: ` 3,5 GB `, szóközökkel a szélén. A `meret` most 0. Írd át azt az egy sort úgy, hogy a `valasz` szövegből készüljön a szám, és a program `Kétszerese: 7.0 GB`-ot írjon ki.
:::

```python starter=pb-vesszo
valasz = " 3,5 GB "
meret = 0
print("Kétszerese:", meret * 2, "GB")
```

```python solves=pb-vesszo
valasz = " 3,5 GB "
meret = float(valasz.replace("GB", "").replace(",", ".").strip())
print("Kétszerese:", meret * 2, "GB")
```

:::hint for=pb-vesszo level=1
Három dolog zavarja a `float`-ot: a mértékegység, a vessző és (a rend kedvéért) a szóközök. A mértékegységet üres szövegre cseréld, a vesszőt **pontra**. A cserék egymás után köthetők.
:::

:::solution for=pb-vesszo
`float(valasz.replace("GB", "").replace(",", ".").strip())`. Belülről haladva: `" 3,5  "`, utána `" 3.5  "`, a `strip` után `"3.5"`, végül a `3.5` szám.

Ha a vesszőt üres szövegre cseréled, 35 lesz a méret, és a program hibaüzenet nélkül tízszer akkora számmal dolgozik tovább. Több külön sorban is megoldhatod, úgy könnyebb közben kiírni a részeredményeket.
:::

:::concept id=fo-repr covers="bi:repr" title="A láthatatlan részletek: repr"
**Milyen problémát old meg?** A `print` a szöveget „szépen” írja ki: a szóköz üres helynek, a sortörés új sornak látszik. Hibakereséskor ez félrevezet: egy `"web01 "` és egy `"web01"` kiírva ugyanolyan, mégis különböznek.

**Hogyan működik?** A `repr(x)` az érték kódbeli leírását adja vissza szövegként: egy szöveget idézőjelek között, a láthatatlan karaktereket kiírva (`\n` a sortörés, `\t` a tabulátor). Számra a `repr` és a `str` ugyanazt adja.

**Mire használjuk?** Annak kiderítésére, hogy egy beolvasott szövegben van-e fölösleges szóköz vagy sortörés: `print(repr(sor))`. A naplózásban is gyakori, mert egyértelműen mutatja egy érték határait.

**Mire figyelj?** A `repr` hibakereséshez és a fejlesztőnek szól, nem a felhasználónak; a jelentésbe a tiszta érték kerüljön.
:::

## Keresés a szövegben

A metódusok második csoportja kérdez: hol van, hányszor szerepel, ezzel kezdődik-e. A naplóelemzés legtöbb lépése ilyen kérdés.

```python id=ex7 level=2
sor = "2026-12-22 03:14:07 ERROR disk full on /dev/sda1"
print(sor.startswith("2026-12"))
print(sor.endswith("sda1"))
print(sor.count("ERROR"))
print(sor.find("ERROR"))
print(sor.find("WARN"))
utvonal = "/var/log/nginx/access.log"
print(utvonal[utvonal.rfind("/") + 1:])
print(utvonal[utvonal.rfind(".") + 1:])
print("8080".isdecimal(), "80a".isdecimal())
```

```output for=ex7
True
True
1
20
-1
access.log
log
True False
```

:::explain for=ex7
- L1: Egy naplósor, a végén egy eszköz útvonalával.
- L2: A `startswith` megmondja, hogy a szöveg ezzel kezdődik-e. A válasz `True` (igaz) vagy `False` (hamis): ez egy újabb típus, a logikai érték, amelyet a [3. fejezet](chapter:P3) tanít, és amellyel döntéseket lehet hozni.
- L3: Az `endswith` a szöveg végét vizsgálja.
- L4: A `count` megszámolja, hányszor fordul elő a keresett rész: egyszer.
- L5: A `find` megadja az első előfordulás indexét: az `ERROR` a 20. indexen kezdődik, pontosan ott, ahonnan az előző részben a `[20:25]` szelet indult.
- L6: Ha nincs találat, a `find` −1-et ad, nem hibát.
- L7: Egy fájl útvonala.
- L8: A fájlnév az utolsó `/` után kezdődik. Az `rfind` hátulról keres, és az utolsó előfordulás indexét adja; ehhez 1-et adunk, hogy maga a `/` ne kerüljön bele. A szelet kezdő indexe itt egy kifejezés eredménye.
- L9: Ugyanez az utolsó pontig: a kiterjesztés.
- L10: Az `isdecimal` megmondja, hogy a szöveg csak számjegyekből áll-e: a `"8080"` igen, a `"80a"` nem. Amire igazat mond, azt az `int` is át tudja alakítani.
:::

:::concept id=fo-kereses covers="meth:startswith meth:endswith meth:count meth:find meth:rfind meth:isdecimal" title="Keresés: find, rfind, count, startswith, endswith, isdecimal"
**Milyen problémát old meg?** A szövegben lévő információ helye sokszor nem rögzített: a naplószint lehet `WARN` vagy `ERROR`, a fájlnév előtt bármilyen hosszú könyvtárlánc állhat. Meg kell találni, hol van a keresett rész, hányszor szerepel, vagy hogy a szöveg egy bizonyos módon kezdődik-e.

**Hogyan működik?** A `find(rész)` az első előfordulás indexét adja, és −1-et, ha nincs; az `rfind(rész)` ugyanezt hátulról, az utolsó előfordulásra. Mindkettőnek megadható, honnan keressen: a `sor.find(" ", 20)` a 20. indextől keresi az első szóközt. A `count(rész)` az előfordulások száma (az egymásba lógókat nem számolja kétszer). A `startswith` és az `endswith` `True` vagy `False` választ ad. Az `isdecimal` `True`, ha a szöveg nem üres és csak számjegyekből áll.

**Mire használjuk?** Naplósorok feldolgozására (hol kezdődik az üzenet, hány `ERROR` van egy kimenetben), útvonalakra és fájlnevekre (fájlnév, kiterjesztés), bemenet ellenőrzésére (`isdecimal`). A `find` eredményéből szelet lesz: `sor[sor.find(":") + 1:]` a kettőspont utáni rész.

**Mire figyelj?** A −1 érvényes indexnek is látszik: ha a `find` nem talál semmit, és az eredményt szeletben használod, a `sor[-1:]` az utolsó karaktert adja, hibaüzenet nélkül. A találat meglétét ezért ellenőrizni kell; ehhez a döntéseket a [3. fejezet](chapter:P3) tanítja. A keresés kis- és nagybetűre érzékeny: az `"error"` nem találja az `"ERROR"`-t, ezért előtte érdemes egységesíteni (`lower()`). Az `isdecimal` a negatív előjelet és a tizedespontot nem fogadja el számjegynek. Más programokban gyakran a hasonló nevű `isdigit` szerepel; az a felső indexbe írt `²` jelre is igazat mond, amelyet az `int` nem tud átalakítani, ezért itt az `isdecimal` a biztos választás.
:::

:::claim id=c-find
A `find` a keresett rész első előfordulásának legkisebb indexét adja, és −1-et, ha nem találja.
:::

:::exercise id=pb-kereses objective="o4" kind=debug ladder=try check=pb_kereses
**Név kiterjesztés nélkül.** A program a fájl nevét írná ki a kiterjesztés nélkül: `jelentes.2026`. Most csak annyit ír ki, hogy `jelentes`. Javítsd egyetlen helyen.
:::

```python starter=pb-kereses
fajl = "jelentes.2026.pdf"
hely = fajl.find(".")
print(fajl[:hely])
```

```python solves=pb-kereses
fajl = "jelentes.2026.pdf"
hely = fajl.rfind(".")
print(fajl[:hely])
```

:::hint for=pb-kereses level=1
A névben két pont van. Melyiknek a helyét adja meg a `find`, és melyik kell itt?
:::

:::solution for=pb-kereses
`find` helyett `rfind`: az utolsó pont helye kell, mert a kiterjesztés az után kezdődik.

A rossz változat az egypontos neveknél (`naplo.txt`) hibátlanul működik. Ezért érdemes olyan adattal is próbálni egy programot, amely eltér a megszokottól.
:::

## Formázott kimenet: f-string

A `print("Foglaltság:", szazalek, "%")` működik, de a kimenetét nem lehet finomhangolni: a tizedesjegyek száma, a szóközök és az igazítás kötött. Az [[f-string]] egy szöveg, amelynek idézőjele elé `f` betű kerül, és a kapcsos zárójelek közé írt kifejezések értéke beíródik a szövegbe. A kettőspont után egy [[formátumleíró]] adja meg, hogyan jelenjen meg az érték.

```python id=ex8 level=3
szerver = "web01"
szazalek = 73.456
szabad_bajt = 145236987904
print(f"Szerver: {szerver}")
print(f"Foglaltság: {szazalek:.1f}%")
print(f"Szabad: {szabad_bajt / 1024 ** 3:.2f} GiB")
print(f"Bájtban: {szabad_bajt:,}")
print(f"|{szerver:<10}|{szazalek:>8.1f}|")
print("web01", "web02", "db01", sep=", ")
print("Feldolgozva: 3 sor", end="")
print(" (kész)")
```

```output for=ex8
Szerver: web01
Foglaltság: 73.5%
Szabad: 135.26 GiB
Bájtban: 145,236,987,904
|web01     |    73.5|
web01, web02, db01
Feldolgozva: 3 sor (kész)
```

:::explain for=ex8
- L1: A szerver neve.
- L2: A foglaltság, sok tizedesjeggyel.
- L3: A szabad hely bájtban.
- L4: A `{szerver}` helyére a változó értéke kerül. Az idézőjel előtti `f` teszi f-stringgé; nélküle a kapcsos zárójel és a név betű szerint jelenne meg.
- L5: A `:.1f` formátumleíró: tört szám (`f`), egy tizedesjeggyel (`.1`). A kerekítés a kiírásnál történik, a `szazalek` értéke változatlan marad.
- L6: A kapcsos zárójelben kifejezés is állhat: itt az átváltás GiB-ra, két tizedesjegyre formázva.
- L7: A `:,` ezres tagolást kér. A Python angol szokás szerint vesszővel tagol; magyar szóközös tagoláshoz utána a `replace(",", " ")` való.
- L8: Igazítás: a `<10` balra igazítva 10 karakter szélesre tölti ki a nevet, a `>8.1f` jobbra igazítva 8 karakter szélesen írja a számot. A `|` jelek csak azért vannak ott, hogy lásd a mezők szélét.
- L9: A `print` `sep=` beállítása megadja, mi kerüljön az értékek közé a szóköz helyett: itt vessző és szóköz.
- L10: Az `end=""` beállítás miatt a `print` nem kezd új sort a végén.
- L11: Ezért ez a kiírás ugyanabban a sorban folytatódik.
:::

:::concept id=fo-fstring covers="fstring fstring-format" title="F-string és formátumleíró"
**Milyen problémát old meg?** Egy jelentésben a számoknak egységes alakban kell megjelenniük: a foglaltság egy tizedesre, a méret két tizedesre, a táblázat oszlopai egymás alatt. Szövegek és számok `+`-szal való összefűzése ehhez körülményes (minden számot `str`-rel kellene átalakítani), és a tizedesjegyeket sem szabályozza.

**Hogyan működik?** Az `f"..."` szövegben a `{kifejezés}` helyére a kifejezés értéke kerül, szövegként. A `{kifejezés:leíró}` alakban a kettőspont utáni leíró szabja meg a megjelenést. A leggyakoribb elemek: `.2f` (tört szám két tizedesre), `,` (ezres tagolás), `<10`, `>10`, `^10` (balra, jobbra, középre igazítás 10 karakter szélességben), és ezek együtt: `>8.1f`. A kerekítés csak a kiírt szövegre vonatkozik, a változó értékét nem változtatja meg.

**Mire használjuk?** Minden emberi olvasásra szánt kimenethez: jelentések, összefoglalók, igazított táblázatok egy terminálban, naplóüzenetek (`f"{ido} {szint}: {uzenet}"`).

**Mire figyelj?** Az `f` betű nélkül a kapcsos zárójelek betű szerint jelennek meg, hibaüzenet nélkül. A `.1` önmagában (az `f` nélkül) mást jelent: összesen egy értékes jegyet, ezért a `f"{73.0:.1}"` eredménye `7e+01`. A tört számok formázásánál ezért mindig írd ki az `f`-et. Az f-stringen belül a kapcsos zárójelbe ne tegyél olyan idézőjelet, amilyen a szöveget határolja.
:::

:::claim id=c-format-precision
A formátumleíró pontossága `f` típusnál azt adja meg, hány jegy jelenjen meg a tizedespont után.
:::

:::claim id=c-format-align
A `<` balra, a `>` jobbra igazítja az értéket a megadott szélességen belül.
:::

:::concept id=fo-kulcsszo covers="keyword-args" title="Kulcsszavas argumentum: sep=, end="
**Milyen problémát old meg?** Egy függvénynek sokszor van olyan beállítása, amelyet csak ritkán kell módosítani: a `print` alapból szóközt tesz az értékek közé és sortörést a végére. Ha mindig minden beállítást meg kellene adni, a hívások hosszúak és nehezen olvashatók lennének.

**Hogyan működik?** A zárójelben `név=érték` alakban adhatsz meg egy beállítást, amelyet a függvény a neve alapján ismer fel: ez a [[kulcsszavas argumentum]]. A `print(..., sep=", ")` az értékek közé vesszőt és szóközt tesz, a `print(..., end="")` nem kezd új sort. A kulcsszavas argumentumok a többi érték után állnak. Ugyanígy működik a `round(szam, ndigits=2)` is, ahol a név megmondja, mit jelent a 2.

**Mire használjuk?** Vesszővel elválasztott kimenethez (`sep=","`, amelyet egy táblázatkezelő be tud olvasni), folyamatjelzőhöz, amely egy sorban halad (`end=""`), és általában minden hívásban, ahol a név olvashatóbbá teszi a kódot.

**Mire figyelj?** A kulcsszó nevét pontosan kell írni: a `print("a", spe=",")` hibát ad (`TypeError: 'spe' is an invalid keyword argument`). A kulcsszavas argumentum nem állhat a sima, név nélküli értékek előtt.
:::

:::claim id=c-print-keywords
A `print` `sep` beállítása az értékek közé kerülő szöveget, az `end` az utolsó érték után kiírt szöveget adja meg.
:::

:::exercise id=pb-formazas objective="o5" kind=program ladder=try check=pb_formazas
**Egy sor a táblázatból.** A kimenet most `db01: 63.4571%`. Írd át az f-stringet úgy, hogy a szerver neve balra igazítva 10 karakter széles legyen, kettőspont nélkül, utána a terhelés egy tizedesjeggyel:

```text
db01      63.5%
```
:::

```python starter=pb-formazas
szerver = "db01"
terheles = 63.4571
print(f"{szerver}: {terheles}%")
```

```python solves=pb-formazas
szerver = "db01"
terheles = 63.4571
print(f"{szerver:<10}{terheles:.1f}%")
```

:::hint for=pb-formazas level=1
A leíró a kapcsos zárójelen belül, kettőspont után áll. Az igazításhoz `<` és a szélesség kell, a tizedesjegyekhez `.1f`.
:::

:::solution for=pb-formazas
`f"{szerver:<10}{terheles:.1f}%"`. A `db01` négy karakter, a `<10` ezért hat szóközt tesz utána.

Ha a szóközöket kézzel írod be, a `db01` sora jó lesz, de egy hosszabb nevű szervernél elcsúszik az oszlop.
:::

## Hibák és még egy hasznos függvény

Szöveget és számot nem lehet `+`-szal összeadni. Ez a kezdők egyik leggyakoribb hibája:

```python id=ex9 level=3 expect=error
szabad = 135
print("Szabad: " + szabad + " GB")
```

```output for=ex9
TypeError: can only concatenate str (not "int") to str
```

:::explain for=ex9
- L1: A szabad hely egész számként.
- L2: A `"Szabad: " + szabad` egy szöveget és egy számot illesztene össze. A Python nem találgat, ezért `TypeError` (típushiba) hibával megáll: „csak szöveget lehet szöveghez fűzni, egész számot nem”. A javítás `str(szabad)`, vagy egyszerűbben egy f-string: `f"Szabad: {szabad} GB"`.
:::

Az [[abszolút érték]] egy szám nagysága előjel nélkül: a −47 abszolút értéke 47. Akkor hasznos, ha két mérés eltérése érdekel, de az nem, hogy melyik a nagyobb.

:::concept id=fo-abs covers="bi:abs" title="Abszolút érték: abs"
**Milyen problémát old meg?** Két érték különbsége lehet pozitív vagy negatív attól függően, melyiket vonod ki melyikből. Az eltérés nagysága viszont ugyanaz: ha egy szerver órája 47 másodpercet siet vagy 47-et késik, mindkét esetben 47 másodperc a hiba.

**Hogyan működik?** Az `abs(x)` az `x` előjel nélküli értékét adja: `abs(-47)` az `47`, `abs(47)` is `47`. Egész számból egész, tört számból tört szám lesz.

**Mire használjuk?** Eltérések mérésére: óraszinkron (a helyi idő és az időszerver különbsége), egy mért és egy várt érték közötti hiba, két mérés közötti változás nagysága.

**Mire figyelj?** Az `abs` elveszíti az irányt: ha az is számít, hogy siet vagy késik az óra, az előjeles különbséget kell megtartani.
:::

:::claim id=c-abs
Az `abs` egy szám abszolút értékét adja vissza.
:::

## A gyakorlatban

:::practice id=pr-ntp kind=sysadmin
**Az óra eltérése.** A Kerberos-alapú bejelentkezés (például egy Active Directory tartományban) alapbeállítása legfeljebb 5 perc óraeltérést tűr el a kliens és a szerver között. Ha egy szerver órája ennél jobban elcsúszik, a bejelentkezések hibával elutasításra kerülnek, ami elsőre rejtélyes hibának látszik. Az eltérés mérése egyszerű: a helyi idő és egy időszerver ideje közötti különbség abszolút értéke. Az időt itt Unix-időbélyegként adjuk meg (az 1970. január 1. óta eltelt másodpercek), mert így két idő különbsége egy kivonás.
:::

:::claim id=c-kerberos-skew
Az MIT Kerberos alapbeállítása legfeljebb 300 másodperc (5 perc) óraeltérést tűr el; egy Active Directory tartomány alapértelmezett szabályzata szintén 5 percet enged.
:::

```python id=ex10 level=3
helyi_mp = 1734835247
ntp_mp = 1734835200
elteres = abs(helyi_mp - ntp_mp)
print(f"Az óra eltérése: {elteres} másodperc")
print(f"A tűréshatár (300 s) {elteres / 300 * 100:.0f}%-a")
```

```output for=ex10
Az óra eltérése: 47 másodperc
A tűréshatár (300 s) 16%-a
```

:::explain for=ex10
- L1: A helyi gép ideje, másodpercben.
- L2: Az időszerver (NTP) ideje ugyanabban a pillanatban.
- L3: A különbség előjel nélkül: 47 másodperc. Ha a két értéket fordítva vonnánk ki, ugyanez jönne ki.
- L4: Kiírás f-stringgel.
- L5: Az eltérés a tűréshatár hány százaléka: 47 / 300 · 100 ≈ 15,7, egész számra formázva (`:.0f`) 16.
:::

:::practice id=pr-login kind=enterprise
**Felhasználónév egy névből.** Egy új munkatárs fiókjának létrehozásakor a felhasználónév gyakran a teljes névből készül: kisbetűkkel, ékezet nélkül, a vezeték- és a keresztnév között ponttal. A „Kovács Anna” névből így „kovacs.anna” lesz. A lépések a fejezet eszközeivel: `strip()` és `lower()` az egységesítéshez, `replace()` az ékezetes betűkre (`"á"` → `"a"`, `"é"` → `"e"` és így tovább), `find(" ")` a szóköz helyére, szelet a két névrészre, végül egy f-string. Egy valódi rendszer ennél több esetet kezel (kettős nevek, ütköző felhasználónevek); ezekhez döntések és ciklusok kellenek, amelyeket a 3. és a [4. fejezet](chapter:P4) tanít.
:::

:::alternatives id=alt-formazas
| Megoldás | Példa | Előny | Hátrány | Mikor válaszd |
| --- | --- | --- | --- | --- |
| Vesszős `print` | `print("Szabad:", x, "GB")` | a legegyszerűbb | nem formáz, mindig szóközt tesz | gyors, ideiglenes kiírás |
| Összefűzés `+`-szal | `"Szabad: " + str(x) + " GB"` | nincs új szabály | minden számot át kell alakítani; hosszú | ha csak szövegeket fűzöl |
| f-string | `f"Szabad: {x:.1f} GB"` | olvasható, formáz, igazít | csak a Python 3.6-tól létezik | szinte mindig |
| `format` metódus | `"Szabad: {:.1f} GB".format(x)` | a sablon külön tárolható | a sablon és az érték távol kerül egymástól | ha a szöveg sablonja máshonnan jön |
| `%`-os formázás | `"Szabad: %.1f GB" % x` | régi kódban gyakori | a `%` maradékot is jelent; kevésbé olvasható | régi kód olvasásakor |
:::

:::misconception id=m-input-szam
**Tévhit:** Ha a felhasználó számot gépel be, az `input` számot ad vissza. **Valójában:** az `input` mindig szöveget ad; a `"500"` és az `500` két külön dolog. **Miért fontos:** a `"365" / "500"` `TypeError` hibát ad, a `"365" + "500"` pedig csendben `"365500"`-at, ami még rosszabb, mert nincs hibaüzenet.
:::

:::misconception id=m-metodus-helyben
**Tévhit:** A `nev.strip()` megtisztítja a `nev` változót. **Valójában:** a szöveg megváltoztathatatlan; a `strip()` új, megtisztított szöveget ad vissza, a `nev` változatlan marad. A helyes alak: `nev = nev.strip()`. **Miért fontos:** a hiba nem ad hibaüzenetet; a program a tisztítatlan szöveggel dolgozik tovább.
:::

:::misconception id=m-index-egy
**Tévhit:** A szöveg első karaktere a `s[1]`, és a `s[2:5]` a 2–5. karakter. **Valójában:** az index 0-tól indul, és a szelet a záró indexet már nem tartalmazza: a `s[2:5]` a 2., 3. és 4. indexű karakter, összesen három. **Miért fontos:** egy eggyel elcsúszott szelet (például levágott első vagy utolsó karakter) a leggyakoribb szövegfeldolgozási hiba.
:::

:::misconception id=m-int-kerekit
**Tévhit:** Az `int(3.9)` kerekít, és 4-et ad. **Valójában:** az `int` levágja a tört részt a nulla felé: `int(3.9)` az `3`, `int(-3.9)` az `-3`. Kerekítésre a `round` való. **Miért fontos:** ha egy darabszámot vagy egy időtartamot `int`-tel „kerekítesz”, rendszeresen lefelé tévedsz.
:::

## Feladatok

:::worked id=mo-naplosor
**A feladat** Egy alkalmazás naplósorai így néznek ki: `2026-12-22 03:14:07 WARN backup took 3412 s`. A dátum és az idő mindig ugyanott áll, de a naplószint hossza változik (`INFO`, `WARN`, `ERROR`). A naplósorból egy rövid, egységes összefoglalót kell készíteni: `[WARN] 2026-12-22 03:14:07: backup took 3412 s`. Bemenet: egy naplósor. Kimenet: a szint szögletes zárójelben, a dátum, az idő és az üzenet.

**Terv** A sor első 19 karaktere fix: dátum (`[:10]`), szóköz, idő (`[11:19]`), szóköz. A szint a 20. indexen kezdődik, és a következő szóközig tart. Ennek a szóköznek a helyét keresni kell, mert a szint hossza változik: a `find(" ", 20)` a 20. indextől keresi. Az üzenet a szóköz után kezdődik és a sor végéig tart. A terv kipróbálása két soron: egy `WARN` és egy `ERROR` szintűn, mert a kettő hossza különbözik.

**Megvalósítás** Az első próbálkozás a szintet fix szelettel vágja ki, ahogy a fejezet korábbi példájában az `ERROR`-t:

```python id=ex11 level=3
sor = "2026-12-22 03:14:07 WARN backup took 3412 s"
szint = sor[20:25]
print(repr(szint))
```

```output for=ex11
'WARN '
```

A `repr` megmutatja a hibát: a `WARN` négy betű, ezért a szelet a mögötte álló szóközt is levágta. Egy `INFO` sornál ugyanez, egy `CRITICAL` sornál pedig a szó vége maradna le. A szint végét keresni kell:

```python id=ex12 level=3
sor = "2026-12-22 03:14:07 WARN backup took 3412 s"
datum = sor[:10]
ido = sor[11:19]
szint_vege = sor.find(" ", 20)
szint = sor[20:szint_vege]
uzenet = sor[szint_vege + 1:]
print(f"[{szint}] {datum} {ido}: {uzenet}")
print(repr(szint), len(szint))
```

```output for=ex12
[WARN] 2026-12-22 03:14:07: backup took 3412 s
'WARN' 4
```

**Ellenőrzés** Az összefoglaló pontosan a kért alakú, és a `repr` szerint a szintben nincs szóköz. A második próbasor: `"2026-12-22 03:15:00 ERROR disk full"` esetén a `find(" ", 20)` 25-öt ad, a szint `ERROR`, az üzenet `disk full`, vagyis a megoldás a hosszabb szintre is jó. Kézi ellenőrzés a `WARN` sorra: a 20. indextől a `W`, `A`, `R`, `N` után a 24. indexen áll a szóköz, tehát a szint `sor[20:24]`, az üzenet a 25. indextől indul. A határeset: ha egy sorban a szint után nincs szóköz (üres üzenet), a `find` −1-et ad, és a szelet hibás lesz; ezt a [3. fejezet](chapter:P3) döntéseivel kezeljük. A tanulság: a rögzített index csak a rögzített hosszú mezőkre jó, a változó hosszúakat keresni kell.
:::

:::explain for=ex11
- L1: Egy `WARN` szintű naplósor.
- L2: A szint kivágása fix szelettel, az `ERROR` öt betűjére méretezve.
- L3: A `repr` a szóközt is láthatóvá teszi: `'WARN '`.
:::

:::explain for=ex12
- L1: A feldolgozandó naplósor.
- L2: A dátum, az első tíz karakter.
- L3: Az idő, a 11. indextől a 19. előttiig.
- L4: A szint utáni szóköz helye, a 20. indextől keresve: 24.
- L5: A szint a 20. indextől a szóközig: `WARN`.
- L6: Az üzenet a szóköz utáni karaktertől a sor végéig.
- L7: Az összefoglaló egy f-stringben.
- L8: Az ellenőrzés: a szint pontosan négy karakter, szóköz nélkül.
:::

:::exercise id=gy-gepnev objective="o3 o4" kind=program ladder=guided check=gy_gepnev
**Gépnév szétbontása.** A program kérjen be egy teljes gépnevet (FQDN), például `  Web01.Example.COM `, és írja ki külön a rövid nevet és a tartományt, kisbetűvel: `Rövid név: web01` és `Tartomány: example.com`. A lépések:

1. olvasd be a nevet az `input` függvénnyel (a kiinduló kódban kész);
2. tisztítsd meg: vágd le a széleiről a szóközöket, és alakítsd kisbetűssé, az eredmény a `nev` változóba kerüljön;
3. keresd meg az első pont helyét a `find` metódussal, és tárold a `pont` változóban;
4. a rövid név (`rovid`) a pont előtti rész, a tartomány (`tartomany`) a pont utáni rész: mindkettő egy-egy szelet;
5. a kiírás f-stringgel (a kiinduló kódban kész).

Az ellenőrzés más gépnévvel is lefuttatja a programot. A StackLabban a **Bemenet** mezőbe írd a kipróbálandó nevet.
:::

```python starter=gy-gepnev
nyers = input("Gépnév: ")

# 2. Tisztítás: szóközök le a szélekről, kisbetűsítés.
nev = nyers

# 3. Az első pont helye.
pont = 0

# 4. A pont előtti és a pont utáni rész.
rovid = ""
tartomany = ""

print(f"Rövid név: {rovid}")
print(f"Tartomány: {tartomany}")
```

```python solves=gy-gepnev
nyers = input("Gépnév: ")
nev = nyers.strip().lower()
pont = nev.find(".")
rovid = nev[:pont]
tartomany = nev[pont + 1:]
print(f"Rövid név: {rovid}")
print(f"Tartomány: {tartomany}")
```

:::hint for=gy-gepnev level=1
A tisztítás két metódus egymás után: `nyers.strip().lower()`. A pont helyét a `nev.find(".")` adja meg. A rövid név a szöveg elejétől a pontig tart, a pont nélkül.
:::

:::hint for=gy-gepnev level=2
A rövid név `nev[:pont]`. A tartomány a pont utáni karakterrel kezdődik, ezért a kezdő index `pont + 1`, és a végéig tart: `nev[pont + 1:]`.
:::

:::solution for=gy-gepnev
A `"  Web01.Example.COM "` bemenetből a `strip()` a `"Web01.Example.COM"`, a `lower()` a `"web01.example.com"` szöveget adja. A `find(".")` az első pont indexét adja: 5. A rövid név a `nev[:5]`, vagyis `"web01"`; a tartomány a `nev[6:]`, vagyis `"example.com"`. A második pontot a `find` nem keresi, mert az első találatnál megáll. Ezért marad egyben az `example.com`.

Tipikus hibák: (1) a `strip()` eredményét nem tárolni el, ekkor a szóközök a rövid név elejére kerülnek; (2) a tartomány szeletét `pont`-tól indítani, ekkor a pont is benne marad (`".example.com"`); (3) `rfind`-ot használni, ekkor az utolsó pontnál vág, és a rövid név `"web01.example"` lesz. A program egy korlátja: ha a névben nincs pont, a `find` −1-et ad, és a rövid név az utolsó karakter nélküli szöveg lesz. Ezt a [3. fejezetben](chapter:P3) egy döntéssel javítod.
:::

:::exercise id=gy-szazalek objective="o1 o2" kind=debug ladder=independent check=gy_szazalek
**Hibás interaktív jelentés.** Az alábbi program bekéri a lemez méretét és a foglalt helyet GB-ban, és kiírja a foglaltságot egy tizedesre. 500 és 365 bemenettel ezt kellene kiírnia: `Foglaltság: 73.0%`. A program nem működik: először hibaüzenettel leáll, és ha azt kijavítod, akkor is rossz alakú számot ír ki. Keresd meg és javítsd mindkét hibát. A változónevek maradjanak, és a százalék a `szazalek` változóba kerüljön.
:::

```python starter=gy-szazalek
meret = input("A lemez mérete (GB): ")
foglalt = input("Foglalt hely (GB): ")
szazalek = foglalt / meret * 100
print(f"Foglaltság: {szazalek:.1}%")
```

```python solves=gy-szazalek
meret = input("A lemez mérete (GB): ")
foglalt = input("Foglalt hely (GB): ")
szazalek = int(foglalt) / int(meret) * 100
print(f"Foglaltság: {szazalek:.1f}%")
```

:::hint for=gy-szazalek level=1
Futtasd le, és olvasd el a hibaüzenet utolsó sorát: milyen típusú értékekkel próbál osztani a program? A második hibához nézd meg a formátumleírót: mi hiányzik a `.1` mögül ahhoz, hogy tizedesjegyeket jelentsen?
:::

:::hint for=gy-szazalek level=2
Az osztás előtt mindkét beolvasott szöveget alakítsd számmá (`int(...)`). A formátumleíróban a tizedesjegyek számához egy `f` betű is kell: `.1f`.
:::

:::solution for=gy-szazalek
**Tünet 1:** `TypeError: unsupported operand type(s) for /: 'str' and 'str'`. **Hipotézis:** az `input` szöveget ad, és két szöveget nem lehet elosztani. **Ellenőrzés:** egy `print(type(meret))` sor `<class 'str'>`-t írna ki. **Javítás:** osztás előtt mindkettőt számmá kell alakítani: `int(foglalt) / int(meret) * 100`. Ha tört méretet is el akarsz fogadni (`499.5`), az `int` helyett `float` kell.

**Tünet 2:** a javítás után a kimenet `Foglaltság: 7e+01%`. **Hipotézis:** a formátumleíró. **Ellenőrzés:** a `.1` önmagában egy értékes jegyet jelent, ezért a 73,0-ból `7e+01` (7 · 10¹) lesz. **Javítás:** a `.1f` egy tizedesjegyet jelent a tizedespont után: `Foglaltság: 73.0%`.

A tanulság: az első hibát a Python jelezte, a másodikat nem; azt csak az eredmény ellenőrzése fogja meg.
:::

:::exercise id=gy-ido objective="o2 o3" kind=program ladder=transfer check=gy_ido
**Mennyi van még éjfélig?** Egy napi karbantartási feladat éjfélkor indul. A program kérjen be egy időpontot `ÓÓ:PP:MM` alakban (például `03:14:07`), és számolja ki, hány másodperc telt el éjfél óta (`eltelt`), és hány másodperc van hátra a következő éjfélig (`hatra`). A kiírás: `11647 másodperc telt el éjfél óta, 74753 van hátra.` A fejezet ezt a feladatot nem mutatta meg; az [1. fejezet](chapter:P1) számolását kell összekötnöd ennek a fejezetnek a szövegfeldolgozásával. Az ellenőrzés más időpontokkal is lefuttatja a programot.
:::

```python starter=gy-ido
ido = input("Időpont (ÓÓ:PP:MM): ")
```

```python solves=gy-ido
ido = input("Időpont (ÓÓ:PP:MM): ").strip()
ora = int(ido[:2])
perc = int(ido[3:5])
mp = int(ido[6:8])
eltelt = ora * 3600 + perc * 60 + mp
hatra = 86400 - eltelt
print(f"{eltelt} másodperc telt el éjfél óta, {hatra} van hátra.")
```

:::hint for=gy-ido level=1
Melyik ismert minta hasonlít rá? Az idő három része rögzített helyen áll, mint a naplósor dátuma: az óra az első két karakter, a perc a 3. és 4. indexű, a másodperc a 6. és 7. indexű. Mindegyik szöveg, ezért át kell alakítani, mielőtt számolsz vele. Az [1. fejezetben](chapter:P1) fordított irányban már számoltál ilyet: másodpercből órát és percet.
:::

:::hint for=gy-ido level=2
`ora = int(ido[:2])`, és ugyanígy a perc (`ido[3:5]`) és a másodperc (`ido[6:8]`). Az eltelt idő `ora * 3600 + perc * 60 + mp`, a hátralévő `86400 - eltelt`.
:::

:::solution for=gy-ido
A gondolatmenet: a bemenet egy szöveg rögzített szerkezettel, mint a naplósor. A szeletekből számokat csinálunk, és a P1 számolásával másodperccé alakítjuk: 3 · 3600 + 14 · 60 + 7 = 11 647. Egy nap 86 400 másodperc, a hátralévő idő a különbség: 74 753. Ellenőrzés: a `23:59:59` időpontra 86 399 és 1, a `00:00:00`-ra 0 és 86 400 jön ki.

Tipikus hibák: (1) a szeleteket nem alakítani számmá: ekkor a `"03" * 3600` egy 7200 karakteres szöveg lesz, az összeadás szövegeket fűz össze, és csak a `86400 - eltelt` kivonásnál jön `TypeError`; (2) elcsúszott szelet (`ido[2:4]`), ekkor a kettőspont is a percbe kerül, és az `int` `ValueError` hibát ad; (3) a perc szorzója 60 helyett 100. Egy korlát: ha a felhasználó `3:14:07`-et ír (egyjegyű órával), a rögzített szeletek elcsúsznak. Ezt a `find(":")` használatával lehet kiküszöbölni, ahogy a kidolgozott feladatban a naplószintnél.
:::

## Ellenőrző kérdések

:::check id=k-input objective="o1 o2"
A felhasználó a `42` számot gépeli be erre: `x = input("Szám: ")`. Mi lesz a `type(x)`?

- [ ] `<class 'int'>`
  Az `input` nem alakít át semmit, mindig szöveget ad.
- [x] `<class 'str'>`
  Az `input` mindig szöveget ad vissza; számmá az `int` alakítja.
- [ ] Attól függ, mit gépelt be.
  Nem függ tőle: számjegyekből álló válasz is szövegként érkezik.
:::

:::solution for=k-input
`<class 'str'>`.

Az `input` a begépelt sort mindig szövegként adja vissza. Ha számra van szükség, át kell alakítani: `int(input("Szám: "))`.
:::

:::check id=k-index objective=o3
Mi a `"web01"[1]` értéke?

- [ ] `"w"`
  Ez a `[0]` volna: az index 0-tól indul.
- [x] `"e"`
  Az 1-es index a második karakter.
- [ ] `"we"`
  Az egyetlen index egyetlen karaktert ad, nem szeletet.
:::

:::solution for=k-index
`"e"`.

Az index 0-tól indul: a `w` a 0., az `e` az 1. indexen áll. Egy index egy karaktert ad; több karakterhez szelet kell (`"web01"[0:2]` a `"we"`).
:::

:::check id=k-szelet objective=o3
Mi a `"2026-12-22"[5:7]` értéke?

- [x] `"12"`
  Az 5. és a 6. indexű karakter: a hónap.
- [ ] `"-12"`
  A 4. indexen álló kötőjel nincs benne, mert a szelet az 5. indexen kezdődik.
- [ ] `"12-"`
  A 7. indexen álló kötőjel nincs benne, mert a záró index nem része a szeletnek.
:::

:::solution for=k-szelet
`"12"`.

A szelet az 5. indextől a 7. előttiig tart, vagyis az 5. és a 6. karaktert adja. A dátumban a 4. és a 7. index a két kötőjel, ezért a szelet pontosan a hónapot vágja ki.
:::

:::check id=k-negativ objective=o3
Mit ad a `"access.log"[-3:]`?

- [ ] `"acc"`
  Ez a `[:3]`, az első három karakter.
- [x] `"log"`
  A negatív index hátulról számol: az utolsó három karakter.
- [ ] `".log"`
  Ez a `[-4:]` volna.
:::

:::solution for=k-negativ
`"log"`.

A `-3` a hátulról számított harmadik karakter, az `l`; a záró index elhagyása a szöveg végét jelenti. Ez fix hosszú kiterjesztésre jó. Változó hosszúhoz az `rfind(".")` való, ahogy a fejezet példája mutatta.
:::

:::check id=k-valtozatlan objective=o4
Mit ír ki ez a program?

```python runnable=false
s = "web01"
s.upper()
print(s)
```

- [x] `web01`
  Az `upper()` új szöveget ad, amelyet itt senki nem tárolt el; az `s` változatlan.
- [ ] `WEB01`
  Ehhez `s = s.upper()` kellene.
- [ ] Hibát ad.
  Szabályos program, csak az eredmény elvész.
:::

:::solution for=k-valtozatlan
`web01`.

A szöveg megváltoztathatatlan, a metódusok új szöveget adnak vissza. A második sor kiszámolja a `"WEB01"`-et, de nem tárolja el, így elveszik. Az `s` továbbra is a `"web01"`-re mutat.
:::

:::check id=k-find objective=o4
Mit ad a `"web01".find("x")`?

- [ ] `0`
  A 0 azt jelentené, hogy a szöveg elején megvan.
- [x] `-1`
  A `find` −1-gyel jelzi, hogy nincs találat.
- [ ] Hibát ad.
  A `find` nem ad hibát, ha nem talál; hibát a hasonló `index` metódus adna.
:::

:::solution for=k-find
`-1`.

A `find` sikertelen keresésnél −1-et ad vissza. Erre figyelni kell, mert a −1 szeletben használva érvényes indexnek számít (az utolsó karakter), és csendben rossz eredményt ad.
:::

:::check id=k-formatum objective=o5
Mit ír ki a `print(f"{2 / 3:.2f}")`?

- [ ] `0.66`
  A formázás kerekít, nem levág.
- [x] `0.67`
  Két tizedesjegyre kerekítve.
- [ ] `0.6666666666666666`
  A `.2f` leíró két tizedesjegyre formáz.
:::

:::solution for=k-formatum
`0.67`.

A `.2f` formátumleíró a számot két tizedesjegyre kerekítve írja ki. A 2/3 = 0,666… két tizedesre kerekítve 0,67.
:::

:::check id=k-int objective=o1
Mi történik az `int("3.5")` hívásnál?

- [ ] `3`-at ad.
  Tört **számból** az `int` levágna, de itt egy szöveget kap.
- [ ] `4`-et ad.
  Az `int` nem kerekít.
- [x] `ValueError` hibát ad.
  A `"3.5"` nem egész szám leírása, ezért az `int` nem fogadja el.
:::

:::solution for=k-int
`ValueError` hibát ad.

Szövegből az `int` csak egész szám leírását fogadja el. A `"3.5"`-öt a `float` alakítja át (`3.5`), és abból az `int` már levágja a tört részt: `int(float("3.5"))` az `3`.
:::

## Vizsgafeladat

:::exam id=v-jelentes objective="o2 o5" check=v_jelentes
**Interaktív lemezjelentés.** Írj programot, amely bekéri:

1. a szerver nevét (bármilyen kis- és nagybetűvel, szóközökkel a szélein);
2. a lemez méretét GB-ban (a felhasználó a végére írhatja a „GB”-t is, például `500 GB`);
3. a foglalt helyet GB-ban, ugyanígy.

A program írjon ki egy háromsoros, igazított jelentést. A három címke (`Szerver:`, `Foglaltság:`, `Szabad:`) 12 karakter szélesen, balra igazítva álljon, a szerver neve nagybetűvel, a foglaltság egy tizedesre, a szabad hely GiB-ban két tizedesre. Az 500 és 365 GB bemenetre a szabad hely 125.73 GiB. Ellenőrizd a programot legalább két bemenettel, köztük egy „GB” végűvel.
:::

:::solution for=v-jelentes
A lépések: a nevet `strip().upper()` tisztítja; a méretekről a `replace("GB", "")` leveszi a mértékegységet, a `strip()` a maradék szóközt, az `int` számmá alakít. A szabad hely bájtban `(meret - foglalt) * 1000 ** 3`, GiB-ban ennek az `1024 ** 3`-ad része. Azt kérdezzük, hányszor fér bele egy GiB (1 073 741 824 bájt) a szabad helybe, ezért osztunk; nagyobb egységgel mérve kisebb számot kapunk. Ellenőrzés: pontosan 1 073 741 824 bájtból 1 GiB lesz. Az igazításhoz a `:<12` formátumleíró kell.

```python id=ex13 level=3
nev = input("Szerver: ").strip().upper()
meret = int(input("Lemez (GB): ").replace("GB", "").strip())
foglalt = int(input("Foglalt (GB): ").replace("GB", "").strip())
szazalek = foglalt / meret * 100
szabad_gib = (meret - foglalt) * 1000 ** 3 / 1024 ** 3
print()
print(f"{'Szerver:':<12}{nev}")
print(f"{'Foglaltság:':<12}{szazalek:.1f}%")
print(f"{'Szabad:':<12}{szabad_gib:.2f} GiB")
```

```stdin for=ex13
  web01 
500 GB
365
```

```output for=ex13
Szerver: Lemez (GB): Foglalt (GB): 
Szerver:    WEB01
Foglaltság: 73.0%
Szabad:     125.73 GiB
```

Értékelési szempontok: (1) a bemenet tisztítása (`strip`, `upper`, a „GB” eltávolítása), mielőtt az `int` megkapja; (2) helyes átváltás: a gyártói GB tízes, a GiB kettes alapú; (3) igazított, egységes kimenet f-stringgel; (4) kipróbálás két bemenettel, köztük egy „GB” végűvel.
:::

:::explain for=ex13
- L1: A név beolvasása, tisztítása és nagybetűsítése egy sorban: belülről kifelé, előbb az `input`, aztán a `strip`, végül az `upper`.
- L2: A méret: a „GB” eltávolítása, a szóközök levágása, végül számmá alakítás. Ha nincs „GB” a végén, a `replace` nem csinál semmit.
- L3: A foglalt hely ugyanígy.
- L4: A foglaltság százalékban.
- L5: A szabad hely tízes alapú GB-ból bájtba, onnan kettes alapú GiB-ba: (500 − 365) · 1000³ / 1024³ ≈ 125,73.
- L6: Egy üres `print()` egy üres sort ír, hogy a jelentés elváljon a kérdésektől.
- L7: Az f-stringben szöveg is formázható: a `'Szerver:'` 12 karakter szélesen, balra igazítva. A belső idézőjel egyszeres, mert a külső kettős.
- L8: A foglaltság egy tizedesre.
- L9: A szabad hely két tizedesre, mértékegységgel.
:::

## A saját programod

:::project id=pj-monitor builds_on="P1" thread=monitor check=pj_monitor
**A szervermonitor, 2. változat.** Az [1. fejezet](chapter:P1) programja csak egy szervert ismer, mert az adatai a kódban állnak. Most a felhasználó adja meg őket. A szerkesztő a saját programoddal nyílik meg.

**Mit tudjon a program?**

- Kérdezze meg sorban: a szerver neve, a lemez mérete és a foglalt hely GB-ban, a memória és a foglalt memória MiB-ban, az üzemidő másodpercben.
- A név nagybetűvel jelenjen meg. A beírt értékek előtti és utáni szóközök ne okozzanak gondot.
- A százalékok egy, a szabad hely (GiB) két tizedesre jelenjen meg, az értékek egymás alá igazítva.
- Az üzemidő alakja `14 nap 06:56` legyen: az óra és a perc mindig két számjegy.

**Amit te döntesz el:** mi marad meg az eddigi programból, és mi változik. A tervbe írd le, melyik sorokhoz kell hozzányúlni, és keress olyan próbaadatot, amelynél az óra vagy a perc egyjegyű.
:::

:::hint for=pj-monitor level=1
A számítások szinte változatlanok: csak az változik, honnan jön az adat, és hogyan jelenik meg. Kezdd egyetlen adattal: kérdezd meg a lemez méretét, a többit hagyd rögzítve, és futtasd le. Figyeld meg, milyen típust ad az `input`.
:::

:::hint for=pj-monitor level=2
Egy szám bekérése: `lemez_meret = int(input("Lemez mérete (GB): ").strip())`. A név: `input(...).strip().upper()`. A GB és a GiB között `* 1000 ** 3 / 1024 ** 3` a váltás. A kiírásnál a `:<22` a címkét igazítja, a `:>8.1f` a számot, a `:02d` pedig két számjegyre egészít ki.
:::

:::solution for=pj-monitor
A szerkezet ugyanaz a három rész maradt: adatok, számítások, kiírás. Csak az első és a harmadik változott, ezért volt jó az első változatban szétválasztani őket. A számmá alakítás rögtön a bekérésnél történik, így a program többi része már számokkal dolgozik.

Tipikus eltérések: kimarad a GB és a GiB közötti váltás, ekkor a szabad hely 135.00 lesz 125.73 helyett; vagy az óra `6` marad `06` helyett, mert hiányzik a `:02d`.
:::

:::summary
- A `type` megmondja egy érték típusát. Az `int`, a `float` és a `str` át is alakít: szövegből számot, számból szöveget. Nem átalakítható szövegre `ValueError` jön. Az `int` a tört részt levágja, nem kerekít.
- Az `input` kiírja a kérdést, és a begépelt sort mindig szövegként adja vissza; számoláshoz át kell alakítani: `int(input("Méret: "))`.
- A szöveg karakterek sorozata. Az index 0-tól indul, a negatív index hátulról számol. A `s[i:j]` szelet az `i`-től a `j` előttiig tart. A `len` a hossz.
- A szöveg megváltoztathatatlan: a metódusok (`strip`, `lower`, `upper`, `replace`) új szöveget adnak, amelyet el kell tárolni. A `repr` a láthatatlan karaktereket is megmutatja.
- A keresés: `find` és `rfind` (indexet ad, vagy −1-et), `count`, `startswith`, `endswith`, `isdecimal`. Változó hosszú mezőt kereséssel vágj ki, ne rögzített indexszel.
- Az f-string (`f"{x:.1f}"`) formázott kimenetet ad: tizedesjegyek, ezres tagolás, igazítás. A `print` `sep=` és `end=` kulcsszavas argumentuma az elválasztót és a sor végét szabja meg. Az `abs` az előjel nélküli eltérés.
- Következik a [3. fejezet](chapter:P3): összehasonlítás és döntés. A program akkor fog riasztani, ha a foglaltság átlép egy küszöböt, és akkor kezeli a hiányzó pontot vagy a rossz bemenetet, amelyre ebben a fejezetben még nem volt eszköz.
:::
