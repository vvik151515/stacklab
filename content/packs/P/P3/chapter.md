---
id: P3
title: "Döntések: feltételek és logikai kifejezések"
title_en: "Decisions: conditions and Boolean expressions"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Összehasonlítással igaz vagy hamis logikai értéket állítasz elő, és tudod, miért nem szabad két tört számot egyenlőségre vizsgálni, és miért más a szöveg és a szám összehasonlítása.", competency: python, writes: true}
  - {id: o2, text: "Az if, elif és else utasítással a program a feltételektől függően más-más utat jár be, a feltételek sorrendjét a küszöbökhöz igazítod, és a szabály szövegéből eldöntöd, hogy egymást kizáró ágak vagy külön vizsgálatok kellenek.", competency: python}
  - {id: o3, text: "Az and, or és not operátorral összetett feltételt írsz, és a rövidzár-kiértékeléssel megelőzöd például a nullával osztást.", competency: python}
  - {id: o4, text: "Az in operátorral szövegrészt keresel, és a felhasználói bemenetet használat előtt ellenőrzöd (üres, nem szám, tartományon kívüli).", competency: python}
  - {id: o5, text: "Egy döntést a határértékeken teszteled, és megtalálod a sorrendi és az operátorhibákat.", competency: python}
terms: [logikai érték, összehasonlítás, feltétel, elágazás, kódblokk, logikai operátor, rövidzár-kiértékelés, védőfeltétel, igazságérték, tartalmazás, feltételes kifejezés, döntési táblázat, határérték]
exempt: {}
---

# Döntések: feltételek és logikai kifejezések

A [2. fejezet](chapter:P2) szervermonitora bekéri az adatokat és jelentést ír, de mindig ugyanazt csinálja: 95%-os foglaltságnál is csak kiírja a számot. Hogy ez baj-e, azt neked kell észrevenned. Egy figyelőprogramnak viszont az a dolga, hogy **döntsön**: ha a foglaltság átlép egy küszöböt, szóljon, ha nem, maradjon csendben.

Ehhez a programnak három dolgot kell tudnia, és a fejezet ebben a sorrendben halad:

- **kérdezni:** nagyobb-e a foglaltság 90-nél? Erre igaz vagy hamis a válasz;
- **választani:** a választól függően más-más sorokat futtatni;
- **összetenni a kérdéseket:** a lemez **vagy** a memória telt meg, **és** nincs karbantartás.

A nyelvi elemek hamar megtanulhatók. Nehezebb egy mondatban leírt szabályból jó programot csinálni: mi pontosan a határ, mi történik üres bemenetnél, melyik kérdés jön előbb. Ezért külön rész szól arról, hogyan jutsz el a szabály szövegétől a kódig.

A fejezet végére a szervermonitor minden mért értékhez állapotot rendel (OK, FIGYELEM, KRITIKUS), és az üres névre vagy a nulla méretre érthető üzenetet ad, nem hibát. (Szöveget szám helyett még nem visel el: arról a [4. fejezet](chapter:P4) gondoskodik, ahol a program újra tud kérdezni.) Közben a [2. fejezet](chapter:P2) két nyitva hagyott hibája, a pont nélküli gépnév és a `find` −1-es eredménye is megoldást kap.

A magyarázatok után rövid próbák jönnek. Nem számítanak bele a tudásod mérésébe, hibázni ér bennük.

:::prereq chapter=P2
A [2. fejezetből](chapter:P2) ezekre lesz szükség:

- A `type` megmondja egy érték típusát; az `int`, a `float` és a `str` át is alakít. A nem átalakítható szövegre `ValueError` jön.
- Az `input` a begépelt sort mindig szövegként adja: `meret = int(input("Méret: "))`.
- Az index 0-tól indul, az `s[i:j]` szelet az `i`-től a `j` előttiig tart, a `len` a hossz.
- A szövegmetódusok új szöveget adnak (`strip`, `lower`, `upper`, `replace`). A `find` a találat indexét adja, vagy −1-et, ha nincs találat. Az `isdecimal` megmondja, hogy a szöveg csak számjegyekből áll-e.
- Az f-string formáz: `f"{szazalek:.1f}%"`, igazítás `:<12`, két jegyre kiegészítés `:02d`.
- Az `abs` az előjel nélküli érték.
:::

## Igaz vagy hamis: összehasonlítás

Ha ránézel a 85%-ra, és tudod, hogy 80 a határ, a fejedben egy kérdés és egy válasz születik: „több 80-nál? igen”. A programnak ugyanezt ki kell számolnia, és a választ valamilyen értékként kell továbbadnia. Ennek a válasznak csak két lehetősége van, ezért saját típust kapott.

A kérdés neve [[összehasonlítás]], a válasza [[logikai érték]]: `True` (igaz) vagy `False` (hamis). A típus neve `bool`; ez a negyedik típus az `int`, a `float` és az `str` után.

```python id=ex1 level=1 vary="szazalek:70:100:2.5"
szazalek = 85.0
print(szazalek > 80)
print(szazalek < 80)
print(szazalek == 85)
print(szazalek != 85)
print(type(szazalek >= 90))
```

```output for=ex1
True
False
True
False
<class 'bool'>
```

:::explain for=ex1
- L1: Ezt az egy értéket fogjuk ötféleképpen megkérdezni, ezért kerül változóba.
- L2-3: Két ellentétes irányú kérdés ugyanarról a számról. A `print` a választ írja ki, nem a kérdést: a Python előbb kiszámolja a zárójelben álló összehasonlítást, és csak az eredményt adja tovább.
- L4: A dupla egyenlőségjel kérdez: egyenlő-e? A `85.0` és a `85` más típusú, de számként ugyanannyi, ezért igaz.
- L5: A `!=` a „nem egyenlő” jele. Mindig az ellenkezőjét adja annak, amit a `==` adna.
- L6: A `type` mutatja meg, hogy a válasz valódi érték, saját típussal. Ezért lehet majd változóba tenni és továbbadni.
:::

:::concept id=fo-bool covers="bool compare" title="Logikai érték és összehasonlítás"
**Milyen problémát old meg?** Egy programnak sokszor kérdésekre kell felelnie: túllépte-e a foglaltság a küszöböt, megegyezik-e a kód, üres-e a bemenet. A válasz mindig igen vagy nem. A logikai értékkel ez a válasz ugyanúgy tárolható, kiírható és továbbadható, mint egy szám.

**Hogyan működik?** Két értéke van: `True` és `False`, nagy kezdőbetűvel, idézőjel nélkül. Az összehasonlítás a két oldalát kiszámolja, összeveti, és ilyen értéket ad. Hat jele van:

| Jel | Jelentés | 90-re igaz? |
| --- | --- | --- |
| `<` | kisebb | `90 < 90` hamis |
| `<=` | kisebb vagy egyenlő | `90 <= 90` igaz |
| `>` | nagyobb | `90 > 90` hamis |
| `>=` | nagyobb vagy egyenlő | `90 >= 90` igaz |
| `==` | egyenlő | `90 == 90` igaz |
| `!=` | nem egyenlő | `90 != 90` hamis |

A harmadik oszlop mutatja, hol tér el a `<` a `<=` jeltől: kizárólag akkor, amikor a két oldal éppen egyenlő.

**Mire használjuk?** Küszöbök figyelésére (foglaltság, válaszidő, hibaszám) és azonosításra (a megadott név egyezik-e a várttal). Ha ugyanaz a válasz többször is kell, változóba tesszük, beszédes névvel: `tul_magas = szazalek >= 90`.

**Miről ismered fel?** A feladat szövegében eldöntendő kérdés van: elérte-e, több-e, megegyezik-e. Ha a válasz egy mennyiség (mennyi, hány), az számítás; ha igen vagy nem, az összehasonlítás.

**Mire figyelj?** Az egy egyenlőségjel (`=`) értéket ad egy névnek, a dupla (`==`) kérdez. A kettő összekeverése a leggyakoribb kezdő hiba.
:::

## Két csendes buktató: tört számok és szövegek

Az összehasonlításnak két olyan hibája van, amelyre semmi nem figyelmeztet. A program lefut, csak a válasz rossz.

```python id=ex2 level=1
print(0.1 + 0.2 == 0.3)
print(0.1 + 0.2)
print(abs(0.1 + 0.2 - 0.3) < 0.000001)
print("10" < "9")
print(int("10") < int("9"))
print("web01" == "WEB01")
print("web01" == "WEB01".lower())
```

:::prediction id=pred-hasonlit objective=o1 for=ex2 lines=1
Mielőtt futtatod: mit ír ki az első sor? Gondolj arra, amit az [1. fejezetben](chapter:P1) a tört számok pontosságáról láttál (a havi kiesés, amely 43,2 perc helyett 43,199999999997544 lett).
:::

```output for=ex2
False
0.30000000000000004
True
True
False
False
True
```

:::explain for=ex2
- L1-2: Papíron a két oldal egyenlő, a gépben nem. A `0.1` és a `0.2` kettes számrendszerben csak kerekítve tárolható, és az összegük egy hajszállal több lesz `0.3`-nál. A második sor ezt a hajszálat teszi láthatóvá.
- L3: A használható kérdés nem az, hogy egyenlők-e, hanem hogy elég közel vannak-e egymáshoz. Az `abs` azért kell, mert a különbség negatív is lehet, és egy negatív szám minden kis tűrésnél kisebb volna.
- L4: Az idézőjelek miatt ez két szöveg. A Python az első karaktereket veti össze, és az `"1"` előrébb áll a `"9"`-nél. Hogy utána mi jön, már nem számít.
- L5: Számmá alakítva a kérdés arról szól, amiről kell: a 10 nem kisebb a 9-nél.
- L6: A kis- és a nagybetű két különböző karakter, ezért a két név nem egyezik.
- L7: Ha a kis- és nagybetű a feladatban nem számít, előbb azonos alakra kell hozni a két oldalt, és csak utána összehasonlítani.
:::

A szövegek összehasonlítása úgy működik, mint a szótári sorrend: karakterről karakterre halad, és az első eltérés dönt. Az `"alma"` ezért kisebb, mint a `"körte"`. (A kis- és nagybetűk, valamint az ékezetes betűk helye eltér a szótárétól; ennek okát a [10. fejezet](chapter:F3) magyarázza el.) Számoknál ez félrevezet, mert a szöveg nem tudja, hogy a `"10"` tízet jelent.

:::claim id=c-float-eq
A Pythonban a `0.1 + 0.2 == 0.3` összehasonlítás eredménye `False`, mert az összeg `0.30000000000000004`.
:::

:::claim id=c-str-compare
A szövegeket a Python karakterenként, a karakterek Unicode-kódpontja szerint hasonlítja össze.
:::

:::exercise id=pb-igazhamis objective=o1 kind=predict ladder=try check=pb_igazhamis
**Öt kérdés fejben.** Futtatás nélkül döntsd el, mi az öt összehasonlítás eredménye, és írd a `"?"` helyére: `True` vagy `False`. Utána kattints az Ellenőrzésre.
:::

```python starter=pb-igazhamis
elso = "?"      # 80 > 80
masodik = "?"   # 80 >= 80
harmadik = "?"  # 9 > 10
negyedik = "?"  # "9" > "10"
otodik = "?"    # "Web01" == "web01"
```

```python solves=pb-igazhamis
elso = False
masodik = True
harmadik = False
negyedik = True
otodik = False
```

:::hint for=pb-igazhamis level=1
Az első kettő csak abban különbözik, mi a válasz egyenlőségnél. A harmadik két szám, a negyedik két szöveg: a szövegeknél az első karaktert vesd össze.
:::

:::solution for=pb-igazhamis
A `80 > 80` hamis, mert semmi nem nagyobb önmagánál; a `80 >= 80` igaz, mert az egyenlőség is elég neki. A `9 > 10` számként hamis. A `"9" > "10"` szövegként igaz: az első karakterek döntenek, és a `"9"` hátrébb áll az `"1"`-nél. A `"Web01" == "web01"` hamis, mert a `W` és a `w` különböző karakter.

Ha a negyediket elrontottad, jegyezd meg a tünetet: a program számokat rendez vagy hasonlít, és a 10 a 9 elé kerül. Ilyenkor szinte mindig szövegként tárolt számokról van szó.
:::

:::exercise id=pb-meres objective=o1 kind=modify ladder=try check=pb_meres
**Változott-e a foglaltság?** Ez a program két mérést hasonlít össze, és azt írja ki, változatlan-e a foglaltság. A mérőeszköz azonban akkor is néhány tized GB eltérést mutat, ha semmi nem történt. Írd át az összehasonlítást: a válasz `True` legyen, ha a két mérés közti eltérés **kisebb 0,5 GB-nál**, mindegy, melyik a nagyobb.
:::

```python starter=pb-meres
regi = 365.2
uj = 365.4
print("Változatlan:", regi == uj)
```

```python solves=pb-meres
regi = 365.2
uj = 365.4
print("Változatlan:", abs(uj - regi) < 0.5)
```

:::hint for=pb-meres level=1
A tört számoknál a különbség nagyságát érdemes kérdezni. Mi történne előjelek nélküli különbség helyett a sima kivonással, ha az új mérés jóval kisebb a réginél?
:::

:::solution for=pb-meres
A feladat szövege segít: nem azt kérdezi, egyenlők-e, hanem hogy mekkora az eltérés. Ez előbb egy számítás (`abs(uj - regi)`), és csak utána egy összehasonlítás (`< 0.5`).

Az `abs` nélkül a program akkor hibázik, amikor a foglaltság csökken. Ha 140 GB-ról 100-ra esik, a különbség −40, és a −40 valóban kisebb 0,5-nél: a program azt állítaná, hogy semmi nem változott. Ezért kell egy olyan próba is, ahol az új érték a kisebb.
:::

## Elágazás: if, elif, else

A `True` és a `False` önmagában csak válasz. Döntés akkor lesz belőle, ha a program ettől függően mást csinál. Eddig minden programod fentről lefelé futott, és minden sort végrehajtott. Az `if` utasítás után már vannak sorok, amelyek csak bizonyos esetben futnak le. Ez az [[elágazás]], és a kérdést, amelytől függ, [[feltétel|feltételnek]] hívjuk.

```python id=ex3 level=2 vary="szazalek:60:100:0.5"
szazalek = 85.0
if szazalek >= 90:
    print("KRITIKUS: a lemez majdnem megtelt")
elif szazalek >= 80:
    print("FIGYELEM: a lemez foglaltsága magas")
else:
    print("OK")
print("Az ellenőrzés kész.")
```

```output for=ex3
FIGYELEM: a lemez foglaltsága magas
Az ellenőrzés kész.
```

Kövesd végig, mit csinál a Python, ha a `szazalek` 85:

| Lépés | Mit néz meg? | Válasz | Mi következik? |
| --- | --- | --- | --- |
| 1 | `85.0 >= 90` | `False` | az alatta behúzott sort átugorja |
| 2 | `85.0 >= 80` | `True` | lefuttatja a FIGYELEM ágat |
| 3 | – | – | az `else` ágat meg sem nézi, az utolsó sorral folytatja |

:::explain for=ex3
- L1: Ettől az értéktől függ, melyik út fut le. Írd át 95-re vagy 50-re, és nézd meg, mi változik.
- L2: Az első kérdés. A sor végén álló kettőspont jelzi, hogy most az következik, amit igaz válasznál kell csinálni.
- L3: A négy szóközzel beljebb kezdett sor az ághoz tartozik. 85-nél kimarad.
- L4-5: Az `elif` az „else if” rövidítése: különben ha. Csak akkor kerül sorra, ha az előtte lévő feltételek mind hamisak voltak, ezért itt már tudjuk, hogy a szám 90 alatti.
- L6-7: Az `else` minden maradék esetre vonatkozik, ezért nincs feltétele. Itt a 80 alatti értékek maradnak.
- L8: Ez a sor nincs behúzva, tehát már nem része a döntésnek: bármelyik ág futott le, a program itt folytatódik.
:::

:::figure id=f-dontes src=dontes-kuszob.svg alt="Folyamatábra. A szazalek = 85.0 dobozból nyíl vezet egy rombuszhoz: szazalek >= 90. A True ág egy szürke KRITIKUS dobozhoz vezet, a kiemelt False ág egy második rombuszhoz: szazalek >= 80. Ennek kiemelt True ága a narancs FIGYELEM dobozhoz vezet, a False ága egy szürke OK dobozhoz. Mindhárom doboz az Az ellenőrzés kész dobozba fut össze. Mellette felirat: a feltételeket fentről lefelé nézi, az első igaznál lefut az ág, a többit már meg sem vizsgálja; ha egyik sem igaz, az else ága fut le."
Az `if`–`elif`–`else` útja 85%-os foglaltságnál (kiemelve). Mindig pontosan egy ág fut le, és utána a program az `if` utáni sorral folytatódik.
:::

:::concept id=fo-if covers="if" title="Elágazás: if, elif, else"
**Milyen problémát old meg?** Egy program, amely minden esetben ugyanazt teszi, nem tud reagálni: nem szól, ha baj van, és nem utasítja el a hibás bemenetet. Az elágazással a viselkedése az adatoktól függ.

**Hogyan működik?** Az `if feltétel:` után a beljebb kezdett sorok alkotják a [[kódblokk|kódblokkot]], amely csak igaz feltételnél fut le. Utána tetszőleges számú `elif feltétel:` ág és legfeljebb egy `else:` ág jöhet.

A Python fentről lefelé értékeli ki a feltételeket, és **az első igaz feltétel ágát** hajtja végre. A többit már meg sem nézi. Ha egyik sem igaz, az `else` ága fut le; ha nincs `else`, egyik sem.

Hogy meddig tart egy ág, azt a behúzás mutatja. A szokás négy szóköz, és egy blokkon belül minden sornak ugyanannyival kell beljebb kezdődnie. Egy ágon belül újabb `if` is állhat; ezt beágyazott elágazásnak hívjuk.

**Mire használjuk?** Állapotok meghatározására (OK, FIGYELEM, KRITIKUS), a bemenet ellenőrzésére, és arra, hogy egy hibás esetet külön kezelj, mielőtt a program tovább számol.

**Miről ismered fel?** A leírásban „ha … akkor … különben” rejlik, gyakran más szavakkal: „90 fölött”, „üres névnél”, „egyébként”. Az `if`–`elif`–`else` lánc akkor illik rá, ha az esetek közül **mindig csak egy** érvényes. Ha több is igaz lehet egyszerre, és mindegyikkel tenni kell valamit, külön `if`-ek kellenek.

**Mire figyelj?** A feltételek sorrendje számít: ha a `>= 80` állna elöl, a 95%-ra is „FIGYELEM” jönne. A behúzás nem formázás, hanem a program része: ha rossz helyen áll, a sor rossz ágba kerül, és erről nem kapsz hibaüzenetet.
:::

:::claim id=c-if
Az `if` utasítás a feltételeket sorban értékeli ki, és legfeljebb egy ág kódját hajtja végre: az első igaz feltételét. Ha egyik sem igaz, az `else` ága fut le; ha `else` sincs, egyik ág sem.
:::

Mi történik, ha a behúzás teljesen elmarad? Futtasd le, és olvasd el az üzenetet. Hányadik sort nevezi meg, és hányadik sorban kell javítani?

```python id=ex4 level=2 expect=error
szazalek = 85.0
if szazalek >= 80:
print("FIGYELEM")
```

```output for=ex4
IndentationError: expected an indented block after 'if' statement on line 2
```

:::explain for=ex4
- L1-2: A kettőspont ígéret: utána legalább egy behúzott sornak kell jönnie.
- L3: A `print` a sor elején áll, ezért a Python nem tudja, mi tartozik az `if`-hez. Két sorszám is szerepel az üzenetben. A `line 3` az a hely, ahol a Python elakadt, a `line 2` pedig az `if`, amely után behúzott blokkot várt. Javítani a 3. sort kell: négy szóköz a `print` elé. A program el sem indult, mert ez szintaktikai hiba, ahogy a hiányzó zárójel is az volt.
:::

:::exercise id=pb-ut objective=o2 kind=predict ladder=try check=pb_ut
**Melyik ág fut le?** Egy vizsga eredményét ez a program írja ki:

```python runnable=false
if pont >= 40:
    print("megfelelt")
elif pont >= 80:
    print("kiváló")
else:
    print("nem felelt meg")
```

Futtatás nélkül írd be, mi jelenik meg 85, 40 és 39 pontnál. A negyedik kérdés: van egy szöveg, amelyet ez a program **soha** nem ír ki. Melyik az?
:::

```python starter=pb-ut
p85 = "?"
p40 = "?"
p39 = "?"
soha = "?"
```

```python solves=pb-ut
p85 = "megfelelt"
p40 = "megfelelt"
p39 = "nem felelt meg"
soha = "kiváló"
```

:::hint for=pb-ut level=1
Minden pontszámnál kezdd felül, és állj meg az első igaz feltételnél. Melyik ág előtt áll meg mindig a keresés?
:::

:::solution for=pb-ut
85 pontnál az első kérdés (`85 >= 40`) igaz, ezért „megfelelt” jelenik meg, és a program a 80-as feltételig el sem jut. 40-nél ugyanez történik, 39-nél az `else` marad.

A „kiváló” soha nem jelenhet meg: aki elérte a 80-at, az a 40-et is elérte, tehát az első ág mindig elkapja. A javítás a két feltétel cseréje: előbb a 80, aztán a 40. Az ilyen hibát egy 50 pontos próba nem mutatja meg, csak egy olyan érték, amelyre **mindkét** feltétel igaz.
:::

:::exercise id=pb-mentes objective=o2 kind=modify ladder=try check=pb_mentes
**Indulhat-e a mentés?** A program a szabad hely alapján dönt a mentés indításáról. Két dolog változott:

- a mentéshez **legalább** 20 GB kell, tehát pontosan 20 GB-nál is induljon el;
- ha **5 GB-nál kevesebb** a hely, a „Kevés a hely.” helyett ez jelenjen meg: `Törölj régi mentéseket!`

Írd át a programot. Az ellenőrzés más `szabad_gb` értékekkel is lefuttatja.
:::

```python starter=pb-mentes
szabad_gb = 20
if szabad_gb > 20:
    print("Indulhat a mentés.")
else:
    print("Kevés a hely.")
```

```python solves=pb-mentes
szabad_gb = 20
if szabad_gb >= 20:
    print("Indulhat a mentés.")
elif szabad_gb >= 5:
    print("Kevés a hely.")
else:
    print("Törölj régi mentéseket!")
```

:::hint for=pb-mentes level=1
A „legalább” a határt is magába foglalja. Az új eset egy harmadik ág: mi igaz az 5 és 20 közötti helyre, és mi marad az `else`-nek?
:::

:::solution for=pb-mentes
Az első változás egyetlen jel: a `>` helyett `>=`. A második egy új eset. Három lehetőség van, és mindig pontosan egy érvényes, ezért egy `if`–`elif`–`else` lánc kell. A középső ágban elég a `>= 5`: oda már csak 20 alatti szám juthat.

Próbáld ki a határok mindkét oldalán: 20 és 19, valamint 5 és 4. Ugyanilyen jó az a megoldás is, amely alulról indul (`if szabad_gb < 5:`), ha a sorrend végig következetes.
:::

## Tartományok: láncolt összehasonlítás

Gyakori kérdés, hogy egy érték két határ közé esik-e: 0 és 100 között van-e egy százalék, érvényes-e egy portszám. A Python ezt úgy engedi leírni, ahogy a matematikában szokás.

```python id=ex5 level=2 vary="szazalek:-10:120:5, port:0:70000:5000"
szazalek = 85.0
print(0 <= szazalek <= 100)
port = 70000
print(1 <= port <= 65535)
print(1 <= port and port <= 65535)
```

```output for=ex5
True
False
False
```

:::explain for=ex5
- L1-2: Egyetlen kifejezés két kérdést tesz fel: nem kisebb-e 0-nál, és nem nagyobb-e 100-nál. Mindkét határ beletartozik, mert mindkét jelben benne van az egyenlőség.
- L3-4: A TCP- és UDP-portok számozása 65535-ig tart, a 0-s port pedig nem használható célportként. A 70000 az alsó határnál nagyobb ugyan, de a felsőt túllépi, és egyetlen hamis tag az egész láncot hamissá teszi.
- L5: Ugyanez két külön kérdésként. Az `and` jelentése „és”, a következő rész foglalkozik vele. A láncolt alak rövidebb, és a változó nevét csak egyszer kell leírni.
:::

:::concept id=fo-lanc covers="compare-chain" title="Láncolt összehasonlítás: a <= x <= b"
**Milyen problémát old meg?** A tartományvizsgálat két külön összehasonlítással hosszú, és könnyű benne az egyik oldalt elrontani. A láncolt alak egy pillantással olvasható.

**Hogyan működik?** Az `a < b < c` azt jelenti, hogy `a < b` **és** `b < c`; a középső értéket a Python csak egyszer számolja ki. A lánc akkor igaz, ha minden szomszédos pár igaz.

**Mire használjuk?** Érvényes tartományok ellenőrzésére (százalék, port, óra 0–23, perc 0–59) és sávokra: `80 <= szazalek < 90` a figyelmeztetési sáv.

**Miről ismered fel?** A szövegben „között”, „-tól -ig” vagy két határ szerepel ugyanarra az értékre. Egyetlen határnál („legalább 80”) nem kell lánc.

**Mire figyelj?** A „8-tól 17-ig” nem árulja el, hogy a 17 még benne van-e. Ezt a feladat szövegéből vagy a megrendelőtől kell megtudni, és utána a határértéken ki is kell próbálni. Időpontoknál és sávoknál gyakori, hogy az alsó határ beletartozik, a felső nem: így két egymás utáni sáv között nincs sem hézag, sem átfedés.
:::

:::claim id=c-chain
Az `a op1 b op2 c` láncolt összehasonlítás egyenértékű az `a op1 b and b op2 c` kifejezéssel, de a `b` csak egyszer értékelődik ki.
:::

:::exercise id=pb-ugyfel objective=o1 kind=program ladder=try check=pb_ugyfel
**Nyitva van-e?** Az ügyfélszolgálat 8 órától 17 óráig fogad hívást: a 8 óra már beletartozik, a 17 óra már nem. Írj egyetlen `print` sort, amely `True`-t vagy `False`-t ír ki aszerint, hogy az `ora` ebbe az időbe esik-e. Az ellenőrzés más órákkal is kipróbálja.
:::

```python starter=pb-ugyfel
ora = 17
```

```python solves=pb-ugyfel
ora = 17
print(8 <= ora < 17)
```

:::hint for=pb-ugyfel level=1
Két határ van ugyanarra az értékre. Az egyik jelben benne kell lennie az egyenlőségnek, a másikban nem.
:::

:::solution for=pb-ugyfel
A két határ két külön döntés. „A 8 már beletartozik”: `8 <= ora`. „A 17 már nem”: `ora < 17`. Láncba fűzve: `8 <= ora < 17`.

Ehhez nem kell `if`: a kérdés eredménye maga a válasz. Kezdőként könnyű ilyet írni: „ha igaz, írj True-t, különben False-t”. Ugyanazt adja, csak négy sorban, és négy helyen lehet elrontani.
:::

## Több feltétel együtt: and, or, not

Egy valódi szabály ritkán áll egyetlen kérdésből: riassz, ha a lemez **vagy** a memória kritikus, **de** csak akkor, ha **nem** fut karbantartás. A [[logikai operátor|logikai operátorok]] igaz és hamis válaszokból készítenek egy új választ.

```python id=ex6 level=2 vary="lemez:70:100:2.5, memoria:70:100:2.5, karbantartas:False|True"
lemez = 85.0
memoria = 95.0
print(lemez >= 90 or memoria >= 90)
print(lemez >= 90 and memoria >= 90)
print(not lemez >= 90)
karbantartas = False
if (lemez >= 90 or memoria >= 90) and not karbantartas:
    print("Riasztás küldése")
```

```output for=ex6
True
False
True
Riasztás küldése
```

:::explain for=ex6
- L1-2: Két mérés, amelyek közül csak a második kritikus. Így látszik, miben más az „és” meg a „vagy”.
- L3: Az `or` jelentése „vagy”: elég neki egyetlen igaz oldal, és a memória az.
- L4: Az `and` jelentése „és”: mindkét oldalnak igaznak kell lennie, a lemez viszont nem érte el a 90-et.
- L5: A `not` megfordítja a választ. Gyengébben köt, mint az összehasonlítás, ezért a `lemez >= 90` egészét tagadja, nem csak a `lemez` szót.
- L6: Egy logikai érték saját névvel. A feltételben így úgy olvasható, mint egy mondat.
- L7: A zárójel mondja meg, mi tartozik össze: előbb derüljön ki, van-e baj, és csak utána számítson a karbantartás.
- L8: Ez a sor most lefut, mert a memória kritikus, és nincs karbantartás.
:::

Az összetett feltételt a Python lépésenként egyszerűsíti, ahogy egy számítást is. Írd a részek helyére az értéküket, belülről kifelé:

| Lépés | A feltétel |
| --- | --- |
| eredetileg | `(lemez >= 90 or memoria >= 90) and not karbantartas` |
| az összehasonlítások után | `(False or True) and not False` |
| a zárójel és a `not` után | `True and True` |
| a végén | `True` |

Ezt a behelyettesítést papíron is elvégezheted. Ha egy feltétel nem azt csinálja, amit vársz, ez a leggyorsabb módja annak, hogy megtaláld, melyik része a hibás.

:::concept id=fo-logika covers="bool-ops" title="Logikai operátorok: and, or, not"
**Milyen problémát old meg?** A valódi szabályok több kérdésből állnak. Egymásba ágyazott `if`-ekkel nehéz átlátni őket; a logikai operátorokkal egyetlen feltételbe írhatók.

**Hogyan működik?** A négy lehetséges párosítás:

| `a` | `b` | `a and b` | `a or b` |
| --- | --- | --- | --- |
| igaz | igaz | igaz | igaz |
| igaz | hamis | hamis | igaz |
| hamis | igaz | hamis | igaz |
| hamis | hamis | hamis | hamis |

A `not a` megfordítja az értéket. Ha nincs zárójel, előbb a `not`, aztán az `and`, végül az `or` következik; az összehasonlítások mindháromnál előbb.

**Mire használjuk?** Összetett riasztási és jogosultsági szabályokra, és a bemenet több szempontú ellenőrzésére (nem üres **és** csak számjegy).

**Miről ismered fel?** Kötőszavakról: „és”, „is”, „kivéve ha”, „vagy”, „legalább az egyik”, „csak ha nem”. Vigyázz a magyar „vagy”-ra: ha azt jelenti, hogy „vagy ez, vagy az, de nem mindkettő”, az `or` nem elég, mert az akkor is igaz, ha mindkét oldala az.

**Mire figyelj?** Ha `and`-et és `or`-t keversz, tegyél zárójelet akkor is, ha nélküle is jó volna: az olvasónak így nem kell a sorrendet fejben tartania. Mindkét oldalon teljes kérdés álljon: az `allapot == "FIGYELEM" or "KRITIKUS"` nem azt jelenti, amit a magyar mondat (a tévhiteknél megmutatjuk, miért). Helyesen: `allapot == "FIGYELEM" or allapot == "KRITIKUS"`.
:::

:::exercise id=pb-ujraind objective=o3 kind=program ladder=try check=pb_ujraind
**Újraindítható-e a szerver?** Fordítsd le ezt a szabályt egyetlen feltételre: egy szervert akkor szabad most újraindítani, ha **nincs zárolva**, és a következő kettőből **legalább az egyik** igaz:

- tartalék gép;
- éjszaka van, vagyis az óra 5-nél kisebb.

A `False` helyére írd a feltételt. Az ellenőrzés minden párosítást kipróbál.
:::

```python starter=pb-ujraind
zarolva = False
tartalek = False
ora = 3
if False:
    print("Újraindítható.")
else:
    print("Várni kell.")
```

```python solves=pb-ujraind
zarolva = False
tartalek = False
ora = 3
if not zarolva and (tartalek or ora < 5):
    print("Újraindítható.")
else:
    print("Várni kell.")
```

:::hint for=pb-ujraind level=1
Írd le előbb a két részt külön: „nincs zárolva”, illetve „legalább az egyik”. A kettőt „és” köti össze. Mit tenne a Python zárójel nélkül?
:::

:::solution for=pb-ujraind
A mondat szerkezete adja a feltételét: egy „nem” (`not zarolva`), egy „és”, és egy csoport, amelyben „legalább az egyik” áll (`tartalek or ora < 5`). A csoport köré zárójel kell.

Zárójel nélkül a Python előbb az `and`-et köti össze: `(not zarolva and tartalek) or ora < 5`. Ez hajnali 3-kor egy **zárolt** szervert is újraindíthatónak mond. A hiba csak akkor látszik, ha zárolt géppel is kipróbálod, éjszaka.
:::

## A sorrend véd: rövidzár-kiértékelés

A logikai operátoroknak van egy fontos tulajdonsága: ha a bal oldalból már kiderül az eredmény, a jobb oldalt a Python **ki sem számolja**. Ha az `and` bal oldala hamis, az egész már csak hamis lehet; ha az `or` bal oldala igaz, az egész már biztosan igaz. Ez a [[rövidzár-kiértékelés]].

Ez elsőre apróságnak látszik, pedig egy gyakori leállást előz meg. Ha egy lemez mérete 0, mert a mérés nem sikerült, a foglaltság kiszámítása nullával osztana:

```python id=ex7 level=3 vary="meret:0:1000:100"
meret = 0
foglalt = 475
if meret > 0 and foglalt / meret * 100 >= 90:
    print("KRITIKUS")
else:
    print("Nincs riasztás (vagy nincs adat)")
print(meret > 0 and foglalt / meret > 0.9)
```

```output for=ex7
Nincs riasztás (vagy nincs adat)
False
```

:::explain for=ex7
- L1-2: A foglalt hely valódi adat, a méret lekérdezése viszont nem sikerült, ezért 0 maradt.
- L3: A bal oldal a kapuőr. Mivel hamis, a Python a jobb oldali osztáshoz el sem jut. Cseréld meg a két oldalt, és futtasd újra: `ZeroDivisionError` lesz belőle.
- L4: Ez csak akkor futna le, ha a méret nagyobb 0-nál, és a foglaltság is elérte a 90%-ot.
- L5-6: Az `else` ág két különböző esetet fog össze, ezért az üzenete is mindkettőt megemlíti.
- L7: Az eredmény a bal oldal értéke, `False`. A jobb oldal most sem futott le, különben a program itt leállt volna.
:::

:::figure id=f-rovidzar src=rovidzar.svg alt="Két sor. Az első: meret > 0 and foglalt / meret >= 0.9. Előbb a meret > 0 értékelődik ki. Ha True, a jobb oldal is kiértékelődik, és az lesz az eredmény; ha False, az eredmény False, a jobb oldalt meg sem nézi, így nincs nullával osztás. A második: lemez >= 90 or memoria >= 90. Ha a bal oldal False, a jobb oldal dönt; ha True, az eredmény True, a jobb oldal már nem számít."
A rövidzár-kiértékelés. Az `and` hamis bal oldalnál, az `or` igaz bal oldalnál nem értékeli ki a jobb oldalt.
:::

:::concept id=fo-rovidzar title="Rövidzár-kiértékelés és védőfeltétel"
**Milyen problémát old meg?** Egyes kérdéseket csak akkor szabad feltenni, ha egy másikra már jó a válasz. Osztani csak nem nulla számmal lehet, számmá alakítani csak számjegyekből álló szöveget. A [[védőfeltétel]] az a kérdés, amely előre kerül, és elzárja az utat a veszélyes rész elől.

**Hogyan működik?** Az `and` a hamis bal oldalt, az `or` az igaz bal oldalt azonnal visszaadja, és a jobb oldalt nem értékeli ki. Különben a jobb oldal lesz az eredmény. Ezért a sorrend nem mindegy: a `meret > 0 and foglalt / meret > 0.9` biztonságos, fordítva leállhat.

**Mire használjuk?** Nullával osztás megelőzésére, és az `int` védelmére: a `szoveg.isdecimal() and int(szoveg) > 0` nem ad `ValueError`-t, mert az `int` csak számjegyekre fut le.

**Miről ismered fel?** Amikor a feltételben olyan művelet van, amely bizonyos adatnál **hibával leállhat**: osztás, `int(…)`, később egy üres lista első eleme. Kérdezd meg: milyen adatnál törik el ez a sor? Ennek a kizárása kerül balra.

**Mire figyelj?** `and`-nél a védőfeltétel azt mondja ki, mikor szabad továbbmenni (`meret > 0`); `or`-nál azt, mikor nem kell (`meret == 0 or …`). A védelem csak a leállástól óv meg. Hogy mit jelentsen a hiányzó adat, azt neked kell eldöntened: „rendben” vagy „nem tudjuk”, a kettő nem ugyanaz.
:::

:::claim id=c-shortcircuit
Az `x and y` kifejezés előbb az `x`-et értékeli ki: ha hamis, azt adja vissza, különben kiértékeli és visszaadja az `y`-t. Az `x or y` igaz `x` esetén az `x`-et adja vissza, különben az `y`-t.
:::

:::exercise id=pb-atlag objective=o3 kind=debug ladder=try check=pb_atlag
**Éjjel leáll a jelentés.** Ez a program akkor szól, ha egy szolgáltatás átlagos válaszideje **200 ms fölött** van. Nappal jól működik, éjjel viszont, amikor nem érkezik kérés, hibával leáll. Futtasd le, olvasd el a hibát, és javítsd ki úgy, hogy kérések nélkül a `Nincs lassulás.` sor jelenjen meg.
:::

```python starter=pb-atlag
keresek = 0
ossz_ms = 0
if ossz_ms / keresek > 200 and keresek > 0:
    print("Lassú a szolgáltatás.")
else:
    print("Nincs lassulás.")
```

```python solves=pb-atlag
keresek = 0
ossz_ms = 0
if keresek > 0 and ossz_ms / keresek > 200:
    print("Lassú a szolgáltatás.")
else:
    print("Nincs lassulás.")
```

:::hint for=pb-atlag level=1
A program készítője gondolt a nullára, mégis hiba van. Melyik oldalt számolja ki a Python előbb?
:::

:::solution for=pb-atlag
Minden szükséges rész megvan, csak rossz sorrendben. A Python balról jobbra halad, ezért az osztás megtörténik, mielőtt a `keresek > 0` szóhoz jutna. A két oldal cseréje megoldja.

A hibaüzenet az osztás sorára mutat, és ebből könnyű azt gondolni, hogy a számítás rossz. A számítás jó; a hiányzó kérdés az, hogy **mikor szabad** elvégezni.
:::

## Igazságérték: mikor számít igaznak egy szöveg?

Sokszor nem az a kérdés, mekkora egy érték, hanem hogy van-e egyáltalán. Beírt-e valamit a felhasználó, vagy csak Entert nyomott? Ilyenkor nem kell külön összehasonlítás: feltételben bármely érték állhat, és a Python igaznak vagy hamisnak veszi. Ez az érték [[igazságérték|igazságértéke]].

```python id=ex8 level=3
print(bool(0), bool(42), bool(0.0))
print(bool(""), bool(" "), bool("0"))
nev = input("Szerver neve: ").strip()
if nev:
    print(f"Ellenőrzött szerver: {nev}")
else:
    print("Nincs megadva szervernév.")
```

```stdin for=ex8
  web01 
```

```output for=ex8
False True False
False True True
Szerver neve: Ellenőrzött szerver: web01
```

:::explain for=ex8
- L1: A `bool` megmutatja, minek számít egy érték. A számok közül csak a nulla hamis, az egész és a tört is.
- L2: A szövegek közül csak az üres hamis. Az egyetlen szóköz és a `"0"` is igaz, mert mindkettőben van karakter; hogy mi az a karakter, az itt nem számít.
- L3: A `strip()` miatt a csupa szóköz is üres szöveggé válik. Nélküle a következő sor a szóközöket érvényes névnek venné.
- L4-5: Az `if nev:` kérdése: van-e benne valami? Ugyanaz, mint az `if nev != "":`, csak úgy hangzik, ahogy mondanánk.
- L6-7: Üres névvel nincs értelme tovább dolgozni, ezért a program ezt az esetet kimondja.
:::

:::concept id=fo-igazsag covers="bi:bool" title="Igazságérték és a bool függvény"
**Milyen problémát old meg?** Röviden megkérdezi, hogy van-e adat: begépelt-e a felhasználó valamit, nem nulla-e a méret.

**Hogyan működik?** Hamis a `False`, a nulla (`0`, `0.0`) és az üres szöveg (`""`). A többi szám és szöveg igaz. Később jön még néhány hamis érték, például a `None` és az üres lista: ami „semmi” vagy „üres”, az rendszerint hamis. A `bool(x)` ezt az értéket ki is adja.

Az `and` és az `or` az egyik oldalát adja vissza, nem feltétlenül `True`-t vagy `False`-t. Ezért a `nev or "ISMERETLEN"` eredménye a név, ha van; ha üres, az `"ISMERETLEN"` szöveg.

**Mire használjuk?** Üres bemenet kiszűrésére (`if not nev:`), és hiányzó adat helyettesítésére alapértékkel (`nev = nev or "ISMERETLEN"`).

**Miről ismered fel?** „Ha megadták”, „ha üres”, „ha nincs”, „alapértelmezés szerint”. Ha a feladat egy konkrét értékről szól (pontosan 0, pontosan `"igen"`), írd ki az összehasonlítást.

**Mire figyelj?** A `"0"` és a `"False"` szöveg igaz, mert nem üres. Ha a nulla érvényes adat (0 hiba, 0 fok), az `if hibak:` és az `or` összekeveri azzal, hogy nincs adat. Az igazságérték azt sem mondja meg, hogy egy szöveg szám-e: arra az `isdecimal` való.
:::

:::claim id=c-truth
A Pythonban hamisnak számít a `False`, a `None`, a numerikus nulla és minden üres sorozat vagy gyűjtemény, például az üres szöveg. Más érték alapértelmezésben igaz.
:::

:::exercise id=pb-megjegyzes objective=o4 kind=program ladder=try check=pb_megjegyzes
**Megjegyzés a jegyhez.** Egy hibajegykezelő megjegyzést kér. Írd meg a folytatást:

- ha a felhasználó írt valamit: `Rögzítve: <a megjegyzés>`, a széleken lévő szóközök nélkül;
- ha csak Entert vagy szóközöket nyomott: `Rögzítve: (nincs megjegyzés)`.

Próbáld ki a `0` megjegyzéssel is: az is megjegyzés.
:::

```python starter=pb-megjegyzes
megjegyzes = input("Megjegyzés: ")
```

```python solves=pb-megjegyzes
megjegyzes = input("Megjegyzés: ").strip()
if megjegyzes:
    print(f"Rögzítve: {megjegyzes}")
else:
    print("Rögzítve: (nincs megjegyzés)")
```

:::hint for=pb-megjegyzes level=1
Előbb tisztíts, aztán kérdezz: a csupa szóközből így lesz üres szöveg. Az üres szöveg feltételben hamisnak számít.
:::

:::solution for=pb-megjegyzes
Két lépés: a `strip()` eltünteti a szélső szóközöket, az `if megjegyzes:` pedig megkérdezi, maradt-e valami. A `0` begépelve a `"0"` szöveg, amely nem üres, ezért igaz.

Fordított sorrendben a csupa szóköz igaznak számítana, és egy láthatatlan megjegyzés kerülne a jegyre. Az alapértékes alak is jó, és rövidebb: `megjegyzes = input("Megjegyzés: ").strip() or "(nincs megjegyzés)"`, utána egyetlen `print`.
:::

## Tartalmazás: in

Egy naplósornál az a kérdés, szerepel-e benne az „ERROR”; egy gépnévnél az, hogy van-e benne pont. A [2. fejezetben](chapter:P2) erre a `find` szolgált, amely −1-et ad, ha nincs találat. Ott láttad, mi történik, ha valaki ezt elfelejti ellenőrizni: a `web01` rövid neve `web0` lett. A [[tartalmazás]] vizsgálata egyszerűbb, mert az `in` eleve igaz vagy hamis választ ad.

```python id=ex9 level=3 vary="nev:web01|web01.example.com|.local"
sor = "2026-12-22 03:14:07 ERROR disk full on /var"
print("ERROR" in sor)
print("error" in sor)
print("WARN" not in sor)
print("" in sor)
nev = "web01"
if "." in nev:
    print("Teljes név, a rövid név:", nev[:nev.find(".")])
else:
    print("Rövid név:", nev)
```

```output for=ex9
True
False
True
True
Rövid név: web01
```

:::explain for=ex9
- L1-2: Balra kerül, amit keresel, jobbra, amiben keresed. Úgy olvasható, mint egy mondat: „ERROR van a sorban”.
- L3: A keresés betűpontos, ezért a kisbetűs alakot nem találja meg. Ha a feladatban ez mindegy, a kisbetűsített sorban keress: `"error" in sor.lower()`.
- L4: A `not in` a „nincs benne”. Egyetlen operátor, nem kell hozzá külön `not` és zárójel.
- L5: Az üres szöveg minden szövegben benne van. Ez akkor okoz meglepetést, ha a keresett szót a felhasználó adja meg, és nem ír be semmit: minden sor találat lesz.
- L6-8: A pont helyét csak akkor keressük, ha biztosan van pont. Az `in` itt védőfeltétel, és a `find` soha nem ad −1-et.
- L9-10: Pont nélkül nincs mit szétvágni: a teljes név a rövid név.
:::

:::concept id=fo-in covers="in" title="Tartalmazás: in és not in"
**Milyen problémát old meg?** Szövegek feldolgozásánál gyakran csak az számít, hogy valami előfordul-e. A `find` erre is jó, de helyet ad, amelyet még össze kell hasonlítani −1-gyel. Az `in` közvetlenül a kérdésre válaszol.

**Hogyan működik?** Szövegeknél az `x in y` akkor igaz, ha az `x` megszakítás nélkül szerepel az `y`-ban. Ugyanaz, mint az `y.find(x) != -1`. Listákra ([6. fejezet](chapter:P6)) és szótárakra ([7. fejezet](chapter:P7)) is működik majd.

**Mire használjuk?** Naplósorok szűrésére (`"ERROR" in sor`), formátumok előzetes ellenőrzésére (van-e pont a gépnévben), és tiltásokra (a jelszóban ne legyen benne a felhasználónév).

**Miről ismered fel?** „Szerepel benne”, „tartalmazza”, „előfordul”. Ha az a kérdés, **hol** van, a `find` kell; ha az, hogy ezzel kezdődik vagy végződik-e, a `startswith` és az `endswith`; ha az, hogy pontosan ennyi-e, az `==`.

**Mire figyelj?** A szó belsejében is talál: az `"ERROR" in "NO_ERRORS_FOUND"` igaz. Ha a szónak a sor egy meghatározott helyén kell állnia, vágd ki azt a részt, és azt vizsgáld; a vizsgafeladat pontosan erről szól.
:::

:::claim id=c-in
Szövegeknél az `x in y` pontosan akkor igaz, ha az `x` részszövege az `y`-nak; ezzel egyenértékű az `y.find(x) != -1`. Az üres szöveg minden szövegnek részszövege.
:::

:::exercise id=pb-szuro objective="o3 o4" kind=modify ladder=try check=pb_szuro
**Finomabb szűrő.** A program egy naplósorról dönti el, van-e vele teendő. Két panasz érkezett: az `Error` és az `error` alakú hibák kimaradnak, a már megoldott hibákra viszont szól. Írd át úgy, hogy

- az „error” szót kis- és nagybetűtől függetlenül találja meg;
- ha a sorban a „resolved” szó is szerepel (szintén bármilyen betűkkel), ne legyen teendő.

Próbáld ki ezekkel: `backup: Error 17 on db01`, `Error 17 RESOLVED by admin`, `backup finished`.
:::

```python starter=pb-szuro
sor = input("Naplósor: ")
if "ERROR" in sor:
    print("Teendő van.")
else:
    print("Nincs teendő.")
```

```python solves=pb-szuro
sor = input("Naplósor: ").lower()
if "error" in sor and "resolved" not in sor:
    print("Teendő van.")
else:
    print("Nincs teendő.")
```

:::hint for=pb-szuro level=1
Ha a sort egyszer kisbetűssé teszed, utána mindkét szót kisbetűvel keresheted. A két kérdést melyik kötőszó köti össze?
:::

:::solution for=pb-szuro
A panaszokból két külön változtatás lesz. Az első az adatot érinti: `lower()` a beolvasáskor, és attól kezdve minden keresés kisbetűs. A második a döntést: „van benne error, **és nincs** benne resolved”.

Tipikus hiba, hogy a sort kisbetűssé teszed, de továbbra is az `"ERROR"` szót keresed: ez soha nem lehet benne egy csupa kisbetűs szövegben, tehát a program mindig hallgat. Ezért érdemes egy olyan sort is kipróbálni, amelyre **van** teendő.
:::

## Választás egy sorban, és a pass

Előfordul, hogy egy döntés csak annyi: egy név két érték közül melyiket kapja. Az eddigi eszközökkel ez négy sor:

```python id=ex17 level=3 vary="szazalek:60:100:2.5"
szazalek = 85.0
if szazalek < 80:
    allapot = "RENDBEN"
else:
    allapot = "MAGAS"
print(allapot)
```

```output for=ex17
MAGAS
```

:::explain for=ex17
- L2-5: Nézd meg, mi közös a két ágban. Mindkettő ugyanannak a névnek ad értéket, egyetlen dologban térnek el: melyik szöveg áll az egyenlőségjel jobb oldalán.
- L6: Bármelyik ág futott le, itt az `allapot` már létezik.
:::

Ami mindkét ágban ugyanaz, azt elég egyszer leírni. Ebből lesz a rövid alak, a [[feltételes kifejezés]]:

1. A közös rész marad: `allapot = …`
2. A három pont helyén azt kell megmondani, melyik érték legyen, milyen feltétellel, és különben melyik: `"RENDBEN" if szazalek < 80 else "MAGAS"`
3. Összerakva: `allapot = "RENDBEN" if szazalek < 80 else "MAGAS"`

Olvasni balról jobbra szokás, a Python viszont **nem** balról kezdi. Előbb a középen álló feltételt számolja ki. Ha igaz, a bal oldali értéket veszi, ha hamis, az `else` utánit; a másikhoz hozzá sem nyúl. Az értékadás a legvégén jön.

```python id=ex10 level=3 vary="szazalek:60:100:2.5, nap:1:5"
szazalek = 85.0
allapot = "RENDBEN" if szazalek < 80 else "MAGAS"
print(f"Lemez: {szazalek:.1f}% ({allapot})")
nap = 1
print(f"Uptime: {nap} {'day' if nap == 1 else 'days'}")
if szazalek >= 90:
    pass  # később: értesítés küldése
print("Kész.")
```

```output for=ex10
Lemez: 85.0% (MAGAS)
Uptime: 1 day
Kész.
```

:::explain for=ex10
- L1-3: A második sort így olvasd: „RENDBEN, ha a foglaltság 80 alatt van, különben MAGAS”. A név mindkét esetben kap értéket, ezért a kiírásnak már nem kell döntenie.
- L4-5: Mivel ez kifejezés, vagyis van értéke, f-string belsejében is állhat. Itt az angol egyes vagy többes számot választja ki: a kapcsos zárójelen belül előbb a `nap == 1` dől el, abból lesz a `day` vagy a `days`, és ez a szó kerül a mondatba. Belül egyszeres idézőjel áll, mert a külső kettős.
- L6-7: Az `if` után kötelező legalább egy behúzott sor. A `pass` az az utasítás, amely nem csinál semmit: amíg a teendő nincs megírva, tartja a helyét.
- L8: A program ugyanúgy fut tovább, akár lefutott az előző ág, akár nem.
:::

:::concept id=fo-ifexp covers="ifexp pass" title="Feltételes kifejezés és a pass utasítás"
**Milyen problémát old meg?** Sok döntés csak egy érték kiválasztása: `"OK"` vagy `"HIBA"`, `"day"` vagy `"days"`. A feltételes kifejezés ezt egy sorban mondja ki. A `pass` akkor kell, ha egy ág a szerkezet miatt kötelező, de még nincs benne teendő.

**Hogyan működik?** Az `a if feltétel else b` értéke `a`, ha a feltétel igaz, különben `b`. Mindkét ág kötelező, és csak a kiválasztott számolódik ki. A `pass` végrehajtásakor nem történik semmi.

**Mire használjuk?** Rövid választásra két **érték** között: állapotszöveg, egyes vagy többes szám, alapérték. A `pass`-t vázlat készítésekor: előbb összeáll a szerkezet, aztán kerül tartalom az ágakba.

**Miről ismered fel?** A mondat így szól: „a … legyen X, ha …, különben Y”. Ha az ágakban **csinálni** kell valamit (kiírni, riasztani), vagy kettőnél több eset van, az `if` utasítás az olvashatóbb.

**Mire figyelj?** Ne fűzz egymásba több feltételes kifejezést: rövid lesz, de nehéz kibogozni. A kész programban ne maradjon `pass`, amely elfedi, hogy egy esettel senki nem foglalkozik.
:::

### Egy sor, amelyben három dolog történik

Más programjában gyakran látsz ilyen sort. Elsőre soknak tűnik, mert egyszerre van benne egy kérdés, egy átalakítás és egy értékadás:

`port = int(port_sz) if port_sz.isdecimal() else -1`

Így keletkezik. A feladat: a beírt szövegből szám kell, de ha nem szám, a program ne álljon le. Hosszan leírva ez egy `if`–`else`, amelynek mindkét ága ugyanannak a névnek ad értéket. Vagyis pontosan az a helyzet, amelyből rövid alak készülhet:

```python id=ex18 level=3 vary="port_sz:https|443|"
port_sz = "https"

if port_sz.isdecimal():
    port = int(port_sz)
else:
    port = -1
print("Hosszan:", port)

port = int(port_sz) if port_sz.isdecimal() else -1
print("Röviden:", port)
```

```output for=ex18
Hosszan: -1
Röviden: -1
```

:::explain for=ex18
- L3-4: A kérdés az átalakítás előtt áll. A `https` nem számjegyekből áll, ezért az `int` el sem indul; ha elindulna, `ValueError` állítaná le a programot.
- L5-6: A −1 itt egy megállapodás: „nem kaptunk számot”. Azért jó erre, mert valódi portszám soha nem lehet negatív, így nem keverhető össze egy igazi adattal.
- L9: Ugyanaz a három darab egy sorban: elöl az érték, ha igaz; középen a kérdés; a végén az érték, ha hamis.
:::

A Python a rövid sort is ugyanabban a sorrendben hajtja végre, mint a hosszút:

| Lépés | Ha `port_sz` értéke `"443"` | Ha `port_sz` értéke `"https"` |
| --- | --- | --- |
| 1. a feltétel: `port_sz.isdecimal()` | `True` | `False` |
| 2. a kiválasztott érték | `int("443")`, vagyis `443` | `-1` |
| 3. ami kimarad | a `-1` | az `int("https")`, ezért nincs hiba |
| 4. az értékadás | `port` = 443 | `port` = −1 |

A „Lépésenként” gomb ugyanezt a futó programon mutatja meg, a saját kódodon is.

**Melyiket írd?** Amíg gondolkodni kell rajta, a hosszút: abba könnyebb beletenni egy próbakiírást, és a hibaüzenet is pontosabb helyre mutat. Rövidíteni kész, kipróbált programban érdemes, és csak akkor, ha a sor egy levegővel felolvasható marad.

:::exercise id=pb-tomor objective="o2 o4" kind=modify ladder=try check=pb_tomor
**Amikor a rövid alak már kevés.** Ez a program egy válaszidőt kér be, és szám helyett 0-val dolgozik tovább. Panasz érkezett rá: elgépelt adatnál azt írja, hogy a válaszidő 0 ms, mintha a szolgáltatás villámgyors volna. Írd át úgy, hogy

- számnál minden maradjon a régiben: `Válaszidő: 120 ms`;
- minden másnál ez jelenjen meg: `Hibás adat: abc`, a beírt szöveggel.

A beírt `0` érvényes mérés, arra továbbra is `Válaszidő: 0 ms` kell.
:::

```python starter=pb-tomor
valasz_sz = input("Válaszidő (ms): ").strip()
valasz = int(valasz_sz) if valasz_sz.isdecimal() else 0
print(f"Válaszidő: {valasz} ms")
```

```python solves=pb-tomor
valasz_sz = input("Válaszidő (ms): ").strip()
if valasz_sz.isdecimal():
    valasz = int(valasz_sz)
    print(f"Válaszidő: {valasz} ms")
else:
    print(f"Hibás adat: {valasz_sz}")
```

:::hint for=pb-tomor level=1
Először csak bontsd ki a második sort `if`–`else` alakra, és futtasd: ugyanúgy kell működnie, mint eddig. Utána nézd meg, melyik ágba kerül a kiírás.
:::

:::solution for=pb-tomor
A két eset mostantól nemcsak az értékben tér el, hanem abban is, mit **csinál** a program. Erre a feltételes kifejezés nem való, ezért a sort vissza kell bontani `if`–`else` alakra, és a kiírás bekerül az ágakba.

Sokan inkább a végére tesznek egy kérdést: `if valasz == 0:`. Ez a beírt `0`-t is hibának veszi. A helyettesítő érték csak addig jó, amíg nem lehet valódi adat: a portnál a −1 ilyen volt, a válaszidőnél a 0 nem az.
:::

:::claim id=c-pass
A `pass` utasítás végrehajtásakor nem történik semmi; helykitöltőként használják, ahol a nyelv utasítást követel meg.
:::

## A szabály szövegétől a programig

Az eddigi eszközök külön-külön egyszerűek. Egy valódi feladat viszont mondatokban érkezik, és nem árulja el, melyik kell. A nehézség ilyenkor ritkán a Python: azt nem tudjuk még, **mit** akarunk leírni. Ebben a részben egy sorrendet mutatunk, amelyet bármilyen szabálynál követhetsz. Végig ez lesz a példa:

> A gépterembe munkatárs munkaidőben szabadon beléphet, munkaidőn kívül csak engedéllyel. Vendég csak munkaidőben mehet be, akkor is csak kísérővel.

**Ha nem tudod, hogyan kezdd: dönts el egyetlen esetet fejben.** Ne a kóddal kezdj, és ne is az egész szabállyal. Például: „Vendég vagyok, délelőtt tíz óra van, és kísérővel jövök. Bemehetek?” Igen. Most figyeld meg, mit kérdeztél meg magadtól, és milyen sorrendben: ki vagyok, munkaidő van-e, van-e kísérőm. Ezek a kérdések lesznek a program feltételei. Aztán változtass meg egyetlen dolgot (nincs kísérő; este van; munkatárs vagyok), és válaszolj újra. Három-négy ilyen eset után a szabály már a te szavaiddal is megvan.

**1. Keresd meg a kérdéseket.** A döntő szavak szinte mindig megmondják a jelet:

| A szövegben | Jel | A határ benne van? |
| --- | --- | --- |
| legalább 80, 80-tól, 80 vagy több | `>= 80` | igen |
| több mint 80, 80 fölött, meghaladja a 80-at | `> 80` | nem |
| legfeljebb 80, nem több 80-nál | `<= 80` | igen |
| kevesebb mint 80, 80 alatt, nem éri el a 80-at | `< 80` | nem |
| 8 és 17 között | `8 <= x <= 17` vagy `8 <= x < 17` | nem egyértelmű: kérdezz rá |

**2. Döntsd el, hány eset lehet igaz egyszerre.** Ettől függ a szerkezet:

- mindig pontosan egy érvényes (OK, FIGYELEM vagy KRITIKUS): `if`–`elif`–`else` lánc;
- több is igaz lehet, és mindegyikkel tenni kell valamit (egy űrlap összes hibája): külön `if`-ek;
- csak egy igen vagy nem kell a folytatáshoz: elég a feltétel, `if` nélkül, változóba téve.

**3. Ha a szabály bonyolult, rajzolj táblázatot.** A [[döntési táblázat]] minden esetnek ad egy sort. A gépterem szabályából négy lesz:

| Ki? | Munkaidő? | Beléphet? |
| --- | --- | --- |
| munkatárs | igen | igen |
| munkatárs | nem | csak engedéllyel |
| vendég | igen | csak kísérővel |
| vendég | nem | nem |

A táblázat azonnal megmutatja, ha egy esetről a szabály nem beszél. Azt is látni belőle, melyik kérdés osztja ketté a legtisztábban: itt az, hogy munkatársról vagy vendégről van-e szó.

**4. Írd le a lépéseket magyarul.** Ez a terv, más néven algoritmus. Nem kell hozzá Python, csak annyi, hogy minden sora egyetlen teendő vagy egyetlen kérdés legyen, és ami egy kérdés válaszától függ, beljebb kezdődjön:

```plan
ha munkatárs:
    beléphet, ha munkaidő van, vagy van engedélye
különben:
    beléphet, ha munkaidő van, és van kísérője
írd ki az eredményt
```

Ezen a szinten a hiba még olcsó. Vedd elő az előbbi eseteket, és vezesd végig őket az ujjaddal az ábrán: a vendég kísérővel, délelőtt hová jut?

**5. Fordítsd le soronként.** Ha a terv jó, a program már nem kitalálás, hanem fordítás:

```python id=ex16 level=3 vary="munkatars:False|True, munkaido:False|True, engedely:False|True, kisero:False|True"
munkatars = False
munkaido = True
engedely = False
kisero = True
if munkatars:
    belephet = munkaido or engedely
else:
    belephet = munkaido and kisero
print("Beléphet." if belephet else "Nem léphet be.")
```

```output for=ex16
Beléphet.
```

:::explain for=ex16
- L1-4: A táblázat minden kérdése egy logikai változó. Ez egy vendég munkaidőben, kísérővel: a harmadik sor. Állítsd át őket, és kövesd, melyik sorba kerülsz.
- L5: Ez a kérdés vágja ketté a táblázatot, ezért ez a külső döntés. Utána mindkét felében csak két sor marad.
- L6: A munkatárs két sora egyetlen mondat: elég, ha munkaidő van, vagy ha van engedélye.
- L7-8: A vendég két sora: munkaidő kell, és kísérő is. Az ág egy igaz vagy hamis értéket számol ki, nem ír ki semmit.
- L9: A kiírás egyetlen helyen áll. Ha holnap más szöveg kell, vagy a kiírás helyett ajtót kell nyitni, csak ez a sor változik.
:::

**6. A próbákat még a kód előtt válaszd ki.** A táblázat minden sora egy próba. Ahol szám dönt, a [[határérték]] és a két szomszédja kell: 80-as küszöbnél 79, 80 és 81. Végül ami kilóg a sorból: üres bemenet, nulla, szöveg szám helyett.

Azért előbb, mert kész kódnál az ember arra hajlik, hogy azt próbálja ki, amiről tudja, hogy működik. Egy próba annyit ér, amennyi hibás programot lebuktat.

:::exercise id=pb-probak objective=o5 kind=design ladder=try check=pb_probak
**Buktasd le a hibás programokat!** Egy webáruház szabálya: a szállítás **20 000 Ft-tól** ingyenes, de **törékeny** áru esetén soha. Öt kezdő megírta, és mindegyik máshol hibázott. A programjaikat nem látod.

Válassz három próbát (összeg forintban, és hogy törékeny-e), úgy, hogy mind az öt hibás program legalább az egyiken rossz választ adjon. A megadott hármas még kevés: az ellenőrzés megmondja, miféle hiba csúszott át rajta.
:::

```python starter=pb-probak
osszeg_1 = 5000
torekeny_1 = False
osszeg_2 = 50000
torekeny_2 = False
osszeg_3 = 5000
torekeny_3 = True
```

```python solves=pb-probak
osszeg_1 = 20000
torekeny_1 = False
osszeg_2 = 19999
torekeny_2 = False
osszeg_3 = 20000
torekeny_3 = True
```

:::hint for=pb-probak level=1
Gondold végig, hol lehet ezt a szabályt elrontani: a határon, a határ alatt, vagy úgy, hogy valaki elfelejti a törékeny árut. Mindegyikhez egy olyan adat kell, amelyre a jó és a rossz program mást mond.
:::

:::solution for=pb-probak
Pontosan 20 000 Ft, nem törékeny: ez buktatja le azt, aki `>` jelet írt `>=` helyett. 19 999 Ft, nem törékeny: ez azt, aki elírta a határt, vagy mindenkinek ingyen szállít. A harmadik egy olyan törékeny áru, amelynél az összeg már elég volna: csak ezen látszik, ha valaki kihagyta a törékenységet.

Egy 5000 Ft-os törékeny csomag nem próba erre: azért fizetni kell akkor is, ha a program semmit nem tud a törékenységről. Ha két feltételt vizsgálsz, az egyiket állítsd be úgy, hogy csak a másikon múljon az eredmény.
:::

:::exercise id=pb-ertesites objective="o2 o3" kind=program ladder=try check=pb_ertesites
**Ki kapjon értesítést, és hogyan?** Egy szolgáltatás hibáiról ez a táblázat dönt:

| Súlyos? | Munkaidő? | Értesítés |
| --- | --- | --- |
| igen | igen | `telefon` |
| igen | nem | `telefon` |
| nem | igen | `e-mail` |
| nem | nem | `reggeli lista` |

Írd meg a döntést: a `modja` változó kapja meg a megfelelő szöveget, és a program írja is ki. Előbb nézd meg a táblázatot: kell-e mind a négy sorhoz külön ág?
:::

```python starter=pb-ertesites
sulyos = False
munkaido = False
```

```python solves=pb-ertesites
sulyos = False
munkaido = False
if sulyos:
    modja = "telefon"
elif munkaido:
    modja = "e-mail"
else:
    modja = "reggeli lista"
print(modja)
```

:::hint for=pb-ertesites level=1
Hasonlítsd össze az első két sort. Ha a hiba súlyos, számít-e, hogy munkaidő van-e? Kezdd azzal a kérdéssel, amelyik egyszerre két sort elintéz.
:::

:::solution for=pb-ertesites
Az első két sor eredménye azonos, tehát súlyos hibánál a munkaidő nem számít. Egyetlen `if sulyos:` elintézi mindkettőt. Utána már csak nem súlyos hiba marad, és azoknál a munkaidő dönt. A négy sorból három ág lett.

Négy ággal is jó a program (`if sulyos and munkaido:` és így tovább), csak hosszabb, és minden új feltétel megduplázza az ágakat. A táblázat arra való, hogy az ilyen összevonásokat kódolás előtt észrevedd. Próbáld ki mind a négy párosítást.
:::

### Amikor megváltozik a szabály

Egy küszöb ritkán marad örökké ugyanaz. Az alábbi két program ma minden foglaltságra ugyanazt írja ki. Az első láncot használ, a másodikban három külön `if` áll, és mindegyik kimondja a saját sávját:

```python id=ex19 level=3 vary="szazalek:60:100:1"
szazalek = 87
if szazalek >= 90:
    allapot = "KRITIKUS"
elif szazalek >= 80:
    allapot = "FIGYELEM"
else:
    allapot = "OK"
print(allapot)
```

```output for=ex19
FIGYELEM
```

:::explain for=ex19
- L2-3: A 90 az egész programban egyszer szerepel.
- L4-5: Az `elif` miatt itt már csak 90 alatti szám lehet, ezért a felső határt nem kell kiírni.
- L6-7: Az alsó sávot sem kell megnevezni: ami eddig nem akadt fenn, az mind ide jut.
:::

```python id=ex20 level=3 vary="szazalek:60:100:1"
szazalek = 87
if szazalek >= 90:
    allapot = "KRITIKUS"
if 80 <= szazalek < 90:
    allapot = "FIGYELEM"
if szazalek < 80:
    allapot = "OK"
print(allapot)
```

```output for=ex20
FIGYELEM
```

:::explain for=ex20
- L2-3: Az első sáv. A 90 itt az alsó határ.
- L4-5: A második sáv. A 90 újra megjelenik, most felső határként. Ezt a kérdést a Python akkor is felteszi, ha az előző már igaz volt.
- L6-7: A 80 is kétszer szerepel: egyszer a sáv aljaként, egyszer az alatta lévő sáv tetejeként.
:::

Most megváltozik a kérés: a kritikus szint 90 helyett **85** legyen. Végezd el a cserét mindkét programban úgy, ahogy sietve tennéd: csak az első 90-et írd át. Mielőtt futtatod, tippeld meg, mit ír ki a két program 87-re.

A lánc azt írja, hogy `KRITIKUS`, és kész. A másik továbbra is azt, hogy `FIGYELEM`. Kövesd végig a 87-et:

| Sor a második programban | Válasz | `allapot` utána |
| --- | --- | --- |
| `if szazalek >= 85:` | `True` | `"KRITIKUS"` |
| `if 80 <= szazalek < 90:` | `True` | `"FIGYELEM"`, felülírta az előzőt |
| `if szazalek < 80:` | `False` | `"FIGYELEM"` |

Hibaüzenet nem jön, a program csendben téved, és csak 85 és 89 között. A láncnál ez nem fordulhatott elő, mert ott a 90 egyetlen helyen állt, és az első igaz ág után a többi kérdés el sem hangzik.

Ebből nem az következik, hogy a lánc mindig jobb. Képzeld el a másik fajta kérést: *„ha a gépen adatbázis fut, a foglaltságtól függetlenül írja ki azt is, hogy `ADATBÁZIS`”*. Ez az új szabály nem a régiek helyett, hanem **mellettük** igaz. Ha `elif`-ként fűznéd a lánc végére, soha nem futna le, mert az `else` már mindent elkapott, elé téve pedig elnyelné az állapotot. Ide külön `if` való.

Amikor tehát új szabály érkezik, előbb ezt kérdezd meg: **a régiek helyett érvényes, vagy mellettük?** Ha helyettük, új ág lesz a láncban, a megfelelő helyen. Ha mellettük, külön `if`.

:::exercise id=pb-ujszabaly objective="o2 o5" kind=modify ladder=try check=pb_ujszabaly
**Két új szabály egyszerre.** A figyelőprogramhoz két kérés érkezett:

- 95%-tól az állapot ne `KRITIKUS`, hanem `MEGTELT` legyen;
- ha a gép éles rendszer (`eles` értéke `True`), és az állapot nem `OK`, az állapot után egy második sorban ez is jelenjen meg: `Hívd az ügyeletest!`

Írd át a programot. Mindkét kérésnél döntsd el előbb: a régi szabályok helyett érvényes, vagy mellettük? Az ellenőrzés más foglaltságokkal, éles és nem éles géppel is lefuttatja.
:::

```python starter=pb-ujszabaly
szazalek = 96
eles = True
if szazalek >= 90:
    allapot = "KRITIKUS"
elif szazalek >= 80:
    allapot = "FIGYELEM"
else:
    allapot = "OK"
print(allapot)
```

```python solves=pb-ujszabaly
szazalek = 96
eles = True
if szazalek >= 95:
    allapot = "MEGTELT"
elif szazalek >= 90:
    allapot = "KRITIKUS"
elif szazalek >= 80:
    allapot = "FIGYELEM"
else:
    allapot = "OK"
print(allapot)
if eles and allapot != "OK":
    print("Hívd az ügyeletest!")
```

:::hint for=pb-ujszabaly level=1
Lehet-e egy lemez egyszerre `MEGTELT` és `KRITIKUS`? És lehet-e egyszerre `KRITIKUS` az állapot, és szükség az ügyeletesre? A két válasz két különböző szerkezetet kíván.
:::

:::solution for=pb-ujszabaly
Az első kérés a meglévő állapotok **helyett** ad újat: 95 fölött már nem `KRITIKUS` az eredmény. Ezért új ág lesz, és a legszigorúbb feltételként a lánc elejére kerül. Ha a 90-es ág után állna, soha nem futna le.

A második **mellettük** igaz: az állapot is megjelenik, és az üzenet is. Ezért a lánc után egy külön `if` jön, amely a kész állapotot kérdezi. Az `allapot != "OK"` azért jobb, mint a három rossz állapot felsorolása, mert egy holnap érkező ötödik állapotnál sem kell hozzányúlni.

A próbák: 94, 95 és 96 az új határhoz, 79 és 80 éles géppel az üzenethez, és egy nem éles gép magas foglaltsággal.
:::

## A gyakorlatban

:::practice id=pr-plugin kind=sysadmin
**Monitorozó plugin állapota.** A Nagios-kompatibilis felügyeleti rendszerek (Icinga, Naemon, Zabbix-integrációk) apró ellenőrző programokat, úgynevezett pluginokat futtatnak, és a plugin **visszatérési kódjából** döntik el a szolgáltatás állapotát: 0 = OK, 1 = WARNING, 2 = CRITICAL, 3 = UNKNOWN. A plugin a küszöböket paraméterként kapja (figyelmeztetési és kritikus szint), és egy sorban ki is írja az állapotot. Az alábbi program ennek a döntésnek a magja; a visszatérési kód tényleges beállítását (`sys.exit`) a [36. fejezet](chapter:P13a) mutatja meg.
:::

:::claim id=c-plugin-codes
A Nagios bővítmények fejlesztési irányelvei szerint a plugin visszatérési kódja 0 (OK), 1 (Warning), 2 (Critical) vagy 3 (Unknown), és az állapotot mindig a visszatérési kód határozza meg.
:::

```python id=ex11 level=3 vary="szazalek:60:100:0.1"
nev = "web01"
szazalek = 91.3
figyelmeztetes = 80
kritikus = 90
if szazalek >= kritikus:
    allapot = "CRITICAL"
    kod = 2
elif szazalek >= figyelmeztetes:
    allapot = "WARNING"
    kod = 1
else:
    allapot = "OK"
    kod = 0
print(f"DISK {allapot} - {nev}: {szazalek:.1f}% foglalt")
print("Visszatérési kód:", kod)
```

```output for=ex11
DISK CRITICAL - web01: 91.3% foglalt
Visszatérési kód: 2
```

:::explain for=ex11
- L1-2: A mérés adatai. Egy valódi plugin ezeket a rendszertől kérdezi le.
- L3-4: A küszöbök nevet kaptak, és a döntésben már csak a nevük szerepel. Ha a 80-ból 75 lesz, egyetlen helyen kell átírni.
- L5-7: A súlyosabb állapot áll elöl, mert az első igaz ágnál megáll a keresés. Az ág két összetartozó értéket állít be, hogy a szöveg és a kód soha ne térjen el egymástól.
- L8-10: Ide csak a kritikus szint alatti értékek jutnak, ezért elég az alsó határt megkérdezni.
- L11-13: Az `else` miatt az `allapot` és a `kod` minden esetben kap értéket. Nélküle egy 50%-os lemeznél a kiírás `NameError`-ral állna le.
- L14-15: A kiírás a döntés után, egy helyen áll. Az ágakban így nincs ismétlődő `print`.
:::

:::practice id=pr-jelszo kind=enterprise
**Jelszószabályzat ellenőrzése.** Egy szervezet jelszószabályzata megadja a minimális hosszt, és előírhatja, hogy a jelszóban ne szerepeljen a felhasználónév. Egy önkiszolgáló jelszócsere-felület ezeket a szabályokat a mentés előtt ellenőrzi, és pontosan megmondja, melyik nem teljesült, ahelyett hogy csak annyit írna: „nem megfelelő jelszó”. A szabályok itt csak példák; a valódi követelményt a szervezet szabályzata adja meg. Egy jelszót a gyakorlatban soha nem írunk ki és nem tárolunk olvasható formában.
:::

```python id=ex12 level=3 vary="jelszo:Tavasz-2026!kovacs.anna|tavasz|Tavasz-2026-eleje"
felhasznalo = "kovacs.anna"
jelszo = "Tavasz-2026!kovacs.anna"
hossz_ok = len(jelszo) >= 12
van_kis = jelszo.upper() != jelszo
van_nagy = jelszo.lower() != jelszo
nev_nelkul = felhasznalo not in jelszo.lower()
if hossz_ok and van_kis and van_nagy and nev_nelkul:
    print("A jelszó megfelel a szabályzatnak.")
else:
    print("A jelszó nem felel meg:")
    if not hossz_ok:
        print("- legalább 12 karakter kell")
    if not (van_kis and van_nagy):
        print("- kis- és nagybetű is kell")
    if not nev_nelkul:
        print("- nem tartalmazhatja a felhasználónevet")
```

```output for=ex12
A jelszó nem felel meg:
- nem tartalmazhatja a felhasználónevet
```

:::explain for=ex12
- L1-2: Próbaadat, amely három szabályt teljesít, egyet nem. Így látszik, hogy csak a megsértett szabályról jön üzenet.
- L3: Minden szabály saját, beszédes nevű logikai változót kap, mert kétszer is kell: a végső döntésnél és az üzenetnél.
- L4-5: Ezek a sorok ügyesen kérdeznek. Ha a nagybetűsített változat különbözik az eredetitől, akkor volt benne kisbetű, amit át lehetett írni; a kisbetűsítéssel ugyanígy derül ki a nagybetű.
- L6: A jelszó kisbetűs másolatában keresünk, hogy a `Kovacs.Anna` se csússzon át. A felhasználónév itt eleve kisbetűs.
- L7-8: A jelszó akkor jó, ha minden szabály teljesül, ezért `and` köti össze őket. A jó nevek miatt a feltétel felolvasható.
- L9-10: Az `else` ágba akkor jutunk, ha legalább egy szabály sérült; hogy melyik, az még nem derült ki.
- L11-16: Három külön `if`, nem `elif`. Egyszerre több szabály is sérülhet, és bosszantó volna, ha a felhasználó mindig csak a következő hibáról értesülne. A `not (van_kis and van_nagy)` akkor igaz, ha a kettő közül legalább az egyik hiányzik.
:::

:::alternatives id=alt-dontes
| Megoldás | Példa | Előny | Hátrány | Mikor válaszd |
| --- | --- | --- | --- | --- |
| `if`–`elif`–`else` | állapot küszöbök szerint | bármilyen feltétel, bármennyi ág | hosszabb; a sorrend számít | az esetek kizárják egymást |
| Több külön `if` | jelszószabályok | minden teljesülő ág lefut | nem kizárólagos; könnyű elrontani, ha kizárólagosnak szántad | egyszerre több eset is igaz lehet, és mindet kezelni kell |
| Feltételes kifejezés | `"OK" if ok else "HIBA"` | egy sor, kifejezésként bárhol állhat | csak két eset | érték kiválasztása két lehetőség közül |
| Alapérték `or`-ral | `nev or "ISMERETLEN"` | nagyon rövid | a nullát is cseréli, akkor is, ha érvényes adat | hiányzó szöveg helyettesítése |
| Szótár ([7. fejezet](chapter:P7)) | állapotkód → szöveg | sok fix párosnál átlátható, adatként tárolható | tartományokra nem jó | rögzített értékek leképezése |
| `match` ([36. fejezet](chapter:P13a)) | parancsnév szerinti elágazás | mintákra, szerkezetekre | tartományokra nem kényelmes | sok konkrét érték vagy szerkezet szerinti elágazás |
:::

:::misconception id=m-egyenlo
**Tévhit:** Az `if szazalek = 90:` megvizsgálja, hogy a foglaltság 90-e. **Valójában:** az egy egyenlőségjel értékadás, a feltételben `SyntaxError`. Az összehasonlítás a dupla egyenlőségjel: `if szazalek == 90:`. **Miért fontos:** több más nyelvben ugyanez hibaüzenet nélkül lefut, és felülírja a változót; a Python legalább jelzi.
:::

:::misconception id=m-or-szoveg
**Tévhit:** Az `if allapot == "FIGYELEM" or "KRITIKUS":` azt jelenti, hogy az állapot a kettő valamelyike. **Valójában:** a Python így olvassa: `(allapot == "FIGYELEM") or "KRITIKUS"`. A jobb oldal egy nem üres szöveg, amely mindig igaz, ezért a feltétel **mindig** teljesül. Helyesen: `allapot == "FIGYELEM" or allapot == "KRITIKUS"`. **Miért fontos:** nincs hibaüzenet; a program minden esetben riaszt, és egy idő után senki nem figyel rá.
:::

:::misconception id=m-sorrend
**Tévhit:** Az `elif` ágak sorrendje mindegy, a Python megkeresi a legjobban illőt. **Valójában:** az első igaz feltétel ága fut le, a többit meg sem vizsgálja. Ha a `szazalek >= 80` áll elöl, a 95%-ra is az fut le, és a kritikus ág soha nem kerül sorra. **Miért fontos:** egy 50%-os próba mindkét sorrendben „jó”; a hiba csak olyan értékkel látszik, amelyre több feltétel is igaz.
:::

:::misconception id=m-float-egyenlo
**Tévhit:** Ha két számításnak papíron ugyanaz az eredménye, a `==` igazat ad. **Valójában:** a legtöbb tört szám kettes számrendszerben csak kerekítve tárolható, ezért a `0.1 + 0.2 == 0.3` hamis. Tört számoknál küszöböt vizsgálj (`>=`, `<`), vagy tűréssel hasonlíts: `abs(a - b) < 0.000001`. **Miért fontos:** egy pontos egyenlőségre épülő feltétel egyes adatoknál teljesül, másoknál nem, és a hibát nehéz előidézni.
:::

## Feladatok

:::worked id=mo-kuszob
**A feladat** Egy lemezfigyelő a lemez méretét és a foglalt helyet GB-ban kéri be, és állapotot ír ki: legalább 90%-nál KRITIKUS, legalább 80%-nál FIGYELEM, alatta OK. A bemenet hibás is lehet: szöveg szám helyett, 0 méretű lemez, vagy a méretnél több foglalt hely. Ilyenkor a program ne álljon le hibával, hanem írja ki, mi a baj. Bemenet: két sor. Kimenet: egy sor.

**Terv** *Egy eset kézzel.* A lemez 500 GB, ebből 475 foglalt. 475 / 500 = 0,95, vagyis 95%. Ez legalább 90, tehát KRITIKUS. Mit csináltunk? Osztottunk, százzal szoroztunk, aztán összehasonlítottunk. Ez a program közepe. Most jön a kérdés, hogy mi ronthatja el: mi van, ha a 475 helyén „sok” áll, ha az 500 helyén 0, vagy ha a foglalt a több?

Ebből három eldöntendő kérdés marad.

*Hány eset van, és kizárják-e egymást?* Hat: három állapot és háromféle hibás bemenet. Mindig pontosan egy üzenet kell, tehát egyetlen lánc.

*Mi a sorrend?* Az `int` csak számjegyekre biztonságos, az osztás csak nem nulla méretre. Ezért előbb az jön, hogy szám-e, aztán hogy nulla-e, aztán hogy a foglalt hely nem több-e a méretnél, és legvégül a számítás. Minden ellenőrzés megalapozza a következőt.

*Mivel próbáljuk ki?* A küszöböknél 79, 80, 89, 90%, a hibás bemenetekből egy-egy. Ezt most írjuk le, amíg még nem tudjuk, a kód mit fog csinálni.

A lépések magyarul:

```plan
kérd be a méretet és a foglalt helyet, szövegként
ha valamelyik nem egész szám:
    írd ki: egész számként add meg
különben ha a méret 0:
    írd ki: a méret nem lehet 0
különben ha a foglalt több a méretnél:
    írd ki: nagyobb, mint a lemez
különben:
    számold ki a százalékot
    döntsd el az állapotot
    írd ki a százalékot és az állapotot
```

A „döntsd el az állapotot” még nem egyetlen teendő, hanem külön kis feladat. Az ilyen sort nyugodtan hagyd így, és dolgozd ki elsőként, magában: így egyszerre csak egy dologra kell figyelni.

**Megvalósítás** Az állapot első változata, egy 95%-os próbával:

```python id=ex13 level=3 flow=open vary="szazalek:60:100:2.5"
szazalek = 95.0
if szazalek >= 80:
    print("FIGYELEM")
elif szazalek >= 90:
    print("KRITIKUS")
else:
    print("OK")
```

```output for=ex13
FIGYELEM
```

A 95%-ra KRITIKUS kellene. Kövessük a Python útját: a `95.0 >= 80` igaz, tehát az első ág fut le, és a keresés megáll. Húzd végig a csúszkát 60-tól 100-ig: a KRITIKUS ág **soha** nem fut le. Egy 50%-os vagy 85%-os próba ezt nem mutatta volna ki. A javítás: a szigorúbb feltétel kerül előre. A teljes program, a terv sorrendjében:

```python id=ex14 level=3
meret_sz = input("Lemez mérete (GB): ").strip()
foglalt_sz = input("Foglalt hely (GB): ").strip()
if not meret_sz.isdecimal() or not foglalt_sz.isdecimal():
    print("Hiba: a méreteket egész számként add meg.")
elif int(meret_sz) == 0:
    print("Hiba: a lemez mérete nem lehet 0.")
elif int(foglalt_sz) > int(meret_sz):
    print("Hiba: a foglalt hely nagyobb, mint a lemez.")
else:
    szazalek = int(foglalt_sz) / int(meret_sz) * 100
    if szazalek >= 90:
        allapot = "KRITIKUS"
    elif szazalek >= 80:
        allapot = "FIGYELEM"
    else:
        allapot = "OK"
    print(f"Foglaltság: {szazalek:.1f}% - {allapot}")
```

```stdin for=ex14
500
475
```

```output for=ex14
Lemez mérete (GB): Foglalt hely (GB): Foglaltság: 95.0% - KRITIKUS
```

**Ellenőrzés** Az előre leírt próbák, 100 GB-os lemezzel, kézzel is számolható adatokkal: 79 → OK, 80 → FIGYELEM, 89 → FIGYELEM, 90 → KRITIKUS. A hibás bemenetek: `500 GB` → „egész számként add meg”, `0` méret → „nem lehet 0”, 100 és 120 → „nagyobb, mint a lemez”. Egyik sem okoz leállást, mert az `int` és az osztás csak az ellenőrzések után fut le.

Egy korlát: az `isdecimal` a tört számot (`499.5`) is elutasítja. Itt ez rendben van, mert a program egész GB-ot kér, és ezt meg is mondja.

*Lehetne másképp?* Külön `if`-ekkel, ahogy egy űrlapnál, egyszerre több hibát is felsorolhatnánk. Itt ez rosszabb volna: ha a méret nem szám, értelmetlen azt is megkérdezni, hogy nagyobb-e nála a foglalt hely. Ahol az egyik kérdés csak a másik után tehető fel, ott lánc kell.

Három szokás, amelyet innen érdemes elvinni: a szigorúbb feltétel kerül előre; előbb ellenőrizz, aztán számolj; a próbákat a kód előtt válaszd ki.
:::

:::explain for=ex13
- L1: Olyan próbaérték, amelyre mindkét küszöb feltétele igaz. Éppen az ilyen érték árulja el a sorrend hibáját.
- L2-3: Ez a tágabb feltétel; mivel elöl áll, minden 80 fölötti értéket elkap, a 95-öt is.
- L4-5: Halott kód: ide csak 80 alatti szám juthatna el, az viszont 90-nél sem lehet nagyobb.
- L6-7: Az `else` ág jól működik, ezért egy 50%-os próba azt a hamis benyomást kelti, hogy minden rendben.
:::

:::explain for=ex14
- L1-2: Szándékosan szövegként marad mindkét válasz. Ha itt rögtön `int` állna, egy elgépelt betű már a beolvasásnál leállítaná a programot, és nem lenne mit ellenőrizni.
- L3-4: Az első kapu: ha bármelyik nem csak számjegyből áll, nem lehet vele számolni. Az `or` miatt egyetlen hibás szöveg is elég.
- L5-6: Ide csak számjegyekből álló szövegek jutnak, ezért az `int` biztonságos. A 0 méretet az osztás előtt kell kizárni.
- L7-8: Ez a szám már használható volna, de értelmetlen: egy lemezen nem lehet több adat, mint amekkora.
- L9-10: Minden ellenőrzés átment, tehát most szabad számolni. Az `else` minden sora ennek a behúzásnak a szintjén marad.
- L11-16: A beágyazott döntés az állapotot csak kiválasztja, nem írja ki, így a kiírás egyszer szerepel.
- L17: A közös kiírás a belső döntés után áll, de még az `else` ágán belül: hibás bemenetnél nem futhat le.
:::

:::exercise id=gy-gepnev objective=o4 kind=modify ladder=guided check=gy_gepnev
**A gépnév pont nélkül is.** A [2. fejezet](chapter:P2) gépnévbontó programja pontot tartalmazó névre jó, a `web01` névre viszont a `web0` rövid nevet adja: a `find` −1-et ad vissza, és a szelet az utolsó karakter előtt áll meg. Egészítsd ki egy döntéssel. A lépések:

1. futtasd a kiinduló programot a `web01` bemenettel, és nézd meg a hibás eredményt;
2. vizsgáld meg az `in` operátorral, hogy van-e pont a `nev` szövegben;
3. ha van, a `rovid` és a `tartomany` úgy készüljön, mint eddig;
4. ha nincs, a `rovid` legyen maga a `nev`, a `tartomany` pedig a `(nincs)` szöveg;
5. a két kiírás mindkét esetben fusson le.

Próbáld ki a `Web01.Example.COM` és a `web01` bemenettel is.
:::

```python starter=gy-gepnev
nyers = input("Gépnév: ")
nev = nyers.strip().lower()

pont = nev.find(".")
rovid = nev[:pont]
tartomany = nev[pont + 1:]

print(f"Rövid név: {rovid}")
print(f"Tartomány: {tartomany}")
```

```python solves=gy-gepnev
nyers = input("Gépnév: ")
nev = nyers.strip().lower()
if "." in nev:
    pont = nev.find(".")
    rovid = nev[:pont]
    tartomany = nev[pont + 1:]
else:
    rovid = nev
    tartomany = "(nincs)"
print(f"Rövid név: {rovid}")
print(f"Tartomány: {tartomany}")
```

:::hint for=gy-gepnev level=1
Melyik sorok érvényesek csak akkor, ha van pont? Azok kerülnek az `if` ágába, négy szóközzel beljebb. Mi az, amit mindkét esetben el kell végezni?
:::

:::hint for=gy-gepnev level=2
A feltétel: `if "." in nev:`, alatta behúzva a három meglévő sor. Az `else:` ágban `rovid = nev` és `tartomany = "(nincs)"`. A két `print` maradjon behúzás nélkül.
:::

:::solution for=gy-gepnev
A meglévő számítás jó, csak van egy eset, amikor nem szabad elvégezni. Ezért nem a szeletelést kell átírni, hanem egy kérdést tenni elé: van-e egyáltalán pont? Az `else` ágban a két név más úton kap értéket, de mindkét ág ugyanazt a kettőt állítja be, így a kiírásnak nem kell tudnia, melyik futott le.

Tipikus hibák:

- a két `print` is be van húzva: pont nélküli névnél ekkor nem jelenik meg semmi;
- a feltétel fordított (`if "." not in nev:` a szétbontással): éppen a pont nélküli név kerül a szétbontáshoz;
- a `find` eredményét vizsgálod `if pont > 0:` alakban. Ez a −1-et kiszűri, de a `.local` alakú nevet is, ahol a pont a 0. indexen áll. Az `in` pontosan azt kérdezi, amit tudni szeretnél.
:::

:::exercise id=gy-riasztas objective="o2 o5" kind=debug ladder=independent check=gy_riasztas
**Hibás riasztó.** Az alábbi program bekéri a lemez foglaltságát (egész százalék), kiírja az állapotot (90-től KRITIKUS, 80-tól FIGYELEM, alatta OK), és ha az állapot nem OK, értesítést küld (itt: kiír egy sort). Az ügyeletes két dologra panaszkodik: 95%-nál csak FIGYELEM jön, és minden gépről kap értesítést, a rendben lévőkről is.

Mielőtt átírnál valamit, írd fel, milyen bemenetekkel próbálod ki, és mit vársz mindegyikre. A változónevek (`szazalek`, `allapot`) és a kiírt szövegek maradjanak.
:::

```python starter=gy-riasztas
szazalek = int(input("Foglaltság (%): "))
if szazalek >= 80:
    allapot = "FIGYELEM"
elif szazalek >= 90:
    allapot = "KRITIKUS"
else:
    allapot = "OK"
print(f"Állapot: {allapot}")
if allapot == "FIGYELEM" or "KRITIKUS":
    print("Értesítés küldése az ügyeletesnek.")
```

```python solves=gy-riasztas
szazalek = int(input("Foglaltság (%): "))
if szazalek >= 90:
    allapot = "KRITIKUS"
elif szazalek >= 80:
    allapot = "FIGYELEM"
else:
    allapot = "OK"
print(f"Állapot: {allapot}")
if allapot == "FIGYELEM" or allapot == "KRITIKUS":
    print("Értesítés küldése az ügyeletesnek.")
```

:::hint for=gy-riasztas level=1
Kövesd végig kézzel a 95-öt: melyik feltétel igaz rá elsőként, és megnézi-e a Python utána a többit? A második panaszhoz: helyettesítsd be az `"OK"` állapotot az utolsó feltételbe. Mi marad az `or` két oldalán?
:::

:::hint for=gy-riasztas level=2
Cseréld meg a két küszöböt: a szigorúbb kerüljön előre. Az `or` mindkét oldalára teljes összehasonlítás kell: `allapot == … or allapot == …`.
:::

:::solution for=gy-riasztas
A két panasz két külön hiba, ezért egyenként haladunk: tünet, feltevés, ellenőrzés, javítás.

**95%-ra FIGYELEM.** Feltevés: rossz a feltételek sorrendje. Ellenőrzés: a 95 már a `>= 80` kérdésre igaz, és a lánc ott megáll. A `>= 90` ág semmilyen számra nem futhat le. Javítás: a két feltétel cseréje.

**50%-ra is értesítés.** Feltevés: a feltétel mindig igaz. Ellenőrzés behelyettesítéssel: `("OK" == "FIGYELEM") or "KRITIKUS"`, vagyis `False or "KRITIKUS"`. Az eredmény a `"KRITIKUS"` szöveg, amely nem üres, tehát igaz. Javítás: mindkét oldalon teljes kérdés kell.

Van egy rövidebb út is: `if allapot != "OK":`. Ez azt mondja ki, amit az ügyeletes szeretne: minden szóljon, ami nincs rendben. Ha később új állapot jön (például ISMERETLEN), arról is küld értesítést. Hogy ez előny vagy hátrány, azt a feladat dönti el, nem a kód hossza.

Mindkét hiba csendes, és egy 85%-os próbán a hibás program jónak látszik. A 90 és egy rendben lévő eset (50) buktatja le őket.
:::

:::exercise id=gy-feltoltes objective="o3 o4" kind=program ladder=independent check=gy_feltoltes
**Feltöltés előtti ellenőrzés.** Egy belső fájlmegosztó csak olyan fájlt fogad el, amelynek

- a nevében nincs szóköz;
- a neve `.zip`-re végződik (a `.ZIP` is jó);
- a mérete legalább 1 és legfeljebb 500 MB, egész számként megadva.

A program kérje be a fájl nevét, majd a méretét. Ha minden rendben, ezt írja ki: `Feltölthető.` Ha nem, sorolja fel az **összes** hibát, hogy a feltöltő egyszerre kijavíthassa őket, hibánként egy sorban:

- `- szóköz van a névben`
- `- nem zip fájl`
- `- hibás méret`

A név és a méret szélén lévő szóközök nem számítanak hibának. Kezdj a tervvel: hány sor jelenhet meg egyszerre, és honnan fogja tudni a program a végén, hogy volt-e hiba?
:::

```python starter=gy-feltoltes
nev = input("Fájlnév: ")
meret = input("Méret (MB): ")
```

```python solves=gy-feltoltes
nev = input("Fájlnév: ").strip()
meret = input("Méret (MB): ").strip()
van_szokoz = " " in nev
nem_zip = not nev.lower().endswith(".zip")
rossz_meret = not meret.isdecimal() or not 1 <= int(meret) <= 500
if van_szokoz:
    print("- szóköz van a névben")
if nem_zip:
    print("- nem zip fájl")
if rossz_meret:
    print("- hibás méret")
if not (van_szokoz or nem_zip or rossz_meret):
    print("Feltölthető.")
```

```python solves=gy-feltoltes alt="Egy jelző változóval"
nev = input("Fájlnév: ").strip()
meret = input("Méret (MB): ").strip()
rendben = True
if " " in nev:
    print("- szóköz van a névben")
    rendben = False
if not nev.lower().endswith(".zip"):
    print("- nem zip fájl")
    rendben = False
if not meret.isdecimal() or not 1 <= int(meret) <= 500:
    print("- hibás méret")
    rendben = False
if rendben:
    print("Feltölthető.")
```

:::hint for=gy-feltoltes level=1
Egy fájl egyszerre több szabályt is megszeghet, és mindegyikről üzenni kell. Melyik szerkezetben fut le több ág is? A „Feltölthető.” sorhoz pedig emlékezni kell arra, volt-e hiba: ezt egy logikai változó is megjegyezheti.
:::

:::hint for=gy-feltoltes level=2
A méretnél előbb az a kérdés, szám-e, és csak utána a tartomány: `not meret.isdecimal() or …`. A végződésről az `endswith` dönt, a kisbetűsített néven. Három külön `if` kell, a végén egy negyedikkel, amely csak hiba nélkül fut le.
:::

:::solution for=gy-feltoltes
Az első döntés a szerkezet. „Az **összes** hibát”: egyszerre több is lehet, tehát külön `if`-ek kellenek. Egy `elif` lánc az elsőnél megállna.

A méret két kérdés egymás után: szám-e, és ha igen, jó tartományba esik-e. Az `or` rövidzára miatt az `int` csak számjegyekre fut le. Az üres szöveg sem számjegy, ezért az is hibás méret.

A végződésnél az `in` csapda volna: a `mentes.zip.txt` nevében benne van a `.zip`, mégsem arra végződik.

**A két megoldás összevetése.** A mintamegoldás előbb megválaszolja a kérdéseket, és csak utána ír ki. Így a szabályok egymás alatt olvashatók, és a válaszokkal mást is lehet kezdeni. Cserébe egy új szabályt két helyre kell beírni: külön `if`-nek, és a végső feltételbe is. Ha az egyik kimarad, a program hibát jelez, és közben azt írja, hogy feltölthető. A másik megoldás egy jelzőt visz végig: `True`-ról indul, és minden hiba hamisra állítja. Itt egy új szabály egyetlen helyre kerül, ezért sok szabálynál ez a biztonságosabb.
:::

:::exercise id=gy-mentesnap objective="o2 o4" kind=program ladder=independent recalls="P1.o2" check=gy_mentesnap
**Melyik mentés készül ma?** Egy mentőrendszer a telepítés napjától számolja a napokat; a telepítés napja az 1. Hetente egyszer, a 7., a 14., a 21. napon és így tovább, **teljes** mentés készül, a többi napon csak a változások. A program kérje be a nap sorszámát, és írja ki, mi a teendő:

- a teljes mentés napján: `Teljes mentés.`
- más napon a hátralévő napok számával: `Változások mentése, 3 nap a teljes mentésig.`
- ha a bemenet nem egész szám, vagy 0: `Hibás sorszám.`

A rendszer évekig fut, tehát a 2100. napra is jól kell felelnie. Számold ki kézzel a 11. napot, mielőtt programot írsz.
:::

```python starter=gy-mentesnap
nap_sz = input("Hányadik nap? ").strip()
```

```python solves=gy-mentesnap
nap_sz = input("Hányadik nap? ").strip()
if not nap_sz.isdecimal() or int(nap_sz) == 0:
    print("Hibás sorszám.")
elif int(nap_sz) % 7 == 0:
    print("Teljes mentés.")
else:
    hatra = 7 - int(nap_sz) % 7
    print(f"Változások mentése, {hatra} nap a teljes mentésig.")
```

:::hint for=gy-mentesnap level=1
Írd fel egymás alá a 7-et, a 14-et, a 21-et, és melléjük a 11-et. Mi igaz az első háromra, ami a 11-re nem? Oszd el mindegyiket héttel. Ha nem jut eszébe a művelet, amely ezt megmondja, az [1. fejezet](chapter:P1) percekből órát számoló példáiban megtalálod.
:::

:::hint for=gy-mentesnap level=2
A `% 7` maradéka 0 a teljes mentés napján. A 11. napon a maradék 4, vagyis ennyi nap telt el az utolsó óta; a hátralévő napok száma ennek a hétre kiegészítő párja. A 0-t külön kell kizárni, mert annak is 0 a maradéka.
:::

:::solution for=gy-mentesnap
A felsorolás (7, 14, 21, „és így tovább”) szabályt rejt: ezek a héttel osztható számok. A 11 kézzel: 11-ben egyszer van meg a 7, marad 4. Négy nap telt el a teljes mentés óta, tehát három van hátra. A művelet a maradék, és ugyanaz a szám két kérdésre is felel: nulla-e, és ha nem, mennyi hiányzik hétig.

Az ellenőrzés elöl áll, mert az `int` csak számjegyekre biztonságos. A 0 külön eset: `0 % 7` is 0, ezért a program nélküle teljes mentést jelentene egy olyan napra, amely nem létezik. Ezt a hibát csak az találja meg, aki kipróbálja a 0-t.

Tipikus hibák: `nap == 7 or nap == 14 or nap == 21` (a 28. napon elromlik); a maradék kiírása a hátralévő napok helyett (a 11. napon 4 jelenik meg 3 helyett, a 8. napon 1 a 6 helyett). Próbának jó a 6, 7 és 8, a 28, a 0 és egy szöveg.
:::

:::exercise id=gy-port objective="o2 o5" kind=program ladder=transfer check=gy_port
**Portszám besorolása.** Egy tűzfalszabály-ellenőrző a megadott portszámot három tartományba sorolja: 0–1023 rendszerport, 1024–49151 regisztrált port, 49152–65535 dinamikus port. A program kérjen be egy portszámot, és írja ki a kategóriáját: `Kategória: rendszerport`, `Kategória: regisztrált port` vagy `Kategória: dinamikus port`. Ha a bemenet nem szám (például `https` vagy `-1`), vagy 65535-nél nagyobb, a kategória `érvénytelen` legyen. A kategória a `kategoria` változóba kerüljön.

Ilyen feladatot a fejezet nem mutatott meg. A tervedben szerepeljen, melyik kérdés jön elsőnek, és melyik hét számmal próbálod ki.
:::

```python starter=gy-port
port_sz = input("Port: ").strip()
```

```python solves=gy-port
port_sz = input("Port: ").strip()
if not port_sz.isdecimal():
    kategoria = "érvénytelen"
elif int(port_sz) <= 1023:
    kategoria = "rendszerport"
elif int(port_sz) <= 49151:
    kategoria = "regisztrált port"
elif int(port_sz) <= 65535:
    kategoria = "dinamikus port"
else:
    kategoria = "érvénytelen"
print(f"Kategória: {kategoria}")
```

```python solves=gy-port alt="Mindkét határ kiírva"
port_sz = input("Port: ").strip()
port = int(port_sz) if port_sz.isdecimal() else -1
if 0 <= port <= 1023:
    kategoria = "rendszerport"
elif 1024 <= port <= 49151:
    kategoria = "regisztrált port"
elif 49152 <= port <= 65535:
    kategoria = "dinamikus port"
else:
    kategoria = "érvénytelen"
print(f"Kategória: {kategoria}")
```

:::hint for=gy-port level=1
A lemezfigyelő kidolgozott feladata hasonlít rá: ott is előbb derült ki, hogy a szöveg szám-e, és csak utána jöttek a sávok. Most a kisebb határtól haladhatsz a nagyobb felé. Mit tudsz már a számról, amikor a második feltételhez érsz?
:::

:::hint for=gy-port level=2
`if not port_sz.isdecimal():` → érvénytelen. Utána `elif int(port_sz) <= 1023:`, `elif int(port_sz) <= 49151:`, `elif int(port_sz) <= 65535:`, végül `else:` → érvénytelen.
:::

:::solution for=gy-port
A bemenet szöveg, és nem biztos, hogy szám; ezért az első kérdés az `isdecimal`. A mínuszjelet ez sem fogadja el, így a `-1` is itt esik ki. A három tartomány egymás után következik, ezért elég a felső határokat kérdezni, növekvő sorrendben: ami túljutott az 1023-on, az legalább 1024.

A hét próba a tartományok szélei: 0, 1023, 1024, 49151, 49152, 65535, 65536. Ezekhez jön a `https`, a `-1` és az üres sor.

**A két megoldás összevetése.** A második megoldás második sorát a [12. példa](example:ex18) bontja ki lépésekre: számnál a szám, minden másnál −1.

Az első rövidebb, és egy határ csak egyszer szerepel benne. Az ágai viszont egymásra épülnek: ha valaki felcseréli őket, csendben elromlik. A másodikban minden ág önmagában is igaz mondat, a sorrend nem számít, és egy ellenőr könnyebben összeveti a szabvánnyal. Itt az a veszély, hogy az egyik határt átírják, a párját nem, és rés marad a két sáv között. A −1 azért jó jelzés, mert egyik sávba sem esik bele.

Tipikus hibák: a `< 1023` (az 1023 rossz sávba kerül); a hiányzó `isdecimal` (a `https`-re `ValueError` jön); a hiányzó felső határ (a 70000 dinamikus port lesz). A tartományokat az RFC 6335 rögzíti; egy port „rendszerport” volta csak arról szól, ki osztja ki, a biztonságáról nem mond semmit.
:::

:::claim id=c-port-ranges
Az RFC 6335 szerint a portszámok három tartománya: a rendszerportok (jól ismert portok) 0–1023, a felhasználói (regisztrált) portok 1024–49151, a dinamikus (privát vagy ideiglenes) portok 49152–65535.
:::

:::exercise id=gy-protokoll objective="o2 o4" kind=program ladder=transfer follows=gy-port check=gy_protokoll
**Megváltozott a kérés: protokoll is van.** Kiderült, hogy a tűzfalszabályokban a port így szerepel: `443/tcp` vagy `53/UDP`. Alakítsd tovább a portbesoroló programodat:

- a `/` előtti rész a portszám, a mögötte álló a protokoll; a protokoll kis- és nagybetűvel is jöhet;
- ha nincs `/`, a protokoll `tcp`;
- érvényes adatnál a protokoll is megjelenik, kisbetűvel: `Kategória: rendszerport (tcp)`;
- ha a portszám érvénytelen, vagy a protokoll nem `tcp` és nem `udp`: `Kategória: érvénytelen`.

Mielőtt a kódhoz nyúlsz, döntsd el: melyik része maradhat változatlan, és hol kell az új rész?
:::

```python solves=gy-protokoll
bemenet = input("Port: ").strip().lower()
if "/" in bemenet:
    per = bemenet.find("/")
    port_sz = bemenet[:per]
    protokoll = bemenet[per + 1:]
else:
    port_sz = bemenet
    protokoll = "tcp"

if not port_sz.isdecimal():
    kategoria = "érvénytelen"
elif protokoll != "tcp" and protokoll != "udp":
    kategoria = "érvénytelen"
elif int(port_sz) <= 1023:
    kategoria = "rendszerport"
elif int(port_sz) <= 49151:
    kategoria = "regisztrált port"
elif int(port_sz) <= 65535:
    kategoria = "dinamikus port"
else:
    kategoria = "érvénytelen"

if kategoria == "érvénytelen":
    print("Kategória: érvénytelen")
else:
    print(f"Kategória: {kategoria} ({protokoll})")
```

:::hint for=gy-protokoll level=1
A sávok nem változtak, csak a portszám érkezik máshogy. Ha a besorolás **előtt** előállítod ugyanazt a `port_sz` változót, amellyel eddig dolgoztál, a besorolás maradhat. Szövegszétvágást a gépnévnél láttál.
:::

:::hint for=gy-protokoll level=2
`if "/" in bemenet:` alatt a `find` megadja a jel helyét, két szelet a két részt; az `else` ágban a protokoll `"tcp"`. A nem jó protokoll: `protokoll != "tcp" and protokoll != "udp"`. A végén a kiírás attól függ, érvénytelen-e a kategória.
:::

:::solution for=gy-protokoll
A jó kérdés nem az, mit kell újraírni, hanem az, mi maradhat. A sávok ugyanazok, tehát a besorolás marad. Változott a bemenet alakja, ezért **elé** kerül egy szétvágás, amely ugyanazt a `port_sz` nevet állítja elő. És változott a kimenet, ezért a végén a kiírás is dönt. Így a program három részből áll: szétvágás, besorolás, kiírás, és a középsőhöz alig kellett nyúlni.

A szétvágás ugyanaz a minta, mint a gépnévnél: `in`, `find`, két szelet, és az `else` ágban az alapérték. A feladat nem mondta, hogy ez kell; az árulta el, hogy egy szövegben egy jel választ el két részt.

A protokoll feltételénél sokan `or`-t írnak: `protokoll != "tcp" or protokoll != "udp"`. Ez mindig igaz, mert egy szöveg nem lehet egyszerre mindkettő. Helyettesíts be `"tcp"`-t: `False or True`. A „se nem ez, se nem az” kifejezés `and`.

Végül ellenőrizd, hogy a régi esetek is működnek: a sima `443` továbbra is rendszerport, csak most `(tcp)` áll mögötte.
:::

## Ellenőrző kérdések

:::check id=k-egyenlo objective=o1
Melyik vizsgálja meg helyesen, hogy a `port` értéke 443-e?

- [ ] `if port = 443:`
  Az egy egyenlőségjel értékadás; feltételben `SyntaxError`.
- [x] `if port == 443:`
  A dupla egyenlőségjel az összehasonlítás.
- [ ] `if port == "443":`
  A szám és a szöveg akkor sem egyenlő, ha ugyanúgy néz ki.
:::

:::solution for=k-egyenlo
`if port == 443:`.

Az `=` értéket ad, a `==` összehasonlít. A `443` és a `"443"` különböző típusú, ezért nem egyenlők; a beolvasott szöveget előbb `int`-tel számmá kell alakítani.
:::

:::check id=k-szoveg-szam objective=o1
Mi a `"100" < "20"` értéke?

- [x] `True`
  A szövegeket karakterenként hasonlítja: az `"1"` kisebb a `"2"`-nél.
- [ ] `False`
  Ez a számok összehasonlításának eredménye volna.
- [ ] `TypeError` hibát ad.
  Két szöveg összehasonlítható; hibát a szöveg és a szám `<` összehasonlítása adna.
:::

:::solution for=k-szoveg-szam
`True`.

Két szöveget a Python karakterenként hasonlít össze, és az első különböző karakter dönt: az `"1"` kódja kisebb a `"2"`-énél. Számként (`int("100") < int("20")`) az eredmény `False`.
:::

:::check id=k-elif objective=o2
Mit ír ki ez a program, ha `x = 75`?

```python runnable=false
if x >= 50:
    print("A")
elif x >= 70:
    print("B")
else:
    print("C")
```

- [x] `A`
  Az első igaz feltétel a `>= 50`; a többit meg sem vizsgálja.
- [ ] `B`
  A 75 a `>= 70` feltételnek is megfelel, de az csak akkor kerülne sorra, ha az első hamis lenne.
- [ ] `A` és `B`
  Egy `if`–`elif`–`else` láncból legfeljebb egy ág fut le.
:::

:::solution for=k-elif
`A`.

Az `if` sorban értékeli ki a feltételeket, és az első igaz ágát hajtja végre. A 75 legalább 50, ezért az első ág fut le, a `>= 70` vizsgálatra már nem kerül sor.
:::

:::check id=k-valaszt-szerkezet objective=o2 kind=choose
Egy program egy kitöltött űrlapot ellenőriz. Ha a felhasználó több mezőt is hibásan töltött ki, mindegyikről külön üzenetet kell kapnia. Mivel oldod meg?

- [x] Mezőnként egy külön `if`.
  Mindegyik kérdés a többitől függetlenül kerül sorra, így több üzenet is megjelenhet.
- [ ] Egy `if`–`elif` lánc, mezőnként egy ággal.
  Az első hibánál megállna, a többiről a felhasználó nem értesülne.
- [ ] Egyetlen `if`, amelyben `or` köti össze a feltételeket.
  Annyit tudna, hogy valahol hiba van, azt nem, hogy hol.
- [ ] Egy feltételes kifejezés.
  Egyetlen értéket választ ki kettő közül.
:::

:::solution for=k-valaszt-szerkezet
Mezőnként egy külön `if`.

A döntő szó a „mindegyikről”: egyszerre több eset is igaz lehet. Lánc akkor kell, ha az esetek kizárják egymást, például ha minden űrlap pontosan egy állapotot kap.
:::

:::check id=k-ifexp objective=o2
Mi lesz az `allapot` értéke: `allapot = "OK" if hibak == 0 else "HIBA"`, ha `hibak = 3`?

- [ ] `"OK"`
  Ez akkor volna, ha a feltétel igaz lenne.
- [x] `"HIBA"`
  A `hibak == 0` hamis, ezért az `else` utáni érték.
- [ ] `False`
  A feltételes kifejezés az egyik ág értékét adja, nem a feltételét.
:::

:::solution for=k-ifexp
`"HIBA"`.

Az `a if feltétel else b` értéke `a`, ha a feltétel igaz, különben `b`. A 3 nem egyenlő 0-val, ezért a `"HIBA"`.
:::

:::check id=k-and objective=o3
Mi a `meret > 0 and foglalt / meret > 0.9` értéke, ha `meret = 0` és `foglalt = 10`?

- [x] `False`
  Az `and` bal oldala hamis, ezért a jobb oldalt ki sem értékeli.
- [ ] `ZeroDivisionError` hibát ad.
  Az osztás nem fut le, mert az `and` rövidzáras.
- [ ] `True`
  Az `and` csak akkor igaz, ha mindkét oldala igaz.
:::

:::solution for=k-and
`False`.

A rövidzár-kiértékelés miatt az `and` a hamis bal oldalt adja vissza, és a jobb oldali osztás el sem kezdődik. Ezért kerül a védőfeltétel balra.
:::

:::check id=k-or-szoveg objective=o3
Mikor igaz az `allapot == "OK" or "HIBA"` feltétel?

- [ ] Ha az állapot `"OK"` vagy `"HIBA"`.
  A magyar mondat ezt jelentené, de a Python másként olvassa.
- [x] Mindig.
  A jobb oldal a `"HIBA"` szöveg, amely nem üres, ezért igaznak számít.
- [ ] Csak ha az állapot `"OK"`.
  Ha az állapot nem `"OK"`, az `or` a jobb oldalt adja vissza, amely igaz.
:::

:::solution for=k-or-szoveg
Mindig.

A kifejezés `(allapot == "OK") or "HIBA"`. Ha a bal oldal hamis, az eredmény a `"HIBA"` szöveg, amely nem üres, tehát igaz. Helyesen: `allapot == "OK" or allapot == "HIBA"`.
:::

:::check id=k-valaszt-vedo objective=o3 kind=choose
Egy jelentés akkor jelöl meg egy szolgáltatást, ha a hibás kérések aránya 5% fölött van. Éjjel előfordul, hogy egyetlen kérés sem érkezik. Melyik feltétel működik minden éjszaka?

- [x] `keres > 0 and hiba / keres > 0.05`
  Nulla kérésnél a bal oldal hamis, és az osztás elmarad.
- [ ] `hiba / keres > 0.05 and keres > 0`
  Előbb osztana, ezért nulla kérésnél `ZeroDivisionError` jön.
- [ ] `keres > 0 or hiba / keres > 0.05`
  Nulla kérésnél a jobb oldal is sorra kerül, és oszt; egyébként pedig mindig igaz.
:::

:::solution for=k-valaszt-vedo
`keres > 0 and hiba / keres > 0.05`.

A leírásban két jel mutat rá: egy arány (osztás), és egy eset, amikor az osztó nulla. A védőfeltétel balra kerül, és `and` köti össze a kockázatos résszel.
:::

:::check id=k-ures objective=o4
Melyik érték számít hamisnak egy `if` feltételében?

- [ ] `"0"`
  Nem üres szöveg, ezért igaz.
- [ ] `" "`
  Egy szóközből álló szöveg sem üres, ezért igaz.
- [x] `""`
  Az üres szöveg hamis.
:::

:::solution for=k-ures
`""`.

A számok közül a nulla, a szövegek közül az üres szöveg hamis. A `"0"` szöveg, nem szám, és nem üres, ezért igaz. A `" "` sem üres; a `strip()` után lesz belőle üres szöveg.
:::

:::check id=k-in objective=o4
Mi a `"err" in "2026-12-22 ERROR disk full"` értéke?

- [ ] `True`
  A kis- és nagybetű különbözik: a sorban `ERR` áll, nem `err`.
- [x] `False`
  Az `in` betűpontos részszöveget keres.
- [ ] `TypeError` hibát ad.
  Két szövegre az `in` szabályos.
:::

:::solution for=k-in
`False`.

Az `in` részszöveget keres, de a kis- és nagybetű számít. Ha mindegy, előbb egységesíts: `"err" in sor.lower()` igaz.
:::

:::check id=k-valaszt-in objective=o4 kind=choose
Egy webszerver naplójából azok a sorok érdekelnek, amelyek az `/admin` címről szólnak. A cím a sor belsejében áll, soronként más helyen, és csak az számít, hogy szerepel-e. Melyik feltétel jó?

- [x] `"/admin" in sor`
  A sor bármelyik helyén megtalálja.
- [ ] `sor == "/admin"`
  Csak akkor igaz, ha a teljes sor ennyi, és semmi más.
- [ ] `sor.startswith("/admin")`
  Csak a sor elején keresi.
- [ ] `sor.find("/admin")`
  A találat helyét adja, és a −1 (nincs találat) feltételben igaznak számít.
:::

:::solution for=k-valaszt-in
`"/admin" in sor`.

A „szerepel-e” eldöntendő kérdés, és a hely nem számít. A `find` is használható, de csak összehasonlítva: `sor.find("/admin") != -1`. Magában azért csapda, mert a −1 nem nulla, tehát igaz; a 0 (a sor elején van) viszont hamis.
:::

:::check id=k-hatar objective=o5
A szabály: riasztás **90%-tól**. A programban ez áll: `if szazalek > 90:`. Melyik próbaadat mutatja ki a hibát?

- [ ] 50
  Erre a hibás és a helyes program is csendben marad.
- [ ] 95
  Erre mindkettő riaszt.
- [x] 90
  A helyes program riaszt, ez nem.
:::

:::solution for=k-hatar
90.

A `>` és a `>=` kizárólag egyenlőségnél tér el, ezért csak maga a határérték különbözteti meg őket. A jó próbaadat az, amelyre a hibás és a helyes program **mást** ad.
:::

:::check id=k-sorrend-proba objective=o5
Egy program így osztályoz: `if x >= 60:` „közepes”, `elif x >= 85:` „jeles”, `else:` „gyenge”. Melyik próbaadat mutatja ki, hogy rossz a sorrend?

- [ ] 59 és 60
  Ezekre a helyes sorrend is ugyanezt adná: „gyenge” és „közepes”.
- [ ] 70
  A 70 valóban közepes, a hiba nem látszik.
- [x] 85
  „Jeles” kellene, de az első feltétel már igaz rá, ezért „közepes” lesz.
:::

:::solution for=k-sorrend-proba
85.

A sorrend csak olyan értéknél számít, amelyre egyszerre több feltétel is igaz. A 85-re és minden nagyobb számra mindkettő az, a többire legfeljebb egy.
:::


## Vizsgafeladat

:::exam id=v-naplo objective="o2 o4" check=v_naplo
**Naplósor-osztályozó.** Írj programot, amely bekér egy naplósort `ÉÉÉÉ-HH-NN ÓÓ:PP:MM SZINT üzenet` alakban (minden nem üres sor ilyen), és eldönti, mi a teendő:

1. üres sorra (vagy csak szóközökre): `Üres sor, nincs teendő.`;
2. ha a szint `ERROR` vagy `CRITICAL`: `RIASZTÁS <idő>: <a sor a szinttől>`;
3. ha a szint `WARN`, és az üzenetben (kis- és nagybetűtől függetlenül) szerepel a `disk` betűsor (a `diskette` is találat): `FIGYELEM <idő>: <a sor a szinttől>`;
4. minden más esetben: `Rendben, nincs teendő.`

A `2026-12-22 03:14:07 ERROR disk full on /var` sorra a kimenet `RIASZTÁS 03:14:07: ERROR disk full on /var`. A szintet a **helye** jelöli ki, nem az, hogy a szó valahol szerepel: a `2026-12-22 03:14:07 INFO previous ERROR resolved` sor nem riasztás. Ellenőrizd a programot mind a négy esetre.
:::

:::solution for=v-naplo
A feladat két részre bomlik: előbb **ki kell szedni** a sorból, ami a döntéshez kell (szint, üzenet), és csak utána lehet dönteni. A négy eset kizárja egymást, tehát egyetlen lánc.

A dátum és az idő mindig ugyanolyan hosszú, ezért az idő a 11. és a 19. index közötti szelet, a szint pedig a 20. indexen kezdődik. A szint hossza változó (`WARN`, `CRITICAL`), a végét a [2. fejezetben](chapter:P2) látott módon az utána álló szóköz jelöli.

Csábító volna a szintet az egész sorban keresni (`" ERROR " in sor`). Ez a szokásos sorokon működik, de az `INFO previous ERROR resolved` sorra is riaszt, pedig az éppen azt közli, hogy a hiba elmúlt. Az ilyen téves riasztás miatt szoktak le az emberek arról, hogy a riasztásokat komolyan vegyék. Az `in` arra válaszol, szerepel-e a szó; itt az a kérdés, hogy **a szint helyén** mi áll.

```python id=ex15 level=3
sor = input("Naplósor: ").strip()
szint_vege = sor.find(" ", 20)
szint = sor[20:szint_vege]
uzenet = sor[szint_vege + 1:]
if not sor:
    print("Üres sor, nincs teendő.")
elif szint == "ERROR" or szint == "CRITICAL":
    print(f"RIASZTÁS {sor[11:19]}: {sor[20:]}")
elif szint == "WARN" and "disk" in uzenet.lower():
    print(f"FIGYELEM {sor[11:19]}: {sor[20:]}")
else:
    print("Rendben, nincs teendő.")
```

```stdin for=ex15
2026-12-22 03:14:07 ERROR disk full on /var
```

```output for=ex15
Naplósor: RIASZTÁS 03:14:07: ERROR disk full on /var
```

Értékelési szempontok: (1) az üres sor külön ága; (2) a szint a helye szerint kivágva és `==`-vel összehasonlítva; (3) helyes logikai operátorok, a súlyosabb eset előbb; (4) kipróbálás mind a négy esetre, köztük egy olyan INFO sorral, amelynek az üzenetében szerepel az `ERROR` szó.
:::

:::explain for=ex15
- L1: A szélső szóközöket azért kell levágni, mert egy vezető szóköz minden indexet eltolna.
- L2: A szint végét a 20. indextől keressük, különben a dátum utáni első szóközt találnánk meg.
- L3-4: A sor két használható darabja. Üres sornál mindkettő üres marad: a szeletelés üres szövegen sem okoz hibát, ezért ezek a sorok az ellenőrzés előtt is állhatnak.
- L5-6: Az üres szöveg hamis, így a `not sor` pontosan az üres sorra igaz.
- L7-8: A két súlyos szintet `or` köti össze, mindkét oldalon teljes összehasonlítással. A kiírásban az idő és a sor vége szelet.
- L9-10: Két feltétel egyszerre: a szintnek pontosan WARN-nak kell lennie, a `disk` viszont bárhol állhat az üzenetben. Ezért az egyikhez `==`, a másikhoz `in` való.
- L11-12: Minden más sor ide jut, az INFO is, amelyik csak emlegeti az ERROR szót.
:::

## A saját programod

:::project id=pj-monitor builds_on="P2" thread=monitor check=pj_monitor
**A szervermonitor, 3. változat.** A [2. fejezet](chapter:P2) programja számokat mutat, de a döntést rád hagyja. Mostantól a program mondja meg, van-e baj.

**Mit tudjon a program?** A kérdések és a sorrendjük nem változnak, és az eddig kiírt számok is maradnak.

- 80%-tól `FIGYELEM`, 90%-tól `KRITIKUS`, alatta `OK`. A lemez sorában és a memória sorában is jelenjen meg a saját állapota.
- Egy `Állapot:` kezdetű sor adja meg a szerver összesített állapotát: a kettő közül a súlyosabbat.
- Ha a név üres, `ISMERETLEN` jelenjen meg helyette.
- Ha a lemez vagy a memória mérete 0, a foglaltsága 0.0 legyen, és a program ne álljon le. *(egyszerűsítés)* A 0 méret valójában hiányzó vagy hibás adat, amelyből nem lehet foglaltságot számolni; az [5. fejezet](chapter:P5) programja ezért már nem fogadja el, és újra megkérdezi.
- Ha az üzemidő 10 percnél rövidebb, jelenjen meg egy megjegyzés az `újraindult` szóval.

**Amit te döntesz el:** a vizsgálatok sorrendje, és hogy hol tárolod a küszöböket. Jó kérdés a tervhez: hány helyen kellene javítani, ha a 80 holnap 75 lesz? Az összesített állapothoz rajzolj döntési táblázatot a két állapottal. A próbaadatok közé a küszöbök két oldala is kerüljön be.
:::

:::hint for=pj-monitor level=1
Haladj egyesével: előbb csak a lemez állapota, futtatással kipróbálva; utána ugyanez a memóriára; végül az összesített állapot. Az összesítéshez már nem a százalékok kellenek, hanem a két kész állapot. A nullával osztást az osztás előtt kell kivédeni.
:::

:::hint for=pj-monitor level=2
A küszöbök két változóban a program elején: `FIGYELMEZTETES = 80`, `KRITIKUS = 90`. Egy állapot: `if … >= KRITIKUS`, `elif … >= FIGYELMEZTETES`, `else`. Az összesített: `if lemez_allapot == "KRITIKUS" or memoria_allapot == "KRITIKUS"`, és így tovább. A nulla méretnél a foglaltság 0.0, különben a szokásos osztás: ezt írhatod `if`–`else` alakban, vagy ha már magabiztosan olvasod, egy sorban.
:::

:::solution for=pj-monitor
A program négy részre tagolódik: bekérés, számítás, döntés, kiírás. A döntés eredménye szövegként változókba kerül, ezért a kiíró részben alig marad elágazás. Ha holnap e-mailben kell elküldeni a jelentést, csak az utolsó részhez kell nyúlni.

Az összesített állapot táblázata kilenc sor (három állapot a lemezre, három a memóriára), de két kérdés elintézi: van-e köztük KRITIKUS, és ha nincs, van-e FIGYELEM. A többi eset OK. A sorrend itt is a súlyosabbtól halad.

Észrevehetted, hogy a lemez és a memória vizsgálata szinte ugyanaz a hat sor. Ez egyelőre így jó; az [5. fejezet](chapter:P5) függvényei szüntetik meg az ismétlést.
:::

:::summary
- Az összehasonlítás logikai értéket ad: `True` vagy `False`. Az `=` értéket ad, a `==` kérdez. Tört számoknál tűrést vizsgálj, szövegként tárolt számokat előbb alakíts számmá.
- Az `if`–`elif`–`else` az **első** igaz feltétel ágát futtatja, a többit kihagyja. A szigorúbb feltétel kerül előre. Ha egyszerre több eset is igaz lehet, külön `if`-ek kellenek.
- Két határhoz láncolt összehasonlítás való (`0 <= x <= 100`), több kérdéshez `and`, `or`, `not`. Keveréskor tegyél zárójelet, és mindkét oldalra teljes kérdést.
- A rövidzár miatt a sorrend véd: a védőfeltétel (`meret > 0 and …`) balra kerül.
- Az üres szöveg és a nulla hamis: `if not nev:`. Az `in` megmondja, hogy szerepel-e valami egy szövegben, de azt nem, hogy hol.
- Az `a if feltétel else b` egy érték kiválasztása egy sorban. A Python a feltétellel kezdi, és csak a kiválasztott oldalt számolja ki. Ha az ágakban tenni is kell valamit, marad az `if` utasítás.
- A szabály szövegétől a programig: dönts el egy esetet fejben, keresd meg a határt jelző szavakat, döntsd el, hány eset lehet igaz egyszerre, írd le a lépéseket magyarul, és csak utána Pythonul. Bonyolult szabálynál rajzolj döntési táblázatot.
- Ha új szabály érkezik, kérdezd meg: a régiek helyett érvényes, vagy mellettük? Az első új ág a láncban, a második külön `if`.
- A próbaadatot a kód előtt válaszd ki: a határ, a két szomszédja, és ami kilóg a sorból. Jó próba az, amelyre a hibás program mást ad, mint a helyes.
- Következik a [4. fejezet](chapter:P4): ismétlés. A program addig kérdez, amíg érvényes adatot nem kap, és egymás után több szervert vagy naplósort dolgoz fel.
:::
