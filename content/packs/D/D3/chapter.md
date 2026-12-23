---
id: D3
title: "Idő, időzóna, időbélyeg"
title_en: "Time, time zones and timestamps"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Két időpont között eltelt időt számolsz, és előre megmondod, hogy egy művelet időpontot, időtartamot vagy hibát ad.", competency: python, writes: true}
  - {id: o2, text: "Különböző alakú szövegekből időpontot olvasol be, a hibás szöveget jelzed, és a kért alakban írsz ki.", competency: python}
  - {id: o3, text: "Megmondod, melyik pillanatot jelenti egy leírt időpont, és a más-más helyről jövő időpontokat közös alapra hozod.", competency: python, writes: true}
  - {id: o4, text: "Az óraátállítás éjszakáján is jó időtartamot számolsz, és eldöntöd, hogy egy feladat az óra állására vagy az eltelt időre kíváncsi.", competency: python}
  - {id: o5, text: "Egy eszközt, amelyet még nem ismersz, a hivatalos leírása alapján kipróbálsz és felhasználsz.", competency: python}
  - {id: o6, text: "A saját mappádban több gép naplóját fésülöd egyetlen időrendbe, és ami nem értelmezhető, azt nem hagyod ki csendben.", competency: python, own_work: true}
terms: [időtartam, ISO-alak, időzóna, világidő, UTC-eltolás, zóna nélküli időpont, óraátállítás, időbélyeg]
exempt: {}
---

# Idő, időzóna, időbélyeg

A [21. fejezetben](chapter:P9) a szervermonitor naplójának minden sora egy időponttal kezdődött: `2027-03-03T08:00`. A program eltette, kiírta, de számolni nem tudott vele. Pedig az első kérdés, amelyet egy üzemeltető feltesz, ez: *mióta nem jelentkezett?*

Az idővel számolni könnyűnek látszik, hiszen fejben is megy: 23:40-től 0:20-ig negyven perc. Ebben a fejezetben ezt a negyven percet két gép is megméri, az egyik Budapesten, a másik New Yorkban, és egy olyan éjszakán, amikor hajnalban átállítják az órát. A végén mindhárom helyzetben jó számot fogsz kapni, és ami fontosabb: **észreveszed, mikor nem lenne jó**. Az időszámítás hibái ugyanis ritkán járnak hibaüzenettel. A program lefut, csak egy órával téved.

:::prereq chapter=P9
A [21. fejezetből](chapter:P9): a `ValueError` a rossz adat jele, és soronként kapjuk el; a függvény `raise` segítségével szól; hibaüzenetnél négy kérdés jön sorban (mi történt, hol, milyen értékkel, jó-e az az érték).
:::

:::prereq chapter=P8
A [20. fejezetből](chapter:P8): egy fájl sorait `for` ciklussal olvassuk, a hibás sort a sorszámával jelezzük. Egy értéknek lehetnek pont után írt részei, ezek az attribútumok: ilyen volt az útvonal `name` és `suffix` része.
:::

:::prereq chapter=F7
A [13. fejezetből](chapter:F7): a szabványos időpont év, hónap, nap sorrendben áll, és az eltolás (`+02:00` vagy `Z`) mondja meg, mennyivel tér el a világidőtől. Ott csak az alakját ellenőrizted, most számolni is fogsz vele.
:::

## Az időpont még csak szöveg

Egy szerver 2026. március 28-án 23:40-kor leállt, és 29-én 0:20-kor indult újra. A naplóban ez két szöveg. Vonjuk ki őket egymásból:

```python id=ex1 level=1 expect=error
leallt = "2026-03-28T23:40"
elindult = "2026-03-29T00:20"
print(elindult - leallt)
```

```output for=ex1
TypeError: unsupported operand type(s) for -: 'str' and 'str'
```

:::explain for=ex1
- L1-2: Két szöveg, a napló két sorából.
- L3: A Python a két szöveg típusát nézi, nem azt, hogy mit jelentenek. Szövegek között nincs kivonás.
:::

Mielőtt tovább olvasol: a négy kérdés közül melyiknél derül ki, mit kell tenni? *Mi történt?* Két `str` között kivonás állt. *Milyen értékkel?* Két hibátlan időponttal. *Jó ez az érték?* Igen, csak rossz alakban van: át kell alakítani. Az a kérdés, hogy mivé.

Kézzel már kétszer próbálkoztál. A [21. fejezet](chapter:P9) menetidőket számoló programja percekre váltotta az órát, és az éjfélt is kezelte, de csak akkor, ha a járat egy napon belül beért. A [17. fejezet](chapter:E1a) könyvtári programja napokat vont ki egymásból, és a hónap végén mínusz harmincat adott. Mindkettő **egy** szabályt felejtett el a sok közül:

- a hónapok 28, 29, 30 vagy 31 naposak;
- a szökőév négyévente jön, de 1900-ban és 2100-ban nem;
- éjfélkor a nap is változik, szilveszterkor az év is;
- és tavasszal van egy nap, amelyik csak 23 órás.

Ezt nem érdemes újra megírni. A Python `datetime` modulja mindet tudja, csak érteni kell, **mit kérdezel tőle**.

## Időpont, amellyel számolni lehet

A `datetime` egy időpont: év, hónap, nap, óra, perc, másodperc egyetlen értékben.

```python id=ex2 level=1
from datetime import datetime

leallt = datetime(2026, 3, 28, 23, 40)
elindult = datetime(2026, 3, 29, 0, 20)
print(leallt)
print(leallt.month, leallt.hour)
print(elindult - leallt)
```

```output for=ex2
2026-03-28 23:40:00
3 23
0:40:00
```

:::explain for=ex2
- L1: A `datetime` **modulból** kivesszük a `datetime` **típust**. Sajnos egyforma a nevük.
- L3-4: A sorrend mindig a nagyobbtól a kisebb felé halad: év, hónap, nap, óra, perc. A másodperc elhagyható, ilyenkor nulla.
- L5: Kiíráskor olvasható szöveg lesz belőle, de a változóban nem szöveg van.
- L6: Minden része külön is elérhető: `year`, `month`, `day`, `hour`, `minute`, `second`.
- L7: Két időpont között már van kivonás. Az eredmény óra:perc:másodperc alakban jelenik meg, tehát 40 perc.
:::

A két egyforma név az első napokban mindenkit megtréfál. Ha csak `import datetime` áll a program elején, a program megáll. Futtasd, és nézd meg az üzenetben: mit próbáltunk meghívni, és mi az valójában?

```python id=ex3 level=1 expect=error
import datetime

leallt = datetime(2026, 3, 28, 23, 40)
```

```output for=ex3
TypeError: 'module' object is not callable. Did you mean: 'datetime.datetime(...)'?
```

:::explain for=ex3
- L1: Most a `datetime` név az egész modult jelenti, nem a benne lévő típust.
- L3: A modul olyan, mint egy szekrény. Időpontot nem lehet belőle „meghívni”, csak elővenni belőle azt, amivel lehet.
:::

Az üzenet második mondata már a javítást is felajánlja: `datetime.datetime(...)`, vagyis a szekrény, és benne a típus. Ez is jó, de hosszú. Ebben a fejezetben végig a `from datetime import …` alakot használjuk.

Van még egy haszna annak, hogy az időpont nem szöveg. A `"2026-02-30"` szöveg gond nélkül létezik. A `datetime(2026, 2, 30)` viszont azonnal `ValueError: day is out of range for month` hibát ad, mert ilyen nap nincs. **Ha egyszer van egy `datetime` értéked, az biztosan létező nap és óra.** Ezt utána sehol nem kell újra ellenőrizned.

### Az időtartam más, mint az időpont

Az előbb a kivonás `0:40:00` lett. Ez nem éjfél után negyven perccel, hanem **negyven perc**, akármikor. Az ilyen értéknek külön típusa van, a `timedelta`, magyarul [[időtartam]].

Gondolj egy országútra. Az időpont a kilométerkő: *itt vagyok*. Az időtartam a távolság: *ennyit mentem*. A 120-as és a 80-as kő között 40 kilométer van. A 80-as kőtől 40 kilométerre a 120-as áll. De mennyi a 120-as kő meg a 80-as kő? Ennek a kérdésnek nincs értelme, és ezt a Python is tudja.

```python id=ex4 level=1
from datetime import datetime, timedelta

leallt = datetime(2026, 3, 28, 23, 40)
elindult = datetime(2026, 3, 29, 0, 20)
allt = elindult - leallt
print(allt.total_seconds() / 60, "perc")
print(allt > timedelta(minutes=30))
print(leallt - timedelta(hours=26))
print(leallt + timedelta(days=30))
print(timedelta(hours=3) / timedelta(minutes=20))
```

```output for=ex4
40.0 perc
True
2026-03-27 21:40:00
2026-04-27 23:40:00
9.0
```

:::explain for=ex4
- L1: A `timedelta` ugyanabban a modulban van.
- L3-4: A szerver leállása és újraindulása.
- L5: Időpont mínusz időpont: időtartam. Kő és kő között a távolság.
- L6: Számot a `total_seconds()` ad belőle: a teljes hosszt másodpercben. Percet hatvannal osztva kapsz.
- L7: Két időtartam összehasonlítható. A 40 perc hosszabb, mint 30.
- L8: Időpont mínusz időtartam: egy korábbi időpont. Az előző napra visszalépést nem neked kell kiszámolni.
- L9: Időpont plusz időtartam: egy későbbi időpont. Harminc nap múlva már április 27. van.
- L10: Időtartam osztva időtartammal: egy szám. Azt mondja meg, hányszor fér bele a húsz perc három órába.
:::

:::exercise id=pb-mitad objective=o1 kind=predict ladder=try check=pb_mitad
**Kő vagy távolság?** Futtatás nélkül írd be, mit ad mindegyik kifejezés: `"időpont"`, `"időtartam"`, `"szám"`, `"igaz/hamis"` vagy `"hiba"`. Az `a` és a `b` egy-egy `datetime`.
:::

```python starter=pb-mitad
kulonbseg = "?"       # b - a
negyedora = "?"       # a + timedelta(minutes=15)
osszeg = "?"          # a + b
masodperc = "?"       # (b - a).total_seconds()
kesobb = "?"          # b > a
ketszer = "?"         # (b - a) * 2
felido = "?"          # a + (b - a) / 2
```

```python solves=pb-mitad
kulonbseg = "időtartam"
negyedora = "időpont"
osszeg = "hiba"
masodperc = "szám"
kesobb = "igaz/hamis"
ketszer = "időtartam"
felido = "időpont"
```

:::hint for=pb-mitad level=1
Fordítsd le mindegyiket az országútra. A `b - a` két kő között a távolság. Mi lesz egy távolság kétszerese? És ha egy kőtől elindulsz, és mész valamennyit, hol állsz meg?
:::

:::solution for=pb-mitad
Az egyetlen hiba az `a + b`. Az üzenete: `TypeError: unsupported operand type(s) for +: 'datetime.datetime' and 'datetime.datetime'`. A típusokkal van baj, tehát másik időpont sem segítene.

Az utolsó a leghasznosabb. Két időpont **felét** így nem lehet kérni: `(a + b) / 2`, mert az összeadás már elbukik. Úgy viszont igen, hogy az első kőtől elindulsz a távolság feléig: `a + (b - a) / 2`.

A két külön típus segít is neked. Ha egy sor `TypeError` hibát ad, kérdezd meg: követ adtam össze kővel?
:::

### Egy nap, két óra, öt perc: hány óra?

Itt egy leállás, amely több mint egy napig tartott. Mielőtt futtatod, számold ki fejben: május 5-én 8:10-től 6-án 10:15-ig hány óra telt el?

```python id=ex5 level=1
from datetime import datetime

allt = datetime(2026, 5, 6, 10, 15) - datetime(2026, 5, 5, 8, 10)
print(allt)
print(allt.days, "nap és", allt.seconds, "másodperc")
print("Óra a seconds részből:", allt.seconds / 3600)
print("Óra a total_seconds() alapján:", allt.total_seconds() / 3600)

hatra = datetime(2026, 5, 5, 8, 10) - datetime(2026, 5, 5, 9, 0)
print(hatra)
print(hatra.total_seconds() / 60, "perc")
```

```output for=ex5
1 day, 2:05:00
1 nap és 7500 másodperc
Óra a seconds részből: 2.0833333333333335
Óra a total_seconds() alapján: 26.083333333333332
-1 day, 23:10:00
-50.0 perc
```

:::explain for=ex5
- L1-3: Több mint 24 óra, ezért a kiírásban külön látszik a nap.
- L4-5: A `timedelta` belül napokat és másodperceket tárol, külön. A 7500 másodperc csak a napokon **felüli** rész.
- L6: Két óra lett belőle, pedig huszonhat telt el. A kiesett egy napot semmi nem jelzi.
- L7: A `total_seconds()` a napokat is beleszámolja, ez a teljes hossz.
- L9: Fordított sorrend: a korábbiból vontuk ki a későbbit.
- L10: A mínusz ötven perc furcsán jelenik meg: mínusz egy nap, meg 23 óra 10 perc.
- L11: Számként már egyértelmű: mínusz ötven.
:::

A `seconds` azért veszélyes, mert rövid leállásnál **jó számot ad**. Negyven percnél a `seconds` és a `total_seconds()` ugyanaz. A hiba akkor jön elő, amikor a legnagyobb a baj: ha a leállás egy napnál tovább tart.

:::claim id=c-seconds
A `timedelta.seconds` értéke 0 és 86 399 közé esik, a napok nincsenek benne. A dokumentáció külön figyelmeztet rá, hogy gyakori hiba ezt használni a `total_seconds()` helyett.
:::

:::exercise id=pb-riaszto objective=o1 kind=debug ladder=try check=pb_riaszto
**A riasztó, amely egy nap után elhallgat.** A program akkor ír `RIASZTÁS` szót, ha egy gép két óránál régebben jelentkezett. A `web01` három órája hallgat, erre szól. A `db01` egy napja és egy órája hallgat, erre `rendben` jelenik meg. Keresd meg az okot, és javítsd ki.
:::

```python starter=pb-riaszto
from datetime import datetime


def allapot(utolso, most):
    csend = most - utolso
    if csend.seconds > 2 * 3600:
        return "RIASZTÁS"
    return "rendben"


most = datetime(2026, 5, 6, 12, 0)
print("web01:", allapot(datetime(2026, 5, 6, 9, 0), most))
print("db01:", allapot(datetime(2026, 5, 5, 11, 0), most))
```

```python solves=pb-riaszto
from datetime import datetime, timedelta


def allapot(utolso, most):
    csend = most - utolso
    if csend > timedelta(hours=2):
        return "RIASZTÁS"
    return "rendben"


most = datetime(2026, 5, 6, 12, 0)
print("web01:", allapot(datetime(2026, 5, 6, 9, 0), most))
print("db01:", allapot(datetime(2026, 5, 5, 11, 0), most))
```

```python solves=pb-riaszto alt="Másodpercben"
from datetime import datetime


def allapot(utolso, most):
    csend = most - utolso
    if csend.total_seconds() > 2 * 3600:
        return "RIASZTÁS"
    return "rendben"


most = datetime(2026, 5, 6, 12, 0)
print("web01:", allapot(datetime(2026, 5, 6, 9, 0), most))
print("db01:", allapot(datetime(2026, 5, 5, 11, 0), most))
```

:::hint for=pb-riaszto level=1
Írasd ki a `db01` esetében a `csend` értékét, aztán külön a `csend.seconds` részt. Melyik darab veszett el a kettő között?
:::

:::solution for=pb-riaszto
A `db01` csendje `1 day, 1:00:00`. Ennek a `seconds` része 3600, vagyis egyetlen óra, és ez kevesebb kettőnél.

A két jó megoldás közül az első jobban olvasható: `csend > timedelta(hours=2)`, vagyis *a csend hosszabb, mint két óra*. Időtartamot időtartammal hasonlítunk, nincs szükség a 3600-as szorzásra, amelyet szintén el lehet rontani.
:::

### Több időtartam összege

Egy hét alatt három leállás volt. Mennyi ideig állt összesen a szerver? Az összegzés mintája ugyanaz, mint a számoknál ([4. fejezet](chapter:P4)), csak a kiinduló érték nem lehet nulla, mert szám és időtartam nem adható össze:

```python id=ex6 level=2
from datetime import datetime, timedelta

leallasok = [
    (datetime(2026, 5, 4, 23, 50), datetime(2026, 5, 5, 0, 10)),
    (datetime(2026, 5, 5, 8, 10), datetime(2026, 5, 6, 10, 15)),
    (datetime(2026, 5, 7, 12, 0), datetime(2026, 5, 7, 12, 45)),
]
osszes = timedelta()
for kezdet, veg in leallasok:
    osszes += veg - kezdet
print(osszes)
print(round(osszes.total_seconds() / 60), "perc")
```

```output for=ex6
1 day, 3:10:00
1630 perc
```

:::explain for=ex6
- L1: Időpontokra és időtartamra is szükség van.
- L3-7: Három pár: mikor kezdődött, és mikor lett vége.
- L8: A `timedelta()` a nulla hosszúságú időtartam. Innen indul az összegzés.
- L9-10: Minden körben egy különbség kerül az eddigihez.
- L11: Húsz perc, huszonhat óra öt perc és negyvenöt perc együtt.
- L12: Ugyanez percben, egész számra kerekítve.
:::

A `sum` is nulláról indul, ezért a `sum([veg - kezdet for kezdet, veg in leallasok])` így áll meg: `unsupported operand type(s) for +: 'int' and 'datetime.timedelta'`. Az üzenetben ott a magyarázat: az `int` a `sum` saját nullája. Második értékként megadhatod, honnan induljon: `sum(…, timedelta())`.

:::exercise id=pb-leallasok objective=o1 kind=program ladder=try check=pb_leallasok recalls="P4.o2"
**A hét legrosszabb leállása.** Írj egy `osszegzes(leallasok)` függvényt. A lista (kezdet, vég) párokból áll. Két értéket adjon vissza: a leállások összes hosszát **percben**, egész számként, és a leghosszabb leállás **kezdetét**, `datetime` értékként. Üres listára a válasz `(0, None)`.
:::

```python starter=pb-leallasok
from datetime import datetime, timedelta


def osszegzes(leallasok):
    return 0, None


print(osszegzes([(datetime(2026, 5, 4, 23, 50), datetime(2026, 5, 5, 0, 10))]))
```

```python solves=pb-leallasok
from datetime import datetime, timedelta


def osszegzes(leallasok):
    """(összes perc, a leghosszabb leállás kezdete); üres listára (0, None)."""
    osszes = timedelta()
    leghosszabb = timedelta()
    kezdete = None
    for kezdet, veg in leallasok:
        hossz = veg - kezdet
        osszes += hossz
        if kezdete is None or hossz > leghosszabb:
            leghosszabb = hossz
            kezdete = kezdet
    return round(osszes.total_seconds() / 60), kezdete


print(osszegzes([(datetime(2026, 5, 4, 23, 50), datetime(2026, 5, 5, 0, 10))]))
```

```python solves=pb-leallasok alt="Beépített függvényekkel"
from datetime import datetime, timedelta


def osszegzes(leallasok):
    """(összes perc, a leghosszabb leállás kezdete); üres listára (0, None)."""
    if not leallasok:
        return 0, None
    osszes = sum([veg - kezdet for kezdet, veg in leallasok], timedelta())
    kezdet, veg = max(leallasok, key=lambda par: par[1] - par[0])
    return round(osszes.total_seconds() / 60), kezdet


print(osszegzes([(datetime(2026, 5, 4, 23, 50), datetime(2026, 5, 5, 0, 10))]))
```

:::hint for=pb-leallasok level=1
Két külön kérdés, egy ciklusban. Az összeghez a fenti példa mintája kell. A leghosszabbhoz az eddigi legjobbat kell megjegyezni, ahogy a legnagyobb számnál is ([4. fejezet](chapter:P4)), és mellé azt is, **mikor** kezdődött.
:::

:::solution for=pb-leallasok
Az első megoldás egyetlen ciklusban mindkét kérdésre felel. A második rövidebb: a `max` a `key` szerint hasonlít, itt a pár két elemének különbsége szerint. A `timedelta` értékek összehasonlíthatók, ezért nem kell őket előbb számmá alakítani.

Percre csak a legvégén váltunk. Ha minden leállást külön kerekítenél, a kerekítések összeadódnának: húsz darab 90 másodperces leállás 30 perc, külön kerekítve 40.
:::

:::concept id=fo-idotartam covers="meth:total_seconds" title="Az időtartam"
**Milyen problémát old meg?** A „mennyi” és a „mikor” két különböző kérdés. Ha mindkettő szám vagy szöveg volna, semmi nem szólna, amikor összekevered őket.

**Hogyan működik?** Két `datetime` különbsége `timedelta`. Magad is készíthetsz: `timedelta(days=1, hours=2, minutes=5)`. Belül napokat és másodperceket tárol. Összeadható, szorozható, összehasonlítható, és egy időponthoz adva másik időpontot ad.

**Mire használjuk?** Leállások hosszára, menetidőre, határidőre, arra, hogy egy adat hány perce érkezett.

**Miről ismered fel?** A feladatban ilyen szavak állnak: *mennyi ideig, hány perce, ennyivel később, legalább két órája*.

**Mire figyelj?** A teljes hossz a `total_seconds()`, nem a `seconds`. Az összegzés `timedelta()` értékről indul. Hónapot és évet nem lehet megadni benne; hogy miért nem, az mindjárt kiderül.
:::

### Honnan tudja, hány nap telt el?

A `datetime` nem táblázatból nézi ki, hány nap van két dátum között. Minden napnak **sorszáma** van, és két sorszámot már ki lehet vonni egymásból. Ezt egy éven belül te is meg tudod csinálni. Hányadik napja az évnek április 2.?

```python id=ex7 level=2 vary="honap:1:12, nap:1:28"
honapok = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
honap = 4
nap = 2
sorszam = nap
for hossz in honapok[: honap - 1]:
    sorszam += hossz
print(sorszam)
```

```output for=ex7
92
```

:::explain for=ex7
- L1: A tizenkét hónap hossza, nem szökőévben.
- L2-3: Április a negyedik hónap, a napja a második.
- L4: Az induló érték a hónapon belüli nap.
- L5-6: A `honapok[: honap - 1]` a **már elmúlt** hónapokat adja: januárt, februárt, márciust. Áprilist nem, mert az még tart.
- L7: Az évnek ez a napja a kilencvenkettedik.
:::

:::trace id=kt-sorszam for=ex7 watch="hossz, sorszam" line=6
Az elágazás nélküli ciklusban könnyű eggyel elcsúszni. Töltsd ki futtatás nélkül: melyik hónap hossza kerül sorra, és mennyi lesz utána a sorszám?
:::

Március 28. ugyanígy `28 + 31 + 28 = 87`. A két nap között tehát `92 - 87 = 5` nap telt el, és közben eszünkbe sem jutott, hogy hónapváltás volt közöttük. **Ezért nem hibázik a hónap végén**: a sorszámok egyenletesen nőnek, a hónapok nem.

A Python ugyanezt teszi, csak nem az év elejétől számol, hanem az 1. év január 1-jétől, és a szökőéveket is ismeri. A [17. fejezet](chapter:E1a) könyvtári programja egyetlen sorral megjavítható volna.

### Amikor az óra nem számít: date

Ha csak a nap érdekes, használd a `date` típust. Ugyanúgy viselkedik, óra és perc nélkül:

```python id=ex8 level=2
from datetime import date, datetime, timedelta

kivette = date(2026, 3, 31)
visszahozta = date(2026, 4, 1)
print((visszahozta - kivette).days, "nap")
print(date(2028, 3, 1) - date(2028, 2, 28))

napok = ["hétfő", "kedd", "szerda", "csütörtök", "péntek", "szombat", "vasárnap"]
print(kivette, napok[kivette.weekday()])
print(kivette + timedelta(days=30))

meres = datetime(2026, 3, 31, 14, 5)
print(meres.date() == kivette)
```

```output for=ex8
1 nap
2 days, 0:00:00
2026-03-31 kedd
2026-04-30
True
```

:::explain for=ex8
- L1: Mindhárom típus ugyanabból a modulból jön.
- L3-4: Két nap, óra nélkül. A `date(2026, 3, 31, 14)` hibát adna.
- L5: Egész napoknál a `days` rész elég, mert itt nincs mit elveszíteni.
- L6: A 2028-as év szökőév, ezért február 28. és március 1. között két nap van.
- L8-9: A `weekday()` hétfőre 0-t ad, vasárnapra 6-ot. Listaindexnek éppen jó.
- L10: Harminc nappal később április 30. van. Ez nem ugyanaz, mint „egy hónap múlva”.
- L12-13: A `.date()` egy időpontból csak a napot tartja meg. Erre akkor van szükség, ha napok szerint csoportosítasz.
:::

Miért nincs `timedelta(months=1)`? Mert a „január 31. után egy hónappal” kérdésre nincs egyetlen jó válasz. Február 28.? Március 3.? Egy bank az elsőt mondja, egy tartozásnál a második is szóba jön. Ilyenkor nem a programozó dönt, hanem az, akinek a program készül: **ez pontosítandó kérés** ([14. fejezet](chapter:I5a)).

:::exercise id=pb-kartya objective=o1 kind=program ladder=try check=pb_kartya
**Lejáró belépőkártyák.** Írj egy `hatra(ma, lejarat)` függvényt. Mindkét paramétere `date`. A kártya a lejárat napján még érvényes. A válasz egy szöveg:

- a lejárat előtt: `még 12 nap`;
- a lejárat napján: `ma jár le`;
- utána: `3 napja lejárt`.
:::

```python starter=pb-kartya
from datetime import date


def hatra(ma, lejarat):
    return ""


print(hatra(date(2026, 2, 27), date(2026, 3, 11)))
```

```python solves=pb-kartya
from datetime import date


def hatra(ma, lejarat):
    """Hány nap van még a lejáratig, vagy mióta járt le."""
    napok = (lejarat - ma).days
    if napok > 0:
        return f"még {napok} nap"
    if napok == 0:
        return "ma jár le"
    return f"{-napok} napja lejárt"


print(hatra(date(2026, 2, 27), date(2026, 3, 11)))
```

:::hint for=pb-kartya level=1
Számold ki először a különbséget napokban, és írd le, milyen előjelű a három esetben. A három ág ebből az egy számból eldönthető.
:::

:::solution for=pb-kartya
Egyetlen különbség elég, az előjele választ a három ág közül. A `(lejarat - ma)` sorrend miatt a pozitív szám jelenti azt, hogy van még idő; fordítva is jó, csak akkor az ágakat is meg kell cserélni.

A `-napok` a mínusz hármat teszi pozitívvá, hogy ne „-3 napja lejárt” jelenjen meg. A három próba, amely minden ágat megnéz: egy nappal előtte, aznap, egy nappal utána.
:::

:::concept id=fo-idopont covers="mod:datetime meth:weekday meth:date" title="Időpont és nap"
**Milyen problémát old meg?** A naptár szabályai (eltérő hosszú hónapok, szökőévek, évváltás) túl sokan vannak ahhoz, hogy minden programban újra megírd őket.

**Hogyan működik?** A `datetime(év, hónap, nap, óra, perc)` egy létező időpont, a `date(év, hónap, nap)` egy nap. Nem létező napra `ValueError` a válasz. A nagyobb a későbbi, ezért a `min`, a `max` és a `sorted` is működik velük.

**Mire használjuk?** Mindenre, ahol két esemény sorrendje vagy távolsága számít.

**Miről ismered fel?** A *mikor* kérdésre felel. Ha óra is tartozik hozzá, `datetime`, ha nem, `date`.

**Mire figyelj?** A modulnak és a típusnak ugyanaz a neve. A `date` és a `datetime` nem hasonlítható össze: a `<` jelre `TypeError` jön, az `==` viszont csendben `False`. Előbb a `.date()` kell. Az eredeti érték soha nem változik: a `t + timedelta(days=1)` új időpontot ad, a `t` marad.
:::

### És mennyi most az idő?

A `datetime.now()` a gép órájának állását adja, a `date.today()` a mai napot. Használni könnyű. Az a kérdés, **hol** használod. Itt van ugyanaz a függvény kétféleképpen:

```python runnable=false
def lejart(lejarat):
    return lejarat < date.today()


def lejart(lejarat, ma):
    return lejarat < ma
```

Próbálj meg tesztet írni az elsőhöz. Az `assert not lejart(date(2026, 12, 31))` ma átmegy, 2027 januárjában elbukik, pedig a programhoz senki nem nyúlt. Az a kérdés pedig, hogy a lejárat **napján** mit mond, csak egyetlen napon próbálható ki.

A másodikat bármikor bármelyik nappal megkérdezheted, ezért kapott a `hatra` függvény is egy `ma` paramétert. A szabály ugyanaz, mint a fájloknál ([20. fejezet](chapter:P8)): **a külvilágot a főprogram kérdezi meg, a függvények értéket kapnak.** A `now()` és a `today()` egyetlen helyen álljon, a program elején:

```python runnable=false
ma = date.today()
for nev, lejarat in kartyak:
    print(nev, hatra(ma, lejarat))
```

Ennek van még egy haszna. Ha a program éjfélkor fut, és minden sornál újra megkérdezi az időt, a lista első fele tegnapi, a másik mai lenne.

:::concept id=fo-most covers="meth:now meth:today" title="A „most” is bemenet"
**Milyen problémát old meg?** Az a függvény, amelyik maga nézi meg az órát, minden futáskor mást csinál, ezért nem lehet megbízhatóan kipróbálni.

**Hogyan működik?** A főprogram egyszer megkérdezi: `most = datetime.now()`. Innentől a `most` ugyanolyan érték, mint a többi, és paraméterként megy tovább.

**Miről ismered fel?** Ha egy teszthez meg kellene várnod egy bizonyos napot, a függvényben bent maradt a `now()` vagy a `today()`.

**Mire figyelj?** A `datetime.now()` zárójel nélküli időzónával a gép saját óráját adja, és ez a gép **helyi** ideje. Hogy ez mikor baj, arról szól a fejezet második fele.
:::

## Szövegből időpont, időpontból szöveg

A naplókban, űrlapokon, táblázatokban az időpont szövegként áll. Beolvasáskor `datetime` lesz belőle, kiíráskor megint szöveg. Ezt a két lépést a program két szélén kell megtenni, közöttük pedig már csak igazi időpontokkal dolgozni.

Ha a szöveg szabványos, [[ISO-alak|ISO-alakú]], nincs vele dolgod:

```python id=ex9 level=2 vary="szoveg:2026-03-28T23:40|2026-03-28 23:40:15|2026-03-28"
from datetime import datetime

szoveg = "2026-03-28T23:40"
t = datetime.fromisoformat(szoveg)
print(t)
print(t.hour, "óra", t.minute, "perc")
print(t.isoformat())
```

```output for=ex9
2026-03-28 23:40:00
23 óra 40 perc
2026-03-28T23:40:00
```

:::explain for=ex9
- L1: Csak az időpont típusa kell.
- L3: A `T` betű választja el a napot az időtől. Szóköz is állhat a helyén.
- L4: A `fromisoformat` szövegből készít időpontot, ezért a típuson hívjuk: még nincs időpontunk, amelyiken hívhatnánk.
- L5: A sima kiírásban szóköz áll a `T` helyén.
- L6: Innentől számok vannak benne, nem betűk.
- L7: Az `isoformat` a másik irány. Már egy kész időponton hívjuk.
:::

Ha az alak más, neked kell megmondanod, melyik szám mit jelent. Erre való a minta:

```python id=ex10 level=2
from datetime import datetime

beirt = "2026. 03. 28. 23:40"
t = datetime.strptime(beirt, "%Y. %m. %d. %H:%M")
print(t)
print(t.strftime("%d/%m/%Y"))
print(f"{t:%H:%M}-kor állt le")
```

```output for=ex10
2026-03-28 23:40:00
28/03/2026
23:40-kor állt le
```

:::explain for=ex10
- L1: Megint csak az időpont típusa kell.
- L3: Így írná egy magyar űrlap.
- L4: A `strptime` a szöveg mellé egy **mintát** kap. A `%` jelek helyén számokat vár, minden másnak betűre egyeznie kell, a pontoknak és a szóközöknek is.
- L5: A szövegből időpont lett.
- L6: A `strftime` ugyanilyen mintával ír ki, tetszőleges sorrendben.
- L7: Ugyanez egy f-szövegben: a kettőspont után a minta áll, ahogy a tizedesjegyeknél a `.1f`.
:::

A két név azért hasonlít, mert ugyanannak a munkának a két iránya. Az egyetlen eltérő betű mondja meg, melyik melyik: `strptime`, *p* mint *parse*, értelmezni; `strftime`, *f* mint *format*, formázni. Sűrű sor, ezért nézzük meg darabonként, hogyan illeszkedik a minta a szövegre:

| A szöveg darabja | A minta darabja | Mi lesz belőle |
| --- | --- | --- |
| `2026` | `%Y` | év, négy számjeggyel |
| `. ` | `. ` | egyeznie kell, aztán eldobjuk |
| `03` | `%m` | hónap |
| `. ` | `. ` | egyeznie kell |
| `28` | `%d` | nap |
| `. ` | `. ` | egyeznie kell |
| `23` | `%H` | óra, 0–23 |
| `:` | `:` | egyeznie kell |
| `40` | `%M` | perc |

A másodperc jele `%S`, a kétjegyű évé `%y`. Két pár könnyen összekeverhető: `%m` és `%M`, `%y` és `%Y`. Segít, ha így jegyzed meg: a **nap részei kisbetűsek** (`%m`, `%d`), az **óra részei nagybetűsek** (`%H`, `%M`, `%S`). Az év a kivétel, ott a nagybetű a hosszabb.

:::exercise id=pb-minta objective=o2 kind=program ladder=try check=pb_minta
**Öt forrás, öt minta.** Írd meg mindegyik szöveghez a mintáját. Mindegyik ugyanazt a pillanatot írja le: 2026. március 28., 23 óra 40 perc (ha van benne óra).
:::

```python starter=pb-minta
from datetime import datetime

szerver = "2026-03-28 23:40"
szerver_minta = "?"

nemet_szamla = "28.03.2026"
nemet_szamla_minta = "?"

naplo = "[2026/03/28 23.40]"
naplo_minta = "?"

mentes = "mentes-20260328-2340.zip"
mentes_minta = "?"

angol = "03/28/26"
angol_minta = "?"
```

```python solves=pb-minta
from datetime import datetime

szerver = "2026-03-28 23:40"
szerver_minta = "%Y-%m-%d %H:%M"

nemet_szamla = "28.03.2026"
nemet_szamla_minta = "%d.%m.%Y"

naplo = "[2026/03/28 23.40]"
naplo_minta = "[%Y/%m/%d %H.%M]"

mentes = "mentes-20260328-2340.zip"
mentes_minta = "mentes-%Y%m%d-%H%M.zip"

angol = "03/28/26"
angol_minta = "%m/%d/%y"
```

:::hint for=pb-minta level=1
Másold le a szöveget a mintába, és cseréld ki egyenként a számokat. Ami nem szám, ahhoz ne nyúlj: a zárójel, a pont és a `mentes-` szó a mintában is ugyanott marad. Ki is próbálhatod: `print(datetime.strptime(szerver, szerver_minta))`.
:::

:::solution for=pb-minta
A fájlnévnél a teljes név a minta, a `.zip` végével együtt. Így egy mentés készítésének idejét a nevéből is ki lehet olvasni, a fájl megnyitása nélkül.

Az utolsóban kétjegyű az év, ezért kicsi az `%y`. Az, hogy a `03` a hónap, csak onnan látszik, hogy 28. hónap nincs. Mindjárt kiderül, mi van akkor, ha a nap is kisebb tizenháromnál.
:::

### Az üzenet mindkettőt megmutatja

Egy éjszakai program ezzel az üzenettel állt le. Előbb olvasd el, és keresd meg benne a négy kérdésre a választ:

```python id=ex11 level=2 expect=error
from datetime import datetime

print(datetime.strptime("2026.03.28. 23:40", "%Y-%m-%d %H:%M"))
```

```output for=ex11
ValueError: time data '2026.03.28. 23:40' does not match format '%Y-%m-%d %H:%M'
```

:::explain for=ex11
- L1: Csak az időpont típusa kell.
- L3: A szöveg és a minta nem illik össze, ezért nem készül időpont, és a kiírásra sem kerül sor.
:::

*Mi történt?* `ValueError`: az adat nem illik a mintára. *Milyen értékkel?* Ez a szép az üzenetben: az adatot és a mintát **egymás mellé** teszi. Írd őket egymás alá, és haladj balról jobbra:

```text
2026.03.28. 23:40
%Y-%m-%d %H:%M
```

Az első eltérés az év után van: pont áll ott, ahol a minta kötőjelet vár. *Jó ez az érték?* Az időpont jó, más alakban. Tehát nem az adatot kell eldobni, hanem a mintát kell hozzá igazítani.

Két másik üzenettel is találkozni fogsz. Mielőtt a magyarázatukat olvasnád, tippeld meg, mit jelentenek:

- `unconverted data remains:  23:40`: a minta elfogyott, a szövegnek még van vége. A kimaradt rész a kettőspont után áll, a szóközzel együtt.
- `day is out of range for month`: a szöveg illik a mintára, de ilyen nap nincs a naptárban. Ez a `2026-02-30`.

:::exercise id=pb-uzenet objective="o2 o1" kind=design ladder=try check=pb_uzenet
**A minta rossz vagy az adat?** Öt üzenet, mindegyik mellett ott van, amit a forrásról tudunk. Írd be, hol kell javítani: `"minta"`, ha a programban lévő minta rossz, `"adat"`, ha az adat használhatatlan, és ki kell hagyni a sort.

- **a)** `unconverted data remains:  23:40`. A napló minden sora nappal és időponttal kezdődik.
- **b)** `day is out of range for month`. Az űrlapra kézzel írták: `2026-02-30`.
- **c)** `time data '2026-28-03' does not match format '%Y-%m-%d'`. A fájl többi sora: `2026-14-04`, `2026-05-04`.
- **d)** `time data 'n/a' does not match format '%Y-%m-%d'`. A fájl többi sora: `2026-04-14`, `2026-04-05`.
- **e)** `unconverted data remains: 26`. A minta `%d.%m.%y`, a fájl minden sora ilyen: `28.03.2026`.
:::

```python starter=pb-uzenet
a = "?"
b = "?"
c = "?"
d = "?"
e = "?"
```

```python solves=pb-uzenet
a = "minta"
b = "adat"
c = "minta"
d = "adat"
e = "minta"
```

:::hint for=pb-uzenet level=1
Nézd meg mindegyiknél a fájl többi sorát. Ha azok is ugyanígy hibásak lennének, a program tévedett, nem az, aki írta.
:::

:::solution for=pb-uzenet
A c) sorban a `28` biztosan nap, mert ilyen hónap nincs. A forrás tehát *év, nap, hónap* sorrendben ír, és a program értette félre. Nézd meg a harmadik sorát: `2026-05-04`. Az a hibás mintával is **átmegy**, csak május 4. lesz belőle április 5. helyett. A hibaüzenet itt szerencse volt: a többi sor csendben rossz lett volna.

Az e) esetben a kis `%y` két számjegyet vár, el is viszi a `20`-at, és a `26` megmarad. Nagy `%Y` kell. Olvasd úgy a `remains` szót, hogy *ennyi maradt ki*, és a minta végéről indulj visszafelé.
:::

### Amikor nincs hibaüzenet

A rossz minta nem mindig szól. A következő program márciusban készült, és egy hétig senkinek nem tűnt fel, hogy minden mérés időpontja `:03`-ra végződik.

:::exercise id=pb-honapperc objective=o2 kind=debug ladder=try check=pb_honapperc
**Minden mérés három perckor.** A jelentésben `08:03`, `08:03`, `09:03` áll, pedig a mérések 8:00-kor, 8:25-kor és 9:10-kor készültek. Hibaüzenet nincs. Az áprilisi próbafájlnál mindegyik `:04` lett. Mielőtt a kódot nézed: mi az, ami márciusban 3, áprilisban 4?
:::

```python starter=pb-honapperc
from datetime import datetime


def jelentes(sorok):
    kesz = []
    for sor in sorok:
        t = datetime.strptime(sor, "%Y-%m-%d %H:%M")
        kesz.append(t.strftime("%m.%d. %H:%m"))
    return kesz


for sor in jelentes(["2026-03-28 08:00", "2026-03-28 08:25", "2026-03-28 09:10"]):
    print(sor)
```

```python solves=pb-honapperc
from datetime import datetime


def jelentes(sorok):
    kesz = []
    for sor in sorok:
        t = datetime.strptime(sor, "%Y-%m-%d %H:%M")
        kesz.append(t.strftime("%m.%d. %H:%M"))
    return kesz


for sor in jelentes(["2026-03-28 08:00", "2026-03-28 08:25", "2026-03-28 09:10"]):
    print(sor)
```

:::hint for=pb-honapperc level=1
A beolvasás vagy a kiírás rossz? Írasd ki a `t` értékét a kettő között: ez a [17. fejezet](chapter:E1a) felezése. Ha a `t` jó, csak egy sor marad.
:::

:::solution for=pb-honapperc
A `t` helyes, tehát a kiírás a hibás: `%H:%m`, az órához a **hónap** került. A `:03` és a `:04` éppen a hónap száma volt.

Miért nem szólt a Python? Mert a kérés értelmes, csak nem az, amit akartál. Az ilyen hibát csak olyan próba fogja meg, amelynél a perc **nem egyezik** a hónappal. Ha a mérés 8:03-kor készül, minden jónak látszik.
:::

Van egy másik csendes hiba, amelyet semmilyen program nem tud kitalálni helyetted. Mit jelent ez: `03/04/2026`? Az Egyesült Államokban március 4., Nagy-Britanniában április 3. Mindkét minta hiba nélkül beolvassa, és az egyik rossz.

Keress a fájlban olyan sort, ahol az egyik szám **nagyobb 12-nél**: az csak nap lehet. Ha nincs ilyen, meg kell kérdezni azt, aki a fájlt adja. És ha te adsz fájlt másnak, írj olyan alakot, amelyet nem lehet félreérteni.

### Miért éppen év, hónap, nap?

A `2026-03-28` alaknak van egy váratlan előnye. Rendezzük ugyanazt a három napot kétféle írásmódban, **szövegként**, időpont nélkül:

```python id=ex12 level=2
szabvanyos = ["2026-03-28", "2025-12-31", "2026-03-09"]
europai = ["28.03.2026", "31.12.2025", "09.03.2026"]
print(sorted(szabvanyos))
print(sorted(europai))
```

```output for=ex12
['2025-12-31', '2026-03-09', '2026-03-28']
['09.03.2026', '28.03.2026', '31.12.2025']
```

:::explain for=ex12
- L1-2: Ugyanaz a három nap ugyanabban a sorrendben, kétféle alakban.
- L3: A betűrend itt megegyezik az idő sorrendjével.
- L4: Itt a decemberi nap a végére került, pedig az volt a legkorábbi. A szövegeket az elejük dönti el, és ott a nap áll.
:::

A szöveg összehasonlítása balról jobbra halad, és az első eltérésnél megáll ([3. fejezet](chapter:P3)). Ha elöl áll az, ami a legtöbbet számít, az év, akkor ez éppen jó. Ezért kapnak a mentések is ilyen nevet: `mentes-20260328-2340.zip`. A Fájlkezelőben név szerint rendezve időrendben állnak.

Ehhez viszont minden számnak azonos hosszúnak kell lennie: a `2026-3-9` a `2026-03-28` **mögé** kerülne. És van még egy feltétel, amely miatt az új fejezetrész kell: az időpontoknak ugyanarra az órára kell vonatkozniuk.

:::claim id=c-rendezes
Az RFC 3339 szerint ha a részek a nagyobbtól a kisebb felé haladnak, az időpontok azonos időzónában vannak, és az eltolást is azonos módon írják, akkor a szövegek betűrendje időrendet ad.
:::

:::exercise id=pb-ketalak objective=o2 kind=program ladder=try check=pb_ketalak
**Két program, egy tábla.** A jelentkezéseket két űrlapról gyűjtik. Az egyik így ír: `2026-03-28 23:40`, a másik így: `28.03.2026 23:40`. Írj egy `idopont(szoveg)` függvényt, amely mindkettőből `datetime` értéket ad. Ha egyik alakra sem illik, `ValueError` kivételt váltson ki, és az üzenetben legyen benne a kapott szöveg.
:::

```python starter=pb-ketalak
from datetime import datetime


def idopont(szoveg):
    return datetime.strptime(szoveg, "%Y-%m-%d %H:%M")


for szoveg in ["2026-03-28 23:40", "28.03.2026 23:40", "tegnap este"]:
    try:
        print(idopont(szoveg))
    except ValueError as hiba:
        print("Kihagyva:", hiba)
```

```python solves=pb-ketalak
from datetime import datetime

ALAKOK = ["%Y-%m-%d %H:%M", "%d.%m.%Y %H:%M"]


def idopont(szoveg):
    """Időpont a két űrlap valamelyikének alakjából; más szövegre ValueError."""
    for alak in ALAKOK:
        try:
            return datetime.strptime(szoveg, alak)
        except ValueError:
            pass  # ez az alak nem illik rá, jöhet a következő
    raise ValueError(f"ismeretlen alakú időpont: {szoveg!r}")


for szoveg in ["2026-03-28 23:40", "28.03.2026 23:40", "tegnap este"]:
    try:
        print(idopont(szoveg))
    except ValueError as hiba:
        print("Kihagyva:", hiba)
```

:::hint for=pb-ketalak level=1
Tedd a két mintát egy listába, és próbáld ki őket sorban. Ha az egyik illik, a `return` rögtön befejezi a munkát. Mikor jut el a program a ciklus **utáni** sorig?
:::

:::solution for=pb-ketalak
A ciklus utáni sorra csak akkor kerül sor, ha egyik minta sem illett. Ez a helye a `raise` utasításnak.

A [21. fejezet](chapter:P9) azt mondta, hogy a csendes `pass` gyanús. Itt van rá ok: egy minta kudarca nem baj, hanem a próbálkozás része, és a végén **mégis** szólunk, ha egyik sem jó. Ezt érdemes megjegyzésbe is odaírni.

Egy harmadik űrlaphoz egyetlen új elem kell a listába. A függvényhez nem kell hozzányúlni.
:::

:::concept id=fo-alak covers="meth:strptime meth:strftime meth:fromisoformat meth:isoformat" title="Beolvasás és kiírás"
**Milyen problémát old meg?** Kívül minden időpont szöveg, és ahány program, annyi írásmód. Belül viszont egyetlen, számolható alak kell.

**Hogyan működik?** Szabványos szövegre `datetime.fromisoformat(szöveg)`, visszafelé `t.isoformat()`. Bármi másra egy minta: `datetime.strptime(szöveg, minta)` olvas, `t.strftime(minta)` ír. A `strptime` pontos egyezést kér, és `ValueError` kivétellel szól.

**Mire használjuk?** Naplósorok, űrlapok, fájlnevek és más programok fájljainak olvasására; jelentések kiírására.

**Miről ismered fel?** Szövegként kaptad, de rendezni, kivonni vagy összehasonlítani akarod.

**Mire figyelj?** `%m` hónap, `%M` perc. A `03/04/2026` jelentését a forrás ismeri, nem a program. Amit te írsz ki más programnak, az legyen ISO-alak.
:::

## Egy eszköz, amelyet még nem ismersz

A `datetime` leírása harmincnál is több műveletet sorol fel. Ez a fejezet egy tucatot mutat meg. A többit nem kell megtanulnod: azt kell tudnod, **hogyan olvasd el** azt az egyet, amelyikre éppen szükséged van. Ez a készség többet ér bármelyik műveletnél, mert ötven fejezet múlva is ezzel fogsz új eszközt megismerni.

Kezdjük olyannal, amelyet már ismersz. Így néz ki a `strptime` a hivatalos leírásban:

```text
classmethod datetime.strptime(date_string, format)

  Return a datetime corresponding to date_string,
  parsed according to format.

  ValueError is raised if the date_string and format
  can't be parsed by time.strptime() […]

  See also strftime() and strptime() Behavior […]
```

Az 1. sor az **aláírás**: a művelet neve és a paraméterei. A 3–4. sor megmondja, mit ad vissza, a 6–7., hogy mikor szól. A 9. sor egy másik részhez küld tovább, ott van a minták teljes táblázata.

Négy kérdésre keress választ, ebben a sorrendben:

1. **Min hívom?** Az aláírás elején `classmethod` áll: ezt a **típuson** hívjuk, `datetime.strptime(…)`. Ha nincs ott, egy kész **értéken**: `t.isoformat()`.
2. **Mit kér?** A zárójelben a paraméterek. Az `=` jeles elhagyható ([13. fejezet](chapter:F7)).
3. **Mit ad vissza?** A mondat, amely a *Return* szóval kezdődik. Nézd meg a típust is: szám, szöveg, vagy valami más?
4. **Mikor lep meg?** A *raised*, *Note*, *Caution* és *Changed in version* szavaknál. Itt áll az, amit a legtöbben átugranak, és ami miatt aztán hibát keresnek.

Utána jön az ötödik lépés, és ez a legfontosabb: **próbáld ki egy olyan értéken, amelynek tudod a válaszát.** A leírást félre lehet érteni, a futtatást nem.

Most egy ismeretlen. A feladathoz naptári hét kell, és a `date` leírásában ezt találod:

```text
date.isocalendar()

  Return a named tuple object with three components:
  year, week and weekday.

  The ISO year consists of 52 or 53 full weeks, and where
  a week starts on a Monday and ends on a Sunday. The first
  week of an ISO year is the first (Gregorian) calendar week
  of a year containing a Thursday. […]

  >>> date(2004, 1, 4).isocalendar()
  datetime.IsoCalendarDate(year=2004, week=1, weekday=7)
```

Menj végig rajta a négy kérdéssel. *Min hívom?* Nincs `classmethod`, tehát egy napon. *Mit kér?* Üres a zárójel, semmit. *Mit ad?* Egy *named tuple* értéket: olyan tuple, amelynek a részeit névvel is el lehet érni, `.week`, nem csak indexszel. *Mikor lep meg?* A hosszú bekezdés szerint az év első hete az, amelyikben **csütörtök** van. Ebből következik valami, amire nem számítanál.

:::exercise id=pb-kuka objective=o5 kind=program ladder=try check=pb_kuka
**Páros héten viszik a papírt.** A szelektív hulladékot minden páros **naptári** héten szállítják el. Írj egy `viszik(nap)` függvényt, amely egy `date` értékre `True` vagy `False` választ ad. A naptári hetet a leírásban talált művelet adja.

Előbb próbáld ki egy ismert napon: a leírás példája szerint 2004. január 4. az első hét vasárnapja. Aztán nézd meg ezt a két napot: `date(2026, 12, 31)` és `date(2027, 1, 1)`. Hányadik hétre tippelsz?
:::

```python starter=pb-kuka
from datetime import date


def viszik(nap):
    return False


print(viszik(date(2026, 3, 28)))
```

```python solves=pb-kuka
from datetime import date


def viszik(nap):
    """Igaz, ha a nap páros naptári hétre esik."""
    return nap.isocalendar().week % 2 == 0


print(viszik(date(2026, 3, 28)))
```

```python solves=pb-kuka alt="Kicsomagolással"
from datetime import date


def viszik(nap):
    """Igaz, ha a nap páros naptári hétre esik."""
    ev, het, hetnap = nap.isocalendar()
    return het % 2 == 0


print(viszik(date(2026, 3, 28)))
```

:::hint for=pb-kuka level=1
Írasd ki egy nap teljes eredményét: `print(date(2026, 3, 28).isocalendar())`. A három rész közül melyik kell? A párosságot a maradék dönti el ([1. fejezet](chapter:P1)).
:::

:::solution for=pb-kuka
2027. január 1. a **2026-os év 53. hetéhez** tartozik, mert péntek, és annak a hétnek a csütörtöke még december 31. volt. Ez az a meglepetés, amelyet a hosszú bekezdés megígért.

A következménye is érdekes. Az 53. hét páratlan, és utána az 1. hét jön, amely szintén páratlan. Évváltáskor tehát három hét telik el két elszállítás között. Ez nem a program hibája, hanem a szabályé, és jó, ha a lakók előre tudják. Ha valaki „napok osztva héttel” számolná a hetet, éppen itt tévedne.
:::

:::concept id=fo-leiras covers="meth:isocalendar" title="Ismeretlen művelet a leírásából"
**Milyen problémát old meg?** Mindent nem lehet előre megtanulni. Aki egy leírásból ki tudja venni, amire szüksége van, annak nem kell megvárnia, hogy valaki megmutassa.

**Hogyan működik?** Négy kérdés: min hívom, mit kér, mit ad vissza, mikor lep meg. Utána próba egy olyan értéken, amelynek ismert a válasza, és csak azután kerül a programba.

**Miről ismered fel?** Azt érzed, hogy „erre biztosan van kész megoldás”. A `dir(date)` és a `help(date.isocalendar)` ([13. fejezet](chapter:F7)) a gépeden is megmutatja a lehetőségeket, internet nélkül.

**Mire figyelj?** A példát ne csak olvasd, futtasd is. És mindig nézd meg, melyik Python-változathoz tartozik a leírás: ami mellett *Added in version 3.14* áll, az a 3.12-ben még nem létezik.
:::

## Ugyanaz a pillanat, két óra

Két szerver ugyanazt a hibát jelezte. A budapesti naplójában `2026-03-28 23:40` áll, a New York-iéban `2026-03-28 18:40`. Melyik szólt előbb?

A két szöveg alapján a New York-i, öt órával. Valójában **ugyanabban a pillanatban** szóltak, csak a falon más idő volt. Ha éjfél előtt felhívsz valakit New Yorkban, nála még csak kora este van, és mégis egyszerre beszéltek.

Ahhoz, hogy két ilyen szöveget össze lehessen hasonlítani, egy közös óra kell. Ez a [[világidő]], rövidítve **UTC**: ehhez igazítja az óráját az egész világ. Minden hely annyival tér el tőle, amennyit a [[UTC-eltolás]] megad. Budapest télen `+01:00`, vagyis egy órával jár előrébb.

A világidőt így kapod: **vedd le az eltolást**. Budapesten `23:40 - 1:00 = 22:40`. New Yorkban, ahol az eltolás aznap `-04:00` volt, `18:40 - (-4:00) = 18:40 + 4:00 = 22:40`. A kettő tényleg egybeesik.

```python id=ex13 level=2
from datetime import datetime, timezone

budapest = datetime.fromisoformat("2026-03-28T23:40+01:00")
new_york = datetime.fromisoformat("2026-03-28T18:40-04:00")
print(budapest)
print(budapest.astimezone(timezone.utc))
print(new_york.astimezone(timezone.utc))
print(budapest == new_york)
print(datetime.fromisoformat("2026-03-28T22:40Z") - budapest)
```

```output for=ex13
2026-03-28 23:40:00+01:00
2026-03-28 22:40:00+00:00
2026-03-28 22:40:00+00:00
True
0:00:00
```

:::explain for=ex13
- L1: A `timezone.utc` a világidő jele, ez is a `datetime` modulból jön.
- L3-4: Mindkét szöveg végén ott az eltolás. A `fromisoformat` ezt is elolvassa, és az időponttal együtt megőrzi.
- L5: Kiíráskor az eltolás is megjelenik.
- L6-7: Az `astimezone` átszámol egy másik időzónára. A két eredmény betűre egyforma.
- L8: Az összehasonlítás a pillanatot nézi, nem az óra állását.
- L9: A `Z` a nulla eltolás rövid jele. A különbség nulla: ez is ugyanaz a pillanat.
:::

:::exercise id=pb-ugyanaz objective=o3 kind=predict ladder=try check=pb_ugyanaz
**Ugyanaz a pillanat?** Számold át mindkettőt világidőre papíron, és csak utána írd be: `True` vagy `False`. Az utolsónál azt, melyik volt előbb: `"első"` vagy `"második"`.

| | Első | Második |
| --- | --- | --- |
| a | `2026-03-28T12:00+01:00` | `2026-03-28T11:00Z` |
| b | `2026-03-28T12:00+02:00` | `2026-03-28T11:00+01:00` |
| c | `2026-03-28T12:00+01:00` | `2026-03-28T12:00Z` |
| d | `2026-03-29T00:30+01:00` | `2026-03-28T18:30-05:00` |
| e | `2026-03-28T09:00+09:00` | `2026-03-28T02:00+01:00` |
:::

```python starter=pb-ugyanaz
a = "?"
b = "?"
c = "?"
d = "?"
elobb_e = "?"
```

```python solves=pb-ugyanaz
a = True
b = True
c = False
d = True
elobb_e = "első"
```

:::hint for=pb-ugyanaz level=1
Pluszos eltolást le kell vonni, mínuszost hozzá kell adni. Ha éjfél alá érsz, az előző napon vagy: `00:30 - 1:00` az előző nap `23:30`.
:::

:::solution for=pb-ugyanaz
a: 11:00 és 11:00. b: 10:00 és 10:00. c: 11:00 és 12:00, tehát egy óra a különbség, hiába egyforma a két óra állása. d: mindkettő március 28., 23:30, pedig a két szövegben még a **nap** is más.

e: az első 0:00, a második 1:00. A tokiói kilenc óra előbb van, mint a budapesti kettő. Szövegként rendezve éppen fordítva jönne ki.
:::

:::claim id=c-aware
Az eltolást ismerő időpont egyetlen, félreérthetetlen pillanatot jelöl. Az eltolás nélküli nem tartalmaz elég adatot ahhoz, hogy más időpontokhoz képest biztosan el lehessen helyezni.
:::

### Amikor hiányzik az eltolás

Az eddigi időpontjaink a fejezet első felében [[zóna nélküli időpont|zóna nélküliek]] voltak. Mi történik, ha egy ilyet és egy eltolással megadottat vonunk ki egymásból? Az üzenetben két új szó lesz. Próbáld kitalálni, melyik illik a `budapest`, és melyik a `masik` névre:

```python id=ex14 level=2 expect=error
from datetime import datetime

budapest = datetime.fromisoformat("2026-03-28T23:40+01:00")
masik = datetime.fromisoformat("2026-03-28T22:10")
print(budapest - masik)
```

```output for=ex14
TypeError: can't subtract offset-naive and offset-aware datetimes
```

:::explain for=ex14
- L1: Csak az időpont típusa kell.
- L3: Ennél tudjuk, melyik pillanat.
- L4: Ennél csak azt, mit mutatott egy óra valahol. Hogy hol, az nincs a szövegben.
- L5: A kivonáshoz tudni kellene, melyik óráról van szó, ezért a Python megáll.
:::

Az üzenet két szava a kulcs: *offset-naive* az, amelyiknek nincs eltolása, *offset-aware* az, amelyiknek van. A Python tehát nem tudja kivonni őket, és ez **jó hír**: ha megtippelné, melyik városról van szó, csendben tévedne.

Csábító gyógymód eldobni az eltolást a másikról is. Akkor nem jön több üzenet, csak éppen rossz eredmény. A valódi kérdés ez: *hol állt az az óra, amelyik a 22:10-et írta?* Ezt a program nem tudhatja, neked kell megmondanod.

Az `==` jelre viszont vigyázz: két ilyen időpontra nem hibát ad, hanem mindig `False` értéket. Ha egy `if` soha nem teljesül két egyformának látszó időpontra, erre gondolj.

### Az eltolás nem az időzóna

Budapest eltolása télen `+01:00`, nyáron `+02:00`. Az [[időzóna]] ezért több, mint egy szám: egy hely **szabálykönyve**, amelyik minden napra megmondja, mennyi az eltolás. A Python a hely nevével kéri:

```python id=ex15 level=2 vary="honap:1:12"
from datetime import datetime
from zoneinfo import ZoneInfo

honap = 7
t = datetime(2026, honap, 15, 8, 0, tzinfo=ZoneInfo("Europe/Budapest"))
print(t)
print(t.astimezone(ZoneInfo("America/New_York")))
print(t.astimezone(ZoneInfo("Asia/Tokyo")))
```

```output for=ex15
2026-07-15 08:00:00+02:00
2026-07-15 02:00:00-04:00
2026-07-15 15:00:00+09:00
```

:::explain for=ex15
- L1: Az időpont típusa.
- L2: Az időzónák külön modulban vannak.
- L4: Júliustól indulunk, állítsd át januárra is.
- L5: A `tzinfo` megmondja, **hol** mutatott az óra reggel nyolcat.
- L6: Az eltolást a szabálykönyv adta hozzá: nyáron két óra.
- L7: Ugyanez a pillanat New Yorkban, hajnalban.
- L8: Tokióban délután. Ott nincs óraátállítás, ezért januárban a különbség nyolc óra lesz.
:::

A nevek alakja *földrész/város*. Ez a szabálykönyv nyilvános adatbázis, és rendszeresen frissül, mert az óraátállításról országok döntenek, és néha meggondolják magukat. Magyarország helyett tehát várost adsz meg, a többit a szabálykönyv tudja.

:::claim id=c-iana
Az időzóna-adatbázis a világ sok jellemző helyére tartalmazza a helyi idő történetét, és rendszeresen frissül, mert a politikai testületek megváltoztatják a zónahatárokat, az eltolásokat és az óraátállítás szabályait.
:::

**Ha a saját terminálodban futtatod.** Windows alatt valószínűleg ezt látod: `ZoneInfoNotFoundError: 'No time zone found with key Europe/Budapest'`. A név jó, a program is jó. A Python nem hozza magával a szabálykönyvet, hanem a rendszertől kéri, és a Windowsban ilyen alakban nincs. A StackLab saját Pythonjában ott van, ezért a szerkesztőben minden példa működik. A saját gépedre egy kiegészítő csomag telepíti (`tzdata`), és a csomagokról a [35. fejezet](chapter:P12b) szól. A saját mappás feladatokhoz addig sem kell: azokban a naplósorok végén ott az eltolás, és ahhoz elég a `datetime` modul.

:::claim id=c-tzdata
Egyes rendszereken, például Windows alatt nincs IANA-adatbázis; ezekhez a `tzdata` csomag adja az adatokat. Ha egyik sincs, a `ZoneInfo` hívása `ZoneInfoNotFoundError` kivételt ad.
:::

### Ráírni vagy átszámolni

A New York-i szerver naplójában `18:40` áll, eltolás nélkül. Tudjuk, hogy New York-i óra írta. Két lépés kell: előbb **ráírni**, melyik óráról van szó, aztán **átszámolni** a budapestire.

```python id=ex16 level=2
from datetime import datetime
from zoneinfo import ZoneInfo

naplo = datetime(2026, 3, 28, 18, 40)
rairva = naplo.replace(tzinfo=ZoneInfo("America/New_York"))
print(rairva)
print(rairva.astimezone(ZoneInfo("Europe/Budapest")))

rossz = naplo.replace(tzinfo=ZoneInfo("Europe/Budapest"))
print(rossz)
```

```output for=ex16
2026-03-28 18:40:00-04:00
2026-03-28 23:40:00+01:00
2026-03-28 18:40:00+01:00
```

:::explain for=ex16
- L1-2: Az időpont típusa és az időzónák.
- L4: Ennyi áll a naplóban, zóna nélkül.
- L5: A `replace` kicserél egy részt az időpontban, a többit békén hagyja. Az óra állása nem változott, csak odakerült, hogy hol mutatta.
- L6: Az eltolás megjelent, a 18:40 maradt.
- L7: Az `astimezone` a pillanatot tartja meg, és az óra állását számolja át.
- L9: Itt a ráírás budapesti lett, pedig New Yorkban történt.
- L10: Hibátlannak látszó időpont, csak öt órával másik pillanat.
:::

| | `t.replace(tzinfo=zóna)` | `t.astimezone(zóna)` |
| --- | --- | --- |
| Mit csinál? | ráírja, melyik óráról van szó | átszámol egy másik órára |
| Mi marad ugyanaz? | az óra állása | a pillanat |
| Mikor kell? | egyszer, beolvasáskor, ha a szövegből hiányzik | bármikor, kiírás és számolás előtt |
| Mi van, ha rosszul használod? | órákkal másik pillanat, hibaüzenet nélkül | – |

:::claim id=c-rairas
A dokumentáció szerint ha csak egy időzónát akarsz egy időponthoz csatolni, az óra állásának módosítása nélkül, arra a `dt.replace(tzinfo=tz)` való; az `astimezone` ugyanazt a világidőt tartja meg.
:::

:::exercise id=pb-tokio objective=o3 kind=debug ladder=try check=pb_tokio
**Reggel hétkor csörög a telefon.** A megbeszélés budapesti idő szerint 15 órakor kezdődik. A program a tokiói kollégának ezt írta: `15:00`, és ő 23 óra helyett délután háromkor várta a hívást, amikor Budapesten még csak reggel hét volt. Javítsd ki a függvényt, hogy minden városra jó időt adjon.
:::

```python starter=pb-tokio
from datetime import datetime
from zoneinfo import ZoneInfo


def meghivo(kezdet, zona):
    """A budapesti óra szerinti kezdet a másik városban, szövegként."""
    ott = kezdet.replace(tzinfo=ZoneInfo(zona))
    return ott.strftime("%Y-%m-%d %H:%M")


print(meghivo(datetime(2026, 1, 20, 15, 0), "Asia/Tokyo"))
```

```python solves=pb-tokio
from datetime import datetime
from zoneinfo import ZoneInfo


def meghivo(kezdet, zona):
    """A budapesti óra szerinti kezdet a másik városban, szövegként."""
    itt = kezdet.replace(tzinfo=ZoneInfo("Europe/Budapest"))
    ott = itt.astimezone(ZoneInfo(zona))
    return ott.strftime("%Y-%m-%d %H:%M")


print(meghivo(datetime(2026, 1, 20, 15, 0), "Asia/Tokyo"))
```

:::hint for=pb-tokio level=1
Hány időzónáról van szó a feladatban, és hány szerepel a programban? Az egyiket rá kell írni, a másikra át kell számolni.
:::

:::solution for=pb-tokio
A program azt állította, hogy a 15 óra **tokiói** 15 óra. A budapesti időzóna sehol nem szerepelt benne: ez a hiány árulja el a hibát.

A jó sorrend: ráírni a honnant, átszámolni a hovára. Ha a megbeszélés este 23 órakor van, Tokióban már **másnap** van, ezért a dátumot is ki kell írni. Próbáld ki.
:::

:::concept id=fo-zona covers="mod:zoneinfo meth:astimezone" title="Időzóna és eltolás"
**Milyen problémát old meg?** Az, hogy „23:40”, önmagában nem pillanat, csak egy óra állása. Hogy melyik pillanat, ahhoz tudni kell, hol állt az az óra.

**Hogyan működik?** Az eltolás egy szám (`+01:00`). Az időzóna egy szabálykönyv, amely minden napra megadja az eltolást: `ZoneInfo("Europe/Budapest")`. Időponthoz a `tzinfo` köti. Az `astimezone` ugyanazt a pillanatot egy másik hely óráján mutatja meg.

**Mire használjuk?** Több gép naplójának összevetésére, külföldi partnerekkel megbeszélt időpontokra, éjszaka futó programokra.

**Miről ismered fel?** Az adat egynél több helyről jön, vagy egynél több helyen olvassák. És minden olyan esetben, amikor az óraátállítás éjszakája is szóba jöhet.

**Mire figyelj?** Ami bejön, arra rögtön ráírod, honnan jött, és világidőre váltod. Belül csak azzal számolsz. A helyi időre kiíráskor váltasz vissza.
:::

## Az éjszaka, amikor ugrik az óra

A fejezet elején a szerver 2026. március 28-án, szombaton 23:40-kor állt le. Tegyük fel, hogy nem 0:20-kor, hanem csak reggel 6:00-kor javították meg. Mennyi ideig állt? Fejben: húsz perc éjfélig, aztán hat óra. Összesen 6 óra 20 perc.

Csakhogy ezen az éjszakán 2 órakor 3-ra állították az órát. Az [[óraátállítás]] miatt a szerver **5 óra 20 percig** állt.

:::viz id=v-orak kind=clocks
```json
{
  "title": "Egy pillanat, három óra",
  "every": 30,
  "count": 25,
  "places": [
    {"name": "Budapest", "zone": "Europe/Budapest"},
    {"name": "New York", "zone": "America/New_York"},
    {"name": "Tokió", "zone": "Asia/Tokyo"}
  ],
  "days": [
    {"label": "2026. február 10., átlagos este", "start": "2026-02-10T17:00:00"},
    {"label": "2026. március 28., tavaszi óraátállítás", "start": "2026-03-28T20:00:00"},
    {"label": "2026. október 24., őszi óraátállítás", "start": "2026-10-24T19:00:00"}
  ],
  "goals": [
    {"text": "Keress olyan pillanatot, amikor nem mindenhol ugyanaz a dátum.", "met": "dates"},
    {"text": "Budapest és New York között többnyire 6 óra a különbség. Keress olyan pillanatot, amikor csak 5.", "met": "closer"},
    {"text": "Keresd meg azt az órát, amely Budapesten egy éjszaka kétszer jön el.", "met": "again"},
    {"text": "Mérj úgy időt, hogy a budapesti óra szerint más teljen el, mint valójában.", "met": "differs"}
  ]
}
```
A csúszka egyetlen pillanatot mozgat, és mindhárom óra ezt a pillanatot mutatja. Válaszd ki az éjszakát, és lépj végig rajta félóránként. Az **Innen mérem az időt** gomb jelölőt tesz le: onnantól látod, mennyi telt el valójában, és mennyit mutat a budapesti óra. Mielőtt a márciusi éjszakát kiválasztod, tippeld meg: hány perc telik el 1:30 és 3:00 között?
:::

Ha végigléptél a két éjszakán, három dolgot láttál:

- **Márciusban** 1:59 után 3:00 következik. A 2:30 ezen az éjszakán **nem létezik**.
- **Októberben** 2:59 után újra 2:00 következik. A 2:30 **kétszer** jön el, egy óra különbséggel.
- New York másik hétvégén állít órát, ezért évente néhány hétig a két város között nem 6, hanem 5 óra a különbség.

Honnan tudja ezt a gép? A szabálykönyvből, amelyet az előbb használtál. Ez benne az Európai Unió két érvényes sora, rövidítve:

```text
Rule  EU   1981  max   Mar  lastSun  1:00u  1:00
Rule  EU   1996  max   Oct  lastSun  1:00u  0
```

Próbáld elolvasni, mielőtt továbbmész. Segítség: az `u` a világidő jele, a `max` azt jelenti, *amíg nem döntenek másképp*. Az utolsó oszlop az, ami a téli eltoláshoz hozzáadódik.

A két sor tehát ezt mondja: 1981 óta március utolsó vasárnapján, 1996 óta október utolsó vasárnapján, világidő szerint 1 órakor változik az eltolás, előbb egy órával több lesz, aztán visszaáll. Az egész unió ugyanabban a pillanatban vált, ezért Budapest és Párizs között átállás közben sincs különbség.

:::claim id=c-atallitas
Az időzóna-adatbázis szerint az Európai Unióban március és október utolsó vasárnapján, világidő szerint 1 órakor állítják át az órát.
:::

### A kivonás, amelyik nem szól

Mostantól ismered az időzónát, tehát megadhatod a Pythonnak, és rábízhatod a számolást. Tippeld meg az első eredményt, mielőtt futtatod:

```python id=ex17 level=3
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

budapest = ZoneInfo("Europe/Budapest")
leallt = datetime(2026, 3, 28, 23, 40, tzinfo=budapest)
elindult = datetime(2026, 3, 29, 6, 0, tzinfo=budapest)
print(leallt)
print(elindult)
print("Közvetlenül:", elindult - leallt)
print("Világidőben:", elindult.astimezone(timezone.utc) - leallt.astimezone(timezone.utc))
```

```output for=ex17
2026-03-28 23:40:00+01:00
2026-03-29 06:00:00+02:00
Közvetlenül: 6:20:00
Világidőben: 5:20:00
```

:::explain for=ex17
- L1-2: Az időpont, a világidő és az időzónák.
- L4: A budapesti szabálykönyv, egyszer elővéve.
- L5-6: Mindkét időpont tudja, hogy budapesti óra mutatta.
- L7-8: Az eltolások jók: az első `+01:00`, a második már `+02:00`.
- L9: A közvetlen kivonás mégis az óra állását vonja ki, és egy órával többet mond.
- L10: Világidőben mindkettőnek ugyanaz az alapja, ezért ez a valóban eltelt idő.
:::

Ez a fejezet legfontosabb csapdája, mert **minden látszólag rendben van**: a zóna ott van, az eltolás jó, hibaüzenet nincs. A Python szabálya így szól: ha a két időpontnak **ugyanaz** az időzónája, a kivonás az órák állását hasonlítja össze, mintha az óra soha nem ugrana. Ha különböző a zónájuk, akkor előbb világidőre vált.

:::claim id=c-kivonas
Ha két időpontnak ugyanaz a `tzinfo` attribútuma, a kivonás ezt figyelmen kívül hagyja, és nem végez időzóna-igazítást. Ha különböző, úgy számol, mintha előbb mindkettőt világidőre váltaná.
:::

A megoldás egyetlen szokás: **az eltelt időt mindig világidőben számold.** Akkor nem kell emlékezned, melyik esetben mit csinál.

:::exercise id=pb-muszak objective=o4 kind=program ladder=try check=pb_muszak
**Éjszakai műszak.** A portás budapesti óra szerint írja be, mikor jött és mikor ment el. A fizetés a **ledolgozott** idő után jár. Írj egy `orak(jott, ment)` függvényt: két zóna nélküli `datetime` értéket kap, és a ténylegesen eltelt órák számát adja vissza. Egy közönséges 22:00–6:00 műszak 8 óra.
:::

```python starter=pb-muszak
from datetime import datetime, timezone
from zoneinfo import ZoneInfo


def orak(jott, ment):
    return (ment - jott).total_seconds() / 3600


print(orak(datetime(2026, 3, 14, 22, 0), datetime(2026, 3, 15, 6, 0)))
print(orak(datetime(2026, 3, 28, 22, 0), datetime(2026, 3, 29, 6, 0)))
print(orak(datetime(2026, 10, 24, 22, 0), datetime(2026, 10, 25, 6, 0)))
```

```python solves=pb-muszak
from datetime import datetime, timezone
from zoneinfo import ZoneInfo


def vilagido(helyi):
    """A budapesti óra szerinti időpont világidőben."""
    return helyi.replace(tzinfo=ZoneInfo("Europe/Budapest")).astimezone(timezone.utc)


def orak(jott, ment):
    """A ténylegesen eltelt órák száma."""
    return (vilagido(ment) - vilagido(jott)).total_seconds() / 3600


print(orak(datetime(2026, 3, 14, 22, 0), datetime(2026, 3, 15, 6, 0)))
print(orak(datetime(2026, 3, 28, 22, 0), datetime(2026, 3, 29, 6, 0)))
print(orak(datetime(2026, 10, 24, 22, 0), datetime(2026, 10, 25, 6, 0)))
```

:::hint for=pb-muszak level=1
Írd fel előbb a három várt számot papírra. Ha a program után is 8, 8, 8 jön ki, akkor valahol még az órák állását vonod ki. Két lépés kell mindkét időpontnál: ráírni, honnan jött, és átváltani világidőre.
:::

:::solution for=pb-muszak
A három válasz 8, 7 és 9. Márciusban egy órával rövidebb, októberben egy órával hosszabb az éjszaka.

Mivel mindkét időponttal ugyanaz a két lépés történik, külön függvény lett belőle, és a neve megmondja, mit ad. Ha csak a `replace` áll benne, az eredmény 8, 8, 8 marad: a zóna ott van, de közös, és a kivonás nem törődik vele.
:::

### Ugyanakkor holnap, vagy 24 óra múlva?

Az összeadásra ugyanez a szabály érvényes, és ott **néha éppen ez a jó**. Szombat reggel 7:00-kor beállítasz egy napi ébresztőt, és beveszel egy gyógyszert, amelyet 24 óránként kell szedni:

```python id=ex18 level=3
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

budapest = ZoneInfo("Europe/Budapest")
szombat = datetime(2026, 3, 28, 7, 0, tzinfo=budapest)

ebreszto = szombat + timedelta(days=1)
print("Ébresztő:", ebreszto)

gyogyszer = szombat.astimezone(timezone.utc) + timedelta(hours=24)
print("Gyógyszer:", gyogyszer.astimezone(budapest))
```

```output for=ex18
Ébresztő: 2026-03-29 07:00:00+02:00
Gyógyszer: 2026-03-29 08:00:00+02:00
```

:::explain for=ex18
- L1-2: Az időpont, az időtartam, a világidő és az időzónák.
- L4-5: Szombat reggel hét óra, budapesti óra szerint.
- L7: A saját zónájában hozzáadott nap az óra állását lépteti: másnap ugyanakkor.
- L8: Vasárnap reggel hét van, bár közben csak 23 óra telt el.
- L10: Világidőben hozzáadott 24 óra: valóban ennyi idő telik el.
- L11: A gyógyszer ideje a budapesti órán már reggel nyolc.
:::

Mindkét eredmény helyes, csak **más kérdésre**. Az ébresztőnek az a dolga, hogy hétkor csörögjön, akármilyen hosszú volt az éjszaka. A gyógyszernek az, hogy 24 óra teljen el. A kódolás előtt ezt kell eldöntened, és a feladat szövegéből általában kiderül:

| A feladat ezt mondja | Mire kíváncsi? | Hol számolj? |
| --- | --- | --- |
| *minden nap 8-kor, ugyanakkor, nyitáskor* | az óra állására | a hely saját időzónájában |
| *24 óra múlva, 8 óránként, ennyi ideig tartott* | az eltelt időre | világidőben |

:::exercise id=pb-helyi objective=o4 kind=design ladder=try check=pb_helyi
**Az óra állása vagy az eltelt idő?** Mindegyik mondatnál döntsd el, melyik számít: `"állás"` vagy `"eltelt"`.
:::

```python starter=pb-helyi
# A múzeum minden nap 10 órakor nyit.
muzeum = "?"

# A belépési kód az elküldése után 12 óráig használható.
kod = "?"

# A napi jelentés minden reggel 6:30-kor készüljön el, mert 7-kor olvassák.
jelentes = "?"

# A parkolás díja óránként 600 forint, az éjszakai is.
parkolas = "?"

# Riasztás kell, ha egy szerver 90 perce nem jelentkezett.
riasztas = "?"
```

```python solves=pb-helyi
# A múzeum minden nap 10 órakor nyit.
muzeum = "állás"

# A belépési kód az elküldése után 12 óráig használható.
kod = "eltelt"

# A napi jelentés minden reggel 6:30-kor készüljön el, mert 7-kor olvassák.
jelentes = "állás"

# A parkolás díja óránként 600 forint, az éjszakai is.
parkolas = "eltelt"

# Riasztás kell, ha egy szerver 90 perce nem jelentkezett.
riasztas = "eltelt"
```

:::hint for=pb-helyi level=1
Képzeld magad elé az óraátállítás éjszakáját. Ha a szabály betartásához a **falióra** kell, az állás számít. Ha egy **stopper**, akkor az eltelt idő.
:::

:::solution for=pb-helyi
Falióra: a múzeum és a jelentés. Emberekhez igazodnak, akik szintén a faliórát nézik.

Stopper: a kód, a parkolás és a riasztás. A riasztásnál látszik legjobban, mi történik rossz választás esetén: március 29-én hajnali háromkor minden szerver egyszerre „60 perccel régebbi” lenne, és a rendszer a semmire riasztana.
:::

### Az óra, amely kétszer jön el

A naplóba írt helyi idő októberben **nem visszafejthető**. Nézd meg, mit mutat a budapesti óra két különböző pillanatban:

```python id=ex19 level=3
from datetime import datetime
from zoneinfo import ZoneInfo

budapest = ZoneInfo("Europe/Budapest")
for szoveg in ["2026-10-25T00:30Z", "2026-10-25T01:30Z"]:
    t = datetime.fromisoformat(szoveg).astimezone(budapest)
    print(szoveg, "->", t.strftime("%H:%M"), "teljes alakban:", t)

nincs_ilyen = datetime(2026, 3, 29, 2, 30, tzinfo=budapest)
print(nincs_ilyen.astimezone(ZoneInfo("UTC")).astimezone(budapest))
```

```output for=ex19
2026-10-25T00:30Z -> 02:30 teljes alakban: 2026-10-25 02:30:00+02:00
2026-10-25T01:30Z -> 02:30 teljes alakban: 2026-10-25 02:30:00+01:00
2026-03-29 03:30:00+02:00
```

:::explain for=ex19
- L1-2: Az időpont és az időzónák.
- L4: A budapesti szabálykönyv.
- L5: Két pillanat, pontosan egy óra különbséggel.
- L6: Mindkettőt átszámoljuk a budapesti órára.
- L7: Óra és perc szerint a kettő egyforma. A teljes alakban az eltolás különbözteti meg őket.
- L9: Márciusban ez az időpont nem létezik, a Python mégis elfogadja.
- L10: Oda és vissza átszámolva fél négy lesz belőle. Ebből lehet észrevenni.
:::

Ha a napló csak annyit őrzött meg, hogy `2026-10-25 02:30`, abból már senki nem tudja megmondani, melyik volt. A Python ilyenkor az elsőt választja, de ez csak megállapodás, nem tudás. Ezért írj a naplóba **mindig eltolást** (`+01:00`), vagy eleve világidőt (`Z`).

:::claim id=c-ketszer
Amikor egy helyi idő kétszer fordul elő, a `zoneinfo` alapból az átállítás előtti eltolást használja (`fold=0`), és a `fold=1` jelenti az átállítás utánit.
:::

## Egy időpont egyetlen számban

Sok program nem szöveget, hanem egy nagy számot tárol: `1774737600`. Ez az [[időbélyeg]]: hány másodperc telt el egy közös kezdőpont, 1970. január 1. világidő szerinti éjfél óta. Magad is kiszámolhatod azzal, amit már tudsz:

```python id=ex20 level=3
from datetime import datetime, timezone

kezdopont = datetime(1970, 1, 1, tzinfo=timezone.utc)
t = datetime(2026, 3, 28, 22, 40, tzinfo=timezone.utc)
print((t - kezdopont).total_seconds())
print(t.timestamp())
print(datetime.fromtimestamp(1774737600, tz=timezone.utc))
```

```output for=ex20
1774737600.0
1774737600.0
2026-03-28 22:40:00+00:00
```

:::explain for=ex20
- L1: Az időpont és a világidő kell hozzá.
- L3: A közös kezdőpont, amelyhez minden időbélyeg igazodik.
- L4: A fejezet elején szereplő pillanat világidőben.
- L5: Egy közönséges kivonás, másodpercben.
- L6: A `timestamp()` ugyanezt adja, készen.
- L7: Visszafelé a `fromtimestamp` készít időpontot. A `tz` nélkül a gép saját órája szerinti időt adná, zóna nélkül.
:::

Az időbélyegnek nincs időzónája, és nincs is rá szüksége: egy pillanathoz a világon mindenhol ugyanaz a szám tartozik. Rendezni és kivonni is könnyű. Az ára az, hogy ember nem tudja elolvasni.

:::claim id=c-belyeg
Időzónás időpont `timestamp()` értéke az 1970. január 1. (világidő) óta eltelt másodpercek száma. Zóna nélküli időpontnál a Python azt feltételezi, hogy a gép helyi idejéről van szó.
:::

A leggyakoribb baj a **mértékegység**. A webes rendszerek egy része ezredmásodpercben számol, és onnan `1774737600000` érkezik. Számold meg a jegyeket: tíz jegy másodperc, tizenhárom ezredmásodperc. Az ezerszeres értékből több mint ötvenezer évvel későbbi dátum lenne, és azt a `fromtimestamp` már nem is fogadja el.

:::exercise id=pb-ezred objective="o3 o2" kind=program ladder=try check=pb_ezred
**A webáruház számai.** Egy webáruház a rendelés idejét ezredmásodperces időbélyegként adja át. Írj egy `rendeles_ideje(ezred)` függvényt, amely a budapesti órának megfelelő szöveget adja, ilyen alakban: `2026.03.28. 23:40`.
:::

```python starter=pb-ezred
from datetime import datetime, timezone
from zoneinfo import ZoneInfo


def rendeles_ideje(ezred):
    return ""


print(rendeles_ideje(1774737600000))
```

```python solves=pb-ezred
from datetime import datetime, timezone
from zoneinfo import ZoneInfo


def rendeles_ideje(ezred):
    """Ezredmásodperces időbélyegből a budapesti idő, szövegként."""
    t = datetime.fromtimestamp(ezred / 1000, tz=timezone.utc)
    return t.astimezone(ZoneInfo("Europe/Budapest")).strftime("%Y.%m.%d. %H:%M")


print(rendeles_ideje(1774737600000))
```

```python solves=pb-ezred alt="Rögtön a budapesti zónával"
from datetime import datetime
from zoneinfo import ZoneInfo


def rendeles_ideje(ezred):
    """Ezredmásodperces időbélyegből a budapesti idő, szövegként."""
    t = datetime.fromtimestamp(ezred / 1000, tz=ZoneInfo("Europe/Budapest"))
    return f"{t:%Y.%m.%d. %H:%M}"


print(rendeles_ideje(1774737600000))
```

:::hint for=pb-ezred level=1
Három lépés: mértékegység, időpont, szöveg. Mindegyik után írasd ki, mid van. Az elsőnél egy osztás kell.
:::

:::solution for=pb-ezred
Az időbélyeg világidőhöz kötött, ezért itt nincs mit „ráírni”: a `tz` csak azt mondja meg, melyik órán szeretnéd látni. A második megoldás ezért egy lépéssel rövidebb.

Próbáld ki egy nyári értékkel is, például `1784016000000`. Ha a budapesti eltolást kézzel, egy óra hozzáadásával számoltad volna, télen jó lenne, nyáron nem.
:::

:::concept id=fo-belyeg covers="meth:timestamp meth:fromtimestamp" title="Az időbélyeg"
**Milyen problémát old meg?** Adatbázisok, naplók és webes rendszerek között egyetlen szám a legegyszerűbb: nincs alakja, nincs zónája, nem lehet félreolvasni a hónapot.

**Hogyan működik?** Az 1970. január 1. világidő szerinti éjfél óta eltelt másodpercek száma. `t.timestamp()` adja, `datetime.fromtimestamp(szám, tz=…)` fordítja vissza. A szökőmásodperceket kihagyja, minden napot 86 400 másodpercnek vesz.

**Miről ismered fel?** Tíz- vagy tizenhárom jegyű szám olyan helyen, ahol időpontot vársz, és 1-gyel kezdődik.

**Mire figyelj?** Másodperc vagy ezredmásodperc. Mindig add meg a `tz` értékét, különben az eredmény attól függ, melyik gépen fut a program.
:::

:::claim id=c-szoko
A `datetime` úgy számol, mintha minden nap pontosan 86 400 másodpercből állna; a szökőmásodperc fogalma nem létezik benne.
:::

## Két beolvasás, mindkettő működik

Visszatérünk a beolvasáshoz, most azzal a kérdéssel, amelyet a [20. fejezetben](chapter:P8) kezdtünk: két program ugyanazt az eredményt adja, melyiket tartanád meg? Az első kézzel darabolja a szöveget, ahogy a [21. fejezet](chapter:P9) menetidőprogramja is tette. A második mintát használ.

```python id=exkezzel level=3
from datetime import datetime


def idopont(szoveg):
    datum, ido = szoveg.split(" ")
    ev, honap, nap = datum.split("-")
    ora, perc = ido.split(":")
    return datetime(int(ev), int(honap), int(nap), int(ora), int(perc))


print(idopont("2026-03-28 23:40") - idopont("2026-03-27 22:10"))
```

```output for=exkezzel
1 day, 1:30:00
```

:::explain for=exkezzel
- L1: Csak az időpont típusa kell.
- L4: Egy szövegből egy időpont.
- L5-7: Három darabolás: előbb a szóköznél, aztán a kötőjeleknél, végül a kettőspontnál.
- L8: Öt átalakítás, a `datetime` által várt sorrendben.
- L11: Egy nap, egy óra és harminc perc.
:::

```python id=exmintaval level=3
from datetime import datetime


def idopont(szoveg):
    return datetime.strptime(szoveg, "%Y-%m-%d %H:%M")


print(idopont("2026-03-28 23:40") - idopont("2026-03-27 22:10"))
```

```output for=exmintaval
1 day, 1:30:00
```

:::explain for=exmintaval
- L1: Csak az időpont típusa kell.
- L4-5: Egyetlen sor: a szöveg és az elvárt alakja egymás mellett.
- L8: Ugyanaz a különbség jelenik meg.
:::

:::compare id=ke-beolvasas of="exkezzel exmintaval" names="Kézzel darabol | Mintával olvas"
Mielőtt választasz, próbáld ki mindkettőn ezt a kettőt: `"26-3-28 23:40"` és `"2026-03-28"`.

- **Átlátható** B: A másodikban a minta úgy néz ki, mint az adat. Az elsőből össze kell rakni fejben, milyen szöveget vár.
- **Karbantartható** B: Ha a forrás átáll a `28.03.2026 23:40` alakra, a másodikban egy szöveget kell átírni. Az elsőben a darabolást és a sorrendet is, és ha a sorrend rossz marad, hibaüzenet nélkül felcserélődhet a nap és a hónap.
- **Bővíthető** B: A másodperchez a mintába `:%S` kerül. Az elsőben egy új név, egy új `int` és egy új paraméter kell.
- **Hatékony** A: Megmértük: a kézi daraboló egy időpontot körülbelül fél milliomod másodperc alatt olvas be, a `strptime` három milliomod alatt. Százezer sornál ez 0,05 és 0,3 másodperc. Számít, ha milliókat olvasol; különben nem.
- **Megbízható** B: A `"26-3-28 23:40"` szövegből az első csendben a **26. évet** csinálja. A második megáll.

Itt az első nyert egy szempontot, és mégsem azt választanád. A gyorsaság akkor érv, ha **kevés** az, ami van. És a teljes képhez az is hozzátartozik, hogy szabványos szövegre a `fromisoformat` mindkettőnél gyorsabb és rövidebb: a mérésünkben tizede annyi idő kellett neki, mint a kézi darabolónak.
:::

:::exercise id=pb-valassz objective="o2 o1" kind=design ladder=try check=pb_valassz
**Melyik beolvasást választanád?** Írd be mindegyik helyzethez: `"iso"` (`fromisoformat`), `"minta"` (`strptime`) vagy `"egyik sem"`, ha előbb kérdezni kell.
:::

```python starter=pb-valassz
# A napló sorai így kezdődnek: 2026-03-28T23:40:15+01:00
naplo = "?"

# Egy táblázat dátumai: 28.03.2026
tablazat = "?"

# Egy ismeretlen partner fájljában ez az egyetlen sor van: 05/06/2026
partner = "?"

# Egy régi program ezt írja: 20260328-234015
regi = "?"
```

```python solves=pb-valassz
# A napló sorai így kezdődnek: 2026-03-28T23:40:15+01:00
naplo = "iso"

# Egy táblázat dátumai: 28.03.2026
tablazat = "minta"

# Egy ismeretlen partner fájljában ez az egyetlen sor van: 05/06/2026
partner = "egyik sem"

# Egy régi program ezt írja: 20260328-234015
regi = "minta"
```

:::hint for=pb-valassz level=1
Két kérdés dönt. Szabványos az alak? Ha nem: biztosan tudod, melyik szám mit jelent?
:::

:::solution for=pb-valassz
A partner fájljánál bármelyik minta lefutna, és fele eséllyel rossz lenne. Május 6. vagy június 5.? Itt nem kód kell, hanem egy levél.

A régi program alakját a `"%Y%m%d-%H%M%S"` olvassa. Elválasztó jel nélkül is működik, mert minden résznek rögzített a hossza.
:::

## A gyakorlatban

:::practice id=pr-hajnal kind=sysadmin
**A mentés, amelyik kétszer futott.** Egy szerveren az éjszakai mentés helyi idő szerint 2:30-kor indult. Az év két éjszakáján ez bajt okoz: márciusban a 2:30 kimarad, októberben kétszer jön el. Hogy ilyenkor pontosan mi történik, az ütemező programtól függ. Három egyszerű szabály, amelyekkel nem kell tudnod: a szervereken az óra **világidő** szerint járjon; ami helyi időhöz kötött, ne essen 2 és 3 óra közé; és a naplóba mindig kerüljön eltolás. Az elsővel az is megoldódik, hogy két ország gépeinek naplóját átszámolás nélkül lehessen egymás mellé tenni.
:::

:::practice id=pr-naptar kind=enterprise
**A jövő évi megbeszélés.** Múltbeli eseményt világidőben érdemes tárolni, mert az a pillanat már nem változik. Jövőbeli megbeszélésnél viszont **az óra állása a megállapodás**: 2027. november 10., 9 óra, Budapest. Ha közben az ország eltörli az óraátállítást, a szabálykönyv frissül, és a világidőre előre átszámolt időpont egy órával elcsúszik. Az ilyet ezért helyi idővel **és** a zóna nevével tárolják, és csak a megjelenítéskor számolják át. Egy eltolás (`+01:00`) itt kevés, mert az már az előre kiszámolt eredmény.
:::

:::alternatives id=alt-tarolas
| Így tárolod | Példa | Mikor jó? | Mikor nem? |
| --- | --- | --- | --- |
| ISO-alak világidőben | `2026-03-28T22:40:00+00:00` | napló, fájl, múltbeli esemény; szövegként is rendezhető | ha a helyi órát is tudni kell később |
| ISO-alak helyi eltolással | `2026-03-28T23:40:00+01:00` | ha a pillanat és a helyi óra is számít | szövegként nem rendezhető |
| időbélyeg | `1774737600` | programok között, sok adatnál | embernek olvashatatlan, és nem látszik a mértékegysége |
| helyi idő és zónanév | `2027-11-10T09:00`, `Europe/Budapest` | jövőbeli megbeszélés, nyitvatartás | ha a sorrendet kell gyorsan eldönteni |
| helyi idő, semmi más | `2026-10-25 02:30` | ha minden egyetlen helyen, nappal történik | minden más esetben |
:::

:::misconception id=m-zona-eleg
**Tévhit:** Ha az időpontnak van időzónája, a kivonás biztosan jó. **Valójában:** azonos zónájú időpontoknál a Python az órák állását vonja ki, az óraátállítást nem veszi figyelembe. **Miért fontos:** évente két éjszakán egy órával téved a program, és semmi nem jelzi. Számolj világidőben.
:::

:::misconception id=m-nap24
**Tévhit:** Egy nap mindig 24 óra. **Valójában:** évente van egy 23 és egy 25 órás nap. **Miért fontos:** a „holnap ugyanekkor” és a „24 óra múlva” ezért két különböző kérdés, és a feladat dönti el, melyik kell.
:::

:::misconception id=m-london
**Tévhit:** A világidő a londoni idő. **Valójában:** csak télen esik egybe vele. Nyáron London is előreállítja az óráját, a világidő viszont soha nem ugrik. **Miért fontos:** ha a londoni szerver helyi idejét világidőnek veszed, az év nagyobb részében egy órát tévedsz.
:::

:::misconception id=m-atszamol
**Tévhit:** A `replace(tzinfo=…)` átszámolja az időpontot a másik zónára. **Valójában:** csak a címkét cseréli ki, az óra állása marad, ezért más pillanat lesz belőle. **Miért fontos:** az eredmény szabályos időpontnak látszik, és órákkal téved.
:::

## Feladatok

:::worked id=mo-ketgep
**A feladat** Egy webáruház hajnalban leállt. Két napló van: a `budapest.log` a budapesti webszerveré, a `newyork.log` a New York-i adatbázisé. Mindkettő a **saját** helyi idejét írja, eltolás nélkül. Az a kérdés: *mi volt előbb, a webszerver hibája vagy az adatbázisé?* A két naplóból egyetlen időrend kell.

**Terv** Mielőtt kódot írok, megnézem az adatot, és három dolgot tisztázok.

1. *Melyik óráról van szó?* A naplók nem mondják meg, a fájlnév igen. Ezt nekem kell a programba írnom, fájlonként egy időzónával.
2. *Mi a közös alap?* Világidő. A budapesti 01:50 és a New York-i 20:55 csak így hasonlítható össze.
3. *Mi romolhat el?* Lehet olyan sor, amelynek nem időpont az eleje. Ezt nem hagyhatom ki csendben: hibakeresésnél éppen egy furcsa sor lehet a fontos.

A lépések ezután adják magukat: **beolvasás** fájlonként, rögtön világidőre váltva; **rendezés** egyetlen listában; **kiírás** budapesti idő szerint, mert mi itt olvassuk.

Kézzel is előkészítem az első három sort, hogy legyen mihez hasonlítani: `01:50` Budapesten `00:50` világidő; `20:55` New Yorkban, négy óra eltolással, `00:55`; `03:05` Budapesten, már az átállítás után, `01:05`. Tehát web, adatbázis, web.

**Megvalósítás**

```python id=ex21 level=3
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

NAPLOK = {"budapest.log": "Europe/Budapest", "newyork.log": "America/New_York"}


def bejegyzes(sor, zona):
    """(időpont világidőben, üzenet) egy naplósorból; rossz időpontnál ValueError."""
    helyi = datetime.strptime(sor[:16], "%Y-%m-%d %H:%M")
    return helyi.replace(tzinfo=ZoneInfo(zona)).astimezone(timezone.utc), sor[17:]


# beolvasás: minden sor rögtön világidőt kap
bejegyzesek = []
for fajl, zona in NAPLOK.items():
    with open(fajl, encoding="utf-8") as f:
        for szam, sor in enumerate(f, start=1):
            try:
                mikor, uzenet = bejegyzes(sor.rstrip("\n"), zona)
            except ValueError:
                print(f"Kimaradt: {fajl}, {szam}. sor: {sor.strip()}")
                continue
            bejegyzesek.append((mikor, fajl, uzenet))

# rendezés: a tuple első eleme az időpont, az dönt
bejegyzesek.sort()

# kiírás: vissza a budapesti órára
for mikor, fajl, uzenet in bejegyzesek:
    itt = mikor.astimezone(ZoneInfo("Europe/Budapest"))
    print(f"{itt:%H:%M}  {fajl:<13} {uzenet}")
```

```output for=ex21
Kimaradt: newyork.log, 2. sor: --- karbantartás kezdete ---
01:50  budapest.log  web01: lassú válasz az adatbázistól
01:55  newyork.log   db01: leállt, elfogyott a hely
03:05  budapest.log  web01: nem elérhető az oldal
03:35  newyork.log   db01: elindult
03:40  budapest.log  web01: újra működik
```

**Ellenőrzés** Az első három sor sorrendje egyezik a kézzel számolttal: web, adatbázis, web. Megvan a válasz is: a webszerver panaszkodott előbb, de az adatbázis már öt perccel később leállt, tehát a lassú válasz volt az első jel. A 01:50 és a 03:05 között az órák szerint 75 perc van, a valóságban 15. A kimaradt sor megjelent, a fájl nevével és a sorszámával.

Végül egy próba, amely elrontja: ha az egyik zónát szándékosan rosszra írom át, a sorrend megváltozik, **és semmi nem szól**. Ezt az egy adatot tehát külön ellenőrizni kell, például egy olyan eseménnyel, amelyik mindkét naplóban szerepel.
:::

```file name=budapest.log for=ex21
2026-03-29 01:50 web01: lassú válasz az adatbázistól
2026-03-29 03:05 web01: nem elérhető az oldal
2026-03-29 03:40 web01: újra működik
```

```file name=newyork.log for=ex21
2026-03-28 20:55 db01: leállt, elfogyott a hely
--- karbantartás kezdete ---
2026-03-28 21:35 db01: elindult
```

:::explain for=ex21
- L1-2: Az időpont, a világidő és az időzónák.
- L4: A két fájl és az a hely, ahol az órájuk áll. Egy harmadik gép egyetlen új elem lenne itt.
- L7-8: Egy sorból két adat lesz: mikor, és mi történt.
- L9: Az első tizenhat jel az időpont. A többi rész nem időpont, azt a `strptime` nem fogadná el.
- L10: Ráírjuk, melyik óra mutatta, és világidőre váltunk. Az üzenet a 17. jeltől indul.
- L13-14: Az első lépés a beolvasás, egy közös gyűjtőbe.
- L15-16: Fájlonként megyünk végig, és minden fájlhoz tudjuk a zónáját.
- L17: A sorszám a hibaüzenethez kell.
- L18-19: Csak a bejegyzés értelmezése állhat a `try` blokkban.
- L20-22: A rossz sor látható marad: melyik fájl, hányadik sor, mi áll benne.
- L23: Három adat egy tuple-ben, elöl az időpont.
- L25: A második lépés a rendezés.
- L26: Tuple-ök rendezésekor az első elem dönt, egyezésnél a következő.
- L28: A harmadik lépés a kiírás.
- L29: A lista már időrendben áll.
- L30: Csak itt váltunk vissza helyi időre.
- L31: A `:<13` balra igazítja a fájlnevet, hogy az üzenetek egymás alatt legyenek.
:::

:::exercise id=gy-hivasok objective="o1 o2" kind=program ladder=guided check=gy_hivasok recalls="P6.o4"
**Kivel beszéltél a legtöbbet?** A `hivasok.txt` soronként egy telefonhívás: név, kezdet, vég. A program írja ki minden névhez, hány percet beszéltetek összesen, a legtöbbel kezdve. Azonos időnél a név betűrendje dönt.

```text
Hibás sor (3): Bence;28.03.2026 19:10
Hibás sor (5): Kati;29.03.2026 12:30;29.03.2026 12:10
Kati: 75 perc
Anna: 40 perc
```

A lépések:

1. Írj egy `hossz(sor)` függvényt: egy sorból `(név, időtartam)` párt ad. Próbáld ki egyetlen szöveggel, fájl nélkül.
2. Mi lehet rossz egy sorban? Nem három mező; nem időpont; a vége korábbi, mint a kezdete. Az elsőt és a másodikat a Python jelzi, a harmadikat neked kell.
3. Jöhet a fájl: soronként `try`, a hibás sor a sorszámával. Az üres sor nem hiba.
4. Nevenként gyűjts egy szótárba, időtartamokat. A percet csak a kiírásnál számold ki.
:::

```file name=hivasok.txt for="gy-hivasok gy-hivaszona"
Kati;27.03.2026 23:50;28.03.2026 00:20
Anna;28.03.2026 18:00;28.03.2026 18:40
Bence;28.03.2026 19:10

Kati;29.03.2026 12:30;29.03.2026 12:10
Kati;30.03.2026 08:15;30.03.2026 09:00
```

```python starter=gy-hivasok
from datetime import datetime, timedelta


def hossz(sor):
    """(név, időtartam) egy sorból; hibás sornál ValueError."""
    return "", timedelta()


print(hossz("Kati;27.03.2026 23:50;28.03.2026 00:20"))
```

```python solves=gy-hivasok
from datetime import datetime, timedelta

ALAK = "%d.%m.%Y %H:%M"


def hossz(sor):
    """(név, időtartam) egy sorból; hibás sornál ValueError."""
    nev, kezdet, veg = sor.split(";")
    tartam = datetime.strptime(veg, ALAK) - datetime.strptime(kezdet, ALAK)
    if tartam < timedelta():
        raise ValueError("a vége korábbi, mint a kezdete")
    return nev, tartam


osszes = {}
with open("hivasok.txt", encoding="utf-8") as f:
    for szam, sor in enumerate(f, start=1):
        sor = sor.strip()
        if not sor:
            continue
        try:
            nev, tartam = hossz(sor)
        except ValueError:
            print(f"Hibás sor ({szam}): {sor}")
            continue
        osszes[nev] = osszes.get(nev, timedelta()) + tartam

for nev in sorted(osszes, key=lambda n: (-osszes[n], n)):
    print(f"{nev}: {round(osszes[nev].total_seconds() / 60)} perc")
```

:::hint for=gy-hivasok level=1
A `split(";")` kicsomagolása három névre magától `ValueError` kivételt ad, ha nincs három mező, és a `strptime` is, ha rossz az alak. A harmadik hibához hasonlítsd össze a két időpontot, és `raise`.
:::

:::hint for=gy-hivasok level=2
A szótárba való gyűjtésnél a hiányzó név alapértéke `timedelta()`, nem 0: `osszes.get(nev, timedelta()) + tartam`. A rendezés két szempontja egy tuple: elöl a mínuszos időtartam, mögötte a név, ahogy a [6. fejezetben](chapter:P6).
:::

:::solution for=gy-hivasok
A három hibából kettőről a Python szól, ezért nem kell külön vizsgálat. A fordított időpontokról viszont nem: a mínusz húsz perc érvényes időtartam, és csendben levonódna Kati idejéből. **Ami értelmes a gépnek, de értelmetlen a feladatban, arról neked kell szólnod.**

Az éjfélen átnyúló hívás nem különleges eset, mert a dátum is benne van a sorban. A [21. fejezet](chapter:P9) menetidőprogramjában ezért kellett a maradékos osztás: ott csak az óra volt meg.
:::

:::exercise id=gy-hivaszona objective="o4 o3 o2" kind=modify follows=gy-hivasok ladder=independent check=gy_hivaszona
**Kati Tokióba költözik.** Mostantól a sorokban lehet egy negyedik mező: annak a helynek az időzónája, ahol a telefon a két időpontot felírta. Ha nincs negyedik mező, a telefon Budapesten volt.

```text
Kati;28.03.2026 23:00;29.03.2026 04:00
Kati;02.04.2026 21:00;02.04.2026 21:25;Asia/Tokyo
```

Az összesített perc mindig a **valóban eltelt** idő legyen. Az első sor ezért 240 perc, nem 300. Ismeretlen időzóna: hibás sor. Minden más marad.

Mielőtt írsz, gondold végig: hány helyen kell hozzányúlnod a kész programhoz?
:::

```python starter=gy-hivaszona
from datetime import datetime, timedelta

ALAK = "%d.%m.%Y %H:%M"


def hossz(sor):
    """(név, időtartam) egy sorból; hibás sornál ValueError."""
    nev, kezdet, veg = sor.split(";")
    tartam = datetime.strptime(veg, ALAK) - datetime.strptime(kezdet, ALAK)
    if tartam < timedelta():
        raise ValueError("a vége korábbi, mint a kezdete")
    return nev, tartam


osszes = {}
with open("hivasok.txt", encoding="utf-8") as f:
    for szam, sor in enumerate(f, start=1):
        sor = sor.strip()
        if not sor:
            continue
        try:
            nev, tartam = hossz(sor)
        except ValueError:
            print(f"Hibás sor ({szam}): {sor}")
            continue
        osszes[nev] = osszes.get(nev, timedelta()) + tartam

for nev in sorted(osszes, key=lambda n: (-osszes[n], n)):
    print(f"{nev}: {round(osszes[nev].total_seconds() / 60)} perc")
```

```python solves=gy-hivaszona
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

ALAK = "%d.%m.%Y %H:%M"


def vilagido(szoveg, zona):
    """A zóna órája szerint felírt időpont világidőben."""
    return datetime.strptime(szoveg, ALAK).replace(tzinfo=zona).astimezone(timezone.utc)


def hossz(sor):
    """(név, időtartam) egy sorból; hibás sornál ValueError."""
    mezok = sor.split(";")
    if len(mezok) == 3:
        mezok.append("Europe/Budapest")
    nev, kezdet, veg, hely = mezok
    try:
        zona = ZoneInfo(hely)
    except KeyError:
        raise ValueError(f"ismeretlen időzóna: {hely}")
    tartam = vilagido(veg, zona) - vilagido(kezdet, zona)
    if tartam < timedelta():
        raise ValueError("a vége korábbi, mint a kezdete")
    return nev, tartam


osszes = {}
with open("hivasok.txt", encoding="utf-8") as f:
    for szam, sor in enumerate(f, start=1):
        sor = sor.strip()
        if not sor:
            continue
        try:
            nev, tartam = hossz(sor)
        except ValueError:
            print(f"Hibás sor ({szam}): {sor}")
            continue
        osszes[nev] = osszes.get(nev, timedelta()) + tartam

for nev in sorted(osszes, key=lambda n: (-osszes[n], n)):
    print(f"{nev}: {round(osszes[nev].total_seconds() / 60)} perc")
```

:::hint for=gy-hivaszona level=1
A főprogram nem tudja, hogyan lesz egy sorból időtartam, és nem is kell tudnia. Melyik függvény az egyetlen, amelyik ezzel foglalkozik?
:::

:::hint for=gy-hivaszona level=2
Ha három mező van, tegyél a lista végére egy negyediket: innentől minden sor egyforma. Az ismeretlen zóna `ZoneInfoNotFoundError` kivételt ad, amely a `KeyError` családjába tartozik; a [21. fejezet](chapter:P9) módján alakítsd `ValueError` kivétellé.
:::

:::solution for=gy-hivaszona
Csak a `hossz` függvény változott, a főprogram egyetlen betűje sem. Ez az előző feladat felosztásának az érdeme: ami egy sor jelentéséről szól, az egy helyen van.

Miért kell `raise ValueError` az ismeretlen zónánál? A főprogram a rossz sorra egyféle jelzést ismer. Ha a `KeyError` kijutna, az egész program leállna egyetlen elírt név miatt.

A tokiói sornál nincs óraátállítás, ott a zóna a hosszon nem változtat. A budapesti éjszakánál viszont egy óra a különbség, tehát a világidő nem csak a külföldi hívások miatt kell.
:::

:::exercise id=gy-elso objective="o3 o2" kind=debug ladder=independent check=gy_elso
**Ki volt az első?** Egy koncertjegy az első jelentkezőé. A jelentkezések időpontjában ott az eltolás is, mert sokan külföldről írtak. A program Mariát tette az első helyre, Yuki pedig panaszt tett: ő jó egy órával hamarabb küldte el. Yukinak igaza van. Keresd meg az okot, és javítsd ki a programot úgy, hogy a beérkezés sorrendjében írja ki a neveket, mindegyik mellett a világidővel.
:::

```file name=jelentkezesek.txt for=gy-elso
2026-05-04T09:00:12+02:00 Bence
2026-05-04T14:31:40+09:00 Yuki
2026-05-04T09:00:05+01:00 Oliver
2026-05-03T23:58:00-07:00 Maria
```

```python starter=gy-elso
with open("jelentkezesek.txt", encoding="utf-8") as f:
    sorok = sorted(f.read().splitlines())

for sor in sorok:
    mikor, nev = sor.split(" ")
    print(mikor, nev)
```

```python solves=gy-elso
from datetime import datetime, timezone


def jelentkezes(sor):
    """(világidő, név) egy sorból."""
    mikor, nev = sor.split(" ")
    return datetime.fromisoformat(mikor).astimezone(timezone.utc), nev


with open("jelentkezesek.txt", encoding="utf-8") as f:
    sorrend = sorted([jelentkezes(sor) for sor in f.read().splitlines()])

for mikor, nev in sorrend:
    print(mikor.isoformat(), nev)
```

:::hint for=gy-elso level=1
Futtasd le, és számold át papíron Maria és Yuki sorát világidőre. Mi szerint rendez most a program? A fejezet egyik szabálya megmondja, mikor ad időrendet a szövegek betűrendje, és ez a feltétel itt nem teljesül.
:::

:::hint for=gy-elso level=2
Rendezés **előtt** kell időponttá alakítani. Készíts minden sorból egy `(világidő, név)` párt, és a párok listáját rendezd.
:::

:::solution for=gy-elso
A helyes sorrend: Yuki (5:31:40), Maria (6:58:00), Bence (7:00:12), Oliver (8:00:05). A régi program Mariát tette az élre, mert az ő faliórája még az előző napot mutatta.

A szövegek sorba rendezése azért hibázott, mert a négy időpont négy különböző eltolással készült. Ha mindegyik `+00:00` alakban érkezne, a régi program is jó lenne. Ezért érdemes naplót világidőben vezetni.
:::

:::exercise id=gy-harom objective="o2 o3 o4" kind=program ladder=transfer check=gy_harom
**Három rendszer, egy raktár.** Egy raktár mozgásait három program jegyzi fel, mindegyik a maga módján. Az összegyűjtött `mozgasok.txt` sorai:

```text
bolt|2026-03-28T23:40:00+01:00|3 doboz ki
iroda|29.03.2026 03:10|2 doboz be
web|1774738800|1 doboz ki
```

- a `bolt` ISO-alakot ír, eltolással;
- az `iroda` budapesti helyi időt, eltolás nélkül;
- a `web` időbélyeget, másodpercben.

A program írja ki a mozgásokat időrendben, budapesti idő szerint, így: `2026-03-29 03:10 iroda: 2 doboz be`. Ami nem értelmezhető (ismeretlen rendszer, rossz időpont, nem három mező), az a helyén `Hibás sor (4): …` alakban jelenjen meg, még az időrend előtt. Egy bolti sor eltolás nélkül szintén hibás.

A felosztást te döntöd el. Írás előtt fogalmazd meg egy mondatban, mi az, ami a három rendszernél különböző, és mi az, ami utána már közös.
:::

```file name=mozgasok.txt for=gy-harom
bolt|2026-03-28T23:40:00+01:00|3 doboz ki
iroda|29.03.2026 03:10|2 doboz be
web|1774738800|1 doboz ki
raktar|2026-03-29T01:00:00+01:00|4 doboz be
bolt|2026-03-29T01:00:00|5 doboz ki
iroda|28.03.2026 22:15|1 doboz be
```

```python starter=gy-harom
```

```python solves=gy-harom
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

BUDAPEST = ZoneInfo("Europe/Budapest")


def pillanat(rendszer, szoveg):
    """Az időpont világidőben, a rendszer írásmódja szerint; ha nem értelmezhető, ValueError."""
    if rendszer == "bolt":
        t = datetime.fromisoformat(szoveg)
        if t.tzinfo is None:
            raise ValueError("hiányzik az eltolás")
    elif rendszer == "iroda":
        t = datetime.strptime(szoveg, "%d.%m.%Y %H:%M").replace(tzinfo=BUDAPEST)
    elif rendszer == "web":
        t = datetime.fromtimestamp(int(szoveg), tz=timezone.utc)
    else:
        raise ValueError(f"ismeretlen rendszer: {rendszer}")
    return t.astimezone(timezone.utc)


mozgasok = []
with open("mozgasok.txt", encoding="utf-8") as f:
    for szam, sor in enumerate(f, start=1):
        sor = sor.strip()
        try:
            rendszer, mikor, mi = sor.split("|")
            mozgasok.append((pillanat(rendszer, mikor), rendszer, mi))
        except ValueError:
            print(f"Hibás sor ({szam}): {sor}")

for mikor, rendszer, mi in sorted(mozgasok):
    print(f"{mikor.astimezone(BUDAPEST):%Y-%m-%d %H:%M} {rendszer}: {mi}")
```

:::hint for=gy-harom level=1
A különböző: hogyan lesz a szövegből pillanat. A közös: minden, ami utána jön. Ha az elsőt egyetlen függvénybe zárod, a program többi része nem is tudja, hogy három rendszer van.
:::

:::hint for=gy-harom level=2
Az, hogy egy ISO-alakú időpontban volt-e eltolás, a `tzinfo` részéből látszik: ha `t.tzinfo is None`, nem volt. A `web` sorában az `int` magától szól, ha nem szám áll ott. A sorrendhez rendezz `(világidő, rendszer, mi)` hármasokat.
:::

:::solution for=gy-harom
A három rendszer különbsége egyetlen függvényben van. Ha jön egy negyedik, oda kerül egy ág, és semmi más nem változik.

Az eltolás nélküli bolti sor jó példa arra, mikor kell **szigorúnak** lenni. Lehetne budapestinek venni, és talán igaz is volna. De a bolt programja mindig ír eltolást, tehát ha most nem írt, valami elromlott, és ezt jobb tudni, mint megtippelni.
:::

:::exercise id=gy-naplok objective="o6 o3 o2 o4" kind=program ladder=independent check=gy_naplok place=folder start=naplok
**Több gép, egy időrend, a saját mappádban.** A kiinduló mappában van egy `naplok` mappa, benne gépenként egy `.log` fájl. A sorok eleje egy ISO-alakú időpont eltolással, utána szóköz és az üzenet. Készíts egy `osszefesul.py` programot, amely ezekből egyetlen `kozos.log` fájlt ír:

- minden sor világidővel kezdődik, utána a gép neve (a fájlnév `.log` nélkül) és az üzenet: `2026-03-29T00:50:00+00:00 web01 lassú válasz`;
- a sorok időrendben állnak, azonos időpontnál a gépek neve dönt, egy gépen belül pedig az eredeti sorrend marad;
- amelyik sor nem értelmezhető, vagy nincs benne eltolás, az ilyen alakban jelenik meg a képernyőn: `Kimaradt: web01.log, 3. sor`; a `kozos.log` a többivel elkészül, de a kilépési kód 1;
- ha minden rendben volt, az utolsó sor `Összefésülve: 7 bejegyzés`, a kilépési kód 0;
- az üres sorokat hagyja figyelmen kívül; ha nincs egyetlen `.log` fájl sem, egy érthető mondattal álljon le, a kilépési kód 1.

Az időpont értelmezése külön fájlban legyen: `idopont.py`, benne egy `vilagido(szoveg)` függvénnyel, amely egy ISO-alakú szövegből világidő szerinti `datetime` értéket ad, és `ValueError` kivételt, ha a szöveg nem időpont, vagy hiányzik belőle az eltolás.

Tartozzon hozzá `teszt_idopont.py`, legalább négy állítással. Legyen köztük nyári és téli eltolás, éjfélen átlépő átszámolás, és olyan, amelyik a kivételt várja.
:::

:::hint for=gy-naplok level=1
Az `idopont.py` fájllal kezdd, a tesztjével együtt. Az eltolás hiányát a `tzinfo` részből látod: `if t.tzinfo is None`. Ehhez a feladathoz nem kell `zoneinfo`, mert minden sorban ott az eltolás.
:::

:::hint for=gy-naplok level=2
A fájlok listája: `sorted(Path("naplok").glob("*.log"))`, a gép neve a `.stem` rész ([20. fejezet](chapter:P8)). Egy sor kettévágása az első szóköznél: `sor.partition(" ")`. Gyűjts `(időpont, gép, sorszám, üzenet)` négyeseket, és ezt rendezd: a sorszám őrzi az eredeti sorrendet.
:::

:::solution for=gy-naplok
Ellenőrizd a sajátodat három próbával. Törölj ki egy sorból egy eltolást: a sornak meg kell jelennie a képernyőn, és a `$LASTEXITCODE` értéke legyen 1. Nevezd át a `naplok` mappát: egy mondat jöjjön, ne hosszú hibaüzenet. Végül nyisd meg a `kozos.log` fájlt, és keresd meg benne az óraátállítás óráját: az időpontoknak ott is egyenletesen kell nőniük.

A rendezésnél a sorszám azért kell, mert ugyanabban a másodpercben több bejegyzés is készülhet. Nélküle az üzenetek betűrendje döntene, és a „hiba” az „indulás” elé kerülhetne.

Tedd verziókezelésbe. A `kozos.log` a programból készül, ezért a `.gitignore` fájlba való.
:::

## Ellenőrző kérdések

:::check id=k-kulonbseg objective=o1
Mit ad két `datetime` különbsége?

- [ ] Másodpercek számát.
  Számot csak a `total_seconds()` ad belőle.
- [x] Egy `timedelta` értéket, vagyis időtartamot.
  Ez a „mennyi”, és egy időponthoz adva másik időpontot ad.
- [ ] Egy harmadik időpontot.
  Időpontot az időpont és az időtartam összege ad.
:::

:::solution for=k-kulonbseg
Időtartamot.

Két kilométerkő különbsége távolság, nem egy harmadik kő. Számot akkor kapsz belőle, ha megmondod, miben mérjed: `total_seconds()`, vagy elosztod egy másik időtartammal.
:::

:::check id=k-seconds objective=o1
Egy leállás 3 nap és 10 percig tartott. Mennyi a `timedelta` értékének `seconds` része?

- [x] 600
  A tíz perc hatszáz másodperc; a három nap a `days` részben van.
- [ ] 259 800
  Ez a teljes hossz, amelyet a `total_seconds()` ad.
- [ ] 10
  A perceknek nincs külön részük.
:::

:::solution for=k-seconds
600. A `seconds` csak a napokon felüli részt adja, ezért hosszú leállásnál megtévesztően kicsi. A teljes hossz a `total_seconds()`.
:::

:::check id=k-honap objective=o1 kind=choose
A program minden hónap ugyanazon napján emlékeztetne a számlára, de a `timedelta` nem ismer hónapot. Mi az első lépésed?

- [ ] `timedelta(days=30)` értékkel lépek tovább.
  Január 31. után március 2. következne, és hónapról hónapra csúszna.
- [ ] `timedelta(days=30.44)` értékkel, mert ennyi az átlag.
  Az átlag egyetlen valódi hónapra sem igaz.
- [x] Megkérdezem, mi legyen a 31-i számlával olyan hónapban, amelyik rövidebb.
  Erre a kérdésre a programozás előtt kell válasz, mert több értelmes megoldás van.
:::

:::solution for=k-honap
A kérdés az első lépés.

Utána már egyszerű: a következő hónap ugyanazon napját kell elkészíteni, és ha nincs ilyen nap, a megbeszélt szabályt követni. A `ValueError` éppen azt jelzi, hogy nincs ilyen nap.
:::

:::check id=k-kod objective=o2
Mit ír ki a `t.strftime("%H:%m")`, ha a `t` 2026. október 5., 14:07?

- [ ] `14:07`
  A perc jele `%M`, nagybetűvel.
- [x] `14:10`
  A kis `%m` a hónap, az október a tizedik.
- [ ] Hibaüzenetet ad.
  A kérés értelmes, ezért nem szól semmi.
:::

:::solution for=k-kod
`14:10`.

Az óra jó, a perc helyén a hónap száma áll. Az ilyen hibát csak olyan próba fogja meg, amelynél a perc és a hónap száma különböző, ezért a próbaadatban ne legyen 10:10.
:::

:::check id=k-maradt objective=o2
A program ezzel állt le: `unconverted data remains: :15`. Mit jelent?

- [ ] Az időpont hibás, a sort ki kell hagyni.
  A szöveg eleje illett a mintára, tehát az időponttal nincs baj.
- [x] A minta rövidebb a szövegnél: a másodperc hiányzik belőle.
  A `:15` a szöveg vége, amelyre a mintában már nem jutott jel.
- [ ] A minta hosszabb a szövegnél.
  Akkor a `does not match format` üzenet jönne.
:::

:::solution for=k-maradt
A minta túl rövid.

A *remains* szó azt jelenti, ennyi maradt a szövegből, amikor a minta elfogyott. A `:%S` hozzáadása megoldja. Ha a forrás hol ír másodpercet, hol nem, akkor két minta kell, ahogy a két űrlapnál.
:::

:::check id=k-fajlnev objective=o2 kind=choose
Naponta készül egy mentés, és azt szeretnéd, hogy a Fájlkezelőben név szerint rendezve időrendben álljanak. Melyik nevet választod?

- [ ] `mentes-28-03-2026.zip`
  A nap szerint állnának sorba: minden hónap elsejéi egymás mellé kerülnének.
- [x] `mentes-2026-03-28.zip`
  A legnagyobb egység áll elöl, és minden szám azonos hosszú.
- [ ] `mentes-2026-3-28.zip`
  A `2026-10` a `2026-3` elé kerülne, mert az `1` kisebb a `3` jelnél.
:::

:::solution for=k-fajlnev
`mentes-2026-03-28.zip`.

Év, hónap, nap sorrend, minden szám nullával kiegészítve. Így az első különböző jel mindig a legnagyobb különböző egységnél van, és a betűrend megegyezik az időrenddel.
:::

:::check id=k-naiv objective=o3
Ez az üzenet jön: `can't subtract offset-naive and offset-aware datetimes`. Mit teszel?

- [ ] Az eltolást mindkét időpontról eldobom.
  Az üzenet eltűnik, de más városok óráit vonod ki egymásból.
- [x] Megkeresem, melyik hely órája írta az eltolás nélkülit, és ráírom.
  Ez az adat hiányzik, és csak a forrás ismeretében pótolható.
- [ ] A sort `try` és `except TypeError` közé teszem.
  Az adat jó, csak hiányos. Kihagyni veszteség.
:::

:::solution for=k-naiv
A hiányzó adatot pótolod.

`t.replace(tzinfo=…)`, a forrás időzónájával. Utána a kivonás működik. Ha nem deríthető ki, melyik óra írta, akkor ez a valódi válasz, és ezt kell továbbadni, nem egy találgatást.
:::

:::check id=k-cimke objective=o3
Egy londoni szerver naplójában `2026-07-10 12:00` áll. A program ezt írja: `t.replace(tzinfo=timezone.utc)`. Mi a baj vele?

- [ ] Semmi, London a világidő szerint jár.
  Csak télen. Júliusban az eltolása `+01:00`.
- [x] Egy órával későbbi pillanat lesz belőle, mint amikor az esemény történt.
  A londoni 12:00 júliusban 11:00 világidő, a program viszont 12:00-t ír rá.
- [ ] A `replace` átszámolja az órát, ezért 13:00 lesz.
  A `replace` csak ráír, az óra állása 12:00 marad.
:::

:::solution for=k-cimke
Rossz címke került rá, ezért egy órával későbbi pillanat lett belőle.

`ZoneInfo("Europe/London")` kell, és utána `astimezone(timezone.utc)`. Télen a hiba nem látszana, mert olyankor London eltolása nulla. Fél évig tehát jónak tűnne a program, aztán egyik napról a másikra egy órát tévedne.
:::

:::check id=k-jovo objective=o3 kind=choose
Két év múlva, 2028. június 6-án reggel 9 órakor megbeszélés lesz Budapesten. Mit tárolsz?

- [ ] Az időbélyeget.
  Ha addig megváltozik az óraátállítás szabálya, a szám már nem 9 órát jelent.
- [ ] A világidőt, mert mindig az a biztos.
  Múltbeli eseménynél igen. Itt az óra állása a megállapodás.
- [x] A helyi időt és a zóna nevét.
  Megjelenítéskor a szabálykönyv akkor érvényes változata számol.
:::

:::solution for=k-jovo
A helyi időt és a zóna nevét.

A múltbeli esemény egy pillanat, és az már nem változik. A jövőbeli megbeszélés egy óraállás: ha a szabály közben megváltozik, az emberek akkor is 9-kor mennek oda.
:::

:::check id=k-ejszaka objective=o4
Mindkét időpont `tzinfo` értéke `ZoneInfo("Europe/Budapest")`: 2026. március 28., 22:00 és március 29., 6:00. Mennyi a különbségük közvetlen kivonással, és mennyi idő telt el valójában?

- [ ] Mindkettő 7 óra.
  A közvetlen kivonás nem veszi észre az átállítást.
- [x] A kivonás 8 órát ad, valójában 7 telt el.
  Azonos zónánál az órák állása számít, és az óra egyet ugrott.
- [ ] A kivonás 7 órát ad, valójában 8 telt el.
  Fordítva: az éjszaka lett rövidebb.
:::

:::solution for=k-ejszaka
A kivonás 8 órát ad, valójában 7 telt el.

Az azonos zónájú időpontoknál a Python az órák állását hasonlítja össze. Az eltelt időhöz előbb mindkettőt világidőre kell váltani: 21:00 és 4:00, a kettő között hét óra van.
:::

:::check id=k-ketszer objective=o4
Egy októberi naplóban ez áll, eltolás nélkül: `2026-10-25 02:30`. Mit tudsz mondani a pillanatról?

- [ ] Pontosan meghatározza a zóna: `Europe/Budapest`.
  A szabálykönyv szerint ez az idő kétszer is eljött.
- [ ] Nem létezik, mert az óra átugrotta.
  Az márciusban történik.
- [x] Két pillanat egyike, egy óra eltéréssel, és a naplóból nem derül ki, melyik.
  Ezért kell a naplóba az eltolás is.
:::

:::solution for=k-ketszer
Kettő közül az egyik, és nem derül ki, melyik.

A hiányzó adatot utólag nem lehet kiszámolni. Legfeljebb a szomszédos bejegyzésekből következtethetsz rá: ha előtte 2:55 áll, akkor ez már a második fél három.
:::

:::check id=k-classmethod objective=o5
A leírásban ez áll: `classmethod date.fromisocalendar(year, week, day)`, majd: *Return a date corresponding to the ISO calendar date specified by year, week and day.* Hogyan hívod meg?

- [ ] `nap.fromisocalendar()`
  Üres a zárójel, pedig három szám kell bele, és a `classmethod` miatt nem egy kész napon hívjuk.
- [x] `date.fromisocalendar(2026, 13, 6)`
  A típuson hívjuk, három számmal, és egy napot ad.
- [ ] `fromisocalendar("2026-13-6")`
  Nem önálló függvény, és nem szöveget kér.
:::

:::solution for=k-classmethod
`date.fromisocalendar(2026, 13, 6)`.

Ez a 2026-os év 13. hetének szombatja, március 28. Az `isocalendar` párja, a másik irányban. A `classmethod` szóból tudod, hogy a típuson kell hívni, a zárójelből a három számot, a *Return* mondatból pedig azt, hogy napot ad. Mindez kiolvasható, pedig ezt a műveletet eddig nem láttad.
:::

:::check id=k-eloszor objective=o5
Találtál a leírásban egy műveletet, amely jónak látszik. Mi a következő lépés?

- [ ] Beírom a programba, és megnézem, lefut-e.
  A lefutás nem jelenti azt, hogy jó értéket ad.
- [x] Kipróbálom egy olyan értéken, amelynek tudom a helyes válaszát.
  Így derül ki, jól értetted-e a leírást.
- [ ] Megtanulom az összes paraméterét.
  Elég az, amelyik most kell; a többihez vissza lehet menni.
:::

:::solution for=k-eloszor
Egy próba, amelynek ismered a válaszát.

Ugyanez a szabály, mint a saját függvényeidnél: az elvárást **előbb** kell tudni, mint a program válaszát ([16. fejezet](chapter:D2)). Ha a próba mást ad, még nem a leírás a hibás: olvasd el újra, mit kér és mit ad.
:::

:::check id=k-most objective=o6 kind=choose
Egy függvény azt dönti el, régi-e egy naplóbejegyzés. Hogyan kapja meg a jelenlegi időt, ha tesztet is szeretnél hozzá?

- [ ] A függvényben hívom a `datetime.now()` műveletet.
  Akkor a teszt eredménye attól függ, mikor futtatod.
- [x] Paraméterként kapja, és a főprogram kérdezi meg egyszer.
  Így bármelyik pillanattal kipróbálható, és egy futáson belül mindenhol ugyanaz.
- [ ] Beírom a mai dátumot a függvénybe.
  Holnap már rossz.
:::

:::solution for=k-most
Paraméterként.

A „most” ugyanolyan bemenet, mint egy fájl tartalma, és a program szélén a helye. A teszt így megkérdezheti azt is, mi történik pontosan a határon, anélkül hogy ki kellene várnod azt a percet.
:::

:::check id=k-mindenki objective=o6
Három gép naplóját fésülöd össze. Az egyik gép fájljában egyetlen sor időpontja olvashatatlan. Mi történjen?

- [ ] Az a sor csendben maradjon ki.
  Aki a közös naplóból következtet, nem tudja, hogy hiányzik belőle valami.
- [x] A sor maradjon ki, de jelenjen meg, melyik fájl hányadik sora volt, és a kilépési kód jelezze.
  A többi hasznos marad, és a hiányról is tudni lehet.
- [ ] A program álljon le.
  Egy rossz sor miatt az összes többi elveszne.
:::

:::solution for=k-mindenki
Kimarad, de szólunk róla.

Az egység, amelyik nélkül a többi még értelmes, itt egyetlen sor ([21. fejezet](chapter:P9)). A közös naplóból emberek következtetnek arra, mi történt, ezért a hiányról is tudniuk kell.
:::

## Vizsgafeladat

:::exam id=v-leallas objective="o1 o2 o3 o4" check=v_leallas
**Mennyit állt a hétvégén?** Az `esemenyek.txt` soronként egy eseményt tartalmaz: időpont ISO-alakban, eltolással; a gép neve; `LEÁLLT` vagy `ELINDULT`. A program gépenként, név szerint rendezve kiírja, hány percig állt összesen:

```text
Hibás sor (4): 2026-03-29T04:00:00;db01;ELINDULT
db01: 0 perc, áll 2026-03-29 03:10 óta
web01: 330 perc
```

- A sorok nem feltétlenül időrendben állnak, és az eltolások különbözhetnek.
- Egy leállás a `LEÁLLT` eseménytől a gép következő `ELINDULT` eseményéig tart. Ha közben még egy `LEÁLLT` jön, az ugyanannak a leállásnak a része. Az `ELINDULT`, amely előtt nem volt leállás, nem számít, de a gép ettől még szerepel a listában.
- Ha egy gép még áll, a sorában az is megjelenik, mióta, **budapesti** idő szerint. Az összegbe csak a befejezett leállások számítanak.
- Hibás a sor, ha nem három mezőből áll, nem időpont az eleje, hiányzik belőle az eltolás, vagy más az állapot. A hibás sorok elöl jelennek meg, a program folytatódik. Az üres sor nem hiba.
- Ha nincs meg a fájl, a program ezzel áll le: `Nincs esemenyek.txt.`
:::

```file name=esemenyek.txt for="v-leallas ex22"
2026-03-28T23:40:00+01:00;web01;LEÁLLT
2026-03-29T06:10:00+02:00;web01;ELINDULT
2026-03-28T21:10:00-04:00;db01;LEÁLLT
2026-03-29T04:00:00;db01;ELINDULT
```

:::solution for=v-leallas
Három külön kérdés: mit jelent egy sor, milyen sorrendben történtek az események, és mit kell velük számolni. Az első egy függvény, a második egy rendezés világidőben, a harmadik egy ciklus, amely két dolgot jegyez meg: mennyit állt eddig a gép, és mióta áll éppen.

```python id=ex22 level=3
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo


def esemeny(sor):
    """(világidő, gép, állapot) egy sorból; hibás sornál ValueError."""
    mikor, gep, allapot = sor.split(";")
    t = datetime.fromisoformat(mikor)
    if t.tzinfo is None:
        raise ValueError("hiányzik az eltolás")
    if allapot not in ("LEÁLLT", "ELINDULT"):
        raise ValueError(f"ismeretlen állapot: {allapot}")
    return t.astimezone(timezone.utc), gep, allapot


esemenyek = []
try:
    with open("esemenyek.txt", encoding="utf-8") as f:
        for szam, sor in enumerate(f, start=1):
            sor = sor.strip()
            if not sor:
                continue
            try:
                esemenyek.append(esemeny(sor))
            except ValueError:
                print(f"Hibás sor ({szam}): {sor}")
except FileNotFoundError:
    raise SystemExit("Nincs esemenyek.txt.")

osszes = {}
leallt = {}
for mikor, gep, allapot in sorted(esemenyek):
    osszes.setdefault(gep, timedelta())
    if allapot == "LEÁLLT":
        leallt.setdefault(gep, mikor)
    elif gep in leallt:
        osszes[gep] += mikor - leallt.pop(gep)

for gep in sorted(osszes):
    kesz = f"{gep}: {round(osszes[gep].total_seconds() / 60)} perc"
    if gep in leallt:
        kesz += f", áll {leallt[gep].astimezone(ZoneInfo('Europe/Budapest')):%Y-%m-%d %H:%M} óta"
    print(kesz)
```

```output for=ex22
Hibás sor (4): 2026-03-29T04:00:00;db01;ELINDULT
db01: 0 perc, áll 2026-03-29 03:10 óta
web01: 330 perc
```

Értékelési szempontok:

- a rendezés időpont szerint történik, nem szövegként;
- az eltelt idő világidőben számolódik, ezért a `web01` 330 percet állt, nem 390-et;
- a hiányzó eltolás hiba, nem találgatás;
- az ismételt `LEÁLLT` nem kezdi újra a mérést;
- a még tartó leállás nem kerül az összegbe, de látszik.

A negyediknél segít a `setdefault`: csak akkor írja be az időpontot, ha a gép még nincs a szótárban, tehát az **első** leállás marad meg. Aki `leallt[gep] = mikor` alakot ír, annál a második `LEÁLLT` eltünteti az addigi állásidőt.
:::

:::explain for=ex22
- L1-2: Időpont, időtartam, világidő és időzónák.
- L5-6: Egy sor szabályai egy helyen.
- L7: A kicsomagolás szól, ha nem három mező van.
- L8: Ez szól, ha nem időpont áll az elején.
- L9-10: Az eltolás hiányáról viszont nekünk kell szólnunk.
- L11-12: A harmadik mező csak kétféle lehet.
- L13: Innentől minden időpont közös alapon áll.
- L16: Az események gyűjtője.
- L17-19: A fájl hiánya az egész program végét jelenti, ezért ez a külső `try`.
- L20-22: Üres sor kimarad, a sorszám ettől még jó.
- L23-26: Egy sor hibája csak azt az egy sort érinti, ezért ez a belső `try`.
- L27-28: Fájl nélkül nincs mit számolni.
- L30-31: Gépenként az összes állásidő, és az, hogy most mióta áll.
- L32: A párok első eleme az időpont, tehát időrendben megyünk végig rajtuk.
- L33: Minden gép bekerül, akkor is, ha soha nem állt le.
- L34-35: Csak a leállás kezdetét jegyezzük meg, az ismétlés nem írja felül.
- L36-37: A `pop` visszaadja a kezdetet, és ki is veszi: a gép már nem áll.
- L39-40: Név szerint haladunk, percre itt váltunk.
- L41-42: Ami még a szótárban maradt, az most is áll. A helyi idő csak a kiíráshoz kell.
- L43: Gépenként egyetlen sor jelenik meg.
:::

## A saját programod

:::project id=pj-monitor builds_on="P9" thread=monitor check=pj_monitor wording=own
**A szervermonitor, 10. változat.** Az időpont eddig egy szó volt a sor elején. Mostantól a program érti is: tudja, melyik mérés a legfrissebb, és észreveszi, ha egy szerver **elhallgatott**. Ez utóbbi az egyik leghasznosabb jelzés, mert egy leállt gép nem küld hibás mérést, hanem semmit.

**Mit tudjon a program?** A 9. változat minden szabálya marad, ezekkel az eltérésekkel:

- Az időpont ISO-alak eltolással: `2027-03-03T08:00+01:00` vagy `2027-03-03T07:00Z`. A mérések több ország gépeiről is jöhetnek.
- Két új oka lehet a hibás sornak: az első mező **nem időpont**, illetve **hiányzik belőle az eltolás**. Mindkettőnek legyen saját szövege.
- Egy szerverről a **legkésőbbi időpontú** mérés számít, nem az, amelyik a fájlban később áll. Ha kettő ugyanakkor készült, a fájlban későbbi.
- A „most” a naplóban szereplő legkésőbbi mérés időpontja, bármelyik szerveré. A `jelentes.txt` első sora ezt mutatja világidőben: `Utolsó mérés: 2027-03-03T07:35:00+00:00`. Az `elozmeny.txt` új sora is ezzel az időponttal kezdődik.
- Ha egy szerver utolsó mérése legalább 15 perccel régebbi ennél, a `jelentes.txt` utolsó sora felsorolja, a legrégebben hallgatóval kezdve, egész percre lefelé kerekítve: `Hallgat: BK01 (30 perce), WEB01 (25 perce)`. Ha nincs ilyen szerver, ez a sor elmarad.

**Amit te döntesz el:** hol alakuljon a szöveg időponttá, és mit adjon tovább a beolvasó függvény. Gondold végig azt is, miért nem a `datetime.now()` a „most” ebben a változatban, és milyen bajt nem vesz így észre a program.
:::

```file name=meresek.log for=pj-monitor
# időpont név szerepkör lemez foglalt memória foglalt
2027-03-03T08:10+01:00 web01 web 500 365 16384 9830
2027-03-03T08:00+01:00 db01 adatbázis 1000 860 65536 40000
2027-03-03T07:05Z bk01 mentés 2000 1760 8192 1024
2027-03-03T08:20 web02 web 100 84 8192 4096
2027-03-03T07:35Z db01 adatbázis 1000 640 65536 41000
2027-03-03T08:15+01:00 db01 adatbázis 1000 870 65536 40000
2027-03-03T08:30+01:00 web02 web 100 84 8192 4096
```

```file name=hatarok.txt for=pj-monitor
# szerepkör;figyelmeztetés;kritikus
web;70;85
```

:::hint for=pj-monitor level=1
Az időpont ugyanúgy a mérés része, mint a lemez és a memória, ezért a rekordba való, és ugyanott érdemes ellenőrizni, ahol a többi mezőt. Írj hozzá egy külön függvényt, és próbáld ki fájl nélkül.
:::

:::hint for=pj-monitor level=2
Beolvasáskor hasonlítsd össze az új mérés időpontját a már eltett rekordéval, és csak akkor cseréld le, ha az új nem régebbi. A „most” ezután egyetlen `max` a szerverek időpontjain, és a főprogramból paraméterként megy tovább.
:::

:::hint for=pj-monitor level=3
A hallgató szerverekhez egy függvény elég, amely `(név, csend)` párokat ad: `most - adat["mikor"]`, és csak azok maradnak, ahol ez legalább `timedelta(minutes=15)`. Rendezz a csend szerint fordítva, egyezésnél név szerint. A perc: `int(csend.total_seconds() // 60)`.
:::

:::solution for=pj-monitor
A mintaadatban a `db01` három mérése nincs időrendben: a fájlban utolsó 7:15 világidő, a legkésőbbi viszont 7:35. A 9. változat a régit vette volna, és `KRITIKUS` állapotot írt volna egy olyan gépre, amelyről húsz perccel később már jobb adat jött. Ilyen a valóságban gyakran előfordul, ha egy gép hálózati hiba után egyszerre küldi el a lemaradását.

Miért a napló utolsó mérése a „most”? Mert így ugyanabból a naplóból mindig ugyanaz a jelentés készül, és a program kipróbálható. Az ára: ha **minden** szerver egyszerre hallgat el, a program nem veszi észre, hiszen nincs mihez képest régi az adat. Éles használatban ezért a főprogram a `datetime.now(timezone.utc)` értéket adná át. A függvényekhez ehhez nem kell hozzányúlni, mert a „most” paraméter.

A `15 perc` a program elején áll, névvel. A következő változatban a beállítások fájlból jönnek, és ez is köztük lesz.
:::

:::summary
- `datetime`: mikor. `date`: melyik nap. `timedelta`: mennyi ideig. Időpont mínusz időpont időtartam, időpont plusz időtartam időpont, két időpont nem adható össze.
- A teljes hossz a `total_seconds()`. A `seconds` a napokat kihagyja.
- `fromisoformat` és `isoformat` a szabványos alakhoz, `strptime` és `strftime` minden máshoz. `%m` hónap, `%M` perc.
- A `does not match format` üzenetnél írd egymás alá az adatot és a mintát, és keresd az első eltérést.
- Az év, hónap, nap sorrend szövegként is időrendet ad, ha az eltolás mindenhol ugyanaz.
- Egy óraállás csak eltolással együtt pillanat. A hiányzó zónát `replace(tzinfo=…)` írja rá, a másik hely óráját `astimezone` adja.
- Az eltelt időt világidőben számold: azonos zónájú időpontok kivonása nem veszi észre az óraátállítást.
- „Ugyanakkor holnap” a falióra kérdése, „24 óra múlva” a stopperé.
- Naplóba világidő vagy eltolás kerüljön. Jövőbeli megbeszéléshez helyi idő és zónanév.
- A „most” is bemenet: a főprogram kérdezi meg, a függvények paraméterként kapják.
- Ismeretlen művelet: min hívom, mit kér, mit ad, mikor lep meg; aztán egy próba, amelynek tudod a válaszát.
- Következik a [23. fejezet](chapter:P10): beállítások és adatok fájlban, úgy, hogy más programok is értsék.
:::
