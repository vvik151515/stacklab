---
id: E2a
title: "AI által írt kód ellenőrzése I: egyetlen függvény"
title_en: "Checking AI-written code I: a single function"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Egy kérésből pontos leírást készítesz: bemenet, kimenet, határok, különleges esetek, mielőtt kódot fogadnál el hozzá.", competency: code-review}
  - {id: o2, text: "Egy kapott függvényt elolvasol, és megmondod, mit csinál valójában, akkor is, ha a mellé írt magyarázat mást állít.", competency: code-review, writes: false}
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
    kapott = szokoev(ev)
    jel = "rendben" if kapott == vart else "HIBA"
    print(ev, kapott, jel)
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
- L5-7: Minden évnél megjegyezzük, mit adott a függvény, és összevetjük azzal, ami a szabályból következik. Mindet kiírjuk, nem állunk meg az első eltérésnél. A 2000-es sor `HIBA` jelzése mutatja meg a hiányzó harmadik részt.
:::

A századfordulók közül minden negyedik mégis szökőév: 2000 az volt. A magyarázat meggyőző, a kód egyezik vele, és mindkettő ugyanazt hagyta ki. Három véletlenül választott évvel ezt valószínűleg nem veszed észre: 2001 és 2099 között nincs is olyan év, amelynél kiderülne.

A hiba nem figyelmetlenség. A modell olyan szöveget állít elő, amely **hasonlít** a jó válaszra. Ami sokszor szerepel együtt, azt jól adja vissza; ami ritka kivétel, az könnyen kimarad. Az eredmény a [[hihető hiba]].

:::concept id=fo-hiheto title="Hihető hiba"
**Milyen problémát old meg?** Egy kezdő kódján gyakran ránézésre látszik, hogy valami nincs rendben. Az AI kódja akkor is rendezett, ha rossz. A külső tehát nem mond semmit a tartalomról.

**Hogyan működik?** A nyelvi modell a kérés folytatásaként valószínű szöveget ír. A magyarázat **ugyanígy** készül, nem a kód elemzéséből: ezért lehet a magabiztos mondat és a hibás sor teljes összhangban. Jellegzetes fajtái: kimaradt határ vagy kivétel, csendben eldöntött kérdés, figyelmen kívül hagyott követelmény, nem létező függvény.

**Miről ismered fel?** Szép kód, magabiztos magyarázat, és egyetlen kipróbált példa. A hibát ott keresd, ahol a tesztnél is: a határokon, a kivételeknél, az üres bemenetnél. Ha ismeretlen függvénynévvel találkozol, annál is.

**Mire figyelj?** A „minden esetre működik” mondat nem bizonyíték, csak szöveg. A saját rossz érzésed sem az. Bizonyíték az, amit le lehet futtatni.
:::

:::claim id=c-latszat
Az AI-kódsegéd olyan kódot is adhat, amely helyesnek látszik, de a nyelvtana vagy a jelentése hibás, vagy nem azt teszi, amit a fejlesztő szeretett volna.
:::

:::claim id=c-majdnem
Egy 2025-ös felmérésben a fejlesztők 66%-a jelölte meg gondként a majdnem jó, de nem egészen helyes AI-megoldásokat.
:::

Az egyik fajta szerencsére azonnal kiderül. A kérés: *„Számold ki a pontszámok átlagát a `statistics` modullal.”* Futtasd a választ, és olvasd el az üzenetet: a modul hiányzik, vagy csak valami belőle?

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

**Miről ismered fel?** Olyan mondatot írsz, amelyben ez áll: „értelmesen”, „szépen”, „ahogy szokás”. Ezek helyén a leírásban döntésnek kellene állnia. Ha a leírás kész, a tesztet még a kód **előtt** meg tudod írni, és akkor nem befolyásol az, amit a válaszban látsz.

**Mire figyelj?** Külső szolgáltatásnak ne küldj jelszót, személyes adatot vagy olyan kódot, amelynek a kiadásáról nem te döntesz. A leíráshoz ezek szinte soha nem is kellenek: kitalált példa is megteszi.
:::

:::exercise id=pb-nyitott objective=o1 kind=design ladder=try check=pb_nyitott
**Mi dől el, és mi marad nyitva?** A kérés: *„Írj `kerekit(ar)` függvényt. A bolt végösszegét 5 forintra kerekíti. Az ár egész szám, 0 vagy több.”* Mindegyik kérdéshez írd be: `"eldől"` vagy `"nyitott"`.
:::

```python starter=pb-nyitott
# a) Lehet-e a bemenet 12,5?
a = "?"

# b) Lehet-e nulla?
b = "?"

# c) Mi legyen a 12 forintból: 10 vagy 15?
c = "?"

# d) Az eredmény szám legyen (15), vagy szöveg ("15 Ft")?
d = "?"

# Két válasz érkezett: 13-ra az egyik 10-et, a másik 15-öt ad. Melyik kérdés maradt nyitva? A betűje:
oka = "?"
```

```python solves=pb-nyitott
a = "eldől"
b = "eldől"
c = "nyitott"
d = "nyitott"
oka = "c"
```

:::hint for=pb-nyitott level=1
Keresd meg a kérésben azt a szót, amelyik a kérdésre válaszol. Ha csak **sejted** a választ, az nyitott.
:::

:::solution for=pb-nyitott
Az „egész szám, 0 vagy több” eldönti az első kettőt. A „kerekíti” szó viszont nem mondja meg, **merre**: a legközelebbihez vagy mindig lefelé. A kimenet alakjáról sincs szó.

Aki a boltból tudja, hogyan kerekítenek a pénztárnál, könnyen eldöntöttnek hiszi a harmadikat. A kérést viszont olyasvalaki olvassa, aki nem járt ott. A jó leírás így folytatódna: *a legközelebbi 5-tel osztható egész számra; 12 → 10, 13 → 15*.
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

**Miről ismered fel?** Kaptál egy függvényt, és le tudnád futtatni. Állj meg előtte két percre. AI kódjára, másik ember kódjára és a saját tegnapi kódodra ugyanígy: a teszt csak azt nézi, amire rákérdezel, az olvasás azt is megtalálja, ami eszedbe sem jutott.

**Mire figyelj?** Vigyél végig egy konkrét bemenetet, és mondd ki minden sor után, mi van a változókban. „Átfutottam, jónak látszik” nem átnézés. Amit nem értesz, azt ne vedd át: ha elromlik, neked kell megjavítani.
:::

:::viz id=v-atnezes kind=review
```json
{"title": "Melyik mondathoz melyik sor tartozik?", "items": [{"request": "Egy múzeum kérése: „Írj csoportjegy(letszam) függvényt, amely megadja a fizetendő összeget.” A részleteket öt mondat írja le.", "code": ["def csoportjegy(letszam):", "    if letszam == 0:", "        return None", "    fizet = letszam - letszam // 20", "    ar = 1800", "    if letszam > 10:", "        ar = ar * 0.8", "    return fizet * ar"], "needs": [{"text": "Egy jegy ára 1800 forint.", "lines": [5], "holds": true, "call": "csoportjegy(3)", "got": "5400", "want": "5400", "why": "A 8. sor ezzel az árral szoroz."}, {"text": "Legalább 10 főtől mindenki 20% kedvezményt kap.", "lines": [6, 7], "holds": false, "call": "csoportjegy(10)", "got": "18000", "want": "14400", "why": "A „legalább 10” a 10-et is jelenti, a > jel viszont kihagyja. Tizenegy főtől már jó, ezért könnyű nem észrevenni."}, {"text": "Minden huszadik ember ingyen mehet be.", "lines": [4], "holds": true, "call": "csoportjegy(40) == 38 * 1440", "got": "True", "want": "True", "why": "Az egész osztás megadja, hányszor van meg a 20 a létszámban: 40 főnél ketten nem fizetnek, 38-an igen."}, {"text": "Nulla vagy negatív létszámnál az eredmény None.", "lines": [2, 3], "holds": false, "call": "csoportjegy(-3)", "got": "-3600", "want": "None", "why": "A feltétel csak a nullát nézi. A negatív létszám továbbmegy, és negatív összeg lesz belőle."}, {"text": "Az összeg egész szám.", "lines": [], "holds": false, "call": "csoportjegy(11)", "got": "15840.0", "want": "15840", "why": "Egyetlen sor sem foglalkozik ezzel. A 0.8-cal szorzás törtszámot ad, akkor is, ha a tizedespont után nulla áll."}]}, {"request": "Egy hírportál kérése: „Írj rovidit(cim, hossz) függvényt, amely egy cikk címét rövidíti a listához.”", "code": ["def rovidit(cim, hossz):", "    if not cim:", "        return \"névtelen\"", "    if len(cim) <= hossz:", "        return cim", "    return cim[:hossz] + \"...\""], "needs": [{"text": "Üres cím helyett az eredmény a „névtelen” szó.", "lines": [2, 3], "holds": true, "call": "rovidit('', 10)", "got": "'névtelen'", "want": "'névtelen'", "why": "Az üres szöveg hamisnak számít, a not megfordítja."}, {"text": "Ha a cím legfeljebb hossz karakteres, változatlan marad.", "lines": [4, 5], "holds": true, "call": "rovidit('Eső jön', 7)", "got": "'Eső jön'", "want": "'Eső jön'", "why": "A <= a pontosan egyforma hosszút is átengedi, ahogy a „legfeljebb” kéri."}, {"text": "A levágott cím a három ponttal együtt sem hosszabb, mint hossz.", "lines": [6], "holds": false, "call": "rovidit('Macskafogó', 8)", "got": "'Macskafo...'", "want": "'Macsk...'", "why": "A szelet már maga is hossz karakter, a pontok pedig ráadásként kerülnek mögé: 8 helyett 11 karakter lett."}, {"text": "A három pont előtt ne legyen szóköz.", "lines": [], "holds": false, "call": "rovidit('Vihar és köd jön', 6)", "got": "'Vihar ...'", "want": "'Vih...'", "why": "Erről egyetlen sor sem szól. A 6. karakter éppen a szóköz, és ott marad a pontok előtt."}]}]}
```
Vedd sorra a kérés mondatait. Mindegyikhez keresd meg azt a sort, amelyik **dönt** róla, aztán mondd meg, pontosan azt teszi-e. Lesz olyan mondat, amelyhez nem tartozik sor: ezen a legkönnyebb átsiklani, mert a hiányzó sor nem látszik. A két kérés egymástól független.
:::

:::exercise id=pb-igert objective=o2 kind=predict ladder=try check=pb_igert
**Mit ígér, és mit ad?** A kérés: *„Add meg a három legjobb **különböző** pontszámot, csökkenő sorrendben.”* A magyarázat szerint a függvény „kiválasztja a három legnagyobb értéket”. A kód:

```python runnable=false
def dobogo(pontok):
    return sorted(pontok, reverse=True)[:3]
```
:::

```python starter=pb-igert
# Mit ad valójában a dobogo([90, 70, 90, 85]) hívás?
valodi = "?"

# Mit kellene adnia a kérés szerint?
kert = "?"

# Mit ad a dobogo([60]) hívás: listát, hibát vagy None-t? Írd be magát az eredményt, vagy a "hiba" szót.
rovid = "?"

# Megváltozik a hívó listája? "igen" vagy "nem"
valtozik = "?"
```

```python solves=pb-igert
valodi = [90, 90, 85]
kert = [90, 85, 70]
rovid = [60]
valtozik = "nem"
```

:::hint for=pb-igert level=1
Haladj belülről kifelé: előbb a rendezett lista, aztán a szelet. A `sorted` és a `sort` közül most melyik áll ott?
:::

:::solution for=pb-igert
A rendezés után `[90, 90, 85, 70]` van, ennek az első három eleme `[90, 90, 85]`. A „különböző” szóhoz a kódban nem tartozik semmi.

A magyarázat nem hazudik: tényleg a három legnagyobb értéket adja. Csak éppen nem ezt kértük. Ezért vesd össze a kódot a **kéréssel**, és ne a magyarázattal.

A szelet rövidebb listánál sem hibázik, és a `sorted` új listát készít, ezért a hívóé érintetlen.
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
    legnagyobb = szamok[0] + szamok[1]
    for i in range(len(szamok)):
        for j in range(i):
            legnagyobb = max(legnagyobb, szamok[i] + szamok[j])
    return legnagyobb

random.seed(7)
elteresek = []
for proba in range(500):
    hossz = random.randint(2, 6)
    szamok = [random.randint(0, 9) for _ in range(hossz)]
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
- L1-4: A kapott megoldás egyetlen sor, ezért belülről kifelé olvasd: `set`, `sorted`, az utolsó kettő, `sum`. A `[2, 2]` listából először `{2}` lesz, aztán `[2]`, és az összeg 2. A `set` kidobta az ismétlődőt; a magyarázat szerint ettől gyorsabb.
- L6-11: A mi változatunk minden párt kipróbál, és megjegyzi a legnagyobb összeget. A belső ciklus csak `i`-ig megy, így egy pár egyszer kerül sorra, és senki sem alkot párt önmagával. Lassú, de a leírás szó szerinti fordítása, ezért könnyű megbízni benne.
- L13-14: A rögzített mag miatt minden futás ugyanazokat a számokat adja, így a talált hiba újra előidézhető. Az ellenpéldák listába gyűlnek.
- L15-17: Ötszáz kis feladat, mindegyik kevés és kis számmal. Így sok az ismétlődés, amely a valódi adatokban is előfordul.
- L18-19: Ha a gyors és a lassú változat mást mond, a bemenet ellenpélda.
- L20-22: A legrövidebb ellenpélda a legbeszédesebb, mert fejben is ellenőrizhető. Azt is kiírjuk, milyen gyakori az eltérés.
:::

:::figure id=f-forras src=forras.svg alt="Két ábra egymás mellett. Balra körkörös ellenőrzés: egyetlen kérésből az AI készíti a kódot és a tesztet is, a kettő egymást igazolja. Jobbra független ellenőrzés: a leírásból te készíted a tesztet, az AI a kódot, és a kettő egy összehasonlításnál találkozik."
Balra ugyanaz a félreértés kerül mindkét helyre, és a kettő egyetért. Jobbra két külön út találkozik: ha eltérnek, valamelyik téved.
:::

:::concept id=fo-ellenpelda title="Független bizonyíték"
**Milyen problémát old meg?** „Szerintem rossz” és „szerintem jó” között nem lehet dönteni. Egy bemenettel, amelyre rossz választ ad, igen.

**Hogyan működik?** Két független forrás kell ugyanarra a kérdésre. Lehet kézzel kiszámolt eset a leírásból, a hivatalos leírás példája, vagy egy lassú, egyszerű megoldás. Az utóbbi az [[összehasonlító próba]]: sok kis, véletlen bemenet mindkettőnek, és az eltérések közül a legkisebb az ellenpélda.

**Miről ismered fel?** „Szerintem jó.” „Szerintem nem.” Ha egy kódról így folyik a vita, egyetlen bemenet hiányzik a végéhez. Gyorsításnál és átírásnál is ez kell: ilyenkor a régi változat a „lassú, de jó”.

**Mire figyelj?** Ha a két megoldás ugyanabból a forrásból való, nem független. Két AI egyetértése ezért gyenge érv: hasonló szövegekből tanultak. És ha ötszáz próbából nincs eltérés, nézd meg, hogy a bemenetek között **van-e** különleges: üres, egyelemű, ismétlődő.
:::

:::exercise id=pb-keverek objective="o3 o4" kind=debug ladder=try recalls="F2.o5" check=pb_keverek
**A festékkeverő.** Egy festékbolt gépe csak akkor indulhat el, ha a színek részaránya együtt pontosan 1. A kérés: *„Írj `teljes(reszek)` függvényt. A `reszek` pozitív számok listája, mindegyik legfeljebb két tizedesjeggyel. Az eredmény `True`, ha az összegük 1, különben `False`.”* A válasz a lenti kód, és ez a mondat:

> A függvény összeadja a részeket, és megnézi, kijön-e az 1. Három példán kipróbáltam, mindegyik helyes.

1. Az `ellenpelda` névhez írj egy listát, amely a leírás szerint teljes keverék, a **kapott** függvény mégis `False` értéket ad rá. Futtasd, és nézd meg, tényleg így van-e.
2. Csak ezután javítsd ki a `teljes` függvényt. A majdnem teljes keverék, például a `[0.33, 0.33, 0.33]`, továbbra se induljon el.
:::

```python starter=pb-keverek
def teljes(reszek):
    osszeg = 0
    for resz in reszek:
        osszeg += resz
    return osszeg == 1


# a kapott válasz három példája
print(teljes([0.5, 0.5]), teljes([0.25, 0.75]), teljes([0.3, 0.3]))

ellenpelda = [0.4, 0.6]
print("az ellenpélda:", teljes(ellenpelda))
```

```python solves=pb-keverek
def teljes(reszek):
    szazadok = 0
    for resz in reszek:
        szazadok += round(resz * 100)
    return szazadok == 100


# a kapott válasz három példája
print(teljes([0.5, 0.5]), teljes([0.25, 0.75]), teljes([0.3, 0.3]))

ellenpelda = [0.7, 0.2, 0.1]
print("az ellenpélda:", teljes(ellenpelda))
```

```python solves=pb-keverek alt="közelítő összehasonlítással"
import math


def teljes(reszek):
    return math.isclose(sum(reszek), 1)


# a kapott válasz három példája
print(teljes([0.5, 0.5]), teljes([0.25, 0.75]), teljes([0.3, 0.3]))

ellenpelda = [0.7, 0.2, 0.1]
print("az ellenpélda:", teljes(ellenpelda))
```

:::hint for=pb-keverek level=1
A kapott válasz példáiban a tagok fele és negyede szerepel. Miért éppen ezeknél nincs baj, és melyik tizedes törteknél lesz? A [9. fejezet](chapter:F2) egyetlen összeadással megmutatta.
:::

:::hint for=pb-keverek level=2
Két taggal nem fogsz találni. Próbálj hármat, tizedekből, és cseréld meg a sorrendjüket is. A javításhoz fordíts mindent századokra, és egész számokat adj össze. Miért kell a `round`? Nézd meg, mennyi `0.29 * 100`.
:::

:::solution for=pb-keverek
A `[0.7, 0.2, 0.1]` jó ellenpélda: az összeg `0.9999999999999999` lesz. A `[0.1, 0.2, 0.7]` viszont nem az, pedig ugyanaz a három szám. A kerekítési hiba az összeadás sorrendjétől is függ, ezért lehetett három, sőt harminc példát kipróbálni úgy, hogy egyik sem bukott el.

Századokkal a kérdés egész számokról szól, és ott az `==` megbízható. A `math.isclose` is jó: az egymilliárdodnyi eltérést elnézi, a 0,99-et nem fogadja el.

Van egy csábító félmegoldás: a ciklus helyére `sum(reszek)` kerül, az `== 1` pedig marad. A Python 3.12 óta a `sum` pontosabban ad össze törteket, ezért az ellenpéldád eltűnik. A hiba nem: a `[0.01, 0.29, 0.7]` keveréket ez is visszautasítja. Attól, hogy a **talált** ellenpélda már jó, az ok még ott lehet.
:::

:::claim id=c-sum
A Python 3.12 óta a `sum` törtszámoknál pontosabb összegző eljárást használ.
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

**Miről ismered fel?** A kapott kód már be van másolva a programba, de senki nem mondta ki, hogy maradhat. Ha valaki megkérdezné, miért bízol benne, nem tudnál mit mutatni.

**Mire figyelj?** Az elvetés nem kudarc, gyakran a legolcsóbb megoldás. És a felelősség a tiéd: a programodban lévő hibáért te felelsz, bárki írta is a sort.
:::

:::claim id=c-atnezes
A generált javaslatokat a felhasználónak kell átnéznie és ellenőriznie, mielőtt elfogadja őket.
:::

:::exercise id=pb-dontes objective=o4 kind=design ladder=try check=pb_dontes
**Négy döntés.** Mindegyikhez írd be: `"elfogadom"`, `"javítom"`, `"elvetem"` vagy `"még nem"` (ha előbb tenned kell valamit).
:::

```python starter=pb-dontes
# Minden mondathoz van sor és eset, minden esete jó, és el tudod magyarázni, hogyan működik.
a = "?"

# Hatból öt követelmény teljesül. A hatodiknál < helyett <= kell, a tesztedben ez az egy eset piros.
b = "?"

# Hetven sor. Hat követelményből kettő teljesül, és a felét nem érted.
c = "?"

# Az AI tíz tesztet is írt hozzá, mind zöld. Te még nem olvastad el sem a kódot, sem a teszteket.
d = "?"
```

```python solves=pb-dontes
a = "elfogadom"
b = "javítom"
c = "elvetem"
d = "még nem"
```

:::hint for=pb-dontes level=1
Melyiknél tudnál most bizonyítékot mutatni valakinek, aki rákérdez?
:::

:::solution for=pb-dontes
Az `a` esetben minden mondathoz van bizonyíték. A `b` hibájának pontos helye van, a javítás egy karakter, és a piros eset mutatja, mikor kész.

A `c` javítása hosszabb volna, mint az újraírás; a leírásod és a teszted megmarad. A `d` esetben még semmit nem tudsz: a zöld tesztek a kóddal egy forrásból jöttek. Ez nem gyanú, csak hiányzó munka.
:::

### Két jó válasz közül

Eddig jó és rossz kód között kellett dönteni. Előfordul az is, hogy két válasz van, és **mindkettő jó**. Kérd ugyanazt kétszer, és ritkán kapod kétszer ugyanazt a kódot.

A kérés: *„Egy uszodában a belépő ára délelőtt 1800 forint, 12 órától 2400, 18 órától 1500. Írj függvényt, amely az órából megadja az árat.”* Két válasz érkezett, és a leírásból készített teszted mindkettőn átment:

```python id=exbelepo level=3
def ar_a(ora):
    return [1800, 2400, 1500][(ora >= 12) + (ora >= 18)]

def ar_b(ora):
    if ora < 12:
        return 1800
    if ora < 18:
        return 2400
    return 1500

ESETEK = [(6, 1800), (11, 1800), (12, 2400), (17, 2400), (18, 1500), (21, 1500)]
for ar in [ar_a, ar_b]:
    rosszak = [ora for ora, vart in ESETEK if ar(ora) != vart]
    print("Ezeknél az óráknál téved:", rosszak)
```

```output for=exbelepo
Ezeknél az óráknál téved: []
Ezeknél az óráknál téved: []
```

:::explain for=exbelepo
- L1-2: Egyetlen sor, három művelettel. Az igaz 1-nek számít az összegben ([10. fejezet](chapter:F3)). Délelőtt mindkét feltétel hamis, az összeg 0. Délután az egyik igaz, az összeg 1. Este mindkettő igaz, az összeg 2. Ez a szám a lista indexe.
- L4-9: Három sáv, három ág. Az első, amelyik illik, megadja az árat.
- L11: Az esetek a kérésből készültek: mindkét határ két oldala és egy-egy közönséges óra.
- L12-14: Ugyanaz a teszt mindkét függvényen végigmegy. Egyik sem téved.
:::

A döntés első feltétele, hogy „minden követelményhez találtam sort és esetet”, most mindkettőnél teljesül. Marad a másik fele: **értem minden sorát**. Ezt két kérdéssel lehet próbára tenni, és mindkettőre válaszolni is kell, nem csak bólintani:

1. *El tudnám magyarázni valakinek, miért ad 14 órára 2400-at?* A `b` változatnál: 14 nem kisebb 12-nél, de kisebb 18-nál. Az `a` változatnál előbb azt kell elmagyarázni, hogyan lesz két feltételből szám, a számból pedig index.
2. *Ha holnap megváltozik a kérés, melyik sorhoz nyúlok?* A kapott kód ritkán végleges. Az a változat a tiéd, amelyiket **át is tudod írni**.

A rövidebb kód nem feltétlenül egyszerűbb. Az `a` sorban három dolgot kell egyszerre fejben tartani, a `b` soraiban egyszerre egyet. Aki naponta ír ilyen indexelést, annak az `a` is jó választás lehet; akkor válaszd, ha a két kérdésre gondolkodás nélkül felelsz.

:::exercise id=pb-atiras objective=o4 kind=modify ladder=try check=pb_atiras
**Megváltozott a kérés.** Az uszoda új sávot vezet be: 16 és 18 óra között (16-tól, 18 előtt) a belépő 2000 forint. A többi ár marad. Válaszd ki azt a változatot, amelyiket szívesebben viszed tovább, és írd meg belőle az `ar(ora)` függvényt.

Mielőtt gépelsz, nézd meg **mindkettőt**, és számold össze: hány helyen kellene hozzányúlni?
:::

```python starter=pb-atiras
def ar_a(ora):
    return [1800, 2400, 1500][(ora >= 12) + (ora >= 18)]

def ar_b(ora):
    if ora < 12:
        return 1800
    if ora < 18:
        return 2400
    return 1500

# az új kérés szerint, abból a változatból, amelyiket választottad
def ar(ora):
    return 0

print(ar(15), ar(16), ar(17), ar(18))
```

```python solves=pb-atiras
def ar(ora):
    if ora < 12:
        return 1800
    if ora < 16:
        return 2400
    if ora < 18:
        return 2000
    return 1500

print(ar(15), ar(16), ar(17), ar(18))
```

```python solves=pb-atiras alt="Az indexelős változatból"
def ar(ora):
    return [1800, 2400, 2000, 1500][(ora >= 12) + (ora >= 16) + (ora >= 18)]

print(ar(15), ar(16), ar(17), ar(18))
```

:::hint for=pb-atiras level=1
Az ágaknál a sorrend dönt: az első, amelyik illik, nyer. Hová kerüljön az új sáv, hogy a 16 óra előtti délután a régi áron maradjon?
:::

:::hint for=pb-atiras level=2
Az új teszteseteket a kérésből kapod: 15 óra még 2400, 16 óra már 2000, 17 óra 2000, 18 óra 1500. Írd fel ezeket, mielőtt futtatod.
:::

:::solution for=pb-atiras
A `b` változatban egy új ág kerül a megfelelő helyre, és a délutáni határ 18-ról 16-ra változik. Mindkettő **ott** van, ahol a sávot keresed.

Az `a` változatban két helyen kell egyszerre módosítani: a listába új ár kerül, az összegbe új feltétel, és a kettőnek pontosan össze kell illenie. Ha az új árat rossz helyre teszed a listában, nem kapsz hibaüzenetet, csak más órákban lesz rossz az ár.

Mindkettő megoldható, és a jó tesztedet mindkettő kiállja. A különbség az, hogy melyiknél veszed észre hamarabb, ha elrontottad. A [20. fejezet](chapter:P8) ezt az egy kérdést öt szempontra bontja majd: átláthatóság, karbantarthatóság, bővíthetőség, hatékonyság, megbízhatóság.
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

**Terv**

1. A kérés mondatait követelményekre bontjuk: lista; több egyforma; sorrend; ismétlés nélkül; írásjel; üres.
2. Elolvassuk a kódot: melyik követelményhez melyik sor tartozik?
3. Mindegyikhez egy eset, kézzel számolva.
4. Döntés.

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
    van_szamjegy = any(jel.isdecimal() for jel in jelszo)
    if not van_szamjegy or jelszo.isdecimal():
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

:::exercise id=gy-gondok objective="o1 o2" kind=modify follows=gy-jelszo ladder=independent check=gy_gondok
**„Miért nem jó?”** A felhasználók panaszkodnak: a program csak annyit mond, hogy gyenge a jelszó, de azt nem, miért. Alakítsd át a jó `eros` függvényt `gondok(jelszo, nev)` függvénnyé. Szövegek listáját adja vissza, ebben a sorrendben, mindegyiket csak akkor, ha igaz:

1. `"legalább 12 karakter kell"`
2. `"legyen benne számjegy"`
3. `"ne csak számjegyből álljon"`
4. `"ne legyen benne a neved"`

Az erős jelszóra üres lista a válasz. Egy jelszónak több baja is lehet: **mindet** sorold fel. A kérésben egy dolog nyitott: mi legyen üres jelszónál? Döntés: az első két szöveg.
:::

```python starter=gy-gondok
def eros(jelszo, nev):
    if len(jelszo) < 12:
        return False
    van_szamjegy = any(jel.isdecimal() for jel in jelszo)
    if not van_szamjegy or jelszo.isdecimal():
        return False
    return nev.lower() not in jelszo.lower()


print(eros("anna1", "Anna"))
```

```python solves=gy-gondok
def gondok(jelszo, nev):
    lista = []
    if len(jelszo) < 12:
        lista.append("legalább 12 karakter kell")
    if not any(jel.isdecimal() for jel in jelszo):
        lista.append("legyen benne számjegy")
    if jelszo.isdecimal():
        lista.append("ne csak számjegyből álljon")
    if nev.lower() in jelszo.lower():
        lista.append("ne legyen benne a neved")
    return lista


print(gondok("anna1", "Anna"))
```

:::hint for=gy-gondok level=1
A `return False` az első bajnál kilép. Mi legyen helyette, hogy a többi feltétel is sorra kerüljön?
:::

:::hint for=gy-gondok level=2
A régi függvény két feltételt egyetlen `if` alatt vizsgált. Most két különböző szöveg tartozik hozzájuk.
:::

:::solution for=gy-gondok
Négy független kérdés, négy különálló `if`. Az `elif` itt hiba volna, mert az első baj után a többit már meg sem nézné.

Az átalakítás közben kiderült valami a régi függvényről is: a „nincs benne számjegy” és a „csupa számjegy” egyetlen `or` mögött bújt meg. Amíg csak igen vagy nem volt a válasz, ez elég volt.

A régi `eros` ezután egyetlen sor: `return gondok(jelszo, nev) == []`. Ha megtartod mindkettőt, így írd meg, ne másold le a feltételeket kétszer.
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

```python solves=gy-harom alt="külön függvény dönt egy válaszról"
ESETEK = [(0, 500, 0), (1, 500, 500), (3, 500, 1500), (4, 500, 1500), (5, 500, 2000), (7, 500, 3000), (8, 500, 3000), (12, 490, 4410)]


def megfelel(fizetendo):
    for szal, ar, vart in ESETEK:
        if fizetendo(szal, ar) != vart:
            return False
    return True


def elfogad(valaszok):
    jok = []
    for nev, fizetendo in valaszok.items():
        if megfelel(fizetendo):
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

A két megoldás ugyanazt dönti el. Az első minden választ végigszámol, és a két listát veti össze; a másodikban külön neve van a kérdésnek („megfelel?”), és az első eltérésnél már nem számol tovább. Ha később azt is ki kell írni, **melyik** esetnél bukott el, a második alakítható könnyebben.

Vedd észre, milyen könnyű volna elfogadni a másik kettőt: négy szálra mindhárom ugyanazt az összeget adja, és éppen négyet próbálna ki először mindenki. Az 1 szál a harmadikat, a 8 szál az elsőt leplezi le.
:::

:::exercise id=gy-keres objective="o1 o4" kind=design ladder=independent check=gy_keres
**Rakd össze a kérést.** Egy futóklubnak kell egy `ossz(percek)` függvény: a heti futások összideje olvasható alakban. Mielőtt bárkitől kódot kérsz, öt mondatpárból kell választanod: melyik kerüljön a kérésbe? `"A"` vagy `"B"`.
:::

```python starter=gy-keres
# Bemenet.  A: „kap egy listát”   B: „egész percek listája, lehet üres is”
bemenet = "?"

# Kimenet.  A: „az összeg olvasható formában”   B: „szöveg "2 óra 5 perc" alakban, 60 perc alatt csak a perc”
kimenet = "?"

# Határ.    A: „pontosan 60 perc: "1 óra"”   B: „a kerek értékeket kezelje értelmesen”
hatar = "?"

# Tiltás.   A: „a kapott lista ne változzon”   B: „a kód legyen szép és gyors”
tiltas = "?"

# Példa.    A: „három sor a tagok valódi naplójából”   B: „három kitalált sor”
pelda = "?"

# Hány teszteset írható meg a jó kérésből még a kód előtt?  "egy sem" / "legalább négy"
esetek = "?"
```

```python solves=gy-keres
bemenet = "B"
kimenet = "B"
hatar = "A"
tiltas = "A"
pelda = "B"
esetek = "legalább négy"
```

:::hint for=gy-keres level=1
Melyik mondatról lehet eldönteni egy kész függvény kipróbálásával, hogy teljesült-e?
:::

:::hint for=gy-keres level=2
A példánál nem a pontosság a kérdés, hanem az, hogy kié az adat.
:::

:::solution for=gy-keres
A jó mondat ellenőrizhető: meg tudod mondani, melyik hívás mutatná meg, ha nem teljesül. Az „olvasható”, az „értelmesen” és a „szép” mindenkinek mást jelent.

A valódi napló más emberek adata, és nincs is rá szükség: három kitalált szám ugyanannyit mond.

A kérésből kapásból jön az üres lista, a 60 perc alatti, a pontosan 60 perces és egy vegyes eset, meg az, hogy a lista nem változik. Ha ezeket előre leírod, a választ egy perc alatt ellenőrzöd.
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

:::check id=k-valaszt-bizonyit objective=o3 kind=choose
Egy kapott függvény 30 000 címet rendez körzetekbe, a régi, lassú programod helyett. Hogyan győződsz meg róla, hogy jó?

- [ ] Kézzel kiszámolok három címet
  Kezdetnek jó, de a ritka eseteket nem találod el vele.
- [ ] Megkérek egy másik AI-t, hogy nézze át
  Ötletet adhat, bizonyítékot nem.
- [x] Lefuttatom mindkét programot ugyanazokon a címeken, és megnézem, hol térnek el
  Van független forrásod, a régi program. Az eltérések listája pontosan megmutatja, mit kell átnézni.
:::

:::solution for=k-valaszt-bizonyit
A régi és az új összevetése.

Nem minden eltérés az új hibája: előfordul, hogy a régi volt rossz, csak senki nem vette észre. Ezt is a leírás dönti el.
:::

:::check id=k-valaszt-mikor objective="o1 o4" kind=choose
Három dolgot is AI-tól kérhetnél ma. Melyiknél a legkisebb a kockázat?

- [ ] Egy parancs, amely törli a régi fájlokat a kiszolgálóról
  Egyetlen félreértett szó, és nincs visszaút.
- [x] Egy függvény, amely a neveket nagy kezdőbetűssé alakítja, és amelyhez öt perc alatt írsz tesztet
  Könnyű ellenőrizni, és ha rossz, nem történt semmi.
- [ ] Egy jelszókezelő rész, amelyet nem értesz, de sürgős
  A hibája csendes, és csak akkor derül ki, amikor már baj van.
:::

:::solution for=k-valaszt-mikor
Amelyiket ellenőrizni tudod, és amelynek a hibája olcsó.

Két kérdés dönt: mennyi idő kideríteni, hogy jó-e, és mi történik, ha tévedtél. Ahol mindkettőre rossz a válasz, ott a segítség többe kerülhet, mint amennyit megspórol.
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
    kulonbsegek = []
    for i in range(1, len(allasok)):
        kulonbseg = allasok[i] - allasok[i - 1]
        if kulonbseg < 0:
            kulonbseg += 10000
        kulonbsegek.append(kulonbseg)
    return kulonbsegek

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

Ugyanez egyetlen sorban: `return [(uj - regi) % 10000 for regi, uj in zip(allasok, allasok[1:])]`. A `zip` párba állítja a szomszédokat, a `% 10000` pedig a negatív különbséget is 0 és 9999 közé hozza. Rövidebb, de csak akkor válaszd, ha a fenti lépéseket látod benne.

**A szöveges kérdés.** Az első hibára `[9990, 10]`: a válasz 9980, a helyes érték 20. A másodikra bármely két állás: a hívás után a lista egyetlen elemből áll. Döntés például: *elvetem, mert mindkét hiba az alapötletből következik (`abs` és `pop`), és a helyes változat rövidebb.* A javítás is elfogadható döntés, ha megnevezi a két hibát.

**Értékelés.** A megoldás jó, ha a függvény az átfordulást és a rövid listákat is kezeli, és érintetlenül hagyja a bemenetet; a teszt pedig mind a hat hibás változatot megfogja, köztük azt is, amelyik 9999-cel számol 10000 helyett. A szöveges rész akkor teljes, ha az ellenpéldában a bemenet, a kapott és a várt érték is szerepel.
:::

:::explain for=ex7
- L1-3: A helyes változat. A docstring kimondja az átfordulás szabályát, mert a kódból nem magától értetődő. Az eredmény új lista, a kapotthoz nem nyúlunk.
- L4-5: Az 1. sorszámtól indulunk, mert az elsőnek nincs előzője. Nulla vagy egy állásnál a ciklus egyszer sem fut le, és az üres lista jön vissza.
- L6-7: Ha a különbség negatív, a számláló közben átfordult: a teljes kör 10000 állásból áll.
- L8-9: A különbségek az eredeti sorrendben gyűlnek.
- L11-12: A teszt a kérésből készült: bemenet és várt eredmény párjai.
- L13-15: Nulla és egy állásból nem lesz különbség, háromból kettő lesz.
- L16: A nulla fogyasztás **nem** egy teljes kör.
- L17-20: A számláló átfordulása. A `[9999, 0]` pont a határon van: itt derül ki a 9999 és a 10000 közti tévedés. Az utolsó a lehető legnagyobb fogyasztás.
- L21-25: Minden esetnél két dolgot ellenőrzünk: az eredményt, és hogy a kapott lista nem változott meg. Az utóbbihoz a hívás **előtt** kell másolat.
- L27-28: Futtatjuk a tesztet, és jelezzük, hogy lefutott.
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
- Két jó válasz közül azt válaszd, amelyiket el tudod magyarázni, és át is tudod írni.
- Következik a [19. fejezet](chapter:K4): két régi programod, Git, tesztek, és egy követelmény, amely nem fér bele kényelmesen.
:::
