---
id: E2a
title: "AI által írt kód ellenőrzése I: egyetlen függvény"
title_en: "Checking AI-written code I: a single function"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Egy kérésből pontos leírást készítesz: bemenet, kimenet, határok, különleges esetek, mielőtt kódot fogadnál el hozzá.", competency: code-review}
  - {id: o2, text: "Egy kapott függvényt elolvasol, és megmondod, mit csinál valójában, akkor is, ha a mellé írt magyarázat mást állít.", competency: code-review}
  - {id: o3, text: "Saját teszttel vagy ellenpéldával bizonyítod, hogy egy hihető megoldás hibás.", competency: software-testing}
  - {id: o4, text: "Eldöntöd, hogy a kapott kódot elfogadod, javítod vagy elveted, és bizonyítékkal indokolod.", competency: code-review}
terms: [kódátnézés, hihető hiba, kitalált függvény, leírás, mellékhatás, ellenpélda, körkörös teszt, összehasonlító próba]
exempt: {}
---

# AI által írt kód ellenőrzése I: egyetlen függvény

Leírod egy mondatban, mit szeretnél, és tíz másodperc múlva ott a kész függvény. Szépen tagolt, magyarázat is jár hozzá, sőt azt is hozzáteszi, hogy minden esetre működik. Elindítod, és tényleg működik azon az egy példán, amelyet kipróbáltál.

Ez hatalmas segítség, és egyben a legkényelmesebb módja annak, hogy hibás kód kerüljön a programodba. A gépelés mindig is a munka kisebb része volt. A nagyobb rész annak eldöntése, hogy **ez az-e, ami kell**, és hogy **jó-e**. Ezt a részt az AI nem veszi át, csak hangosabbá teszi a kérdést. Jó hír, hogy a hozzá való eszközöket már ismered: leírás, teszt, hibakeresés.

A fejezetben szereplő AI-válaszok előre rögzített példák. A StackLab nem indít modellt, és neked sem kell AI-előfizetés a feladatokhoz. A hibák viszont olyanok, amilyenekkel a valóságban is találkozni fogsz.

:::prereq chapter=D2
A [16. fejezetből](chapter:D2): teszt táblázattal, határértékek, és az, hogy a várt érték a leírásból jön.
:::

:::prereq chapter=M1
A [11. fejezetből](chapter:M1): egy nyelvi modell azt számolja ki, milyen folytatás **valószínű**. A saját kis modelled is írt hibátlan nyelvtanú, de hamis mondatokat.
:::

## Hihető, de nem igaz

A kérés ez volt: *„Írj függvényt, amely megmondja egy évről, hogy szökőév-e.”* A válasz:

> A függvény a naptár szabályai szerint működik: minden negyedik év szökőév, a századfordulók kivételével. A kód minden évre helyes eredményt ad.

```python id=ex1 level=1
def szokoev(ev):
    return ev % 4 == 0 and ev % 100 != 0

for ev, vart in [(2024, True), (2023, False), (1900, False), (2000, True)]:
    print(ev, szokoev(ev), "rendben" if szokoev(ev) == vart else "HIBA")
```

```output for=ex1
2024 True rendben
2023 False rendben
1900 False rendben
2000 False HIBA
```

:::explain for=ex1
- L1-2: A kapott függvény. A szökőévek szabálya három részből áll, ebben csak kettő van meg.
- L4: A mi eseteink a szabályból jönnek, nem a kódból: egy szökőév, egy közönséges év és két századforduló.
- L5: Mindet kiírjuk, nem állunk meg az első eltérésnél. A 2000-es sor `HIBA` jelzése mutatja meg a hiányzó harmadik részt.
:::

A századfordulók közül minden negyedik mégis szökőév: 2000 az volt. A magyarázat meggyőző, a kód egyezik vele, és mindkettő ugyanazt hagyta ki. Három véletlenül választott évvel ezt valószínűleg nem veszed észre: 2001 és 2099 között nincs is olyan év, amelynél kiderülne.

A hiba nem figyelmetlenség. A modell olyan szöveget állít elő, amely **hasonlít** a jó válaszra. Ami sokszor szerepel együtt, azt jól adja vissza; ami ritka kivétel, az könnyen kimarad. Az eredmény a [[hihető hiba]].

:::concept id=fo-hiheto title="Hihető hiba"
**Milyen problémát old meg?** Egy kezdő kódján gyakran ránézésre látszik, hogy valami nincs rendben. Az AI kódja akkor is rendezett, ha rossz. A külső tehát nem mond semmit a tartalomról.

**Hogyan működik?** A nyelvi modell a kérés folytatásaként valószínű szöveget ír. A magyarázat **ugyanígy** készül, nem a kód elemzéséből: ezért lehet a magabiztos mondat és a hibás sor teljes összhangban. Jellegzetes fajtái: kimaradt határ vagy kivétel, csendben eldöntött kérdés, figyelmen kívül hagyott követelmény, nem létező függvény.

**Mire használjuk?** Ha ismered a fajtáit, tudod, hol keresd. Ugyanott, ahol a tesztnél: a határokon, a kivételeknél, az üres bemenetnél.

**Mire figyelj?** A „minden esetre működik” mondat nem bizonyíték, csak szöveg. A saját rossz érzésed sem az. Bizonyíték az, amit le lehet futtatni.
:::

:::claim id=c-latszat
Az AI-kódsegéd olyan kódot is adhat, amely helyesnek látszik, de a nyelvtana vagy a jelentése hibás, vagy nem azt teszi, amit a fejlesztő szeretett volna.
:::

:::claim id=c-majdnem
Egy 2025-ös felmérésben a fejlesztők 66%-a jelölte meg gondként a majdnem jó, de nem egészen helyes AI-megoldásokat.
:::

Az egyik fajta szerencsére azonnal kiderül. A kérés: *„Számold ki a pontszámok átlagát a `statistics` modullal.”*

```python id=ex2 level=1 expect=error
import statistics

pontok = [7, 9, 4]
print(statistics.average(pontok))
```

```output for=ex2
AttributeError: module 'statistics' has no attribute 'average'
```

:::explain for=ex2
- L1-3: A `statistics` modul létezik, a pontok rendben vannak. Idáig semmi sem árulkodik a hibáról.
- L4: A függvény viszont nem létezik: az igazi neve `mean`. Az `average` más programokban szokásos név, ezért olyan hihető.
:::

A [[kitalált függvény]] hangosan szól, ezért ez a kisebb baj. Itt is a hivatalos leírás dönt: ha egy nevet nem ismersz, nézd meg, létezik-e, és **mit** tesz.

:::exercise id=pb-ellenpelda objective="o3" kind=program ladder=try check=pb_ellenpelda
**Egyetlen példa elég.** Írj egy `ellenpelda(kapott, jo, bemenetek)` függvényt. A `kapott` a vizsgált függvény, a `jo` egy megbízható. Az eredmény az első olyan bemenet, amelyre mást adnak. Ha nincs ilyen, az eredmény `None`.
:::

```python starter=pb-ellenpelda
def ellenpelda(kapott, jo, bemenetek):
    return None


kapott = lambda ev: ev % 4 == 0 and ev % 100 != 0
jo = lambda ev: ev % 4 == 0 and (ev % 100 != 0 or ev % 400 == 0)
print(ellenpelda(kapott, jo, range(1901, 2100)))
```

```python solves=pb-ellenpelda
def ellenpelda(kapott, jo, bemenetek):
    for bemenet in bemenetek:
        if kapott(bemenet) != jo(bemenet):
            return bemenet
    return None


kapott = lambda ev: ev % 4 == 0 and ev % 100 != 0
jo = lambda ev: ev % 4 == 0 and (ev % 100 != 0 or ev % 400 == 0)
print(ellenpelda(kapott, jo, range(1901, 2100)))
```

:::hint for=pb-ellenpelda level=1
A két függvény ugyanazt a bemenetet kapja. Az első eltérésnél kész vagy.
:::

:::solution for=pb-ellenpelda
Kétszáz évből egyetlen egy, a 2000 az ellenpélda.

A `None` jelentése fontos: „**ezek között** nem találtam”. Nem azt jelenti, hogy a kapott függvény jó. Ha a bemenetek listája 2001-től indulna, a hibás függvény hibátlannak látszana.
:::

## Előbb a leírás, aztán a kód

*„Írj függvényt, amely kiszámolja, hány nap van két dátum között.”* Egyszerű kérés. Beleszámít az első nap? És az utolsó? Mi legyen, ha a második dátum korábbi? A válaszban ezek mind el vannak döntve, csak senki nem szól róla.

:::concept id=fo-leiras title="Pontos leírás"
**Milyen problémát old meg?** Ha a kérés többféleképpen érthető, a kód valamelyiket választja. Amíg nem tudod, **te** melyiket akartad, azt sem tudod megmondani, jó-e a válasz.

**Hogyan működik?** A [[leírás]] öt kérdésre felel. Mi a bemenet, milyen típus, milyen határok között? Mi a kimenet, pontosan milyen alakban? Mi történik a határokon? Mi történik a különleges bemenetnél: üres, nulla, ismétlődő, fordított sorrend? Mit **nem** szabad: például módosítani a kapott listát. Végül két-három példa, amelyek között van kellemetlen is.

**Mire használjuk?** Ez a kérés szövege, ez a teszted alapja, és később a dokumentáció. Ha a leírás kész, a tesztet még a kód **előtt** meg tudod írni, és akkor nem befolyásol az, amit a válaszban látsz.

**Mire figyelj?** Külső szolgáltatásnak ne küldj jelszót, személyes adatot vagy olyan kódot, amelynek a kiadásáról nem te döntesz. A leíráshoz ezek szinte soha nem is kellenek: kitalált példa is megteszi.
:::

Ha több választ kérsz ugyanarra, az eltérések megmutatják, hol volt hézag a kérésben.

:::exercise id=pb-kerdesek objective="o1" kind=program ladder=try check=pb_kerdesek
**Hol hiányos a kérés?** Írj egy `kerdesek(valaszok, bemenetek)` függvényt. A `valaszok` függvények listája: mind ugyanarra a kérésre készült. Add vissza azoknak a bemeneteknek a listáját, amelyekre **nem** mind ugyanazt adják. Ezekről a leírásnak döntenie kell.

A példában a kérés ez volt: *„Kerekítsd az átlagot egész jegyre.”*
:::

```python starter=pb-kerdesek
def kerdesek(valaszok, bemenetek):
    return []


VALASZOK = [round, int, lambda atlag: int(atlag + 0.5)]
print(kerdesek(VALASZOK, [2.0, 2.4, 2.5, 2.6, 3.5]))
```

```python solves=pb-kerdesek
def kerdesek(valaszok, bemenetek):
    elterok = []
    for bemenet in bemenetek:
        eredmenyek = [valasz(bemenet) for valasz in valaszok]
        if any(eredmeny != eredmenyek[0] for eredmeny in eredmenyek):
            elterok.append(bemenet)
    return elterok


VALASZOK = [round, int, lambda atlag: int(atlag + 0.5)]
print(kerdesek(VALASZOK, [2.0, 2.4, 2.5, 2.6, 3.5]))
```

:::hint for=pb-kerdesek level=1
Egy bemenetnél gyűjtsd össze az összes választ. Akkor egyeznek, ha mindegyik megegyezik az elsővel.
:::

:::solution for=pb-kerdesek
A 2.5, a 2.6 és a 3.5 az a hely, ahol a „kerekítsd” szó mást jelent a három megoldásnak: a párosra kerekítés, a levágás és a félnél felfelé kerekítés.

Egyik válasz sem „hibás”: mindhárom megfelel a kérés szövegének. A kérés volt kevés. A jó leírás: *a legközelebbi egészre, fél esetén felfelé; 2,5 → 3*.
:::

## Olvasd el, mit tesz

Második lépés: a kód elolvasása. Nem a magyarázaté, hanem a kódé, soronként, egy konkrét értékkel a kezedben. A kérés: *„Add meg a középső értéket (mediánt) egy számlistából.”*

> A függvény sorba rendezi a számokat, és visszaadja a középsőt. Az eredeti listát nem változtatja meg.

```python id=ex3 level=2
def median(szamok):
    szamok.sort()
    return szamok[len(szamok) // 2]

futasok = [31, 24, 27]
print("középső:", median(futasok))
print("a lista utána:", futasok)
print("páros darabnál:", median([10, 20, 30, 40]))
```

```output for=ex3
középső: 27
a lista utána: [24, 27, 31]
páros darabnál: 30
```

:::explain for=ex3
- L1-2: A `sort` a **kapott** listát rendezi át. A mellékelt magyarázat szerint a lista nem változik, tehát a magyarázat hamis.
- L3: A középső elemet adja vissza; páros darabszámnál a felső középsőt.
- L5-6: Az időrendben felvett futások középső értéke helyes. Aki csak ezt a sort nézi, jónak hiszi a függvényt.
- L7: A hívás után megnézzük a bemenetet is: az időrend odalett.
- L8: A második hiba páros darabszámnál látszik: négy számnál a két középső átlaga, 25 lenne a medián.
:::

:::concept id=fo-olvasas title="Átnézés: mit tesz valójában?"
**Milyen problémát old meg?** A teszt csak azt nézi, amire rákérdezel. Hogy a függvény közben átrendezi a listádat, azt akkor látod meg, ha elolvasod a kódot, vagy ha eszedbe jut rákérdezni.

**Hogyan működik?** A [[kódátnézés]] rövid kérdéssor. Mit kap, és mit ad vissza **minden** ágon? Megváltoztat-e valamit a visszatérési értéken kívül? Ez a [[mellékhatás]]: a kapott lista módosítása, kiírás, fájl törlése. Ismerek-e minden nevet, amelyet használ? A leírás minden mondatához melyik sor tartozik? Ha egy mondathoz nem tartozik sor, az a követelmény kimaradt.

**Mire használjuk?** AI kódjára, másik ember kódjára és a saját tegnapi kódodra ugyanígy.

**Mire figyelj?** Vigyél végig egy konkrét bemenetet, és mondd ki minden sor után, mi van a változókban. „Átfutottam, jónak látszik” nem átnézés. Amit nem értesz, azt ne vedd át: ha elromlik, neked kell megjavítani.
:::

:::claim id=c-helyben
A `list.sort()` helyben, magát a listát módosítja; a `sorted()` új listát készít.
:::

:::exercise id=pb-mellek objective="o2" kind=program ladder=try check=pb_mellek
**Hozzányúlt?** Írj egy `modosit(fuggveny, lista)` függvényt, amely `True` értéket ad, ha a `fuggveny` meghívása megváltoztatta a neki átadott listát, különben `False` értéket. A **te** függvényed viszont ne változtassa meg a hívó `lista` értékét. A listában számok vannak.
:::

```python starter=pb-mellek
def modosit(fuggveny, lista):
    return False


print(modosit(lambda l: l.sort(), [3, 1, 2]), modosit(sorted, [3, 1, 2]))
```

```python solves=pb-mellek
def modosit(fuggveny, lista):
    masolat = list(lista)
    fuggveny(masolat)
    return masolat != lista


print(modosit(lambda l: l.sort(), [3, 1, 2]), modosit(sorted, [3, 1, 2]))
```

:::hint for=pb-mellek level=1
A függvénynek másolatot adj, és a hívás után vesd össze az eredetivel. Mi történne, ha a másolat helyett csak egy második nevet adnál ugyanannak a listának?
:::

:::solution for=pb-mellek
A `masolat = lista` nem másolat: két név ugyanarra a listára, és az összehasonlítás mindig egyezést mutatna.

Itt is kell jó bemenet. Rendezett listával a `sort` hívása nem változtat semmit, és a függvény ártatlannak látszik. A próba tehát csak annyit ér, amennyit a bemenete.
:::

## Bizonyítsd be, hogy rossz

Az átnézés gyanút ad. A gyanúból bizonyíték egyetlen bemenettel lesz: ez az [[ellenpélda]].

Előbb egy csapda. A legtöbb eszköz tesztet is ír, ha kéred. A kérés: *„Számold ki a jegyek átlagát egészre kerekítve, fél esetén felfelé. Írj hozzá tesztet is.”*

> Elkészült a függvény és a teszt. Minden teszt sikeres.

```python id=ex4 level=2
def jegy(jegyek):
    return round(sum(jegyek) / len(jegyek))

def kapott_teszt():
    assert jegy([5, 5, 4]) == 5
    assert jegy([2, 3]) == 2
    assert jegy([3, 4]) == 4

kapott_teszt()
print("a kapott teszt: sikeres")
for jegyek, vart in [([5, 5, 4], 5), ([2, 3], 3), ([3, 4], 4)]:
    print(jegyek, "kapott:", jegy(jegyek), "a leírás szerint:", vart)
```

```output for=ex4
a kapott teszt: sikeres
[5, 5, 4] kapott: 5 a leírás szerint: 5
[2, 3] kapott: 2 a leírás szerint: 3
[3, 4] kapott: 4 a leírás szerint: 4
```

:::explain for=ex4
- L1-2: A `round` a felet a páros szomszédhoz kerekíti: 2,5-ből 2 lesz, 3,5-ből 4. A leírás viszont fél esetén felfelé kerekítést kér.
- L4-7: A kapott teszt első esete rendben van. A második azt várja, amit a függvény **ad**, nem azt, amit a leírás kér. A harmadik véletlenül mindkettőnek megfelel.
- L9-10: A teszt lefut, és sikert jelez, pedig a függvény hibás. Egy ilyen teszt a hibát rögzíti, nem kimutatja.
- L11-12: A mi eseteinkben a várt érték a kérésből, kézzel számolva készült. A második sorban a kettő eltér.
:::

Ez a [[körkörös teszt]]: ugyanaz a félreértés írta a függvényt és a tesztet is. A kettő egyetértése semmit nem bizonyít. A várt értéknek a kódtól **független** forrásból kell jönnie: a leírásból, kézi számolásból, vagy egy másik módszerből.

Ha az esetek kézi kiszámolása fárasztó, írj egy lassú, de nyilvánvalóan jó változatot, és hagyd, hogy a gép keressen ellenpéldát. A kérés: *„Add meg egy lista két legnagyobb elemének összegét, minél gyorsabban.”*

```python id=ex5 level=3
import random

def kapott(szamok):
    return sum(sorted(set(szamok))[-2:])

def lassu(szamok):
    parok = [szamok[i] + szamok[j] for i in range(len(szamok)) for j in range(i)]
    return max(parok)

random.seed(7)
elteresek = []
for proba in range(500):
    szamok = [random.randint(0, 9) for _ in range(random.randint(2, 6))]
    if kapott(szamok) != lassu(szamok):
        elteresek.append(szamok)
legkisebb = min(elteresek, key=len)
print(len(elteresek), "eltérés 500 próbából")
print("a legkisebb:", legkisebb, "kapott:", kapott(legkisebb), "jó:", lassu(legkisebb))
```

```output for=ex5
99 eltérés 500 próbából
a legkisebb: [2, 2] kapott: 2 jó: 4
```

:::explain for=ex5
- L1-4: A kapott megoldás rendez, és összeadja az utolsó kettőt. A `set` közben kidobja az ismétlődőket; a magyarázat szerint ettől gyorsabb.
- L6-8: A mi változatunk minden párt kipróbál, és a legnagyobb összeget választja. Lassú, de a leírás szó szerinti fordítása, ezért könnyű megbízni benne.
- L10-11: A rögzített mag miatt minden futás ugyanazokat a számokat adja, így a talált hiba újra előidézhető. Az ellenpéldák listába gyűlnek.
- L12-13: Ötszáz kis feladat, mindegyik kevés és kis számmal. Így sok az ismétlődés, amely a valódi adatokban is előfordul.
- L14-15: Ha a gyors és a lassú változat mást mond, a bemenet ellenpélda.
- L16-18: A legrövidebb ellenpélda a legbeszédesebb, mert fejben is ellenőrizhető. Azt is kiírjuk, milyen gyakori az eltérés.
:::

:::figure id=f-forras src=forras.svg alt="Két ábra egymás mellett. Balra körkörös ellenőrzés: egyetlen kérésből az AI készíti a kódot és a tesztet is, a kettő egymást igazolja. Jobbra független ellenőrzés: a leírásból te készíted a tesztet, az AI a kódot, és a kettő egy összehasonlításnál találkozik."
Balra ugyanaz a félreértés kerül mindkét helyre, és a kettő egyetért. Jobbra két külön út találkozik: ha eltérnek, valamelyik téved.
:::

:::concept id=fo-ellenpelda title="Független bizonyíték"
**Milyen problémát old meg?** „Szerintem rossz” és „szerintem jó” között nem lehet dönteni. Egy bemenettel, amelyre rossz választ ad, igen.

**Hogyan működik?** Két független forrás kell ugyanarra a kérdésre. Lehet kézzel kiszámolt eset a leírásból, a hivatalos leírás példája, vagy egy lassú, egyszerű megoldás. Az utóbbi az [[összehasonlító próba]]: sok kis, véletlen bemenet mindkettőnek, és az eltérések közül a legkisebb az ellenpélda.

**Mire használjuk?** Átvett kódnál, gyorsításnál, átírásnál: a régi változat is lehet a „lassú, de jó”.

**Mire figyelj?** Ha a két megoldás ugyanabból a forrásból való, nem független. Két AI egyetértése ezért gyenge érv: hasonló szövegekből tanultak. És ha ötszáz próbából nincs eltérés, nézd meg, hogy a bemenetek között **van-e** különleges: üres, egyelemű, ismétlődő.
:::

## Döntés

A végén három lehetőség van, és mindháromhoz tartozik indok:

| Döntés | Mikor | Mi marad utána |
| --- | --- | --- |
| **elfogadom** | minden követelményhez találtam sort és esetet, és értem minden sorát | a teszt, amellyel ellenőriztem |
| **javítom** | az alapötlet jó, a hiba helyét pontosan ismerem | a teszt, amely a hibás változaton elbukott |
| **elvetem** | nem értem, vagy több követelmény is hiányzik, vagy a javítás hosszabb, mint újraírni | a leírás és a teszt: ezek a következő változathoz is jók |

:::concept id=fo-dontes title="Elfogadás, javítás, elvetés"
**Milyen problémát old meg?** Ha nincs kimondott döntés, a kód „egyelőre” marad, és egy hónap múlva már senki nem tudja, ki ellenőrizte.

**Hogyan működik?** A döntéshez egy rövid jegyzet elég: mi volt a kérés, mit próbáltál ki, mi lett az eredmény, hogyan döntöttél. Ha valaki megkérdezi, miért bízol ebben a függvényben, ezt mutatod meg.

**Mire használjuk?** Minden átvett kódnál. A tesztkészlet közben megmarad, akkor is, ha a kódot eldobtad: a munkád egyik felét sem kell újrakezdeni.

**Mire figyelj?** Az elvetés nem kudarc, gyakran a legolcsóbb megoldás. És a felelősség a tiéd: a programodban lévő hibáért te felelsz, bárki írta is a sort.
:::

:::claim id=c-atnezes
A generált javaslatokat a felhasználónak kell átnéznie és ellenőriznie, mielőtt elfogadja őket.
:::

## A gyakorlatban

:::practice id=pr-negy kind=enterprise
**„A hibák nagy részét megfogja.”** A StackLab AI-támogatással készül, ezért a projekt saját szabálya, hogy az „igazolt” szóhoz AI-tól független bizonyíték kell. Hogy miért, arra jó példa a [16. fejezet](chapter:D2) vizsgamegoldása. Az első változata azt állította, hogy két megnevezett teszteset a hibák nagy részét megfogja. Jól hangzott, és az indoklás is logikus volt. Egy rövid program végigpróbálta az összes párt a kilenc hibás változaton: a megnevezett kettő **négyet** fogott meg, a legjobb pár **hatot**. A mondatot átírtuk. A mérés egy percig tartott, és nélküle ma is ott állna egy meggyőző, téves állítás.
:::

:::practice id=pr-torles kind=sysadmin
**A parancs, amely takarít.** Egy üzemeltető a harminc napnál régebbi naplók törlésére kért parancsot. A válasz rendben lévőnek látszott, csak a szűrő a **létrehozás** idejét nézte, nem az utolsó módosításét. A folyamatosan írt, élő naplók mind régen jöttek létre. Szerencsére előbb `-WhatIf` kapcsolóval futtatta: a PowerShell ilyenkor csak felsorolja, mit törölne. A listában ott volt az aznapi napló. Visszavonhatatlan műveletnél ez a sorrend: elolvasás, száraz próba, mentés, és csak utána a valódi futtatás.
:::

### Melyiket mikor?

:::alternatives id=alt-ellenorzes
| Módszer | Mit talál meg | Mit nem | Mikor válaszd |
| --- | --- | --- | --- |
| Elolvasás, konkrét értékkel | mellékhatás, kimaradt követelmény, ismeretlen név | ritka értékhatárok | mindig, elsőként |
| Saját teszt a leírásból | határok, különleges esetek | amire nem gondoltál | mindig, lehetőleg a kód előtt |
| Összehasonlítás egyszerű megoldással | olyan eset is, amely eszedbe sem jutott | ha a két megoldás ugyanúgy téved | gyorsított vagy bonyolult kódnál |
| Hivatalos leírás | kitalált vagy félreértett függvény | a te kérésed félreértése | minden ismeretlen névnél |
| Másik AI megkérdezése | új szempont, ötlet az esetekhez | közös tévedés | ötletnek, soha nem bizonyítéknak |
:::

:::misconception id=m-magabiztos
**Tévhit:** Ha ilyen részletesen elmagyarázza, akkor tudja. **Valójában:** a magyarázat is előállított szöveg, és nem a kód ellenőrzésének eredménye. **Miért fontos:** a meggyőző hang éppen ott altatja el a figyelmet, ahol a legnagyobb szükség volna rá.
:::

:::misconception id=m-lefut
**Tévhit:** Lefutott, tehát jó. **Valójában:** a hibaüzenet nélküli rossz eredmény a gyakoribb és a veszélyesebb. **Miért fontos:** a leállást azonnal észreveszed, a rossz számot csak akkor, amikor valaki már felhasználta.
:::

:::misconception id=m-nemkell
**Tévhit:** Ha az AI megírja, nem kell programozni tudni. **Valójában:** az ellenőrzéshez érteni kell, mit tesz a kód, és mit kellene tennie. **Miért fontos:** aki maga is meg tudná írni, percek alatt átnézi; aki nem, annak minden válasz jónak látszik.
:::

## Feladatok

:::worked id=mo-szavak
**A feladat** Egy iskolai újságnak kell. A kérés: *„Írj `leghosszabb(szoveg)` függvényt: add vissza a szöveg leghosszabb szavait listában. Ha több egyforma hosszú van, mindet, az első előfordulás sorrendjében, ismétlés nélkül. A szavak végén lévő írásjel nem számít bele. Üres szövegre üres lista.”* A válasz:

> `return max(szoveg.split(), key=len)`: a `max` a hossz alapján kiválasztja a leghosszabb szót.

**Terv** (1) A kérés mondatait követelményekre bontjuk: lista; több egyforma; sorrend; ismétlés nélkül; írásjel; üres. (2) Elolvassuk a kódot: melyik követelményhez melyik sor tartozik? (3) Mindegyikhez egy eset, kézzel számolva. (4) Döntés.

**Megvalósítás** Már az elolvasás is sokat mond: a `max` egyetlen szót ad, tehát a lista, a több egyforma és az ismétlés is kimaradt. Az írásjelről nincs szó, üres szövegre a `max` hibával leáll. Hat követelményből egy sem teljesül hiánytalanul, ezért **elvetem**; a leírás és az esetek megmaradnak, és a saját változatot már ezek ellenőrzik:

```python id=ex6 level=3
def leghosszabb(szoveg):
    szavak = [szo.strip(".,!?;:") for szo in szoveg.split()]
    hossz = max([len(szo) for szo in szavak], default=0)
    eredmeny = []
    for szo in szavak:
        if szo and len(szo) == hossz and szo not in eredmeny:
            eredmeny.append(szo)
    return eredmeny

ESETEK = [
    ("Ma este hangverseny lesz.", ["hangverseny"]),
    ("piros alma, sárga körte", ["piros", "sárga", "körte"]),
    ("kutya vagy macska? kutya!", ["macska"]),
    ("alma, körte!!!", ["körte"]),
    ("sok, sok alma alma", ["alma"]),
    ("", []),
    ("... !", []),
]
for szoveg, vart in ESETEK:
    kapott = leghosszabb(szoveg)
    assert kapott == vart, f"{szoveg!r}: {vart} kellene, de {kapott} lett"
print(len(ESETEK), "eset rendben")
```

```output for=ex6
7 eset rendben
```

**Ellenőrzés** Minden követelményhez van eset. Az utolsó kettő különleges bemenet: üres, illetve csak írásjelekből álló szöveg. A döntés egy mondatban: *elvetve, mert egyetlen szót ad lista helyett, és üres szövegre leáll; a saját változat hét eseten átment.*
:::

:::explain for=ex6
- L1-2: A saját változat először szavakra vág, és a szavak széléről leveszi az írásjeleket.
- L3: A legnagyobb hossz. Üres listára a `max` hibát adna, a `default` miatt 0 lesz.
- L4-7: Az eredeti sorrendben haladunk, és azt a szót vesszük fel, amelyik nem üres, elég hosszú, és még nincs a listában.
- L8: Mindig lista az eredmény, akkor is, ha egyetlen szó van benne, vagy egy sem.
- L10-12: Az esetek a kérés mondataiból készültek. Az első szokásos, a másodikban három szó egyforma hosszú, és a szöveg sorrendjében kell állniuk.
- L13-15: Három hihető félreértés próbája: nem a leggyakoribb szó kell, az írásjel nem számít a hosszba, és egy szó csak egyszer szerepelhet.
- L16-18: A két különleges eset: üres szöveg, és olyan, amelyben csak írásjelek vannak.
- L19-22: Minden esetre egy hívás; az üzenet megnevezi a bemenetet, a várt és a kapott eredményt.
:::

:::exercise id=gy-jelszo objective="o2 o3 o4" kind=debug ladder=guided check=gy_jelszo
**A jelszóellenőrző.** A kérés: *„Írj `eros(jelszo, nev)` függvényt. Erős a jelszó, ha legalább 12 karakteres, van benne számjegy, de nem csupa számjegy, és nem tartalmazza a felhasználó nevét, a kis- és nagybetűtől függetlenül.”* A kapott válasz lent van; a magyarázata szerint *„mind a négy feltételt ellenőrzi”*.

1. Írd fel a négy feltételt, és keresd meg mindegyikhez a sort.
2. Vidd végig fejben az `eros("abcdefghijk1", "Anna")` hívást. Hány karakter ez?
3. Írd meg a `teszt(eros)` függvényt a leírásból. Bukjon el a kapott változaton.
4. Döntsd el: javítod vagy elveted? Javítsd ki a függvényt.
:::

```python starter=gy-jelszo
def eros(jelszo, nev):
    if len(jelszo) <= 12:
        return False
    if jelszo.isdecimal():
        return False
    return nev not in jelszo


def teszt(eros):
    assert eros("abcdefghijklm123", "Anna")


teszt(eros)
print("rendben")
```

```python solves=gy-jelszo
def eros(jelszo, nev):
    if len(jelszo) < 12:
        return False
    if jelszo.isdecimal() or not any(jel.isdecimal() for jel in jelszo):
        return False
    return nev.lower() not in jelszo.lower()


def teszt(eros):
    esetek = [
        ("abcdefghijk1", "Anna", True),
        ("abcdefghij1", "Anna", False),
        ("abcdefghijkl", "Anna", False),
        ("123456789012", "Anna", False),
        ("123456-789012", "Anna", True),
        ("2024-anna-jelszava", "Anna", False),
        ("2024-Anna-jelszava", "Anna", False),
    ]
    for jelszo, nev, vart in esetek:
        kapott = eros(jelszo, nev)
        assert kapott == vart, f"{jelszo!r}, {nev}: {vart} kellene, de {kapott} lett"


teszt(eros)
print("rendben")
```

:::hint for=gy-jelszo level=1
Három feltétellel van baj: kettő mást vizsgál, mint kellene, egynek pedig nincs is sora. Mit ad a függvény a `"zold-hajo-lassan"` jelszóra?
:::

:::hint for=gy-jelszo level=2
A „van benne” az `any`. A „legalább 12” a 12-t is megengedi. A névnél mindkét oldalt alakítsd kisbetűssé. Tesztnek feltételenként legalább egy olyan jelszó kell, amely **csak** azon az egy feltételen bukik el.
:::

:::solution for=gy-jelszo
A „van benne számjegy” feltételhez egyetlen sor sem tartozik, hiába állítja a magyarázat. A hossz és a név sora megvan, de mást ellenőriz, mint amit a leírás kér: kizárja a pontosan 12 karaktereset, és átengedi a kisbetűvel írt nevet.

Az ilyen esethez jó szabály, hogy minden hibás eset **egyetlen** okból legyen hibás. Az `"anna1"` jelszó két okból is gyenge: rövid, és benne van a név. Ha a függvény elutasítja, nem derül ki, melyik feltételt vette észre.
:::

:::exercise id=gy-harom objective="o3 o4" kind=program ladder=independent check=gy_harom
**Három válasz, egy kérés.** Egy virágbolt akciója: *minden negyedik szál ingyen van. A `fizetendo(szal, ar)` függvény adja meg a végösszeget; a `szal` 0 vagy több egész szám, az `ar` egy szál ára egész forintban, az eredmény is egész szám.*

Írj egy `elfogad(valaszok)` függvényt. A `valaszok` szótár: név → függvény. Az eredmény azoknak a neve ábécérendben, amelyek megfelelnek a leírásnak. A `print` alatti három választ kaptad, de az ellenőrzés másokat is kipróbál, jókat és rosszakat.
:::

```python starter=gy-harom
def elfogad(valaszok):
    return sorted(valaszok)


VALASZOK = {
    "első": lambda szal, ar: szal * ar - (ar if szal >= 4 else 0),
    "második": lambda szal, ar: (szal - szal // 4) * ar,
    "harmadik": lambda szal, ar: szal * ar * 0.75,
}
print(elfogad(VALASZOK))
```

```python solves=gy-harom
def elfogad(valaszok):
    esetek = [
        (0, 500, 0),
        (1, 500, 500),
        (3, 500, 1500),
        (4, 500, 1500),
        (5, 500, 2000),
        (7, 500, 3000),
        (8, 500, 3000),
        (12, 490, 4410),
    ]
    jok = []
    for nev, fizetendo in valaszok.items():
        eredmenyek = [fizetendo(szal, ar) for szal, ar, vart in esetek]
        if eredmenyek == [vart for szal, ar, vart in esetek]:
            jok.append(nev)
    return sorted(jok)


VALASZOK = {
    "első": lambda szal, ar: szal * ar - (ar if szal >= 4 else 0),
    "második": lambda szal, ar: (szal - szal // 4) * ar,
    "harmadik": lambda szal, ar: szal * ar * 0.75,
}
print(elfogad(VALASZOK))
```

:::hint for=gy-harom level=1
Számold ki kézzel, mennyit kell fizetni 3, 4, 5, 7 és 8 szálért. A várt értékeket ne a három válaszból vedd.
:::

:::hint for=gy-harom level=2
Az első válasz 4 és 7 szál között jó. A harmadik a 4 többszöröseinél ad jó számot. Melyik darabszám leplezi le mindkettőt? És mi van a nulla szállal?
:::

:::solution for=gy-harom
Csak a második felel meg.

Vedd észre, milyen könnyű volna elfogadni a másik kettőt: négy szálra mindhárom ugyanazt az összeget adja, és éppen négyet próbálna ki először mindenki. Az 1 szál a harmadikat, a 8 szál az elsőt leplezi le.
:::

:::exercise id=gy-atnezes objective="o1 o2 o3 o4" kind=debug ladder=independent check=gy_atnezes place=folder start=foglalas
**Átnézés a saját mappában.** Hozd létre a kiinduló mappát. A `keres.md` egy zenekari próbaterem foglalásairól szól, a `valasz.md` a kapott magyarázat, a `foglalas.py` a kapott függvény.

1. Olvasd el a kérést, és bontsd követelményekre.
2. Írj `teszt_foglalas.py` néven tesztet a **kérésből**. A kapott függvényen el kell buknia.
3. Javítsd ki a `foglalas.py` fájlt, vagy írd újra.
4. Írj `atnezes.md` fájlt három címmel: `Kérés` (a követelmények), `Ellenpélda` (bemenet, kapott, várt) és `Döntés` (elfogadom, javítom vagy elvetem, és miért).

Az ellenőrzés a tesztedet a kapott függvényen és olyan változatokon is lefuttatja, amelyek csak egy-egy követelményt sértenek.
:::

:::hint for=gy-atnezes level=1
Négy dolog van a kérésben, amelyre a kód könnyen rosszul felel: egymásba érő foglalások, egymást **tartalmazó** foglalások, rendezetlen bemenet, és az, hogy a kapott lista maradjon érintetlen.
:::

:::hint for=gy-atnezes level=2
Próbáld ki ezt: `[(9, 14), (10, 11)]`. Meddig foglalt a terem? Az utolsó követelményhez mentsd el a listát másolatban, hívd meg a függvényt, és hasonlítsd össze.
:::

:::solution for=gy-atnezes
A kapott kód három követelményt sért: a tartalmazott foglalás megrövidíti a tartalmazót, az éppen egymásba érőket nem vonja össze, és átrendezi a hívó listáját. A magyarázat mindhármat jónak állította.

A `javítom` döntés jól indokolható: az alapötlet (rendezés, majd végigmenés) helyes, a három hiba helye pontosan ismert. Az `elvetem` is lehet jó döntés, ha gyorsabban megírod magad. Az nem jó indok, hogy „jobban néz ki”.
:::

:::exercise id=gy-kereso objective="o3" kind=program ladder=transfer check=gy_kereso
**Ellenpélda-kereső.** Írj egy `keres(kapott, jo, general, probak)` függvényt, amelyet bármilyen listás feladathoz használhatsz. A `general(i)` az i-edik próbabemenetet, egy listát ad (`i` 0-tól `probak - 1`-ig). Az eredmény egy pár: hány próbánál tért el a két függvény, és a **legrövidebb** ilyen bemenet (egyformán rövideknél az első), vagy `None`, ha nem volt eltérés.

Két nehezítés, mert átvett kódról van szó: a `kapott` módosíthatja a listát, amelyet kap. Ettől még a `jo` függvénynek és az eredménynek az eredeti bemenet kell.
:::

```python starter=gy-kereso
def keres(kapott, jo, general, probak):
    return 0, None


kapott = lambda szamok: sum(sorted(set(szamok))[-2:])
jo = lambda szamok: sum(sorted(szamok)[-2:])
print(keres(kapott, jo, lambda i: [i % 3, 5, i % 5][: 2 + i % 2], 30))
```

```python solves=gy-kereso
def keres(kapott, jo, general, probak):
    darab, legkisebb = 0, None
    for i in range(probak):
        bemenet = general(i)
        if kapott(list(bemenet)) != jo(list(bemenet)):
            darab += 1
            if legkisebb is None or len(bemenet) < len(legkisebb):
                legkisebb = bemenet
    return darab, legkisebb


kapott = lambda szamok: sum(sorted(set(szamok))[-2:])
jo = lambda szamok: sum(sorted(szamok)[-2:])
print(keres(kapott, jo, lambda i: [i % 3, 5, i % 5][: 2 + i % 2], 30))
```

:::hint for=gy-kereso level=1
Mindkét függvény a bemenet saját másolatát kapja. Így mindegy, mit tesznek vele.
:::

:::hint for=gy-kereso level=2
Az üres lista is lehet ellenpélda, ráadásul a legrövidebb. Ezért a „még nincs találat” esetet `is None` vizsgálja, ne a lista igazságértéke.
:::

:::solution for=gy-kereso
Ez a néhány sor a saját eszközöd lett: bármikor előveheted, ha egy gyorsabb vagy kapott megoldást össze akarsz vetni egy egyszerűvel.

Az `if not legkisebb` hibás volna: az üres lista hamisnak számít, és a program egy hosszabb ellenpéldára cserélné. Érdekes, hogy az ellenőrző eszköz hibája éppen olyan különleges esetnél volna, amilyet keresni szoktunk vele.
:::

## Ellenőrző kérdések

:::check id=k-elobb objective=o1
Mikor érdemes megírni a tesztet egy olyan függvényhez, amelyet AI-tól kérsz?

- [x] A kérés elküldése előtt, a leírásból.
  Így a várt értékeket nem befolyásolja a kapott kód, és a kérés hézagai is kiderülnek.
- [ ] Miután átnéztem a kapott kódot.
  Jobb, mint semmi, de könnyen a kód logikáját írod bele.
- [ ] Megkérem az AI-t, hogy írja meg azt is.
  Ötletnek jó; bizonyítéknak nem, mert a két szöveg ugyanazt a félreértést tartalmazhatja.
:::

:::solution for=k-elobb
Előtte.

Gyakran az derül ki közben, hogy magad sem döntötted el, mi legyen üres bemenetnél. Ezt jó a kérésbe beleírni.
:::

:::check id=k-hezag objective=o1
A kérés: *„Vedd ki a listából az ismétlődőket.”* Mi hiányzik belőle leginkább?

- [ ] Hogy milyen gyors legyen.
  Kis listánál mindegy.
- [ ] Hogy melyik Python-verzióhoz készüljön.
  Néha számít, itt nem.
- [x] Hogy megmaradjon-e az eredeti sorrend, és melyik példány maradjon.
  A `set` például nem őrzi meg a sorrendet, mégis megfelel a kérés szövegének.
:::

:::solution for=k-hezag
A sorrend.

Jó leírás: *az első előfordulások maradjanak, az eredeti sorrendben; új lista készüljön*. Egy példával: `[3, 1, 3, 2]` → `[3, 1, 2]`.
:::

:::check id=k-magyaraz objective=o2
A magyarázat szerint a függvény „üres listára nullát ad”. A kódban ez áll: `return sum(lista) / len(lista)`. Mit teszel?

- [x] A kódnak hiszek: üres listára nullával osztana, és leállna.
  A gép a kódot hajtja végre, a magyarázatot nem.
- [ ] A magyarázatnak hiszek, biztosan van rá külön ág.
  Ha volna, látszana.
- [ ] Megkérdezem az AI-t, melyik igaz.
  Futtatni gyorsabb, és biztos választ ad.
:::

:::solution for=k-magyaraz
A kód dönt.

Egyetlen hívás elég: `atlag([])`. A magyarázat arra jó, hogy tudd, mit **kellene** találnod.
:::

:::check id=k-mellek objective=o2
Melyik függvénynek van mellékhatása?

- [ ] `def f(l): return sorted(l)`
  Új listát készít, az eredetit nem bántja.
- [x] `def f(l): l.append(0); return max(l)`
  A hívó listája egy elemmel hosszabb lesz.
- [ ] `def f(l): l = l + [0]; return max(l)`
  A `+` új listát készít, és csak a helyi név mutat rá.
:::

:::solution for=k-mellek
A második.

A visszaadott érték mindhárom esetben rendben lehet, ezért egy szokásos teszt nem jelez. A mellékhatásra külön kell rákérdezni: mi lett a listával a hívás után?
:::

:::check id=k-kor objective=o3
Az AI a függvényhez tíz tesztet is írt, és mind zöld. Mit bizonyít ez?

- [ ] Hogy a függvény megfelel a leírásnak.
  Csak akkor, ha a várt értékek a leírásból származnak.
- [x] Hogy a függvény és a tesztek egyetértenek.
  Ha mindkettő ugyanazt a félreértést követi, akkor is zöld.
- [ ] Semmit, a tíz teszt törölhető.
  Az esetek ötletnek jók: a várt értékeket kell kézzel ellenőrizni.
:::

:::solution for=k-kor
Az egyetértésüket.

Gyors ellenőrzés: válassz ki kettőt a kellemetlenebbek közül, és számold ki kézzel a leírás alapján.
:::

:::check id=k-ellenpelda objective=o3
Egy összehasonlító próba 1000 véletlen listából egyetlen eltérést sem talált. A listák mind 50–100 eleműek voltak, 0 és 1 000 000 közötti számokkal. Mi a legjobb következő lépés?

- [ ] Elfogadom, ezer próba elég.
  Ezer hasonló próba egyetlen csoportból való.
- [x] Kisebb listákkal és kevés különböző számmal is lefuttatom.
  Az üres, az egyelemű és az ismétlődő esetek így egyáltalán nem fordultak elő.
- [ ] Tízezer próbát futtatok ugyanígy.
  Több ugyanolyan próba nem hoz új helyzetet.
:::

:::solution for=k-ellenpelda
Kicsi, ismétlődő bemenetek.

Egymillió lehetséges szám között ötvenből ritkán lesz két egyforma. A 0–9 közötti számokból álló hatelemű listában szinte mindig van.
:::

:::check id=k-dontes objective=o4
A kapott 40 soros függvény minden teszteden átment, de egy részét nem érted. Mi a jó döntés?

- [ ] Elfogadom, a teszt a lényeg.
  Ha elromlik vagy változik a követelmény, neked kell hozzányúlni.
- [x] Addig nem fogadom el, amíg nem értem; ha nem sikerül, egyszerűbbet kérek vagy írok.
  A megértés is az elfogadás feltétele.
- [ ] Kitörlöm a nem értett részt.
  Próba nélkül ez újabb hibaforrás.
:::

:::solution for=k-dontes
Előbb megérteni.

Lépésenkénti futtatással, köztes értékekkel gyakran negyedóra alatt kiderül, mit tesz. Ha nem, a hosszú, érthetetlen megoldás drágább, mint egy rövid, lassabb.
:::

:::check id=k-elvet objective=o4
A kapott függvény hat követelményből kettőt teljesít. Melyik indoklás a legjobb?

- [ ] Elvetem, mert az AI kódja nem megbízható.
  Ez a szerzőről szól, nem a kódról.
- [ ] Javítom, mert kár volna kidobni.
  A ráfordított tíz másodpercet nem kell megmenteni.
- [x] Elvetem, mert négy követelmény hiányzik; a leírás és a teszt marad a következő változathoz.
  Megnevezi az okot, és azt is, ami megőrzendő.
:::

:::solution for=k-elvet
A harmadik.

A jó indoklás akkor is megállna, ha a kódot egy kolléga írta volna. A kódot nézzük át, nem azt, aki vagy ami írta.
:::

## Vizsgafeladat

:::exam id=v-meroora objective="o2 o3 o4" check=v_meroora
**A vízóra.** A kérés: *„Írj `fogyasztas(allasok)` függvényt. A bemenet egy vízóra havi állásainak listája időrendben, egész számok 0 és 9999 között. Az eredmény a hónapok fogyasztása: a szomszédos állások különbségeinek listája. A számláló négyjegyű: 9999 után 0-ról folytatja, egy hónap alatt legfeljebb egyszer fordul át. Ha kevesebb mint két állás van, az eredmény üres lista. A kapott lista ne változzon.”* A válasz:

> Az `abs` gondoskodik róla, hogy átforduláskor se legyen negatív az eredmény. A függvény minden bemenetre helyes.

```
def fogyasztas(allasok):
    kulonbsegek = []
    while len(allasok) > 1:
        elozo = allasok.pop(0)
        kulonbsegek.append(abs(allasok[0] - elozo))
    return kulonbsegek
```

Írd meg a `teszt(fogyasztas)` függvényt és a helyes `fogyasztas` függvényt. Az ellenőrzés a tesztedet egy jó és hat hibás változaton próbálja ki; az egyik a fenti.

Szövegben: adj egy-egy ellenpéldát a válasz két hibájára, és írd le a döntésedet egy mondatban.
:::

:::solution for=v-meroora
Két hiba van. Az `abs` a 9990 → 10 átfordulásnál 9980-at ad 20 helyett. A `pop(0)` pedig kiüríti a hívó listáját.

```python id=ex7 level=3
def fogyasztas(allasok):
    """A szomszédos állások különbsége; a számláló 9999 után 0-ról indul."""
    return [(uj - regi) % 10000 for regi, uj in zip(allasok, allasok[1:])]

def teszt(fogyasztas):
    esetek = [
        ([], []),
        ([120], []),
        ([120, 135, 151], [15, 16]),
        ([120, 120], [0]),
        ([9990, 10], [20]),
        ([9999, 0], [1]),
        ([5000, 4999], [9999]),
    ]
    for allasok, vart in esetek:
        eredeti = list(allasok)
        kapott = fogyasztas(allasok)
        assert kapott == vart, f"{eredeti}: {vart} kellene, de {kapott} lett"
        assert allasok == eredeti, f"{eredeti}: a kapott lista megváltozott"

teszt(fogyasztas)
print("rendben")
```

```output for=ex7
rendben
```

**A szöveges kérdés.** Az első hibára `[9990, 10]`: a válasz 9980, a helyes érték 20. A másodikra bármely két állás: a hívás után a lista egyetlen elemből áll. Döntés például: *elvetem, mert mindkét hiba az alapötletből következik (`abs` és `pop`), és a helyes változat rövidebb.* A javítás is elfogadható döntés, ha megnevezi a két hibát.

**Értékelés.** A megoldás jó, ha a függvény az átfordulást és a rövid listákat is kezeli, és érintetlenül hagyja a bemenetet; a teszt pedig mind a hat hibás változatot megfogja, köztük azt is, amelyik 9999-cel számol 10000 helyett. A szöveges rész akkor teljes, ha az ellenpéldában a bemenet, a kapott és a várt érték is szerepel.
:::

:::explain for=ex7
- L1-3: A helyes változat. A `zip` párba állítja minden állást a rákövetkezővel. A `% 10000` a negatív különbséget is a 0–9999 közé hozza: −9980-ból 20 lesz. Ezt a docstring is kimondja, mert a kódból nem magától értetődő.
- L5-6: A teszt a kérésből készült: bemenet és várt eredmény párjai.
- L7-9: Nulla és egy állásból nem lesz különbség, háromból kettő lesz.
- L10: A nulla fogyasztás **nem** egy teljes kör.
- L11-14: A számláló átfordulása. A `[9999, 0]` pont a határon van: itt derül ki a 9999 és a 10000 közti tévedés. Az utolsó a lehető legnagyobb fogyasztás.
- L15-19: Minden esetnél két dolgot ellenőrzünk: az eredményt, és hogy a kapott lista nem változott meg. Az utóbbihoz a hívás **előtt** kell másolat.
- L21-22: Futtatjuk a tesztet, és jelezzük, hogy lefutott.
:::

## A saját programod

:::project id=pj-atvetel builds_on="D2" check=pj_atvetel place=folder
**Egy átvett függvény a saját programodban.** Válassz egy olyan apró funkciót, amely régóta hiányzik valamelyik projektedből: szebb időkiírás, rendezés más szempont szerint, egy új összesítés. Írd meg hozzá a leírást, és **mástól** szerezz rá megoldást: AI-tól, könyvből, fórumról vagy egy ismerőstől. Ha egyik sem kéznél lévő, kérd el saját magadtól: írd meg most, és nézd át két nap múlva, mintha más írta volna.

Követelmények a projektmappára, amelyet megadsz:

- van benne `atnezes.md` a `Kérés`, `Forrás`, `Ellenpélda` és `Döntés` címmel, mindegyik kitöltve;
- a `Kérés` legalább három követelményből áll, külön sorokban;
- a `Döntés` tartalmazza az *elfogadom*, a *javítom* vagy az *elvetem* szót, és az indokot;
- van legalább egy `teszt_` kezdetű fájl, amely hiba nélkül lefut, és legalább három `assert` vizsgálatot végez el futás közben.

**Amit te döntesz el:** mi a funkció, és honnan veszed. Ha nem találsz ellenpéldát, azt írd az `Ellenpélda` alá, hogy milyen eseteket próbáltál ki.
:::

:::hint for=pj-atvetel level=1
A leírást és a tesztet írd meg, mielőtt a megoldást megnéznéd. Ha már láttad, takard le, és a kérésből dolgozz.
:::

:::hint for=pj-atvetel level=2
Három jó követelmény például: mit ad szokásos bemenetre, mit ad üresre, és mit nem szabad megváltoztatnia. Ha a megoldásban ismeretlen függvény van, a hivatalos leírásban nézd meg, mielőtt lefuttatod.
:::

:::solution for=pj-atvetel
Nincs egyetlen jó megoldás. Egy lehetséges jegyzet: *Kérés:* a kiesés hossza `1 óra 5 perc` alakban; 60 perc alatt csak perc; 0-ra `0 perc`. *Forrás:* AI. *Ellenpélda:* 60 → `1 óra 0 perc`, a várt `1 óra`. *Döntés:* javítom, egyetlen feltétel hiányzott.

Nézd meg végül, mennyi időt töltöttél a kérés megírásával, és mennyit a kóddal. Ha a leírás tartott tovább, jól csináltad.
:::

:::summary
- Az AI kódja akkor is rendezett, ha hibás. A magyarázat sem bizonyíték, csak szöveg.
- Előbb a leírás és a teszt, utána a kód. Ahol két válasz eltér, ott a kérés volt hiányos.
- Olvasáskor minden követelményhez keress sort, és figyelj a mellékhatásra.
- Egyetlen ellenpélda elég az elvetéshez. A várt érték a kódtól független forrásból jön.
- Összehasonlító próba: lassú, egyszerű változat, sok kicsi, ismétlődő bemenet.
- A döntés: elfogadom, javítom, elvetem; bizonyítékkal, a kódról és nem a szerzőjéről.
- Következik a [19. fejezet](chapter:K4): két régi programod, Git, tesztek, és egy követelmény, amely nem fér bele kényelmesen.
:::
