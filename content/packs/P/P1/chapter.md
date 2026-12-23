---
id: P1
title: "Az első program: kifejezések, változók, kiírás"
title_en: "Your first program: expressions, variables, output"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Lefuttatsz egy Python-programot, és a kimenetéből soronként megmondod, mit csinált.", competency: python}
  - {id: o2, text: "Egész és tört számokkal számolsz az alapműveletekkel, az egészosztással, a maradékkal és a hatványozással, és előre megmondod, milyen sorrendben számol a Python.", competency: python}
  - {id: o3, text: "Változókban tárolsz értékeket, és egy számítást elnevezett, ellenőrizhető lépésekre bontasz.", competency: python}
  - {id: o4, text: "Egy rendszergazdai számítást (lemezfoglaltság, időtartam, mértékegység-átváltás) programmá alakítasz, és kézi számolással ellenőrzöd az eredményét.", competency: python}
  - {id: o5, text: "Egy hibaüzenetből megállapítod, melyik sorban és milyen jellegű hiba történt.", competency: python}
terms: [program, értelmező, utasítás, kifejezés, érték, típus, egész szám, lebegőpontos szám, karakterlánc, operátor, műveleti sorrend, változó, értékadás, megjegyzés, hibaüzenet]
exempt: {}
---

# Az első program: kifejezések, változók, kiírás

Ez a fejezet a kezdőpont: semmilyen programozási előismeretet nem feltételez. A végére megírod az első saját programodat, amely egy szerver lemezének adataiból kiszámolja, mennyi hely szabad, hány százalék foglalt, és mennyi idő múlva telik meg a lemez. Ezt a programot a következő fejezetekben bővíted tovább: bemenetet kap, döntéseket hoz, több szervert figyel, végül fájlból olvas, és naplót ír.

A fejezet menete:

1. mi a program, és hogyan futtatod;
2. milyen értékekkel dolgozik a Python;
3. hogyan számol;
4. hogyan adsz nevet egy értéknek;
5. időtartamok, kerekítés, mértékegységek;
6. mit jelent egy hibaüzenet;
7. a gyakorlat és a feladatok.

A magyarázatok között rövid **próbák** vannak: néhány sornyi kód, amelyet kiegészítesz, átírsz vagy befejezel. Egy-két perc mindegyik, és nem számítanak bele a tudásszintedbe, nyugodtan hibázz bennük.

## Mi a program, és hogyan fut?

A [[program]] utasítások sorozata, amelyet a számítógép sorban, fentről lefelé végrehajt. Egy [[utasítás]] egy elvégzendő lépés, például: „írd ki ezt a számot”. A Python programozási nyelv: a programot olyan szövegként írod meg, amelyet ember is el tud olvasni, és egy másik program, a Python [[értelmező]] (interpreter) olvassa be és hajtja végre, soronként.

A StackLabban a kódblokk alatti **Futtatás** gomb egy külön Python-értelmezőnek adja át a kódot, és alatta megjelenik, amit a program kiírt. A saját gépeden ugyanez így megy:

1. a kódot egy `.py` végű fájlba mented, például `elso.py` néven;
2. egy terminálban, a fájl mappájában kiadod a `python elso.py` parancsot (Windowson `py elso.py`);
3. a program kimenete a terminálban jelenik meg.

Az első program három sor:

```python id=ex1 level=1
print("Helló, szerver!")
print(2 + 3)
print("2 + 3")
```

```output for=ex1
Helló, szerver!
5
2 + 3
```

:::explain for=ex1
- L1: A `print` a kiírás. A zárójelben az áll, amit ki kell írni: itt egy szöveg, idézőjelek között. Az idézőjel nem jelenik meg, csak a köztük lévő betűk.
- L2: Itt nincs idézőjel, ezért a Python a `2 + 3`-at kiszámolja, és az eredményt, az `5`-öt írja ki.
- L3: Ugyanazok a jelek, de idézőjelben: ez most szöveg, nem számítás, ezért betű szerint így jelenik meg.
:::

A második és a harmadik sor különbsége a fejezet egyik legfontosabb gondolata: ugyanaz a jelsor egyszer számítás, egyszer csak szöveg, attól függően, hogy idézőjelben áll-e.

:::concept id=fo-print covers="bi:print" title="Kiírás: print"
**Milyen problémát old meg?** A program kiszámol valamit, de a számítás eredménye a gép memóriájában marad, és te nem látod. A `print` teszi láthatóvá: a program eredményét kiírja a kimenetre, ami általában a terminál ablaka.

**Hogyan működik?** A `print` után zárójelben adod meg, mit írjon ki. Ezt a zárójeles alakot hívásnak nevezzük: a `print` egy beépített függvény, amelyet a Python magától tud, és a zárójelben átadott értékekkel dolgozik. Több értéket vesszővel választasz el: a `print("Szabad:", 135, "GB")` a három értéket egy-egy szóközzel elválasztva egy sorba írja (`Szabad: 135 GB`), és a kiírás végére pedig sortörést tesz. Ezért alapbeállítás szerint a következő `print` már új sorba ír.

**Mire használjuk?** Egy szkript eredményének közlésére: hány gigabájt szabad, hány hibasor van a naplóban, mennyi ideje fut a szerver. Egy másik program (például egy monitorozó rendszer) is ezt a kimenetet olvassa be. Fejlesztés közben pedig a `print` a legegyszerűbb hibakereső eszköz: kiírod vele egy részeredményt, és megnézed, az-e, amire számítottál.

**Mire figyelj?** A program csak azt írja ki, amit `print`-tel kiíratsz. Ha a gép kiszámol egy értéket, de nem íratod ki, a kimenet üres marad. Az idézőjel számít: `print(2 + 3)` számol, a `print("2 + 3")` szöveget ír. A nyitó és a záró idézőjelnek, illetve zárójelnek is párban kell lennie, különben a program el sem indul.
:::

:::claim id=c-print-sep
A `print` több értéket kap, és alapból egy szóközt tesz közéjük, a végére pedig egy sortörést.
:::

:::exercise id=pb-kiiras objective="o1" kind=program ladder=try check=pb_kiiras
**Számítás vagy szöveg?** Az első sor jó, a második a jeleket írja ki az eredmény helyett. Javítsd úgy, hogy `135` jelenjen meg. Utána írj egy harmadik sort is, amely ezt írja ki: `Szabad: 135 GB`. A 135-öt itt is a gép számolja ki, ne te írd be.
:::

```python starter=pb-kiiras
print("Szerver: web01")
print("500 - 365")
```

```python solves=pb-kiiras
print("Szerver: web01")
print(500 - 365)
print("Szabad:", 500 - 365, "GB")
```

:::hint for=pb-kiiras level=1
Az idézőjel dönt: ami közte van, szöveg. A harmadik sorban három dolgot írsz ki egymás után, vesszővel elválasztva: egy szöveget, egy számítást és még egy szöveget.
:::

:::solution for=pb-kiiras
A második sorból csak az idézőjel tűnik el: `print(500 - 365)`. A harmadik sor: `print("Szabad:", 500 - 365, "GB")`.

A vesszők helyén a `print` magától tesz szóközt, ezért a szövegekbe nem kell. A `print("Szabad: 500 - 365 GB")` egyetlen szöveg volna, abban a gép nem számol.
:::

Ha a Pythont parancssorban paraméter nélkül indítod (`python`), egy `>>>` jellel kezdődő interaktív üzemmód jön be. Ott egy beírt számítás eredménye `print` nélkül is megjelenik, mert az interaktív mód kiírja minden sor értékét. Egy fájlban lévő programban ez nem történik meg: ott csak az jelenik meg, amit `print`-tel kiírsz. A StackLab kódblokkjai fájlként futnak, ezért mindenhol `print` áll.

## Értékek és típusok: egész szám, tört szám, szöveg

A program [[érték|értékekkel]] dolgozik. Egy érték egy adat: a `365`, a `3.5`, a `"Helló"`. Minden értéknek van [[típus|típusa]], amely megmondja, milyen fajta adat, és mit lehet vele csinálni. Az első három típus:

| Típus | Python-név | Hogyan írod | Példa |
| --- | --- | --- | --- |
| [[egész szám]] | `int` | számjegyek, tizedespont nélkül | `365`, `0`, `-12` |
| [[lebegőpontos szám]] (tört szám) | `float` | tizedesponttal | `3.5`, `0.1`, `100.0` |
| [[karakterlánc]] (szöveg) | `str` | idézőjelek között | `"web01"`, `'GB'`, `"42"` |

```python id=ex2 level=1
print(42)
print(3.5)
print("42")
print(42 + 1)
print("42" + "1")
print(0.1 + 0.2)
```

```output for=ex2
42
3.5
42
43
421
0.30000000000000004
```

:::explain for=ex2
- L1: Egy egész szám, `int` típus.
- L2: Egy tört szám, `float` típus. A tizedesjel **pont**, nem vessző: a magyar írásmódot (`3,5`) a Python két külön számnak értené.
- L3: Egy szöveg, amely történetesen számjegyekből áll. Kiírva ugyanúgy néz ki, mint az első sor, de a típusa `str`, és nem lehet vele számolni.
- L4: Két szám összeadása: `43`.
- L5: Két szöveg „összeadása” egymás után illesztést jelent: `"42"` és `"1"` együtt `"421"`. A Python a típusból tudja, melyik műveletet kell elvégeznie.
- L6: A tört számok összege nem pontosan `0.3`. Ez nem a Python hibája; az okát lent olvasod.
:::

:::concept id=fo-tipus covers="int float str" title="Típusok: int, float, str"
**Milyen problémát old meg?** A gép számára minden adat bitek sorozata. A típus mondja meg, mit jelentenek ezek a bitek, és mit szabad velük csinálni: egy lemezméretet összeadhatsz egy másikkal, egy szerver nevét nem oszthatod el kettővel. A típus nélkül a `"42" + "1"` és a `42 + 1` jelentése nem volna eldönthető.

**Hogyan működik?** A Python az érték leírt alakjából dönti el a típust. Az idézőjel szöveget jelent (`str`). A tizedespont tört számot jelent (`float`): ezt a gép kettes számrendszerbeli törtként tárolja, ezért nagyon nagy és nagyon kicsi számokat is el tud tárolni, de csak körülbelül 15–17 értékes jegyig pontosan. Az egész szám (`int`) pontos, és bármekkora lehet, amíg a memória elég.

**Mire használjuk?** Az `int` a darabszámokhoz és a bájtokhoz való: hány sor, hány kérés, hány bájt. A `float` a mért és arányszámokhoz: százalék, terhelés, átlagos válaszidő. A `str` a nevekhez és üzenetekhez: szervernév, mértékegység, naplósor.

**Mire figyelj?** A `0.1` kettes számrendszerben végtelen tört, ahogy tízes számrendszerben az 1/3 is (0,333…). A gép ennek egy kerekített változatát tárolja, ezért a `0.1 + 0.2` eredménye `0.30000000000000004`. Pénzt és más, fillérre pontos összeget ezért nem `float`-ban számolunk. Kiírásnál pedig kerekítünk, ezt a fejezet egy későbbi részében tanulod. A `"42"` és a `42` másik típus: az egyikkel lehet számolni, a másikkal nem. Az átalakítást közöttük a [2. fejezet](chapter:P2) tanítja.
:::

:::claim id=c-int-unlimited
Az egész számok hosszának nincs felső korlátja, csak a rendelkezésre álló memória. Szöveggé alakítani, tehát kiírni viszont alapbeállításban legfeljebb 4300 jegyű számot enged a Python, hosszabbnál `ValueError` hibát ad. Ez a túlterhelés ellen véd, hétköznapi számításnál nem találkozol vele.
:::

:::claim id=c-float-double
A Python `float` típusa a gép kétszeres pontosságú (double precision) lebegőpontos száma, ezért a `0.1 + 0.2` értéke `0.30000000000000004`.
:::

:::exercise id=pb-tipus objective="o1 o2" kind=debug ladder=try check=pb_tipus
**Két mentés együtt.** A két mentés mérete 120 és 30 GB, a program mégis `12030`-at ír ki. Futtasd le, találd ki, miért, és javítsd úgy, hogy `Összesen: 150 GB` legyen a kimenet. Az összeget a gép számolja ki a két méretből, ne te írd be.
:::

```python starter=pb-tipus
print("Összesen:", "120" + "30", "GB")
```

```python solves=pb-tipus
print("Összesen:", 120 + 30, "GB")
```

:::hint for=pb-tipus level=1
Milyen típusú a `"120"`, és mit csinál a `+` két ilyen értékkel? Nézd meg újra a fenti példa 4. és 5. sorát.
:::

:::solution for=pb-tipus
Az idézőjel miatt mindkét méret szöveg, a szövegeket pedig a `+` egymás után illeszti. Idézőjel nélkül számok, és a `120 + 30` értéke `150`.

A program nem állt le hibával, mégis rossz volt az eredmény. Ezért kérdezd meg minden kimenetnél: lehet ez igaz? Két ekkora mentés összege nem lehet tizenkétezer gigabájt.
:::

## Számolás: operátorok és műveleti sorrend

A `2 + 3` egy [[kifejezés]]: értékekből és műveleti jelekből álló leírás, amelynek a Python kiszámolja az értékét. A műveleti jel neve [[operátor]]. A Python számtani operátorai:

| Operátor | Jelentés | Példa | Eredmény |
| --- | --- | --- | --- |
| `+` | összeadás | `7 + 2` | `9` |
| `-` | kivonás | `7 - 2` | `5` |
| `*` | szorzás | `7 * 2` | `14` |
| `/` | osztás | `7 / 2` | `3.5` |
| `//` | egészosztás (lefelé kerekített hányados) | `7 // 2` | `3` |
| `%` | maradék | `7 % 2` | `1` |
| `**` | hatványozás | `2 ** 10` | `1024` |

```python id=ex3 level=2
print(7 + 2, 7 - 2, 7 * 2)
print(7 / 2, 8 / 2)
print(7 // 2, 7 % 2)
print(2 ** 10, 2 ** 100)
print(2 + 3 * 4, (2 + 3) * 4)
print(-2 ** 2, (-2) ** 2)
```

:::prediction id=pred-oszt objective=o2 for=ex3 lines=2
Mielőtt lefuttatod: mit ír ki az első két sor? Figyelj a `8 / 2` eredményére is: egész szám lesz vagy tört?
:::

```output for=ex3
9 5 14
3.5 4.0
3 1
1024 1267650600228229401496703205376
14 20
-4 4
```

:::explain for=ex3
- L1: Az összeadás, a kivonás és a szorzás egész számokból egész számot ad. A `print` a három eredményt szóközzel elválasztva egy sorba írja.
- L2: Az osztás (`/`) eredménye **mindig** tört szám, akkor is, ha maradék nélkül megy: a `8 / 2` értéke `4.0`, nem `4`.
- L3: Az egészosztás (`//`) a hányados egész részét adja (7-ben a 2 megvan 3-szor), a maradék (`%`) azt, ami kimarad (1).
- L4: A hatványozás: `2 ** 10` a 2 tizedik hatványa. A `2 ** 100` egy 31 jegyű szám, és a Python pontosan kiszámolja, mert az egész számoknak nincs méretkorlátja.
- L5: A szorzás előbb jön, mint az összeadás: `2 + 3 * 4` az `2 + 12`, vagyis `14`. A zárójel megváltoztatja a sorrendet: `(2 + 3) * 4` az `5 * 4`, vagyis `20`.
- L6: A hatványozás erősebb az előjelnél: `-2 ** 2` azt jelenti, hogy `-(2 ** 2)`, ami `-4`. Ha a −2-t akarod négyzetre emelni, zárójelezd: `(-2) ** 2` az `4`.
:::

:::concept id=fo-arit covers="arith pow" title="Számtani operátorok és a műveleti sorrend"
**Milyen problémát old meg?** A rendszergazdai munkában folyton számolni kell: mennyi a szabad hely, hány százalék a foglaltság, hány kérés jut egy másodpercre. Kézzel vagy számológéppel ez lassú, és minden alkalommal újra el kell végezni. A programban a számítást egyszer írod le, és utána bármikor, bármilyen számokkal lefut.

**Hogyan működik?** A Python a kifejezést az iskolai [[műveleti sorrend]] szerint számolja ki. Először a zárójeleket, aztán a hatványozást (`**`), aztán az előjelet, aztán a szorzást és az osztásokat (`*`, `/`, `//`, `%`), végül az összeadást és a kivonást. Egy szinten belül balról jobbra halad. A kivétel a hatványozás, ami jobbról balra: `2 ** 3 ** 2` az `2 ** 9`. Az eredmény típusa a bemenetektől függ: két `int` összege, különbsége, szorzata `int`; ha bármelyik oldal `float`, az eredmény is `float`; az `/` eredménye mindig `float`. A `+` és a `*` szövegekkel is működik: a `"ab" + "cd"` egymás után illeszt (`"abcd"`), a `"-" * 20` hússzor ismétli a kötőjelet.

**Mire használjuk?** Százalékszámításra (`foglalt / meret * 100`), mértékegység-váltásra (`bajt / 1024 ** 3`), átlagra (`(a + b + c) / 3`), növekedési ütemre. A `"-" * 40` egy elválasztó vonalat ad egy szöveges jelentésben.

**Mire figyelj?** Ha nem vagy biztos a sorrendben, tegyél zárójelet: a fölösleges zárójel nem hiba, a hiányzó viszont csendben rossz eredményt ad, hibaüzenet nélkül. A klasszikus példa az átlag: `a + b + c / 3` csak a `c`-t osztja el, a helyes alak `(a + b + c) / 3`. A szám és a szöveg nem adható össze: a `"42" + 1` hibát ad, mert a Python nem találgatja, melyiket kellene a másikhoz igazítania.
:::

:::figure id=f-sorrend src=muveleti-sorrend.svg alt="Bal oldalon hat sáv fentről lefelé: zárójel, hatványozás (jobbról balra), előjel, szorzás és osztások, összeadás és kivonás, végül az értékadás. Jobb oldalon az x = 2 + 3 * 4 ** 2 kiszámítása négy lépésben: 4 ** 2 = 16, 3 * 16 = 48, 2 + 48 = 50, x = 50."
A műveleti sorrend. A felső sávban lévő művelet számolódik előbb; az értékadás nem operátor, hanem utasítás, és mindig a kifejezés kiszámítása után történik.
:::

:::claim id=c-power-unary
A hatványozás erősebben köt, mint a bal oldalán álló előjel, ezért a `-1**2` értéke `-1`.
:::

:::claim id=c-division
Két egész szám osztása (`/`) tört számot ad, az egészosztásuk (`//`) egész számot.
:::

:::concept id=fo-egesz covers="floordiv-mod" title="Egészosztás és maradék: // és %"
**Milyen problémát old meg?** Sok kérdésre egész szám a válasz, és a „hányszor van meg benne” meg a „mennyi marad ki” együtt kell. Például: 7384 másodperc hány teljes óra, és mennyi marad utána? Hány teljes, 1200 MB-os nap fér a 18 500 MB szabad helybe? A sima osztás erre tört számot ad (`7384 / 3600` = `2.0511…`), amelyből a választ kézzel kellene kibányászni.

**Hogyan működik?** Az `a // b` a hányados egész része, lefelé kerekítve; az `a % b` a maradék. A kettő együtt mindig visszaadja az eredeti számot: `a == (a // b) * b + (a % b)`. Például `7384 // 3600` az `2`, `7384 % 3600` az `184`, és `2 * 3600 + 184` valóban `7384`. Ha az egyik oldal `float`, az eredmény is `float` lesz (`7.0 // 2` az `3.0`).

**Mire használjuk?** Időtartamok bontására (másodpercből nap, óra, perc), lapozásra (hány teljes oldal, és hány sor marad az utolsóra), egyenletes elosztásra (hány fájl jut egy-egy mentőlemezre), és arra, hogy egy szám osztható-e: ha `n % 2` az `0`, a szám páros.

**Mire figyelj?** A `//` lefelé kerekít, nem nulla felé: `-7 // 2` az `-4`, nem `-3`. Negatív számoknál ezért ellenőrizd az eredményt. Nullával sem a `//`, sem a `%` nem működik: a program `ZeroDivisionError` hibával leáll.
:::

:::claim id=c-floordiv-identity
Az egészosztás és a maradék kapcsolata: `x == (x//y)*y + (x%y)`.
:::

:::exercise id=pb-maradek objective="o2 o4" kind=program ladder=try check=pb_maradek
**Fájlok szalagokra.** Egy mentőszalagra 12 fájl fér, és 100 fájlt kell kiírni. Egészítsd ki a két sort úgy, hogy az első a teljesen megtelt szalagok számát, a második a kimaradó fájlok számát írja ki. Mielőtt futtatod, számold ki fejben, mit vársz.
:::

```python starter=pb-maradek
print("Teli szalag:", 100)
print("Kimaradó fájl:", 100)
```

```python solves=pb-maradek
print("Teli szalag:", 100 // 12)
print("Kimaradó fájl:", 100 % 12)
```

:::hint for=pb-maradek level=1
Hányszor van meg a 12 a 100-ban, és mennyi marad ki? Az elsőre az egyik, a másodikra a másik új műveleti jel válaszol.
:::

:::solution for=pb-maradek
`100 // 12` az `8`, `100 % 12` az `4`. Ellenőrzés: 8 · 12 + 4 = 100.

A sima osztás (`100 / 12`) 8,33-at adna. Ebből nem látszik azonnal, hogy négy fájl marad ki.
:::

## Változók: nevet adunk az értékeknek

Eddig minden számot közvetlenül a kifejezésbe írtunk. Egy valódi számításban viszont ugyanaz az érték több helyen is szerepel, és ha változik, mindenhol át kellene írni. A [[változó]] egy név, amely egy értékre mutat. Az [[értékadás]] köti össze a nevet és az értéket: `foglalt_gb = 365`.

```python id=ex4 level=2
meret_gb = 500
foglalt_gb = 365
szabad_gb = meret_gb - foglalt_gb
szazalek = foglalt_gb / meret_gb * 100
print("Szabad:", szabad_gb, "GB")
print("Foglaltság:", szazalek, "%")
```

```output for=ex4
Szabad: 135 GB
Foglaltság: 73.0 %
```

:::explain for=ex4
- L1: Értékadás: a `meret_gb` név mostantól az `500` értékre mutat. A `=` itt nem egyenlőséget állít, hanem utasítás: „legyen a `meret_gb` értéke 500”.
- L2: Egy második változó a foglalt helynek.
- L3: A jobb oldal egy kifejezés, amely a két változó értékével számol: 500 − 365 = 135. Az eredményt a `szabad_gb` név kapja.
- L4: A foglaltság százalékban: 365 / 500 = 0,73, szorozva 100-zal 73,0. Az osztás miatt az eredmény `float`.
- L5: A `print` vesszővel elválasztva szöveget, számot és megint szöveget ír ki, szóközökkel.
- L6: Ugyanígy a százalék. A `73.0` alakot a [2. fejezetben](chapter:P2) formázni is megtanulod (`73,0%`).
:::

Figyeld meg, hogy a program olvasható: a nevekből kiderül, mit számol. A `szazalek = foglalt_gb / meret_gb * 100` sor magyarázat nélkül is érthető, a `c = b / a * 100` nem.

:::concept id=fo-valtozo covers="assign" title="Változó és értékadás"
**Milyen problémát old meg?** A változó nélkül minden számot újra és újra be kellene írni, és egy hosszabb számításban elveszne, melyik szám mit jelent. A változó névvel látja el az értéket, így a részeredményeket el tudod tárolni, újra fel tudod használni, és a programot olvasni is lehet.

**Hogyan működik?** Az értékadás két lépés. Először a Python kiszámolja a `=` jobb oldalán álló kifejezést. Utána a bal oldali nevet ehhez az értékhez köti. A változó tehát nem doboz, amelybe beleteszed a számot, hanem címke, amelyet egy értékre ragasztasz. Egy újabb értékadás a címkét egy másik értékre ragasztja át. Ha a jobb oldalon egy változó szerepel, annak a **jelenlegi** értékével számol. A név betűkből, számjegyekből és aláhúzásból állhat, de nem kezdődhet számjeggyel, és a kis- és nagybetű különbözik: a `szabad_gb` és a `szabad_GB` két külön név.

**Mire használjuk?** Mindenre, amit a program megjegyez: a mért értékekre, a beállításokra (például egy riasztási küszöbre), a részeredményekre. A Pythonban a szokás a kisbetűs, aláhúzással tagolt név (`foglalt_gb`, `napi_novekedes_mb`). Ha a név a mértékegységet is tartalmazza, kevesebb a félreértés.

**Mire figyelj?** A változó értéke csak akkor változik, ha új értéket adsz neki. A `szazalek = foglalt_gb / meret_gb * 100` egyszer, az adott pillanatban számolódik ki. Ha később a `foglalt_gb` megváltozik, a `szazalek` a régi eredményt tartja, amíg újra ki nem számolod. A név nem tartalmazhat szóközt vagy kötőjelet (a `szabad-gb` kivonásnak számít), és nem lehet a Python foglalt szava (például `print` helyett se nevezz el változót így). Ékezetes betű megengedett, de a szkriptek többsége ékezet nélküli nevet használ, mert így minden szerkesztőben és terminálban egyformán jelenik meg.
:::

:::claim id=c-assign
Az értékadás egy nevet köt egy értékhez, és egy újabb értékadás ugyanazt a nevet egy másik értékhez köti.
:::

:::claim id=c-identifiers
A változónevekben a kis- és nagybetű különbözik.
:::

Egy változó a saját régi értékéből is kaphat újat. Ez a számlálók és a gyűjtő változók alapja:

```python id=ex5 level=2
foglalt_gb = 365
szazalek = foglalt_gb / 500 * 100
foglalt_gb = foglalt_gb + 20
foglalt_gb += 5
print(foglalt_gb, szazalek)
szazalek = foglalt_gb / 500 * 100
print(foglalt_gb, szazalek)
```

```output for=ex5
390 73.0
390 78.0
```

:::explain for=ex5
- L1: A kiinduló érték: 365 GB foglalt.
- L2: A foglaltság most számolódik ki, egyszer: 73,0.
- L3: A jobb oldal a **régi** értékkel számol (365 + 20 = 385), és a `foglalt_gb` ezt az új értéket kapja. Matematikai egyenletként ez a sor értelmetlen volna; utasításként azt jelenti: „növeld 20-szal”.
- L4: Ugyanez rövidebben: a `+=` a régi értékhez hozzáad, és az eredményt visszaadja ugyanannak a névnek. Most 390.
- L5: A `foglalt_gb` már 390, de a `szazalek` még mindig 73,0, mert azóta nem számoltuk újra.
- L6: Újraszámolás a jelenlegi értékkel: 390 / 500 · 100 = 78,0.
- L7: Most már a kettő összhangban van.
:::

:::figure id=f-valtozo src=valtozo-cimke.svg alt="Három lépés egymás mellett. 1: a foglalt név egy 365 értékű dobozra mutat. 2: a szazalek név egy 73.0 értékű dobozra mutat, a foglalt továbbra is a 365-re. 3: a foglalt név egy új, 390 értékű dobozra mutat, a régi 365 szürke, és a szazalek továbbra is 73.0."
A változó címke. Az újabb értékadás a címkét egy új értékre teszi át, a többi név nem változik meg tőle.
:::

:::concept id=fo-novel covers="augassign" title="Növelés helyben: +=, -= és társaik"
**Milyen problémát old meg?** Sokszor egy változót a saját értékéhez képest kell módosítani: egy számlálót eggyel növelni, egy összeghez hozzáadni a következő tételt, a maradék keretből levonni a felhasználtat. A `szamlalo = szamlalo + 1` alak hosszú, és a név kétszer szerepel benne, ami elírásra ad alkalmat.

**Hogyan működik?** A `x += 5` ugyanazt jelenti, mint az `x = x + 5`: kiszámolja a régi érték és az 5 összegét, és az eredményt visszaköti az `x` névhez. Minden számtani operátornak van ilyen párja: `-=`, `*=`, `/=`, `//=`, `%=`, `**=`. A változónak előtte már léteznie kell, különben nincs mihez hozzáadni.

**Mire használjuk?** Számlálásra (`hibak += 1` minden hibás naplósornál), összegzésre (`osszes_bajt += fajl_merete`), keretfigyelésre (`marad_kvota -= felhasznalt`). A [4. fejezet](chapter:P4) ciklusaiban ez lesz a leggyakoribb sor.

**Mire figyelj?** A `+=` és a `=+` nem ugyanaz. Az `x =+ 5` szabályos Python, de azt jelenti, hogy `x = +5`, vagyis az `x` értéke egyszerűen 5 lesz, hibaüzenet nélkül. A `/=` az osztás miatt mindig `float`-ot ad.
:::

:::claim id=c-augassign
A kiterjesztett értékadás (például `+=`) egy kétoperandusú műveletet és egy értékadást végez el egyetlen utasításban.
:::

:::exercise id=pb-ujra objective="o3" kind=program ladder=try check=pb_ujra
**Mentés előtt és után.** A program kiírja, mennyi hely szabad. Ezután egy mentés 30 GB-ot ír a lemezre. Folytasd a programot két-három sorral úgy, hogy az új szabad helyet is kiírja, `Utána: 50 GB` alakban. Az ellenőrzés más lemezmérettel is kipróbálja, ezért a változókkal számolj.
:::

```python starter=pb-ujra
meret_gb = 200
foglalt_gb = 120
szabad_gb = meret_gb - foglalt_gb
print("Előtte:", szabad_gb, "GB")

# A mentés 30 GB-ot ír a lemezre. Innen folytasd:
```

```python solves=pb-ujra
meret_gb = 200
foglalt_gb = 120
szabad_gb = meret_gb - foglalt_gb
print("Előtte:", szabad_gb, "GB")

foglalt_gb += 30
szabad_gb = meret_gb - foglalt_gb
print("Utána:", szabad_gb, "GB")
```

:::hint for=pb-ujra level=1
Három lépés: nő a foglalt hely, újra kiszámolod a szabad helyet, és kiírod. Ha a középső kimarad, a `szabad_gb` a régi értéket tartja.
:::

:::solution for=pb-ujra
`foglalt_gb += 30`, utána `szabad_gb = meret_gb - foglalt_gb`, végül `print("Utána:", szabad_gb, "GB")`.

A `szabad_gb -= 30` is jó eredményt ad, csak akkor a `foglalt_gb` marad a régi. Ha a program később azt is használja, a kettő nem illik össze.
:::

A programba magyarázó szöveget is írhatsz: a `#` jeltől a sor végéig tartó rész [[megjegyzés]], a Python nem hajtja végre. Arra való, hogy a kód olvasója megértse, **miért** úgy működik a program, ahogy: `szabad_mb = 18500  # a df kimenetéből, 2026-12-22`.

## Időtartamok bontása: az egészosztás a gyakorlatban

A szerverek az üzemidőt (uptime) és sok más időtartamot másodpercben adják meg. Egy embernek a „2 óra 3 perc 4 másodperc” sokkal többet mond, mint a „7384 másodperc”. A bontás menete: a teljes órák száma az egészosztás, a maradékból jönnek a percek, és ami utána marad, az a másodperc.

```python id=ex6 level=2
masodperc = 7384
ora = masodperc // 3600
maradek = masodperc % 3600
perc = maradek // 60
mp = maradek % 60
print(ora, "óra", perc, "perc", mp, "másodperc")
print(ora * 3600 + perc * 60 + mp)
```

```output for=ex6
2 óra 3 perc 4 másodperc
7384
```

:::explain for=ex6
- L1: A bontandó időtartam másodpercben.
- L2: Egy óra 60 · 60 = 3600 másodperc. A 7384-ben a 3600 kétszer van meg: 2 óra.
- L3: Ami az órák után marad: 7384 − 2 · 3600 = 184 másodperc.
- L4: A 184-ben a 60 háromszor van meg: 3 perc.
- L5: Ami a percek után marad: 184 − 3 · 60 = 4 másodperc.
- L6: Az eredmény ember számára olvasható alakban.
- L7: Az ellenőrzés: ha visszaszámolod, az eredeti számot kell kapnod. Egy jó program a saját eredményét is ellenőrizhetővé teszi.
:::

## Kerekítés és mértékegységek

A lemezek mérete bájtban érkezik, és egy bájtszámból kétféle „gigabájtot” lehet számolni. A szabványos előtagok (kilo, mega, giga) tízes alapúak: 1 GB = 1000³ bájt. Az operációs rendszerek egy része és sok eszköz viszont kettes alapon számol: 1 GiB (gibibájt) = 1024³ bájt. A Linux `df -h` parancsa a kettes alapot használja, a `df --si` a tízeset. Ezért „lesz kisebb” egy 500 GB-osnak vásárolt lemez a rendszerben: ugyanaz a bájtszám, csak más egységben.

:::claim id=c-df-units
A GNU `df -h` kapcsolója 1024 hatványaival számol, a `--si` 1000 hatványaival.
:::

Az osztás eredménye gyakran hosszú tört szám, amelyet kiírás előtt kerekíteni kell:

```python id=ex7 level=3
bajt = 536870912000
gib = bajt / 1024 ** 3
gb = bajt / 1000 ** 3
print(gib, "GiB")
print(gb, "GB")
print(round(gb, 2), "GB")
print(round(gb), "GB")
print(round(2.5), round(3.5))
```

```output for=ex7
500.0 GiB
536.870912 GB
536.87 GB
537 GB
2 4
```

:::explain for=ex7
- L1: Egy lemez mérete bájtban, ahogy a rendszer adja.
- L2: A `1024 ** 3` előbb számolódik ki, mint az osztás (a hatványozás erősebb), vagyis a bájtszámot 1 073 741 824-gyel osztjuk: pontosan 500 GiB.
- L3: Ugyanez tízes alapon: 536,87… GB. Ugyanaz a lemez, más egység.
- L4: A kettes alapú eredmény kiírása.
- L5: A tízes alapú eredmény kiírása, teljes pontossággal.
- L6: `round(gb, 2)`: két tizedesjegyre kerekít, az eredmény `float`.
- L7: `round(gb)` második érték nélkül: egész számra kerekít, és az eredmény `int`.
- L8: A pontosan félúton lévő értékeket a `round` a páros szomszéd felé kerekíti: a 2,5-ből 2 lesz, a 3,5-ből 4. Ez nem az iskolai „ötösnél felfelé” szabály.
:::

:::concept id=fo-round covers="bi:round" title="Kerekítés: round"
**Milyen problémát old meg?** A számítások tört eredménye sokszor túl sok jegyet tartalmaz ahhoz, hogy egy jelentésben értelmes legyen: a `536.870912` GB-ból a felhasználónak a `536.87` vagy az `537` kell. A `round` a megadott pontosságra kerekít.

**Hogyan működik?** A `round(x, n)` az `x`-et `n` tizedesjegyre kerekíti; az eredmény ugyanolyan típusú, mint az `x`. A `round(x)` második érték nélkül a legközelebbi egészre kerekít, és `int`-et ad. Ha a szám pontosan két lehetőség között félúton van, a páros felé kerekít: `round(0.5)` az `0`, `round(1.5)` az `2`, `round(2.5)` az `2`. Ennek az az oka, hogy sok kerekítés összegében így nem halmozódik fel a felfelé kerekítés torzítása.

**Mire használjuk?** Kiírásra és jelentésekre: foglaltság egy tizedesre, átlagos válaszidő milliszekundumra, tárhely két tizedesre.

**Mire figyelj?** Kerekíts a lehető legkésőbb, csak a kiírásnál. Ha egy részeredményt kerekítesz, és tovább számolsz vele, a hiba halmozódik. A tört számok kettes számrendszerbeli tárolása miatt a félútnak látszó értékek nem mindig pontosan félúton vannak: a `round(2.675, 2)` eredménye `2.67`, mert a gépben tárolt 2,675 valójában egy kicsit kevesebb. Pénzügyi kerekítéshez a `decimal` modul való, ezt egy későbbi fejezet tanítja.
:::

:::claim id=c-round-int
A `round` második érték nélkül egész számot ad.
:::

:::claim id=c-round-even
A pontosan félúton lévő értéket a `round` a páros szomszéd felé kerekíti: `round(2.5)` az `2`, `round(3.5)` az `4`.
:::

## Ha valami elromlik: a hibaüzenet

Minden programozó naponta lát hibaüzenetet. Ez nem kudarc, hanem információ: a Python megmondja, hol és miért nem tudta végrehajtani a programot. A [[hibaüzenet]] (angolul traceback) több sorból áll, és **alulról felfelé** érdemes olvasni:

- az utolsó sor a hiba fajtája és rövid leírása, például `NameError: name 'szabad_GB' is not defined`;
- fölötte a fájl neve és a sor száma (`line 2`), ahol a hiba történt;
- alatta maga a hibás sor, gyakran `^` jelekkel aláhúzva a pontos helyet.

A leggyakoribb kezdő hiba az elírt változónév:

```python id=ex8 level=3 expect=error
szabad_gb = 135
print(szabad_GB)
```

```output for=ex8
NameError: name 'szabad_GB' is not defined. Did you mean: 'szabad_gb'?
```

:::explain for=ex8
- L1: A változó neve kisbetűs: `szabad_gb`.
- L2: Itt nagybetűvel szerepel. Ez a Pythonnak egy másik név, amelynek soha nem adtunk értéket, ezért `NameError` hibával leáll. A 3.10-es verziótól a hibaüzenet javaslatot is tesz: „Did you mean: 'szabad_gb'?”, vagyis „erre gondoltál?”.
:::

A második gyakori hiba a nullával osztás. Ez ritkán így, egyenesen történik; általában egy változó értéke lesz váratlanul nulla:

```python id=ex9 level=3 expect=error
napi_novekedes_mb = 0
print(18500 / napi_novekedes_mb)
```

```output for=ex9
ZeroDivisionError: division by zero
```

:::explain for=ex9
- L1: Ezen a napon a lemez egyáltalán nem telt, a napi növekedés 0.
- L2: Ha azt akarjuk kiszámolni, hány nap múlva telik meg, nullával kellene osztani. A matematikában ez értelmetlen, ezért a Python `ZeroDivisionError` hibával megáll. Az ilyen esetet egy döntéssel kell elkerülni („ha a növekedés 0, a lemez nem telik meg”); ezt a [3. fejezet](chapter:P3) tanítja.
:::

A hibaüzenet olvasásának menete: (1) az utolsó sorból megtudod, **mi** a baj; (2) a sorszámból megtudod, **hol**; (3) ott megnézed, milyen értékek szerepelnek a sorban, és melyik nem az, amire számítottál. Ha nem egyértelmű, egy `print` a hibás sor elé kiírja a gyanús változót.

:::exercise id=pb-hiba objective="o5" kind=debug ladder=try check=pb_hiba
**Olvasd el, mit mond.** Ez a program hibával leáll. Futtasd le, keresd meg az üzenetben a sor számát és az utolsó sort, és csak azt javítsd, amit az üzenet mond. Futtasd újra: a Python mindig csak az első hibánál áll meg, ezért lehet, hogy jön még egy. A végén `Szabad: 135 GB` legyen a kimenet.
:::

```python starter=pb-hiba
meret_gb = 500
foglalt_gb = 365
szabad_gb = meret_gb - foglat_gb
print("Szabad:", szabad_GB, "GB")
```

```python solves=pb-hiba
meret_gb = 500
foglalt_gb = 365
szabad_gb = meret_gb - foglalt_gb
print("Szabad:", szabad_gb, "GB")
```

:::hint for=pb-hiba level=1
A `NameError` azt jelenti, hogy ezt a nevet a Python nem ismeri. Hasonlítsd össze betűről betűre azzal a sorral, ahol a változó értéket kapott.
:::

:::solution for=pb-hiba
Az első üzenet a 3. sorra mutat: `foglat_gb`, kimaradt egy `l`. Javítás után a 4. sor következik: a `szabad_GB` nagybetűs, a változó neve viszont `szabad_gb`.

A második hiba végig ott volt, de a program addig nem jutott el. Ezért javíts egyszerre egy hibát, és futtass újra.
:::

## A gyakorlatban

:::practice id=pr-sla kind=enterprise
**Szolgáltatási szint (SLA) és engedélyezett kiesés.** Egy szolgáltatásra havi 99,9%-os rendelkezésre állást vállaltak. Mit jelent ez percben? Egy 30 napos hónap 30 · 24 · 60 = 43 200 perc. A 0,1% ebből 43,2 perc: ennyi kiesés fér bele a hónapba, karbantartással együtt. A 99,99% már csak 4,3 perc. Az üzemeltetési döntések (például hogy egy frissítés belefér-e egy munkaidőn kívüli ablakba) ezen a számon múlnak. A számítás egyben jó példa a tört számok pontatlanságára is.
:::

```python id=ex10 level=3
nap = 30
rendelkezesre_allas = 99.9
perc_osszesen = nap * 24 * 60
kieses_perc = perc_osszesen * (100 - rendelkezesre_allas) / 100
print(kieses_perc)
print(round(kieses_perc, 1), "perc engedélyezett kiesés")
```

```output for=ex10
43.199999999997544
43.2 perc engedélyezett kiesés
```

:::explain for=ex10
- L1: A hónap hossza napban.
- L2: A vállalt rendelkezésre állás százalékban, tört számként.
- L3: A hónap percben: 43 200. Egész szám, mert csak egészeket szoroztunk.
- L4: A kiesés aránya `(100 - 99.9) / 100`. A zárójel kell, különben a kivonás a szorzás után jönne. A `100 - 99.9` a gépben nem pontosan 0,1, hanem egy picivel kevesebb.
- L5: Ezért a nyers eredmény `43.199999999997544`, nem `43.2`.
- L6: Kiíráskor egy tizedesre kerekítünk, és a jelentésbe már a helyes 43,2 kerül. Ezért kerekítünk csak a végén.
:::

:::practice id=pr-df kind=sysadmin
**A lemez „eltűnt” 36 gigabájtja.** Egy új, 500 GB-os lemezt beépítenek a szerverbe, és a `df -h` csak 466G-t mutat. Senki nem vett el belőle: a gyártó tízes alapú gigabájtban (10⁹ bájt), a `df -h` kettes alapú gibibájtban (2³⁰ bájt) számol. 500 · 1000³ / 1024³ ≈ 465,66, amit a `df` 466G-re kerekít. Egy monitorozó szkriptben ezért mindig egy egységgel számolj, és írd ki, melyikkel. Ha a riasztási küszöb GB-ban van, a mért érték pedig GiB-ban, a riasztás rossz időben szól.
:::

:::alternatives id=alt-szamolas
| Megoldás | Előny | Hátrány | Mikor válaszd |
| --- | --- | --- | --- |
| Fejben vagy számológéppel | azonnali, nem kell hozzá semmi | minden alkalommal újra kell csinálni; nem ellenőrizhető utólag | egyszeri, durva becslés |
| Táblázatkezelő (Excel, LibreOffice Calc) | látható részeredmények, grafikon | nehezen automatizálható; szerveren nincs; a képletek a cellákban elbújnak | kézi elemzés, vezetői kimutatás |
| Shell-aritmetika (`$(( 7384 / 3600 ))`) | minden Linux-szerveren megvan | a bash csak egész számokkal számol, a `$(( 7 / 2 ))` eredménye 3 | egy shell-szkriptben egy-egy egyszerű egész számítás |
| Python-szkript | tört számok, nagy egészek, olvasható nevek; bővíthető fájlolvasással, döntésekkel | Python kell a gépre (a legtöbb Linuxon alapból van) | ismétlődő számítás, amely később programmá nő |
:::

:::misconception id=m-osztas
**Tévhit:** A `/` két egész számból egész számot ad, ahogy néhány más nyelvben (és a régi, 2-es Pythonban). **Valójában:** a Python 3-ban a `/` mindig tört számot ad: `8 / 2` az `4.0`. Az egész hányadoshoz a `//` kell. **Miért fontos:** ha egy darabszámot (például napokat) `/`-rel számolsz, `15.416666666666666`-ot kapsz, és egy későbbi lépés, amely egész számot vár, elromlik.
:::

:::misconception id=m-egyenlo
**Tévhit:** Az `=` egyenlőséget jelent, ezért az `x = x + 1` értelmetlen. **Valójában:** az `=` értékadás: a jobb oldalt kiszámolja a jelenlegi értékkel, és az eredményt a bal oldali névhez köti. Az egyenlőség vizsgálatára a `==` való, ezt a [3. fejezet](chapter:P3) tanítja. **Miért fontos:** aki egyenletként olvassa a programot, nem érti, miért változik egy változó értéke sorról sorra.
:::

:::misconception id=m-frissul
**Tévhit:** Ha a `szazalek` a `foglalt_gb`-ből számolódott, akkor magától frissül, amikor a `foglalt_gb` megváltozik, mint egy táblázatkezelő cellája. **Valójában:** az értékadás egyszer számol, az adott pillanatban. A régi eredmény megmarad, amíg újra ki nem számolod. **Miért fontos:** ez a hiba nem ad hibaüzenetet: a program lefut, és régi, rossz számot ír ki.
:::

:::misconception id=m-gep-hiba
**Tévhit:** A `0.1 + 0.2 = 0.30000000000000004` azt jelenti, hogy a Python rosszul számol. **Valójában:** a gép a tört számokat kettes számrendszerben tárolja, és a `0.1` ott végtelen tört, ezért kerekítve tárolódik. Minden programozási nyelv, amely ilyen számokat használ, ugyanezt az eredményt adja. **Miért fontos:** a tört számokat kiírás előtt kerekíteni kell, és pontos összegekre (pénz) más eszköz való.
:::

## Feladatok

:::worked id=mo-megtelik
**A feladat** Egy naplókat tároló partíción 18 500 MB szabad hely van, és a naplók naponta 1200 MB-tal nőnek. Hány teljes napig elég a hely, mennyi marad utána, és az utolsó, töredék napon nagyjából hány óra múlva telik meg? Bemenet: a két szám. Kimenet: a teljes napok száma, a maradék hely MB-ban, és a töredék nap órában, egy tizedesre.

**Terv** Mielőtt kódot írnánk, kézzel kiszámoljuk egy kisebb példán, hogy legyen mihez hasonlítani. 2500 MB szabad helyből 1200 MB/nap mellett: 2 teljes nap (2400 MB), és marad 100 MB. A 100 MB az 1200-nak az 1/12-e, vagyis egy nap 1/12-e, azaz 2 óra. A lépések tehát: (1) teljes napok: egészosztás; (2) a maradék hely: maradék; (3) a maradék hely a napi növekedés hányadrésze, szorozva 24 órával; (4) kiírás, a tört számot kerekítve.

**Megvalósítás** Az első próbálkozás a sima osztással számol:

```python id=ex11 level=3
szabad_mb = 18500
napi_mb = 1200
napok = szabad_mb / napi_mb
print(napok)
```

```output for=ex11
15.416666666666666
```

Ez helyes, de nem az, amit kérdeztünk: a 15 teljes napot és a maradékot külön kell látni. A javított változat a tervet lépésenként követi:

```python id=ex12 level=3
szabad_mb = 18500
napi_mb = 1200
napok = szabad_mb // napi_mb
marad_mb = szabad_mb % napi_mb
orak = marad_mb / napi_mb * 24
print("Teljes napok:", napok)
print("Maradék hely utána:", marad_mb, "MB")
print("Ez még kb.", round(orak, 1), "órára elég.")
```

```output for=ex12
Teljes napok: 15
Maradék hely utána: 500 MB
Ez még kb. 10.0 órára elég.
```

**Ellenőrzés** Visszaszámolás: 15 · 1200 + 500 = 18 500, ez egyezik a bemenettel. A 500 MB az 1200-nak 5/12-e, 24 · 5/12 = 10 óra, ez is egyezik. A kis példánkon (2500 helyett) a program 2 napot, 100 MB-ot és 2,0 órát adna, ahogy kézzel kiszámoltuk. Egy határeset: ha a napi növekedés 0, a program `ZeroDivisionError` hibával leáll. Ezt most még nem tudjuk kezelni, a [3. fejezet](chapter:P3) döntéseivel fogjuk. A tanulság: a sima osztás eredménye igaz volt, de a kérdésre a `//` és a `%` párosa adott választ, és a kis, kézzel kiszámolt példa nélkül nem tudtuk volna, hogy jó-e az eredmény.
:::

:::explain for=ex11
- L1: A szabad hely, egész MB-ban.
- L2: A napi növekedés.
- L3: Sima osztás: az eredmény tört szám.
- L4: Kiírjuk, hogy lássuk, mit kaptunk: 15,4166…, ami nem válaszol közvetlenül a kérdésre.
:::

:::explain for=ex12
- L1: A szabad hely.
- L2: A napi növekedés.
- L3: A teljes napok: 18 500-ban az 1200 tizenötször van meg.
- L4: Ami a 15 nap után marad: 18 500 − 15 · 1200 = 500 MB.
- L5: Az 500 MB a napi 1200-nak 0,4166…-od része; ennyi nap, órában 24-gyel szorozva 10,0.
- L6: A teljes napok kiírása.
- L7: A maradék hely kiírása, mértékegységgel.
- L8: A töredék nap órában, kiíráskor egy tizedesre kerekítve.
:::

:::exercise id=gy-uptime objective="o2 o4" kind=program ladder=guided check=gy_uptime
**Üzemidő napokban.** A szerver üzemideje 200 000 másodperc. Bontsd fel napokra, órákra, percekre és másodpercekre, ahogy a fejezetben a 7384 másodpercet órákra, percekre és másodpercekre bontottuk. A kiinduló kódban az első két lépés kész, a többit neked kell megírnod:

1. a teljes napok: egy nap 86 400 másodperc, ezért `nap = masodperc // 86400` (kész);
2. a napok után maradó másodpercek: `maradek = masodperc % 86400` (kész);
3. a maradékból a teljes órák (`ora`), és ami az órák után marad;
4. abból a teljes percek (`perc`) és a másodpercek (`mp`);
5. a kiírás egy sorban: `2 nap 7 óra 33 perc 20 másodperc` alakban.

A változók neve legyen `nap`, `ora`, `perc` és `mp`. Az ellenőrzés a programodat egy másik üzemidővel is lefuttatja, ezért a számokat ne írd be kézzel, hanem számold ki.
:::

```python starter=gy-uptime
masodperc = 200000

# 1. A teljes napok száma (egy nap 24 * 60 * 60 = 86400 másodperc):
nap = masodperc // 86400

# 2. A napok után megmaradt másodpercek:
maradek = masodperc % 86400

# 3. Ebből a teljes órák, és ami utánuk marad:
ora = 0

# 4. A teljes percek és a másodpercek:
perc = 0
mp = 0

print(nap, "nap", ora, "óra", perc, "perc", mp, "másodperc")
```

```python solves=gy-uptime
masodperc = 200000
nap = masodperc // 86400
maradek = masodperc % 86400
ora = maradek // 3600
maradek = maradek % 3600
perc = maradek // 60
mp = maradek % 60
print(nap, "nap", ora, "óra", perc, "perc", mp, "másodperc")
```

:::hint for=gy-uptime level=1
Ugyanaz a minta ismétlődik, egyre kisebb egységgel: az egészosztás megadja, hány teljes egység van benne, a maradék pedig azt, amiből a következő, kisebb egységet számolod. Egy óra 3600, egy perc 60 másodperc.
:::

:::hint for=gy-uptime level=2
A 3. lépés két sor: `ora = maradek // 3600`, utána `maradek = maradek % 3600`. A 4. lépés ugyanez 60-nal.
:::

:::solution for=gy-uptime
A 200 000 másodpercben a 86 400 kétszer van meg: 2 nap, és marad 200 000 − 172 800 = 27 200 másodperc. Ebben a 3600 hétszer van meg: 7 óra, marad 27 200 − 25 200 = 2000. Ebben a 60 harmincháromszor: 33 perc, marad 20 másodperc. Ellenőrzés: 2 · 86 400 + 7 · 3600 + 33 · 60 + 20 = 200 000.

A teljes program a mintamegoldásban van.

Tipikus hibák: (1) `/`-rel osztani `//` helyett, ekkor az `ora` értéke `7.555…` lesz; (2) az órákat az eredeti `masodperc`-ből számolni (`masodperc // 3600`), ekkor az `ora` 55 lesz, mert a napokat is tartalmazza; (3) a `maradek` frissítését kihagyni, ekkor a perc a napok utáni maradékból jön, és 453 lesz.
:::

:::exercise id=gy-terheles objective="o2 o4" kind=debug ladder=independent check=gy_terheles
**Hibás jelentés.** Az alábbi program egy szerver napi jelentését számolja: a három mért CPU-terhelés átlagát és a lemez foglaltságát a nap végén, miután a mentés még 25 GB-ot írt. Lefut, hibaüzenet nélkül, de két szám rossz: az átlag `118.33333333333333` lesz, holott a három érték mindegyike 100 alatt van, és a foglaltság `73.0`, pedig a mentés után több hely foglalt. Keresd meg és javítsd a két hibát úgy, hogy a változónevek maradjanak. A helyes eredmény: az átlag `55.0`, a foglaltság `78.0`.
:::

```python starter=gy-terheles
terheles1 = 40
terheles2 = 55
terheles3 = 70
atlag = terheles1 + terheles2 + terheles3 / 3

meret_gb = 500
foglalt_gb = 365
szazalek = foglalt_gb / meret_gb * 100
foglalt_gb += 25

print("Átlagos CPU-terhelés:", atlag, "%")
print("Lemezfoglaltság:", szazalek, "%")
```

```python solves=gy-terheles
terheles1 = 40
terheles2 = 55
terheles3 = 70
atlag = (terheles1 + terheles2 + terheles3) / 3

meret_gb = 500
foglalt_gb = 365
foglalt_gb += 25
szazalek = foglalt_gb / meret_gb * 100

print("Átlagos CPU-terhelés:", atlag, "%")
print("Lemezfoglaltság:", szazalek, "%")
```

:::hint for=gy-terheles level=1
Az első hiba a műveleti sorrend: számold ki kézzel, mit jelent a `40 + 55 + 70 / 3`, ha az osztás előbb jön. A második hiba az időzítés: melyik értékkel számol a `szazalek` sora, a mentés előttivel vagy utánival?
:::

:::hint for=gy-terheles level=2
Az átlaghoz az összeget zárójelbe kell tenni, mielőtt 3-mal elosztod. A foglaltsághoz a `foglalt_gb += 25` sornak a százalékszámítás elé kell kerülnie: az értékadás egyszer számol, és később nem frissül.
:::

:::solution for=gy-terheles
**Tünet 1:** az átlag 118,3, holott minden mérés 100 alatt van; az átlag nem lehet nagyobb a legnagyobb értéknél. **Hipotézis:** a műveleti sorrend. **Ellenőrzés:** a `40 + 55 + 70 / 3` az `40 + 55 + 23.33…`, vagyis `118.33…`, pont a hibás érték. **Javítás:** zárójel az összeg köré: `(terheles1 + terheles2 + terheles3) / 3`, ami `165 / 3` = `55.0`.

**Tünet 2:** a foglaltság 73,0, ami a 365 GB-hoz tartozik, nem a mentés utáni 390-hez. **Hipotézis:** a `szazalek` a `foglalt_gb` régi értékével számolt. **Ellenőrzés:** a `szazalek` sora a `+= 25` **előtt** van; az értékadás egyszer számol, és később nem frissül. **Javítás:** a növelést a százalékszámítás elé kell tenni, így 390 / 500 · 100 = `78.0`.

A javított program a mintamegoldásban van.

A tanulság: a hibaüzenet nélküli hibát az eredmény józan ellenőrzése fogja meg („az átlag nem lehet nagyobb a legnagyobb mérésnél”).
:::

:::exercise id=gy-mentes objective=o4 kind=program ladder=transfer check=gy_mentes
**Mennyi ideig tart a mentés?** Egy 250 GB-os mentést kell átvinni a hálózaton egy másik telephelyre, 100 Mbit/s sebességű kapcsolaton. Számold ki, hány másodpercig tart az átvitel (`masodperc`), és ez hány teljes óra (`ora`) és utána hány teljes perc (`perc`). Írd ki az eredményt egy sorban, például `5 óra 33 perc`. A fejezet ezt a helyzetet nem mutatta meg: a mértékegységeken múlik. A hálózati sebességet **bitben** adják meg, a fájlméretet **bájtban**, és 1 bájt 8 bit. Mindkét előtag tízes alapú: 1 GB = 1000³ bájt, 1 Mbit = 1000² bit. A változók neve legyen `mentes_gb`, `savszel_mbit`, `masodperc`, `ora` és `perc`; az ellenőrzés más méretekkel is lefuttatja a programot.
:::

```python starter=gy-mentes
mentes_gb = 250
savszel_mbit = 100
```

```python solves=gy-mentes
mentes_gb = 250
savszel_mbit = 100
bitek = mentes_gb * 1000 ** 3 * 8
bit_per_mp = savszel_mbit * 1000 ** 2
masodperc = bitek // bit_per_mp
ora = masodperc // 3600
perc = masodperc % 3600 // 60
print(ora, "óra", perc, "perc")
```

:::hint for=gy-mentes level=1
Melyik ismert mintára hasonlít? Két lépés: (1) az átvitel ideje = az átviendő bitek száma / a másodpercenkénti bitek száma; ehhez mindkettőt ugyanarra az egységre, bitre kell hozni. (2) A másodpercek felbontása órára és percre ugyanaz, mint az üzemidőnél.
:::

:::hint for=gy-mentes level=2
A bitek száma: `mentes_gb * 1000 ** 3 * 8`. A másodpercenkénti bitek: `savszel_mbit * 1000 ** 2`. Ha a hányadoshoz `//`-t használsz, egész másodpercet kapsz.
:::

:::solution for=gy-mentes
A gondolatmenet: a kérdés idő, a sebesség „mennyiség másodpercenként”, tehát idő = mennyiség / sebesség. Az új elem a mértékegység: a mentés bájtban, a sebesség bitben van, ezért előbb közös egységre hozzuk. 250 GB = 250 · 10⁹ bájt = 2 · 10¹² bit. 100 Mbit/s = 10⁸ bit/s. A hányados 20 000 másodperc. Ebből 5 teljes óra (18 000 s), marad 2000 s, ami 33 teljes perc (és 20 s). A program a mintamegoldásban van.

Tipikus hibák: a 8-as szorzó kihagyása (ekkor 2500 s, vagyis 41 perc jön ki, nyolcadannyi), és az 1024 használata 1000 helyett (a hálózati sebesség mindig tízes alapú). A valóságban a protokollok és a terhelés miatt az átvitel lassabb; ez a számítás az elméleti alsó határ.
:::

## Ellenőrző kérdések

:::check id=k-osztas objective=o2
Mit ír ki a `print(8 / 2)`?

- [ ] `4`
  Ez a `8 // 2` eredménye volna. Az `/` mindig tört számot ad.
- [x] `4.0`
  Az `/` eredménye mindig `float`, akkor is, ha az osztás maradék nélkül megy.
- [ ] `4.00`
  A Python nem ír ki fölösleges nullákat, csak egy tizedesjegyet a pont után.
:::

:::solution for=k-osztas
`4.0`.

A Python 3-ban az osztás (`/`) eredménye mindig tört szám, ezért a `8 / 2` is `4.0`, nem `4`. Egész hányadost az egészosztás (`//`) ad: `8 // 2` az `4`.
:::

:::check id=k-maradek objective="o2 o4"
Egy naplófájl 1000 sorát 300 soros darabokra bontod. Melyik kifejezés adja meg, hány sor kerül az utolsó, nem teljes darabba?

- [ ] `1000 // 300`
  Ez a teljes darabok száma (3), nem a maradék sorok száma.
- [x] `1000 % 300`
  A maradék: 1000 − 3 · 300 = 100 sor.
- [ ] `1000 / 300`
  Ez a hányados tört számként (3,33…), nem a sorok száma.
:::

:::solution for=k-maradek
`1000 % 300`, aminek az értéke `100`.

Az egészosztás (`1000 // 300` = 3) a teljes darabok száma, a maradék (`%`) az, ami az utolsó darabba kerül. A kettő együtt kiadja az eredetit: 3 · 300 + 100 = 1000.
:::

:::check id=k-hatvany objective=o2
Mennyi a `-3 ** 2` értéke?

- [ ] `9`
  Ez a `(-3) ** 2` eredménye volna.
- [x] `-9`
  A hatványozás erősebb a bal oldali előjelnél, ezért ez `-(3 ** 2)`.
- [ ] Hibát ad.
  Szabályos kifejezés, csak a sorrend meglepő.
:::

:::solution for=k-hatvany
`-9`.

A hatványozás erősebben köt, mint az előtte álló előjel, ezért a Python előbb a `3 ** 2`-t számolja ki (9), és utána veszi az ellentettjét. Ha a −3 négyzetére van szükség, zárójelezd: `(-3) ** 2` az `9`.
:::

:::check id=k-valtozo objective="o1 o3"
Mit ír ki ez a program?

```python runnable=false
a = 5
b = a
a = a + 1
print(a, b)
```

- [ ] `6 6`
  A `b = a` a `b`-t az akkori értékhez, az 5-höz köti; az `a` későbbi változása nem hat rá.
- [x] `6 5`
  Az `a` új értéket kap, a `b` a régi 5-re mutat tovább.
- [ ] `5 5`
  Az `a = a + 1` megváltoztatja az `a` értékét.
:::

:::solution for=k-valtozo
`6 5`.

A `b = a` sor a `b` nevet ahhoz az értékhez köti, amelyre az `a` éppen mutat: az 5-höz. Az `a = a + 1` kiszámolja az 5 + 1-et, és az `a`-t a 6-hoz köti. A `b`-hez nem nyúlt semmi, az továbbra is az 5.
:::

:::check id=k-kerekit objective="o2 o4"
Mit ír ki a `print(round(2.5), round(3.5))`?

- [ ] `3 4`
  Ez az iskolai „ötösnél felfelé” szabály; a Python nem így kerekít.
- [x] `2 4`
  A félúton lévő értéket a páros szomszéd felé kerekíti.
- [ ] `2.0 4.0`
  Második érték nélkül a `round` egész számot ad, nem tört számot.
:::

:::solution for=k-kerekit
`2 4`.

A `round` a pontosan félúton lévő értéket a páros szomszéd felé kerekíti: a 2,5 a 2 és a 3 között van, ebből a páros a 2; a 3,5 a 3 és a 4 között, ebből a páros a 4. A második érték elhagyása miatt az eredmény `int`.
:::

:::check id=k-szoveg objective=o1
Mit ír ki a `print("5" * 3)`?

- [ ] `15`
  Ez a `5 * 3` volna; itt az 5 idézőjelben áll, tehát szöveg.
- [x] `555`
  Egy szöveg és egy egész szám szorzata a szöveg ismétlése.
- [ ] Hibát ad.
  Szövegből és egész számból a szorzás szabályos; az összeadás (`"5" + 3`) adna hibát.
:::

:::solution for=k-szoveg
`555`.

Az idézőjel miatt a `"5"` szöveg, nem szám. A szöveg és egy egész szám szorzata a szöveg ismétlése: háromszor egymás után. Ugyanígy a `"-" * 20` húsz kötőjelet ad, ami jól jön egy jelentés elválasztó vonalához.
:::

:::check id=k-nev objective=o3
Melyik szabályos változónév a Pythonban?

- [x] `szabad_gb`
  Betűk és aláhúzás, betűvel kezdődik.
- [ ] `2_szerver`
  Számjeggyel nem kezdődhet a név.
- [ ] `szabad-gb`
  A kötőjel kivonás: a Python ezt `szabad - gb`-ként olvasná.
:::

:::solution for=k-nev
A `szabad_gb`.

A név betűkből, számjegyekből és aláhúzásból állhat, de nem kezdődhet számjeggyel. A kötőjel operátor (kivonás), ezért a `szabad-gb` két név különbsége volna, és ha egyik sincs, `NameError` lesz belőle.
:::

:::check id=k-hiba objective=o5
A `python jelentes.py` parancs ezt írja ki. Melyik sorban és mi a baj?

```text
Traceback (most recent call last):
  File "jelentes.py", line 3, in <module>
    print(foglalt / meret)
          ~~~~~~~~^~~~~~~
ZeroDivisionError: division by zero
```

- [ ] Az 1. sorban: a `Traceback` szó hibás.
  Az első sor csak bevezeti a hibaüzenetet; a hiba helyét a `line` utáni szám adja.
- [x] A 3. sorban: a `meret` értéke 0, és nullával osztunk.
  Az utolsó sor mondja meg, mi a baj, a `line 3` azt, hol; a `^` jel az osztásra mutat.
- [ ] Az 5. sorban: a `ZeroDivisionError` sorát kell kijavítani.
  Ez nem programsor, hanem a hiba fajtája. A program sora a `line 3`.
:::

:::solution for=k-hiba
A 3. sorban: a `meret` értéke 0, és a program nullával osztana.

A hibaüzenetet alulról olvassuk: az utolsó sor a hiba fajtája (`ZeroDivisionError: division by zero`, nullával osztás), fölötte a fájl és a sor száma (`line 3`), alatta a hibás sor, a `~` és `^` jelekkel aláhúzva. A javításhoz azt kell megnézni, miért lett a `meret` nulla.
:::

## Vizsgafeladat

:::exam id=v-jelentes objective="o3 o4" check=v_jelentes
**Fájlszerver napi jelentése.** A fájlszerver adatai: a lemez mérete 2 000 000 000 000 bájt, ebből 1 530 000 000 000 bájt foglalt, és a foglalt hely naponta 9 000 000 000 bájttal nő. Írj programot, amely kiírja:

1. a foglaltságot százalékban, egy tizedesre kerekítve;
2. a szabad helyet GiB-ban (1024³ bájt), egy tizedesre kerekítve;
3. hány teljes napig elég még a szabad hely, és a töredék napon nagyjából hány óra múlva telik meg, egy tizedesre.

Minden kiírt szám mellett álljon a mértékegysége, és mindent a három adatból számolj: az ellenőrzés más foglaltsággal is lefuttatja a programot. Ellenőrizd az eredményeket kézzel vagy visszaszámolással, és írd le, melyik sor milyen ellenőrzést kapott.
:::

:::solution for=v-jelentes
A számítás lépései: a szabad hely bájtban 2 · 10¹² − 1,53 · 10¹² = 470 · 10⁹. A foglaltság 1530 / 2000 · 100 = 76,5%. A szabad hely GiB-ban 470 · 10⁹ / 1024³ ≈ 437,7. A teljes napok: `470000000000 // 9000000000`, vagyis 52, és marad 2 · 10⁹ bájt, ami a napi növekedés 2/9-e, 24 · 2/9 ≈ 5,3 óra.

```python id=ex13 level=3
meret = 2000000000000
foglalt = 1530000000000
napi = 9000000000
szabad = meret - foglalt
szazalek = foglalt / meret * 100
szabad_gib = szabad / 1024 ** 3
napok = szabad // napi
marad = szabad % napi
orak = marad / napi * 24
print("Foglaltság:", round(szazalek, 1), "%")
print("Szabad:", round(szabad_gib, 1), "GiB")
print("Elég még:", napok, "teljes napig, utána kb.", round(orak, 1), "óráig")
```

```output for=ex13
Foglaltság: 76.5 %
Szabad: 437.7 GiB
Elég még: 52 teljes napig, utána kb. 5.3 óráig
```

Értékelési szempontok: (1) a százalék és a GiB helyes egységgel és kerekítéssel (a GiB-nál 1024³, nem 1000³); (2) a napoknál `//` és `%`, nem tört szám; (3) a kerekítés csak a kiírásnál; (4) beszédes változónevek; (5) az ellenőrzés leírva, például 52 · 9 · 10⁹ + 2 · 10⁹ = 470 · 10⁹.
:::

:::explain for=ex13
- L1: A lemez mérete bájtban.
- L2: A foglalt hely bájtban.
- L3: A napi növekedés bájtban.
- L4: A szabad hely: 470 000 000 000 bájt.
- L5: A foglaltság százalékban: 76,5.
- L6: A szabad hely GiB-ban, kettes alapon: 437,7…
- L7: A teljes napok: a 470 milliárdban a 9 milliárd 52-szer van meg.
- L8: Ami az 52 nap után marad: 2 milliárd bájt.
- L9: A maradék a napi növekedés 2/9-e; órában 24-gyel szorozva 5,33…
- L10: A foglaltság kiírása, egy tizedesre kerekítve.
- L11: A szabad hely kiírása, egy tizedesre kerekítve.
- L12: A napok és a töredék nap órában, mértékegységgel.
:::

## A saját programod

:::project id=pj-monitor thread=monitor check=pj_monitor
**A szervermonitor, 1. változat.** Ez a program végigkíséri a tanulást: minden fejezetben te bővíted egy új képességgel, a saját kódodból kiindulva. Most egyetlen szerver rögzített adataiból számol:

- a lemez mérete 500 000 000 000 bájt, ebből foglalt 365 000 000 000 bájt;
- a memória 16 384 MiB, ebből foglalt 11 469 MiB;
- az üzemidő 1 234 567 másodperc.

**Mit tudjon a program?** Írja ki a szerver nevét (`web01`), a lemez foglaltságát százalékban és a szabad helyet GiB-ban, a memória foglaltságát százalékban, az üzemidőt pedig napokban, órákban és percekben. Minden szám mellől derüljön ki, mire vonatkozik (például a `lemez` vagy a `memória` szóból), és mi a mértékegysége. A tört értékek egy tizedesre legyenek kerekítve. Ha holnap más számok kerülnek a program elejére, a jelentés többi része magától legyen jó.

**Amit te döntesz el:** hogyan nevezed el a változókat, milyen sorrendben számolsz, és hogyan néz ki a jelentés. A kód előtt írd le a tervedet: melyik kiírt számhoz milyen adat és milyen képlet kell? Az ellenőrzés csak azt nézi, mit ír ki a program, a felépítése a te dolgod.
:::

:::hint for=pj-monitor level=1
Vegyél egyetlen kiírt sort, például a lemez foglaltságát. Mi kell hozzá? Két adat és egy képlet. Írd meg csak ezt az egyet, futtasd le, és utána jöjjön a következő sor. Az üzemidőnél a maradék és az egészosztás párosa segít: előbb a teljes napok, aztán a maradékból az órák.
:::

:::hint for=pj-monitor level=2
Három rész egymás után: (1) az öt adat változókban, csupa egész szám; (2) a számítások, mindegyik saját változóba; (3) a kiírás. A szabad hely GiB-ban: `(meret - foglalt) / 1024 ** 3`. Az üzemidő: `nap = mp // 86400`, a maradék `mp % 86400`, ebből az óra `// 3600`, a perc `% 3600 // 60`. Kerekítés: `round(ertek, 1)`.
:::

:::solution for=pj-monitor
A felépítés: adatok, számítások, kiírás. Az adatok egy helyen, a program elején állnak, ezért más szerverhez csak azokat kell átírni. A számítások külön változókba kerülnek, így a kiírás sorai rövidek, és minden részeredményt meg lehet nézni.

A két leggyakoribb eltérés: a szabad hely 135.0, ha 1000-rel osztasz 1024 helyett (az GB, nem GiB), és az óra túl nagy, ha a teljes másodpercszámból számolod a napok levonása nélkül.
:::

:::summary
- A program utasítások sorozata, amelyet az értelmező fentről lefelé hajt végre. Egy fájlban lévő program csak azt írja ki, amit `print`-tel kiírsz.
- Az első három típus az `int` (pontos, bármekkora egész), a `float` (tört szám, kerekítve tárolva) és a `str` (szöveg, idézőjelben). A típus dönti el, mit jelent egy művelet: `42 + 1` az `43`, `"42" + "1"` az `"421"`.
- Operátorok: `+ - * /`, `//` (egészosztás), `%` (maradék), `**` (hatványozás). Az `/` mindig tört számot ad. A sorrend: zárójel, hatványozás, előjel, szorzás-osztás, összeadás-kivonás. Kétség esetén zárójelezz.
- A változó egy név, amely egy értékre mutat. Az értékadás előbb kiszámolja a jobb oldalt, aztán a nevet hozzá köti. Egy korábban kiszámolt eredmény magától nem frissül. A `+=` a régi értékhez ad hozzá.
- Az időtartamot és a darabolást a `//` és a `%` párosa bontja fel. A kerekítés (`round`) a kiíráshoz való, a félutat a páros felé viszi. A GB tízes, a GiB kettes alapú.
- A hibaüzenetet alulról olvasd: a fajtája és az oka, a sorszám, a hibás sor.
- Következik a [2. fejezet](chapter:P2): a típusok közötti átalakítás, a szövegek kezelése, a felhasználói bemenet, és a kimenet formázása, amellyel a szervermonitor interaktív lesz.
:::
