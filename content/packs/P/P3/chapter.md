---
id: P3
title: "Döntések: feltételek és logikai kifejezések"
title_en: "Decisions: conditions and Boolean expressions"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Összehasonlítással igaz vagy hamis logikai értéket állítasz elő, és tudod, miért nem szabad két tört számot egyenlőségre vizsgálni, és miért más a szöveg és a szám összehasonlítása.", competency: python}
  - {id: o2, text: "Az if, elif és else utasítással a program a feltételektől függően más-más utat jár be, és a feltételek sorrendjét a küszöbökhöz igazítod.", competency: python}
  - {id: o3, text: "Az and, or és not operátorral összetett feltételt írsz, és a rövidzár-kiértékeléssel megelőzöd például a nullával osztást.", competency: python}
  - {id: o4, text: "Az in operátorral szövegrészt keresel, és a felhasználói bemenetet használat előtt ellenőrzöd (üres, nem szám, tartományon kívüli).", competency: python}
  - {id: o5, text: "Egy döntést a határértékeken teszteled, és megtalálod a sorrendi és az operátorhibákat.", competency: python}
terms: [logikai érték, összehasonlítás, feltétel, elágazás, kódblokk, logikai operátor, rövidzár-kiértékelés, igazságérték, tartalmazás, feltételes kifejezés, határérték]
exempt: {}
---

# Döntések: feltételek és logikai kifejezések

A [2. fejezet](chapter:P2) szervermonitora bekéri az adatokat és jelentést ír, de mindig ugyanazt csinálja: 95%-os foglaltságnál is csak kiírja a számot, és nem szól. Egy figyelőprogramnak viszont az a dolga, hogy **döntsön**: ha a foglaltság átlép egy küszöböt, riasszon, ha nem, maradjon csendben. Ez a fejezet a döntésekről szól:

- hogyan lesz egy kérdésből (nagyobb-e a foglaltság 90-nél?) igaz vagy hamis érték;
- hogyan választ a program két vagy több út közül;
- hogyan kapcsolsz össze több feltételt (a lemez **vagy** a memória telt meg, **és** nincs karbantartás);
- hogyan ellenőrzöd a bemenetet, mielőtt számolsz vele.

A fejezet végén a szervermonitor minden mért értékhez állapotot rendel (OK, FIGYELEM, KRITIKUS), és az üres névre vagy a nulla méretre érthető üzenetet ad, nem hibát. (Szöveget szám helyett még nem visel el: arról a [4. fejezet](chapter:P4) gondoskodik, ahol a program újra tud kérdezni.) Közben a [2. fejezet](chapter:P2) két nyitva hagyott hibája (a pont nélküli gépnév és a `find` −1-es eredménye) is megoldást kap.

:::prereq chapter=P2
A [2. fejezetből](chapter:P2) ezekre lesz szükség:

- A `type` megmondja egy érték típusát; az `int`, a `float` és a `str` át is alakít. A nem átalakítható szövegre `ValueError` jön.
- Az `input` a begépelt sort mindig szövegként adja: `meret = int(input("Méret: "))`.
- Az index 0-tól indul, a `s[i:j]` szelet az `i`-től a `j` előttiig tart, a `len` a hossz.
- A szövegmetódusok új szöveget adnak (`strip`, `lower`, `upper`, `replace`). A `find` a találat indexét adja, vagy −1-et, ha nincs találat. Az `isdecimal` megmondja, hogy a szöveg csak számjegyekből áll-e.
- Az f-string formáz: `f"{szazalek:.1f}%"`, igazítás `:<12`, két jegyre kiegészítés `:02d`.
- Az `abs` az előjel nélküli érték.
:::

## Igaz vagy hamis: összehasonlítás

Egy döntés mindig egy kérdéssel kezdődik: nagyobb-e a foglaltság 80-nál? Egyenlő-e a név a várt névvel? Az [[összehasonlítás]] egy ilyen kérdés, és a válasza egy [[logikai érték]]: `True` (igaz) vagy `False` (hamis). Ez a negyedik típus a számok és a szöveg után, a neve `bool`.

```python id=ex1 level=1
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
- L1: A mért foglaltság, százalékban.
- L2: Nagyobb-e 80-nál? Igen: `True`.
- L3: Kisebb-e 80-nál? Nem: `False`.
- L4: Egyenlő-e 85-tel? A dupla egyenlőségjel (`==`) összehasonlít; a `85.0` és a `85` számként egyenlő, ezért `True`.
- L5: Különbözik-e 85-től? A `!=` a „nem egyenlő”: `False`.
- L6: Az összehasonlítás eredménye `bool` típusú érték.
:::

:::concept id=fo-bool covers="bool compare" title="Logikai érték és összehasonlítás"
**Milyen problémát old meg?** Egy programnak gyakran kérdésekre kell felelnie: túllépte-e a foglaltság a küszöböt, megegyezik-e a jelszó, üres-e a bemenet. A válasz mindig igen vagy nem, és ezt a választ el kell tudni tárolni, kiírni és döntésre használni. Erre való a logikai érték.

**Hogyan működik?** A `bool` típusnak két értéke van: `True` és `False`, nagy kezdőbetűvel, idézőjel nélkül. Az összehasonlító operátorok két értéket vetnek össze, és logikai értéket adnak: `<` (kisebb), `>` (nagyobb), `<=` (kisebb vagy egyenlő), `>=` (nagyobb vagy egyenlő), `==` (egyenlő), `!=` (nem egyenlő). Egy `int` és egy `float` számként hasonlítható össze (`85 == 85.0` igaz). A szövegek is összehasonlíthatók: az egyenlőség betűről betűre egyezést jelent, kis- és nagybetű különbözik.

**Mire használjuk?** Küszöbök figyelésére (foglaltság, válaszidő, hibaszám), azonosításra (a megadott név egyezik-e a várt névvel), és minden döntés alapjaként: a következő részben az `if` egy ilyen logikai értéktől függően választ utat. Egy logikai érték változóba is tehető, ha többször kell: `tul_magas = szazalek >= 90`.

**Mire figyelj?** Az egy egyenlőségjel (`=`) értékadás, a dupla (`==`) összehasonlítás; a kettő összekeverése a leggyakoribb kezdő hiba. Két tört számot ne vizsgálj pontos egyenlőségre, mert a kerekítési hiba miatt a `0.1 + 0.2 == 0.3` hamis (lent megmutatjuk). Szövegként tárolt számokat ne hasonlíts össze: a `"10" < "9"` igaz, mert a szöveget betűnként veti össze.
:::

Az összehasonlításnak két buktatója van, mindkettő csendes: nincs hibaüzenet, csak rossz eredmény.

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
Mielőtt futtatod: mit ír ki az első sor? Gondolj arra, amit az [1. fejezetben](chapter:P1) a tört számok pontosságáról láttál (a 43,199999999997544 másodperces SLA-példa).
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
- L1: A meglepő eredmény: `False`. A `0.1` és a `0.2` kettes számrendszerben nem írható le pontosan, és az összegük egy hajszállal több, mint a `0.3`.
- L2: A kiírás meg is mutatja az eltérést: `0.30000000000000004`.
- L3: A helyes vizsgálat: a két szám különbségének abszolút értéke kisebb-e egy nagyon kicsi tűrésnél. Ez `True`.
- L4: Szövegek összehasonlítása betűről betűre történik: az `"1"` kisebb a `"9"`-nél, ezért a `"10" < "9"` igaz, akármi áll utána.
- L5: Számmá alakítva a helyes eredmény: a 10 nem kisebb a 9-nél.
- L6: A kis- és a nagybetű különböző karakter, ezért a két szöveg nem egyenlő.
- L7: Ha a kis- és nagybetű nem számít, előbb egységesíts: a `lower()` után egyenlők.
:::

:::claim id=c-float-eq
A Pythonban a `0.1 + 0.2 == 0.3` összehasonlítás eredménye `False`, mert az összeg `0.30000000000000004`.
:::

:::claim id=c-str-compare
A szövegeket a Python karakterenként, a karakterek Unicode-kódpontja szerint hasonlítja össze.
:::

## Elágazás: if, elif, else

Egy logikai érték önmagában csak egy válasz. Az [[elágazás]] teszi döntéssé: az `if` utasítás egy [[feltétel]] alapján eldönti, hogy egy programrész lefusson-e. A program eddig fentről lefelé, minden sort végrehajtva futott; az `if` után már vannak sorok, amelyek csak bizonyos esetben futnak le.

```python id=ex3 level=2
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

:::explain for=ex3
- L1: A vizsgált érték.
- L2: Az első feltétel: legalább 90-e? A 85 nem, ezért az alatta behúzott sor kimarad. A sor végén kettőspont áll.
- L3: Ez a sor csak akkor futna le, ha az előző feltétel igaz lenne. A négy szóközzel beljebb kezdett sorok alkotják az ág kódblokkját.
- L4: Az `elif` („else if”, különben ha) csak akkor kerül sorra, ha az előtte lévő feltételek mind hamisak voltak. A 85 legalább 80, ezért ez az ág fut le.
- L5: A kiírás.
- L6: Az `else` (különben) ága akkor futna le, ha egyik feltétel sem teljesült volna. Most kimarad, mert az `elif` már lefutott.
- L7: Az `else` ága.
- L8: Ez a sor nincs behúzva, tehát nem tartozik az `if`-hez: minden esetben lefut.
:::

:::figure id=f-dontes src=dontes-kuszob.svg alt="Folyamatábra. A szazalek = 85.0 dobozból nyíl vezet egy rombuszhoz: szazalek >= 90. A True ág egy szürke KRITIKUS dobozhoz vezet, a kiemelt False ág egy második rombuszhoz: szazalek >= 80. Ennek kiemelt True ága a narancs FIGYELEM dobozhoz vezet, a False ága egy szürke OK dobozhoz. Mindhárom doboz az Az ellenőrzés kész dobozba fut össze. Mellette felirat: a feltételeket fentről lefelé nézi, az első igaznál lefut az ág, a többit már meg sem vizsgálja; ha egyik sem igaz, az else ága fut le."
Az `if`–`elif`–`else` útja 85%-os foglaltságnál (kiemelve). Mindig pontosan egy ág fut le, és utána a program az `if` utáni sorral folytatódik.
:::

:::concept id=fo-if covers="if" title="Elágazás: if, elif, else"
**Milyen problémát old meg?** Egy program, amely minden esetben ugyanazt teszi, nem tud reagálni: nem riaszt, ha baj van, és nem utasítja el a hibás bemenetet. Az elágazással a program viselkedése az adatoktól függ: más történik 95%-os és más 50%-os foglaltságnál.

**Hogyan működik?** Az `if feltétel:` után a beljebb kezdett sorok alkotják a [[kódblokk|kódblokkot]], amely csak akkor fut le, ha a feltétel igaz. Utána tetszőleges számú `elif feltétel:` ág és legfeljebb egy `else:` ág jöhet. A Python a feltételeket fentről lefelé értékeli ki, és **az első igaz feltétel ágát** hajtja végre; a további feltételeket már meg sem vizsgálja. Ha egyik sem igaz, az `else` ága fut le; ha nincs `else`, egyik sem. A kódblokkot a behúzás jelöli: a szokás négy szóköz, és egy blokkon belül minden sornak ugyanannyival kell beljebb kezdődnie. A blokk ott ér véget, ahol a behúzás visszaáll.

**Mire használjuk?** Küszöbök és állapotok kezelésére (OK, FIGYELEM, KRITIKUS), a bemenet ellenőrzésére (üres-e, szám-e, a megengedett tartományban van-e), és arra, hogy egy hibás esetet külön kezelj, mielőtt a program tovább számol. Egy kódblokkon belül újabb `if` is állhat; ez a beágyazott elágazás.

**Mire figyelj?** A feltételek sorrendje számít: ha a `>= 80` állna elöl, a 95%-os foglaltság is „FIGYELEM” lenne, mert az első igaz ágnál megáll (a kidolgozott feladat ezt mutatja meg). Az `if`, az `elif` és az `else` sora kettősponttal végződik. A behúzás nem formázás, hanem a program része: ha elmarad, `IndentationError` jön, ha rossz helyen áll, a sor rossz ágba kerül.
:::

:::claim id=c-if
Az `if` utasítás a feltételeket sorban értékeli ki, és legfeljebb egy ág kódját hajtja végre: az első igaz feltételét. Ha egyik sem igaz, az `else` ága fut le; ha `else` sincs, egyik ág sem.
:::

A behúzás a Pythonban a program része. Ha elmarad, a program el sem indul:

```python id=ex4 level=2 expect=error
szazalek = 85.0
if szazalek >= 80:
print("FIGYELEM")
```

```output for=ex4
IndentationError: expected an indented block after 'if' statement on line 2
```

:::explain for=ex4
- L1: A vizsgált érték.
- L2: Az `if` sora kettősponttal végződik, ezért utána egy behúzott kódblokknak kell jönnie.
- L3: A `print` nincs beljebb kezdve. Az üzenet pontosan megmondja: a 2. sor `if` utasítása után behúzott blokkot várt. A javítás: négy szóköz a `print` elé.
:::

## Tartományok: láncolt összehasonlítás

Gyakori kérdés, hogy egy érték két határ közé esik-e: 0 és 100 között van-e egy százalék, érvényes-e egy portszám. A Python ezt úgy engedi leírni, ahogy a matematikában szokás: `0 <= szazalek <= 100`.

```python id=ex5 level=2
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
- L1: Egy százalékérték.
- L2: A 85 a 0 és a 100 között van, mindkét határt beleértve: `True`.
- L3: Egy portszám. A TCP- és UDP-portok 0 és 65535 közé esnek, a 0-s port nem használható célportként.
- L4: A 70000 nagyobb a felső határnál: `False`.
- L5: Ugyanez két külön összehasonlítással, `and`-del összekötve (lent tanuljuk). A láncolt alak rövidebb és olvashatóbb.
:::

:::concept id=fo-lanc covers="compare-chain" title="Láncolt összehasonlítás: a <= x <= b"
**Milyen problémát old meg?** A tartományvizsgálat (0 és 100 között van-e, 1 és 65535 között van-e) nagyon gyakori. Két külön összehasonlítással hosszú és könnyű elírni; a láncolt alak egy pillantással olvasható.

**Hogyan működik?** Az `a < b < c` azt jelenti, hogy `a < b` és `b < c`, és a középső kifejezést a Python csak egyszer számolja ki. Bármelyik összehasonlító operátor láncolható, és a lánc akkor igaz, ha minden szomszédos pár összehasonlítása igaz. Az `a < b > c` is szabályos, de nem mond semmit az `a` és a `c` viszonyáról, ezért kerülendő.

**Mire használjuk?** Érvényes tartományok ellenőrzésére (százalék, port, óra 0–23, perc 0–59), és sávokra bontásra: `80 <= szazalek < 90` a figyelmeztetési sáv.

**Mire figyelj?** Döntsd el, hogy a határ benne van-e a tartományban: `<=` vagy `<`. A 90 a figyelmeztetési vagy a kritikus sávba esik? Ezt a döntést a határértéken kell kipróbálni, ahogy a fejezet feladatai teszik.
:::

:::claim id=c-chain
Az `a op1 b op2 c` láncolt összehasonlítás egyenértékű az `a op1 b and b op2 c` kifejezéssel, de a `b` csak egyszer értékelődik ki.
:::

## Több feltétel együtt: and, or, not

Egy valódi riasztási szabály gyakran több feltételből áll: riassz, ha a lemez **vagy** a memória kritikus, **de** csak akkor, ha **nem** fut karbantartás. A [[logikai operátor|logikai operátorok]] logikai értékekből készítenek új logikai értéket.

```python id=ex6 level=2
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
- L1: A lemez foglaltsága.
- L2: A memória foglaltsága.
- L3: Az `or` (vagy) akkor igaz, ha legalább az egyik oldala igaz. A memória 95%, ezért `True`.
- L4: Az `and` (és) csak akkor igaz, ha mindkét oldala igaz. A lemez nem éri el a 90-et, ezért `False`.
- L5: A `not` (nem) megfordítja a logikai értéket. A `lemez >= 90` hamis, a tagadása igaz. A `not` gyengébben köt, mint az összehasonlítás, ezért itt a `lemez >= 90` egészét tagadja.
- L6: Egy logikai érték változóban: most nincs karbantartás.
- L7: Az összetett feltétel. A zárójel számít: az `and` erősebben köt, mint az `or`, zárójel nélkül a `memoria >= 90 and not karbantartas` kapcsolódna össze.
- L8: A riasztás, mert a memória kritikus és nincs karbantartás.
:::

A logikai operátoroknak van egy fontos tulajdonsága: ha a bal oldalból már kiderül az eredmény, a jobb oldalt **ki sem értékelik**. Ez a [[rövidzár-kiértékelés]]. Egy üres lemezméretnél ez óv meg a nullával osztástól:

```python id=ex7 level=3
meret = 0
foglalt = 0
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
- L1: Egy hibás vagy hiányzó adat: a lemez mérete 0.
- L2: A foglalt hely.
- L3: Az `and` bal oldala hamis, ezért az eredmény biztosan hamis, és a jobb oldali osztás el sem kezdődik. Fordított sorrendben (`foglalt / meret * 100 >= 90 and meret > 0`) `ZeroDivisionError` jönne.
- L4: Ez az ág kimarad.
- L5: Az `else` ága fut le.
- L6: A kiírás.
- L7: Az `and` a bal oldalt adja vissza, ha az hamis: itt a `meret > 0` értékét, `False`-t. A jobb oldal most sem fut le.
:::

:::figure id=f-rovidzar src=rovidzar.svg alt="Két sor. Az első: meret > 0 and foglalt / meret >= 0.9. Előbb a meret > 0 értékelődik ki. Ha True, a jobb oldal is kiértékelődik, és az lesz az eredmény; ha False, az eredmény False, a jobb oldalt meg sem nézi, így nincs nullával osztás. A második: lemez >= 90 or memoria >= 90. Ha a bal oldal False, a jobb oldal dönt; ha True, az eredmény True, a jobb oldal már nem számít."
A rövidzár-kiértékelés. Az `and` hamis bal oldalnál, az `or` igaz bal oldalnál nem értékeli ki a jobb oldalt. Ezért érdemes a védőfeltételt (`meret > 0`) előre írni.
:::

:::concept id=fo-logika covers="bool-ops" title="Logikai operátorok: and, or, not"
**Milyen problémát old meg?** A valódi szabályok ritkán egyetlen összehasonlításból állnak: „riassz, ha a lemez vagy a memória kritikus, és nincs karbantartás”. Egymásba ágyazott `if`-ekkel ez nehezen olvasható; a logikai operátorokkal egyetlen feltételben leírható.

**Hogyan működik?** Az `a and b` akkor igaz, ha mindkettő igaz; az `a or b` akkor, ha legalább az egyik; a `not a` megfordítja az értéket. Az erősségi sorrend: `not`, aztán `and`, végül `or`, mindhárom gyengébben köt, mint az összehasonlítás. A kiértékelés balról jobbra halad, és rövidzáras: az `and` a hamis bal oldalt, az `or` az igaz bal oldalt adja vissza úgy, hogy a jobb oldalt ki sem értékeli. Az eredmény nem mindig `True` vagy `False`, hanem a két oldal egyike; logikai értékeknél ez nem látszik, a következő rész mutat rá példát.

**Mire használjuk?** Összetett riasztási szabályokra, a bemenet több szempontú ellenőrzésére (nem üres **és** csak számjegy), és védőfeltételként: a `meret > 0 and foglalt / meret > 0.9` a nullával osztást előzi meg, mert a jobb oldal csak érvényes adatra fut le.

**Mire figyelj?** Ha `and`-et és `or`-t keversz, tegyél zárójelet, akkor is, ha a sorrend nélküle is jó: az olvasónak nem kell fejben tartania a szabályt. Az `allapot == "FIGYELEM" or "KRITIKUS"` nem azt jelenti, amit a magyar mondat: a jobb oldal önmagában a `"KRITIKUS"` szöveg, amely mindig igaznak számít (lent megmutatjuk). Helyesen: `allapot == "FIGYELEM" or allapot == "KRITIKUS"`.
:::

:::claim id=c-shortcircuit
Az `x and y` kifejezés előbb az `x`-et értékeli ki: ha hamis, azt adja vissza, különben kiértékeli és visszaadja az `y`-t. Az `x or y` igaz `x` esetén az `x`-et adja vissza, különben az `y`-t.
:::

## Igazságérték: mikor számít igaznak egy szöveg?

Az `if` feltételében nemcsak logikai érték állhat. Bármely érték igaznak vagy hamisnak számít; ez az érték [[igazságérték|igazságértéke]]. Az eddig tanult értékek között a szabály egyszerű: a `False`, a nulla és az üres szöveg hamis, a többi igaz. A `bool` függvény megmutatja, minek számít egy érték.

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
- L1: A nulla hamis, minden más szám igaz, a tört nulla is hamis.
- L2: Az üres szöveg hamis. Az egy szóközből álló szöveg nem üres, ezért igaz, és a `"0"` is igaz, mert szöveg, nem szám.
- L3: A név beolvasása és a szélek levágása. Ha a felhasználó csak Entert vagy szóközöket nyom, a `strip()` után üres szöveg marad.
- L4: Az `if nev:` azt kérdezi, hogy a név nem üres-e. Ugyanaz, mint az `if nev != "":`, csak rövidebb.
- L5: A kiírás, ha van név.
- L6-7: Különben: egy érthető üzenet ahelyett, hogy a program üres névvel dolgozna tovább.
:::

:::concept id=fo-igazsag covers="bi:bool" title="Igazságérték és a bool függvény"
**Milyen problémát old meg?** Sokszor nem az a kérdés, hogy egy szám nagyobb-e valaminél, hanem hogy van-e egyáltalán érték: begépelt-e a felhasználó valamit, nem nulla-e a méret. Az igazságérték ezt röviden kérdezi meg: `if nev:`.

**Hogyan működik?** Minden érték igaznak vagy hamisnak számít, ha feltételben áll. Hamis a `False`, a nulla (`0`, `0.0`) és az üres szöveg (`""`); a többi szám és szöveg igaz, a `" "` és a `"0"` is. Később jön még néhány hamis érték, például a `None` és az üres lista: ami „semmi” vagy „üres”, az rendszerint hamis. A `bool(x)` kifejezetten logikai értékké alakítja az `x`-et. Az összehasonlítások és a `bool` mindig `True`-t vagy `False`-t adnak; az `and` és az `or` viszont az egyik oldalukat adják vissza: a `nev or "ISMERETLEN"` a nevet adja, ha nem üres, különben az `"ISMERETLEN"` szöveget.

**Mire használjuk?** Üres bemenet kiszűrésére (`if not nev:`), hiányzó adat helyettesítésére alapértékkel (`nev = nev or "ISMERETLEN"`), és a nulla kezelésére, mielőtt osztanál vele.

**Mire figyelj?** A `"0"` és a `"False"` szöveg igaz, mert nem üres; ha a felhasználó `0`-t gépel be, az még szöveg, és csak az `int` után lesz hamis szám. Az igazságérték nem mond semmit arról, hogy egy szöveg szám-e: erre az `isdecimal` való.
:::

:::claim id=c-truth
A Pythonban hamisnak számít a `False`, a `None`, a numerikus nulla és minden üres sorozat vagy gyűjtemény, például az üres szöveg. Más érték alapértelmezésben igaz.
:::

## Tartalmazás: in

Egy naplósorban az a kérdés, hogy szerepel-e benne a „ERROR” szó; egy gépnévnél az, hogy van-e benne pont. A [2. fejezetben](chapter:P2) erre a `find` szolgált, amely −1-et ad, ha nincs találat. A [[tartalmazás]] vizsgálata ennél egyszerűbb: az `in` operátor logikai értéket ad.

```python id=ex9 level=3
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
- L1: Egy naplósor.
- L2: Szerepel-e benne az `ERROR` szöveg? Igen.
- L3: A kis- és nagybetű számít: az `error` nem szerepel benne. Ha mindegy, előbb `sor.lower()`.
- L4: A `not in` a tagadás: nincs benne a `WARN`, ezért `True`.
- L5: Az üres szöveg minden szövegben benne van. Ezért ha a keresett szöveg a felhasználótól jön, előbb ellenőrizd, hogy nem üres-e.
- L6: Egy pont nélküli gépnév.
- L7: Csak akkor keressük a pont helyét, ha van pont. Így a `find` soha nem ad −1-et, és a [2. fejezet](chapter:P2) hibája (a −1 mint index) nem fordulhat elő.
- L8: A pontot tartalmazó név ága.
- L9-10: Különben: a név maga a rövid név.
:::

:::concept id=fo-in covers="in" title="Tartalmazás: in és not in"
**Milyen problémát old meg?** Szövegek feldolgozásánál gyakran csak az a kérdés, hogy valami előfordul-e: hibaszó a naplósorban, pont a gépnévben, tiltott karakter a felhasználónévben. A `find` erre is jó, de −1-et és indexet ad, amit még össze kell hasonlítani; az `in` közvetlenül logikai értéket ad.

**Hogyan működik?** Szövegeknél az `x in y` akkor igaz, ha az `x` része az `y`-nak (részszöveg); ugyanaz, mint a `y.find(x) != -1`. A `x not in y` a tagadása. A keresés betűpontos: kis- és nagybetű különbözik. Az üres szöveg minden szövegben benne van. A 6. és a [7. fejezetben](chapter:P7) az `in` listákra és szótárakra is működik.

**Mire használjuk?** Naplósorok szűrésére (`"ERROR" in sor`), formátumok előzetes ellenőrzésére (van-e `@` egy e-mail-címben, van-e pont egy gépnévben), és tiltások kifejezésére (a jelszóban ne legyen benne a felhasználónév).

**Mire figyelj?** Az `in` a részszöveget is megtalálja: az `"ERROR" in "NO_ERRORS_FOUND"` is igaz. Ha egy szónak külön kell állnia, keress szóközökkel együtt (`" ERROR "`), vagy vágd ki a mezőt. Az `in` nem mondja meg a helyet; ha a hely is kell, a `find` való, de csak az `in` ellenőrzése után.
:::

:::claim id=c-in
Szövegeknél az `x in y` pontosan akkor igaz, ha az `x` részszövege az `y`-nak; ezzel egyenértékű a `y.find(x) != -1`. Az üres szöveg minden szövegnek részszövege.
:::

## Feltételes kifejezés és pass

Ha egy döntés csak annyi, hogy egy változó két érték közül melyiket kapja, a teljes `if`–`else` szerkezet helyett egy sor is elég: a [[feltételes kifejezés]]. A `pass` pedig az az utasítás, amely nem csinál semmit: egy még meg nem írt ág helyét tartja.

```python id=ex10 level=3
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
- L1: A foglaltság.
- L2: A feltételes kifejezés: `"RENDBEN"`, ha a foglaltság 80 alatt van, különben `"MAGAS"`. Itt a `"MAGAS"`.
- L3: A kiírás.
- L4: Egy egész szám.
- L5: A feltételes kifejezés egy f-string belsejében is állhat. Egy angol nyelvű jelentésben a szám után egyes vagy többes szám kell (`1 day`, `2 days`); a kifejezés ezt választja ki. Belül egyszeres idézőjel áll, mert a külső kettős.
- L6: Egy feltétel, amelynek az ágát még nem írtuk meg.
- L7: A `pass` nem csinál semmit, de kitölti a kötelező kódblokkot; nélküle `IndentationError` jönne. A megjegyzés jelzi, mi kerül majd ide.
- L8: A program tovább fut.
:::

:::concept id=fo-ifexp covers="ifexp pass" title="Feltételes kifejezés és a pass utasítás"
**Milyen problémát old meg?** Sok döntés csak egy érték kiválasztása: az állapot `"OK"` vagy `"HIBA"`, a mértékegység `"nap"` vagy `"napok"`. Erre egy négysoros `if`–`else` hosszú; a feltételes kifejezés egy sorban, egy kifejezésként írja le. A `pass` akkor kell, ha egy ág szerkezetileg kötelező, de még nincs benne teendő.

**Hogyan működik?** Az `a if feltétel else b` kifejezés értéke `a`, ha a feltétel igaz, különben `b`. Mindig mindkét ág kell, és csak a kiválasztott ág értékelődik ki. Mivel kifejezés, bárhol állhat, ahol érték állhat: értékadás jobb oldalán, f-stringben, függvény argumentumaként. A `pass` utasítás végrehajtásakor nem történik semmi; arra való, hogy kitöltsön egy kódblokkot, amelyet a nyelv megkövetel.

**Mire használjuk?** Rövid választásokra két érték között (állapotszöveg, egyes vagy többes szám, alapérték). A `pass`-t vázlat készítésekor: előbb a szerkezet áll össze, a még meg nem írt ágakba `pass` kerül.

**Mire figyelj?** Kettőnél több eset esetén ne fűzz egymásba feltételes kifejezéseket: az `if`–`elif`–`else` olvashatóbb. Ha az ágaknak mellékhatásuk van (kiírás, riasztás), az `if` utasítás a helyes eszköz, nem a kifejezés. A `pass` ne maradjon a kész programban úgy, hogy elfedje: egy esetet senki nem kezel.
:::

:::claim id=c-pass
A `pass` utasítás végrehajtásakor nem történik semmi; helykitöltőként használják, ahol a nyelv utasítást követel meg.
:::

## A gyakorlatban

:::practice id=pr-plugin kind=sysadmin
**Monitorozó plugin állapota.** A Nagios-kompatibilis felügyeleti rendszerek (Icinga, Naemon, Zabbix-integrációk) apró ellenőrző programokat, úgynevezett pluginokat futtatnak, és a plugin **visszatérési kódjából** döntik el a szolgáltatás állapotát: 0 = OK, 1 = WARNING, 2 = CRITICAL, 3 = UNKNOWN. A plugin a küszöböket paraméterként kapja (figyelmeztetési és kritikus szint), és egy sorban ki is írja az állapotot. Az alábbi program ennek a döntésnek a magja; a visszatérési kód tényleges beállítását (`sys.exit`) a [36. fejezet](chapter:P13a) mutatja meg.
:::

:::claim id=c-plugin-codes
A Monitoring Plugins fejlesztési irányelvei szerint a plugin visszatérési kódja 0 (OK), 1 (Warning), 2 (Critical) vagy 3 (Unknown), és az állapotot mindig a visszatérési kód határozza meg.
:::

```python id=ex11 level=3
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
- L1: A szerver neve.
- L2: A mért foglaltság.
- L3: A figyelmeztetési küszöb. Egy valódi pluginnál paraméterből jön (például `-w 80`).
- L4: A kritikus küszöb (`-c 90`).
- L5: Előbb a súlyosabb állapotot vizsgáljuk, mert az `if` az első igaz ágnál megáll.
- L6: Az állapot szövege.
- L7: A hozzá tartozó visszatérési kód.
- L8: Különben a figyelmeztetési szint.
- L9: Az állapot szövege.
- L10: A kódja.
- L11-13: Ha egyik küszöböt sem érte el: az állapot OK, a kód 0.
- L14: Az egysoros összefoglaló, ahogy a pluginok szokták: szolgáltatás, állapot, részletek.
- L15: A kód, amellyel a plugin kilépne.
:::

:::practice id=pr-jelszo kind=enterprise
**Jelszószabályzat ellenőrzése.** Egy szervezet jelszószabályzata megadja a minimális hosszt, és előírhatja, hogy a jelszóban ne szerepeljen a felhasználónév. Egy önkiszolgáló jelszócsere-felület ezeket a szabályokat a mentés előtt ellenőrzi, és pontosan megmondja, melyik nem teljesült, ahelyett hogy csak annyit írna: „nem megfelelő jelszó”. A szabályok itt csak példák; a valódi követelményt a szervezet szabályzata adja meg. Egy jelszót a gyakorlatban soha nem írunk ki és nem tárolunk olvasható formában.
:::

```python id=ex12 level=3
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
- L1: A felhasználónév.
- L2: A vizsgált jelszó.
- L3: Elég hosszú-e? A logikai értéket változóba tesszük, mert kétszer is kell: a döntésnél és a hibaüzenetnél.
- L4: Van-e benne kisbetű? Ha a nagybetűsített változat különbözik az eredetitől, akkor volt mit nagybetűsíteni.
- L5: Van-e benne nagybetű? Ugyanez fordítva.
- L6: Nem szerepel-e benne a felhasználónév, kis- és nagybetűtől függetlenül.
- L7: Megfelel, ha mind a négy feltétel igaz.
- L8: Az elfogadás.
- L9-10: Különben: a hibák felsorolása.
- L11: Három külön `if`, nem `elif`, mert egyszerre több szabály is sérülhet, és mindet jelezni kell.
- L12: A hossz hibája (most nem lép fel).
- L13: A `not (van_kis and van_nagy)` akkor igaz, ha valamelyik hiányzik.
- L14: A kis- és nagybetű hibája (most nem lép fel).
- L15-16: A felhasználónév szerepel a jelszóban: ez a hiba jelenik meg.
:::

:::alternatives id=alt-dontes
| Megoldás | Példa | Előny | Hátrány | Mikor válaszd |
| --- | --- | --- | --- | --- |
| `if`–`elif`–`else` | állapot küszöbök szerint | bármilyen feltétel, bármennyi ág | hosszabb | kettőnél több eset, mellékhatással (kiírás, riasztás) |
| Több külön `if` | jelszószabályok | minden teljesülő ág lefut | nem kizárólagos; könnyű elrontani, ha kizárólagosnak szántad | ha egyszerre több eset is igaz lehet, és mindet kezelni kell |
| Feltételes kifejezés | `"OK" if ok else "HIBA"` | egy sor, kifejezésként bárhol állhat | csak két eset, mellékhatás nélkül | érték kiválasztása két lehetőség közül |
| Alapérték `or`-ral | `nev or "ISMERETLEN"` | nagyon rövid | csak az üres vagy nulla értéket cseréli; a nullát is cseréli, ha az érvényes adat | hiányzó szöveg helyettesítése |
| Szótár ([7. fejezet](chapter:P7)) | állapotkód → szöveg | sok fix párosnál átlátható, adatként tárolható | tartományokra nem jó | rögzített értékek leképezése |
| `match` ([36. fejezet](chapter:P13a)) | parancsnév szerinti elágazás | mintákra, szerkezetekre | tartományokra nem kényelmes | sok konkrét érték vagy szerkezet szerinti elágazás |
:::

:::misconception id=m-egyenlo
**Tévhit:** Az `if szazalek = 90:` megvizsgálja, hogy a foglaltság 90-e. **Valójában:** az egy egyenlőségjel értékadás, a feltételben `SyntaxError`. Az összehasonlítás a dupla egyenlőségjel: `if szazalek == 90:`. **Miért fontos:** sok más nyelvben ez a hiba csendben fut, és mindig igaz feltételt ad; a Python legalább jelzi.
:::

:::misconception id=m-or-szoveg
**Tévhit:** Az `if allapot == "FIGYELEM" or "KRITIKUS":` azt jelenti, hogy az állapot a kettő valamelyike. **Valójában:** a Python így olvassa: `(allapot == "FIGYELEM") or "KRITIKUS"`. A jobb oldal egy nem üres szöveg, amely mindig igaz, ezért a feltétel **mindig** teljesül. Helyesen: `allapot == "FIGYELEM" or allapot == "KRITIKUS"`. **Miért fontos:** nincs hibaüzenet; a program minden esetben riaszt, a riasztás így elveszíti az értelmét.
:::

:::misconception id=m-sorrend
**Tévhit:** Az `elif` ágak sorrendje mindegy, a Python megkeresi a legjobban illőt. **Valójában:** az első igaz feltétel ága fut le, a többit meg sem vizsgálja. Ha a `szazalek >= 80` áll elöl, a 95%-ra is az fut le, és a kritikus ág soha nem kerül sorra. **Miért fontos:** a hiba csak a határértékek kipróbálásával derül ki; egy 50%-os próba mindkét sorrendben „jó”.
:::

:::misconception id=m-float-egyenlo
**Tévhit:** Ha két számításnak matematikailag ugyanaz az eredménye, a `==` igazat ad. **Valójában:** a tört számok kettes számrendszerben kerekítve tárolódnak, ezért a `0.1 + 0.2 == 0.3` hamis. Tört számoknál küszöböt vizsgálj (`>=`, `<`), vagy tűréssel hasonlíts: `abs(a - b) < 0.000001`. **Miért fontos:** egy pontos egyenlőségre épülő feltétel véletlenszerűen nem teljesül, és a hiba nehezen reprodukálható.
:::

## Feladatok

:::worked id=mo-kuszob
**A feladat** Egy lemezfigyelő a lemez méretét és a foglalt helyet GB-ban kéri be, és állapotot ír ki: 90% fölött (a 90-et is beleértve) KRITIKUS, 80% fölött FIGYELEM, alatta OK. A bemenet hibás is lehet: szöveg szám helyett, 0 méretű lemez, vagy a méretnél több foglalt hely. Ilyenkor a program ne álljon le hibaüzenettel, hanem írja ki, mi a baj. Bemenet: két sor. Kimenet: egy sor, a foglaltság és az állapot, vagy egy hibaüzenet.

**Terv** Előbb a bemenet ellenőrzése, mert hibás adattal nincs értelme számolni: (1) mindkét szöveg csak számjegy-e (`isdecimal`); (2) a méret nem 0; (3) a foglalt hely nem nagyobb a méretnél. Az első két ellenőrzés sorrendje kötelező: az `int` csak az `isdecimal` után biztonságos. Ha minden rendben, jön a számítás és az állapot küszöbök szerint. A próbaadatok a [[határérték|határértékek]] körül: 79, 80, 89, 90 és 95%, mert a hibák a határokon szoktak lenni; a hibás bemenetekből egy-egy.

**Megvalósítás** Az első változat az állapotot így határozza meg, és egy 95%-os próbával ellenőrizzük:

```python id=ex13 level=3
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

A 95% FIGYELEM lett, holott KRITIKUS kellene. Az első igaz feltétel a `>= 80`, és utána a többi ágat meg sem vizsgálja, így a KRITIKUS ág **soha** nem futhat le. Egy 50%-os vagy 85%-os próba ezt nem mutatta volna ki. A javítás: a szigorúbb feltétel kerül előre. A teljes program, az ellenőrzésekkel:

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

**Ellenőrzés** Az 500/475 bemenetre 95,0% és KRITIKUS jön ki. A határértékek kézzel, 100 GB-os lemezzel: 79 → OK, 80 → FIGYELEM (a 80 már a figyelmeztetési sáv), 89 → FIGYELEM, 90 → KRITIKUS, 100 → KRITIKUS. A hibás bemenetek: `500 GB` és `abc` → „egész számként add meg” (az `isdecimal` a szóközt és a betűt nem fogadja el); `0` méret → „nem lehet 0”; 100 és 120 → „nagyobb, mint a lemez”. Egyik bemenet sem okoz `ValueError`-t vagy `ZeroDivisionError`-t, mert az `int` és az osztás csak az ellenőrzések után fut le. Egy korlát: az `isdecimal` a tört számot (`499.5`) is elutasítja; ez itt szándékos, mert a feladat egész GB-ot kér. A tanulság: (1) a szigorúbb feltétel kerül előre; (2) a döntést a határértékeken kell kipróbálni; (3) előbb ellenőrizz, aztán számolj.
:::

:::explain for=ex13
- L1: A próbaérték, amely a kritikus sávba esik.
- L2: Az első feltétel: legalább 80? Igen, ezért ez az ág fut le.
- L3: A kiírás: FIGYELEM.
- L4: Ez a feltétel soha nem kerül sorra 80 fölött, mert az előző ág már elkapta.
- L5: Halott kód: semmilyen bemenetre nem fut le.
- L6: Az `else` ága.
- L7: 80 alatt fut le.
:::

:::explain for=ex14
- L1: A méret beolvasása szövegként, a szélek levágásával.
- L2: A foglalt hely ugyanígy.
- L3: Az első ellenőrzés: ha bármelyik nem csak számjegyből áll, hibaüzenet. A `not` mindkét `isdecimal`-re külön vonatkozik.
- L4: Az érthető hibaüzenet.
- L5: Ide csak akkor jutunk, ha mindkettő szám, ezért az `int` már nem adhat hibát. A 0 méret a későbbi osztás miatt tilos.
- L6: A hibaüzenet.
- L7: A foglalt hely nem lehet több a méretnél.
- L8: A hibaüzenet.
- L9-10: Minden ellenőrzés rendben: a foglaltság százalékban.
- L11: Egy beágyazott `if`: a szigorúbb küszöb áll elöl.
- L12: Az állapot változóba kerül, mert a kiírás közös.
- L13: A figyelmeztetési sáv: 80-tól 90-ig, a 90-et már nem beleértve, mert azt az előző ág elkapta.
- L14: Az állapot.
- L15-16: Különben: rendben.
- L17: A közös kiírás, a beágyazott `if` után, de még az `else` ágán belül.
:::

:::exercise id=gy-gepnev objective=o4 kind=program ladder=guided check=gy_gepnev
**A gépnév pont nélkül is.** A [2. fejezet](chapter:P2) gépnévbontó programja hibás eredményt ad, ha a névben nincs pont: a `find` −1-et ad, és a rövid név az utolsó karakter nélküli szöveg lesz (`web01` helyett `web0`). Javítsd ki egy döntéssel. A lépések:

1. a beolvasás és a tisztítás kész a kiinduló kódban;
2. vizsgáld meg az `in` operátorral, hogy van-e pont a `nev` szövegben;
3. ha van, a `pont`, a `rovid` és a `tartomany` a [2. fejezet](chapter:P2) szerint készüljön;
4. ha nincs, a `rovid` legyen maga a `nev`, a `tartomany` pedig a `(nincs)` szöveg;
5. a kiírás kész a kiinduló kódban.

Próbáld ki a `Web01.Example.COM` és a `web01` bemenettel is. Az ellenőrzés más nevekkel is lefuttatja a programot.
:::

```python starter=gy-gepnev
nyers = input("Gépnév: ")
nev = nyers.strip().lower()

# 2-4. Ha van pont a névben: szétbontás; ha nincs: a név maga a rövid név.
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
A feltétel: `if "." in nev:`. Az alatta lévő három sort húzd be négy szóközzel: ezek csak akkor fussanak le, ha van pont. Utána egy `else:` ág jön a két értékadással.
:::

:::hint for=gy-gepnev level=2
Az `else:` ágban: `rovid = nev` és `tartomany = "(nincs)"`, mindkettő behúzva. A két `print` ne legyen behúzva, mert mindkét esetben le kell futnia.
:::

:::solution for=gy-gepnev
A `Web01.Example.COM` bemenetre a `nev` a `"web01.example.com"`; van benne pont, ezért az `if` ága fut le, és az eredmény a [2. fejezet](chapter:P2) szerinti: `web01` és `example.com`. A `web01` bemenetre nincs pont, az `else` ága fut le: a rövid név `web01`, a tartomány `(nincs)`. A `find` most csak akkor fut le, ha biztosan van találat, ezért soha nem ad −1-et.

Tipikus hibák: (1) a két `print` behúzása, ekkor a pont nélküli névnél nem jelenik meg semmi, vagy csak az egyik ágban jelenik meg a kiírás; (2) a feltétel fordítva (`if "." not in nev:` a szétbontással), ekkor éppen a pont nélküli név kerül a szétbontás ágába; (3) a `find` eredményének vizsgálata `if pont > 0:` alakban: ez az `.local` alakú nevet (pont a 0. indexen) tévesen pont nélkülinek venné. Az `in` ezt a kérdést pontosan fejezi ki.
:::

:::exercise id=gy-riasztas objective="o2 o5" kind=debug ladder=independent check=gy_riasztas
**Hibás riasztó.** Az alábbi program bekéri a lemez foglaltságát (egész százalék), kiírja az állapotot (90-től KRITIKUS, 80-tól FIGYELEM, alatta OK), és ha az állapot nem OK, értesítést küld (itt: kiír egy sort). A programban két hiba van: 95%-ra FIGYELEM jön ki, és 50%-ra is elküldi az értesítést. Egyik sem ad hibaüzenetet. Keresd meg és javítsd mindkettőt. A változónevek maradjanak (`szazalek`, `allapot`), és a kiírt szövegek ne változzanak. Próbáld ki legalább a 95, 90, 85, 80 és 50 bemenettel.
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
Az első hibához: melyik feltétel igaz 95-re elsőként, és megvizsgálja-e a Python utána a többit? A másodikhoz: hogyan olvassa a Python az `allapot == "FIGYELEM" or "KRITIKUS"` kifejezést, és mi az igazságértéke egy nem üres szövegnek?
:::

:::hint for=gy-riasztas level=2
Cseréld meg a két feltételt: a szigorúbb, `>= 90` kerüljön előre. Az `or` mindkét oldalára teljes összehasonlítás kell: `allapot == ... or allapot == ...`.
:::

:::solution for=gy-riasztas
**Tünet 1:** 95-re `Állapot: FIGYELEM`. **Hipotézis:** a feltételek sorrendje. **Ellenőrzés:** a 95 már a `>= 80` feltételnek megfelel, és az `if` az első igaz ágnál megáll; a `>= 90` ág semmilyen bemenetre nem futhat le. **Javítás:** a `>= 90` kerül előre, a `>= 80` az `elif`-be.

**Tünet 2:** 50-re is megjelenik az értesítés. **Hipotézis:** a feltétel mindig igaz. **Ellenőrzés:** a Python `(allapot == "FIGYELEM") or "KRITIKUS"` alakban olvassa; ha a bal oldal hamis, a jobb oldalt adja vissza, a `"KRITIKUS"` szöveget, amely nem üres, tehát igaz. **Javítás:** mindkét oldalon teljes összehasonlítás kell: `allapot == "FIGYELEM" or allapot == "KRITIKUS"`. Egyszerűbb és ugyanolyan helyes: `allapot != "OK"`.

A tanulság: egyik hiba sem ad hibaüzenetet, és egy 85%-os próbán mindkét hibás változat helyesnek látszik. A hibákat a határértékek (90, 80) és egy OK-s eset (50) kipróbálása fogja meg.
:::

:::exercise id=gy-port objective="o2 o5" kind=program ladder=transfer check=gy_port
**Portszám besorolása.** Egy tűzfalszabály-ellenőrző a megadott portszámot besorolja. A port három tartományba esik: 0–1023 rendszerport, 1024–49151 regisztrált port, 49152–65535 dinamikus port. A program kérjen be egy portszámot, és írja ki a kategóriáját: `Kategória: rendszerport`, `Kategória: regisztrált port` vagy `Kategória: dinamikus port`. Ha a bemenet nem szám (például `https` vagy `-1`), vagy 65535-nél nagyobb, a kategória `érvénytelen` legyen. A kategória a `kategoria` változóba kerüljön. A fejezet ezt a feladatot nem mutatta meg; a kidolgozott feladat bemenet-ellenőrzését kell összekötnöd a láncolt összehasonlítással. Az ellenőrzés a határértékekkel is lefuttatja a programot.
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

:::hint for=gy-port level=1
Melyik ismert minta hasonlít rá? A kidolgozott feladat: előbb ellenőrizd, hogy a bemenet szám-e (az `isdecimal` a mínuszjelet sem fogadja el), és csak utána alakítsd át. Utána a tartományok a küszöbök mintájára jönnek, csak most a kisebb határtól haladsz a nagyobb felé.
:::

:::hint for=gy-port level=2
`if not port_sz.isdecimal():` → érvénytelen. Utána `elif int(port_sz) <= 1023:`, `elif int(port_sz) <= 49151:`, `elif int(port_sz) <= 65535:`, végül `else:` → érvénytelen. Az alsó határokat nem kell vizsgálni, mert az előző ágak már kiszűrték a kisebb számokat.
:::

:::solution for=gy-port
A gondolatmenet: a bemenet egy szöveg, amely nem biztos, hogy szám; ezért előbb az `isdecimal` dönt, és csak utána jön az `int`. A tartományok egymás után következnek, ezért elég a felső határokat vizsgálni növekvő sorrendben: ha egy szám nem kisebb vagy egyenlő 1023-mal, akkor biztosan legalább 1024, és így tovább. A láncolt alak (`1024 <= p <= 49151`) is helyes, csak hosszabb. Ellenőrzés a határokon: 1023 rendszerport, 1024 regisztrált, 49151 regisztrált, 49152 dinamikus, 65535 dinamikus, 65536 érvénytelen; és a `0` rendszerport, a `https` és a `-1` érvénytelen.

Tipikus hibák: (1) `< 1023` a `<= 1023` helyett, ekkor az 1023 regisztrált port lesz; (2) az `isdecimal` ellenőrzés kimarad, ekkor a `https`-re `ValueError` jön; (3) a felső határ (65535) vizsgálata kimarad, ekkor a 70000 dinamikus portnak számít. A tartományhatárokat az RFC 6335 rögzíti; egy port „rendszerport” volta önmagában nem mond semmit a biztonságról, csak arról, ki osztja ki.
:::

:::claim id=c-port-ranges
Az RFC 6335 szerint a portszámok három tartománya: a rendszerportok (jól ismert portok) 0–1023, a felhasználói (regisztrált) portok 1024–49151, a dinamikus (privát vagy ideiglenes) portok 49152–65535.
:::

## Ellenőrző kérdések

:::check id=k-egyenlo objective=o1
Melyik vizsgálja meg helyesen, hogy a `port` értéke 443-e?

- [ ] `if port = 443:`
  Az egy egyenlőségjel értékadás; feltételben `SyntaxError`.
- [x] `if port == 443:`
  A dupla egyenlőségjel az összehasonlítás.
- [ ] `if port is "443":`
  A szöveg és a szám nem egyenlő, és az `is` nem egyenlőséget vizsgál ([5. fejezet](chapter:P5)).
:::

:::solution for=k-egyenlo
`if port == 443:`.

Az `=` értéket ad, a `==` összehasonlít. A `443` és a `"443"` különböző típusú, ezért nem egyenlők; a beolvasott szöveget előbb `int`-tel számmá kell alakítani.
:::

:::check id=k-szoveg-szam objective=o1
Mi a `"100" < "20"` értéke?

- [x] `True`
  A szövegeket betűnként hasonlítja: az `"1"` kisebb a `"2"`-nél.
- [ ] `False`
  Ez a számok összehasonlításának eredménye volna.
- [ ] `TypeError` hibát ad.
  Két szöveg összehasonlítható; hibát a szöveg és a szám összehasonlítása adna.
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
  Egy `if`–`elif`–`else` szerkezetből mindig pontosan egy ág fut le.
:::

:::solution for=k-elif
`A`.

Az `if` sorban értékeli ki a feltételeket, és az első igaz ágát hajtja végre. A 75 legalább 50, ezért az első ág fut le, a `>= 70` vizsgálatra már nem kerül sor.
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

A rövidzár-kiértékelés miatt az `and` a hamis bal oldalt adja vissza, és a jobb oldali osztás el sem kezdődik. Ezért érdemes a védőfeltételt balra írni.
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
A lépések: a sort `strip()` tisztítja; az üres szöveg hamis, ezért az első ág `if not sor:`. A dátum és az idő mindig ugyanolyan hosszú, ezért az idő a 11. és a 19. index közötti szelet, a szint pedig a 20. indexen kezdődik. A hossza változó (`WARN`, `CRITICAL`), a végét a [2. fejezetben](chapter:P2) látott módon az utána álló szóköz jelöli.

Csábító volna a szintet az egész sorban keresni (`" ERROR " in sor`). Ez a szokásos sorokon működik, de az `INFO previous ERROR resolved` sorra is riaszt, pedig az éppen azt közli, hogy a hiba elmúlt. Az ilyen téves riasztás miatt szoktak le az emberek arról, hogy a riasztásokat komolyan vegyék.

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

Értékelési szempontok: (1) az üres sor külön ága; (2) a szint a helye szerint kivágva és `==`-vel összehasonlítva, hogy az üzenet szövege ne okozzon téves riasztást; (3) helyes logikai operátorok, a súlyosabb eset előbb; (4) kipróbálás mind a négy esetre, köztük egy olyan INFO sorral, amelynek az üzenetében szerepel az `ERROR` szó.
:::

:::explain for=ex15
- L1: A sor beolvasása és a szélek levágása.
- L2: A szint végét jelző szóköz helye, a 20. indextől keresve.
- L3: A szint: a 20. indextől a szóközig.
- L4: Ami utána következik, az üzenet. Üres sornál mindhárom érték ártalmatlan: a szeletelés üres szövegen sem okoz hibát.
- L5: Üres szöveg hamis, ezért a `not sor` az üres sorra igaz.
- L6: Az üres sor üzenete.
- L7: A súlyos szintek, pontos egyezéssel; a két vizsgálatot `or` köti össze.
- L8: Az idő (`[11:19]`) és a sor a szinttől (`[20:]`), f-stringben.
- L9: A figyelmeztetés: `WARN` szint **és** a `disk` az üzenetben, kisbetűsítve keresve.
- L10: A figyelmeztetés kiírása.
- L11-12: Minden más eset: nincs teendő.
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

**Amit te döntesz el:** a vizsgálatok sorrendje, és hogy hol tárolod a küszöböket. Jó kérdés a tervhez: hány helyen kellene javítani, ha a 80 holnap 75 lesz? A próbaadatok közé a küszöbök két oldala is kerüljön be.
:::

:::hint for=pj-monitor level=1
Haladj egyesével: előbb csak a lemez állapota, futtatással kipróbálva; utána ugyanez a memóriára; végül az összesített állapot. Az összesítéshez már nem a százalékok kellenek, hanem a két kész állapot. A nullával osztást az osztás előtt kell kivédeni.
:::

:::hint for=pj-monitor level=2
A küszöbök két változóban a program elején: `FIGYELMEZTETES = 80`, `KRITIKUS = 90`. Egy állapot: `if … >= KRITIKUS`, `elif … >= FIGYELMEZTETES`, `else`. Az összesített: `if lemez_allapot == "KRITIKUS" or memoria_allapot == "KRITIKUS"`, és így tovább. A nulla méret: `foglalt / meret * 100 if meret > 0 else 0.0`.
:::

:::solution for=pj-monitor
A program négy részre tagolódik: bekérés, számítás, döntés, kiírás. A döntés eredménye szövegként változókba kerül, ezért a kiíró részben nincs elágazás. A súlyosabb esetet vizsgáljuk előbb, így az `elif` ágban már biztosan 90 alatti az érték.

Észrevehetted, hogy a lemez és a memória vizsgálata szinte ugyanaz a hat sor. Ez egyelőre így jó; az [5. fejezet](chapter:P5) függvényei szüntetik meg az ismétlést.
:::

:::summary
- Az összehasonlítás (`<`, `>`, `<=`, `>=`, `==`, `!=`) logikai értéket ad: `True` vagy `False`. Az `=` értékadás, a `==` összehasonlítás. Tört számokat ne vizsgálj pontos egyenlőségre; szövegként tárolt számokat előbb alakíts számmá.
- Az `if`–`elif`–`else` az első igaz feltétel ágát hajtja végre, a többit kihagyja. Ha egyik feltétel sem igaz, az `else` ága fut; `else` nélkül egyik sem. A kódblokkot a behúzás jelöli. A szigorúbb feltétel kerül előre.
- A láncolt összehasonlítás (`0 <= x <= 100`) a tartományvizsgálat rövid alakja.
- Az `and`, az `or` és a `not` feltételeket kapcsol össze. A kiértékelés rövidzáras: a védőfeltétel (`meret > 0 and ...`) megelőzi a nullával osztást. Keveréskor tegyél zárójelet. Az `x == "a" or "b"` mindig igaz.
- A `False`, a nulla és az üres szöveg hamis, a többi szám és szöveg igaz: `if not nev:` az üres bemenetet szűri.
- Az `in` részszöveget keres, és logikai értéket ad; a `find` −1-es eredménye így elkerülhető.
- Az `a if feltétel else b` két érték közül választ; a `pass` egy üres ág helyét tartja.
- Egy döntést a határértékeken tesztelj: a 79, 80, 89, 90 közötti különbség mutatja meg a sorrendi és a `<`/`<=` hibákat.
- Következik a [4. fejezet](chapter:P4): ismétlés. A program addig kérdez, amíg érvényes adatot nem kap, és egymás után több szervert vagy naplósort dolgoz fel.
:::
