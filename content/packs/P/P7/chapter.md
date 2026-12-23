---
id: P7
title: "Szótárak és halmazok"
title_en: "Dictionaries and sets"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Szótárat hozol létre, kulcs alapján olvasod és módosítod, és kezeled a hiányzó kulcsot.", competency: python}
  - {id: o2, text: "Végigmész egy szótáron, érték szerint rendezed, és tudod, mikor nem szabad bejárás közben módosítani.", competency: python}
  - {id: o3, text: "Elemeket számolsz meg és csoportosítasz szótárral, és a kérdéshez illő kulcsot választasz.", competency: python}
  - {id: o4, text: "Egy dolog adatait szótárban, több dologét egymásba ágyazott szerkezetben tárolod, és elkerülöd a véletlenül közös szótárat.", competency: python}
  - {id: o5, text: "Halmazzal kiszűröd az ismétlődést, és két állapotot hasonlítasz össze metszettel, különbséggel és unióval.", competency: python}
  - {id: o6, text: "Egy feladathoz kiválasztod a megfelelő adatszerkezetet (lista, tuple, szótár, halmaz), és megindoklod a döntést.", competency: python}
terms: [szótár, kulcs, kulcs–érték pár, hashelhető, számláló, csoportosítás, rekord, beágyazott szerkezet, halmaz, metszet, unió, különbség]
exempt: {}
---

# Szótárak és halmazok

A [6. fejezet](chapter:P6) végén a szervermonitor minden adatot megjegyez, de nehézkesen: a `szerver[1]` a lemez, a `szerver[2]` a memória, és ezt fejben kell tartani. Ha a `DB01` adataira vagy kíváncsi, végig kell nézni a teljes listát. Ha ugyanazt a szervert kétszer viszed be, kétszer szerepel a jelentésben.

Mindhárom gond ugyanonnan ered: a listában **hely** szerint érhető el az adat, te viszont **név** szerint keresed. Erre való a **szótár**: kulcsokhoz értékeket rendel, ahogy a telefonkönyv a nevekhez számokat. A **halmaz** a rokona: csak azt tudja, mi van benne, és minden elem egyszer szerepel.

A fejezet végén két programod lesz. A monitor szerverenként nevesített adatokkal, szerepkörönkénti határértékekkel dolgozik. A másikat, egy eszköznyilvántartót, az első vonaltól az utolsóig te tervezed: csak a követelményeket kapod meg.

:::prereq chapter=P6
A [6. fejezetből](chapter:P6) ezekre lesz szükség:

- A lista módosítható, és a `b = a` nem másol, hanem második nevet ad. Ez a szótárra és a halmazra is igaz.
- A tuple nem módosítható. Most kiderül, miért hasznos ez kulcsként.
- Kicsomagolás ciklusban: `for nev, szazalek in parok:`.
- `sorted(..., key=lambda x: ..., reverse=True)`, listaértelmezés, `split` és `join`.
:::

## Név szerint elérhető adat

A [[szótár]] kapcsos zárójelben [[kulcs–érték pár|kulcs–érték párokat]] sorol fel. A [[kulcs]] az, ami alapján keresel, az érték az, amit megtalálsz.

```python id=ex1 level=1
portok = {"ssh": 22, "dns": 53, "https": 443}
print(portok["https"])
print("Bejegyzések:", len(portok))
portok["smtp"] = 25
portok["https"] = 8443
print(portok)
print("ssh" in portok, 22 in portok)
```

```output for=ex1
443
Bejegyzések: 3
{'ssh': 22, 'dns': 53, 'https': 8443, 'smtp': 25}
True False
```

:::explain for=ex1
- L1: Három pár. A kulcs szöveg, az érték szám; közöttük kettőspont áll.
- L2: Szögletes zárójelben a kulcs, nem egy sorszám. Az eredmény a hozzá tartozó érték.
- L3: A `len` a párok számát adja.
- L4: Az `smtp` kulcs még nincs a szótárban, ezért új pár jön létre.
- L5: A `https` már benne van, ezért az értéke lecserélődik. Egy kulcs csak egyszer szerepelhet.
- L6: A párok abban a sorrendben látszanak, ahogy a kulcsok bekerültek. A módosítás nem viszi hátra a `https` kulcsot.
- L7: Az `in` a **kulcsok** között keres. A 22 érték, nem kulcs, ezért a második válasz hamis.
:::

Ha olyan kulcsot kérsz, amely nincs a szótárban, a program leáll:

```python id=ex2 level=1 expect=error
portok = {"ssh": 22, "dns": 53, "https": 443}
print(portok["ftp"])
```

```output for=ex2
KeyError: 'ftp'
```

:::explain for=ex2
- L1: Három ismert szolgáltatás.
- L2: Az `ftp` nincs közöttük. A hibaüzenet a hiányzó kulcsot nevezi meg, ezért gyorsan megtalálod, mit keresett a program.
:::

Ez sokszor jó így: ha egy kötelező adat hiányzik, derüljön ki azonnal. Ha viszont a hiány természetes, kérdezz rá előbb, vagy kérj alapértéket:

```python id=ex3 level=1
felelos = {"web01": "Anna", "db01": "Bence"}
print(felelos.get("web01"))
print(felelos.get("mail01"))
print(felelos.get("mail01", "nincs megadva"))
for nev in ["db01", "mail01"]:
    if nev in felelos:
        print(nev, "felelőse:", felelos[nev])
    else:
        print(nev, "gazdátlan")
```

```output for=ex3
Anna
None
nincs megadva
db01 felelőse: Bence
mail01 gazdátlan
```

:::explain for=ex3
- L1: Kinek kell szólni, ha gond van.
- L2: Létező kulcsnál a `get` ugyanazt adja, mint a szögletes zárójel.
- L3: Hiányzó kulcsnál `None` az eredmény, hiba nélkül.
- L4: A második argumentum a hiány esetén adott érték. A szótárba ettől nem kerül be semmi.
- L5: Egy szerver megvan, egy nincs.
- L6: Az `in` előre megmondja, létezik-e a kulcs.
- L7: Itt már biztonságos a szögletes zárójel.
- L8-9: Ha a hiány maga is jelentenivaló, külön ágat kap.
:::

A szótár módosítható, akárcsak a lista. Beállításoknál gyakori, hogy a program alapértékeiből indulunk, és csak az eltéréseket adjuk meg:

```python id=ex4 level=2
alap = {"port": 8080, "naplozas": "info", "idokorlat": 30}
sajat = {"port": 9000, "naplozas": "debug"}
beallitas = dict(alap)
beallitas.update(sajat)
print(beallitas)
print("Az alap port maradt:", alap["port"])

print("Kivéve:", beallitas.pop("idokorlat"))
print(beallitas.pop("jelszo", "nem volt ilyen"))
del beallitas["port"]
print(list(beallitas.keys()))
```

```output for=ex4
{'port': 9000, 'naplozas': 'debug', 'idokorlat': 30}
Az alap port maradt: 8080
Kivéve: 30
nem volt ilyen
['naplozas']
```

:::explain for=ex4
- L1: A program alapértékei.
- L2: Csak az, amiben ez a gép eltér.
- L3: A `dict(alap)` másolatot készít. A `beallitas = alap` csak második nevet adna, és a következő sor az alapértékeket is átírná.
- L4: Az `update` a másik szótár minden párját átveszi: a meglévő kulcs értékét lecseréli, az újat felveszi.
- L5: A port és a naplózás a saját érték, az időkorlát az alapérték maradt.
- L6: Az eredeti szótár érintetlen.
- L8: A `pop` kiveszi a kulcsot, és visszaadja az értékét.
- L9: Hiányzó kulcsnál a `pop` is hibát adna; a második argumentum ezt váltja ki.
- L10: A `del` csak töröl, nem ad vissza semmit.
- L11: A `keys()` a kulcsokat adja. Itt egyetlen kulcs maradt.
:::

:::concept id=fo-szotar covers="dict bi:dict meth:get meth:update meth:keys" title="A szótár"
**Milyen problémát old meg?** Listában egy elemet a helye azonosít, és ha név szerint keresed, végig kell nézni az egészet. A szótárban a kulcs azonosít: egyetlen lépésben megkapod a `db01` adatait, akár tíz, akár tízezer szerver van benne.

**Hogyan működik?** Minden kulcshoz pontosan egy érték tartozik. A `d[kulcs]` olvas, a `d[kulcs] = ertek` létrehoz vagy lecserél, a `del d[kulcs]` töröl. A `get` hiányzó kulcsnál `None`-t vagy a megadott alapértéket adja. A szótár a kulcsból egy számot (hash) képez, és az alapján tudja, hol keresse az értéket, ezért nem kell végigmennie az elemeken. Üres szótár: `{}`.

**Mire használjuk?** Beállításokra, név szerinti keresésre (szerver → felelős, hibakód → jelentés), számlálásra és csoportosításra, és egy dolog nevesített adataira.

**Mire figyelj?** A `d[kulcs]` hiányzó kulcsnál `KeyError`. Ha az adatnak kötelezően ott kell lennie, ez jó: a hiba a hiány helyén jelenik meg. A `get` a hiányt elfedi, ezért csak ott használd, ahol a hiányra van értelmes válasz. Az `in` a kulcsok között keres, nem az értékek között. A `b = a` itt sem másol; másolat a `dict(a)`.
:::

:::claim id=c-keyerror
A `d[key]` a kulcshoz tartozó elemet adja, és `KeyError` hibát vált ki, ha a kulcs nincs a szótárban.
:::

:::claim id=c-get
A `get(key, default)` a kulcs értékét adja, ha a kulcs létezik, különben a `default` értéket. Ha ez nincs megadva, `None` az alapérték, így a metódus soha nem ad `KeyError` hibát.
:::

:::claim id=c-order
A szótár megőrzi a beszúrás sorrendjét. Egy kulcs értékének módosítása nem változtat a sorrenden.
:::

:::claim id=c-hashtable
A CPython szótárai átméretezhető hash-táblák; ez a megoldás a keresésre, a leggyakoribb műveletre ad jó teljesítményt.
:::

### Mi lehet kulcs?

A kulcs lehet szöveg, szám, logikai érték, sőt tuple is, ha minden eleme lehetne kulcs. Lista nem, mert a lista megváltozhat, és akkor a szótár rossz helyen keresné.

```python id=ex5 level=2 expect=error
kapcsolat = {("web01", 443): "nyitva", ("web01", 22): "zárva"}
print(kapcsolat[("web01", 443)])
kapcsolat[["db01", 5432]] = "nyitva"
```

```output for=ex5
TypeError: unhashable type: 'list'
```

:::explain for=ex5
- L1: Két adat együtt azonosít: a gép **és** a port. Az ilyen összetett kulcs tuple.
- L2: Az olvasás ugyanígy megy; ez a sor még lefut, és kiírja, hogy `nyitva`.
- L3: Szögletes zárójellel lista lenne a kulcs. Az üzenet szerint a lista nem [[hashelhető]].
:::

:::claim id=c-hashable
Szöveg és szám mindig lehet kulcs, tuple akkor, ha csak ilyen, nem módosítható elemekből áll. Lista nem lehet kulcs, mert helyben módosítható.
:::

## Végigmenni egy szótáron

```python id=ex6 level=2
foglaltsag = {"web01": 73, "db01": 91, "mail01": 40}
for nev in foglaltsag:
    print(nev, end=" ")
print()
for nev, szazalek in foglaltsag.items():
    print(f"{nev:<8}{szazalek:>3}%")

print("Átlag:", sum(foglaltsag.values()) / len(foglaltsag))
print("Legtelibb:", max(foglaltsag, key=lambda nev: foglaltsag[nev]))
print(sorted(foglaltsag.items(), key=lambda par: par[1], reverse=True))
print({nev: 100 - szazalek for nev, szazalek in foglaltsag.items()})
```

```output for=ex6
web01 db01 mail01 
web01    73%
db01     91%
mail01   40%
Átlag: 68.0
Legtelibb: db01
[('db01', 91), ('web01', 73), ('mail01', 40)]
{'web01': 27, 'db01': 9, 'mail01': 60}
```

:::explain for=ex6
- L1: Szerverenként egy százalék.
- L2: A `for` magán a szótáron a **kulcsokat** adja.
- L3: A három név egy sorban.
- L4: Sorvég.
- L5: Az `items()` kulcs–érték párokat ad, amelyeket rögtön ki lehet csomagolni.
- L6: Így egyszerre van meg a név és az érték.
- L8: A `values()` csak az értékeket adja, a `sum` ezeket összegzi.
- L9: A `max` a kulcsokon megy végig, de az értékük szerint hasonlít: a legtelibb szerver **nevét** kapod.
- L10: Érték szerint rendezve. Az eredmény párok listája, nem szótár.
- L11: Szótárértelmezés: mint a listaértelmezés, csak `kulcs: érték` áll elöl. Itt a szabad hely készül el.
:::

:::concept id=fo-bejaras covers="meth:items meth:values" title="items, values, keys"
**Milyen problémát old meg?** A jelentéshez az összes pár kell, az átlaghoz csak az értékek, az ellenőrzéshez csak a nevek. A három metódus pontosan azt adja, amire szükség van.

**Hogyan működik?** Az `items()` a párokat, a `values()` az értékeket, a `keys()` a kulcsokat adja, a beszúrás sorrendjében. Egyik sem másolat: a szótár aktuális tartalmát mutatják, és ha listára van szükséged, `list(...)` kell köréjük. A `for x in d` ugyanaz, mint a `for x in d.keys()`.

**Mire használjuk?** Táblázat kiírására, érték szerinti rendezésre, összegzésre, új szótár készítésére egy meglévőből.

**Mire figyelj?** A `for nev, szazalek in foglaltsag:` hibás, hiányzik róla az `.items()`: a Python ilyenkor a kulcsot próbálja kétfelé szedni. Érték alapján a szótár nem tud keresni, ahhoz végig kell menni rajta. Ha ezt gyakran teszed, valószínűleg más kulcsot érdemes választani.
:::

A [6. fejezet](chapter:P6) szabálya itt is él: amin éppen végigmész, abból ne törölj. A lista csendben hibázott, a szótár legalább szól:

```python id=ex7 level=2 expect=error
tetlen_perc = {"anna": 5, "bela": 120, "csilla": 45}
for nev in tetlen_perc:
    if tetlen_perc[nev] > 30:
        del tetlen_perc[nev]
```

```output for=ex7
RuntimeError: dictionary changed size during iteration
```

:::explain for=ex7
- L1: Ki hány perce tétlen egy távoli asztalon.
- L2: A ciklus a szótár kulcsain halad.
- L3-4: A 30 percnél régebben tétleneket kiléptetnénk. Az első törlés után a ciklus már nem tud megbízhatóan továbbmenni, ezért a Python leállítja. A megoldás egy új szótár: `{nev: perc for nev, perc in tetlen_perc.items() if perc <= 30}`.
:::

:::claim id=c-changed
Ha bejárás közben új kulcs kerül a szótárba, vagy törlődik belőle egy, a ciklus `RuntimeError` hibát adhat, vagy nem jut el minden elemhez.
:::

## Számlálás és csoportosítás

„Melyikből hány van?” Ez az üzemeltetés egyik leggyakoribb kérdése. A válasz egy szótár, amelyben a kulcs a vizsgált érték, az érték pedig egy [[számláló]].

```python id=ex8 level=2
import collections

hibas_belepes = ["anna", "root", "bela", "root", "admin", "root", "admin"]

darab = {}
for nev in hibas_belepes:
    darab[nev] = darab.get(nev, 0) + 1
print(darab)

szamlalo = collections.Counter(hibas_belepes)
print(szamlalo.most_common(2))
print("vendeg:", szamlalo["vendeg"], "összesen:", sum(szamlalo.values()))
```

:::prediction id=pred-szamlalo objective=o3 for=ex8 lines=1
Mielőtt futtatod: mit ír ki az első `print(darab)`? Haladj végig a listán papíron, és írd le a kulcsokat abban a sorrendben, ahogy megjelennek.
:::

```output for=ex8
{'anna': 1, 'root': 3, 'bela': 1, 'admin': 2}
[('root', 3), ('admin', 2)]
vendeg: 0 összesen: 7
```

:::explain for=ex8
- L1: A `Counter` a `collections` modulban van.
- L3: Sikertelen belépési kísérletek, időrendben.
- L5: Üres szótár: még senkit nem számoltunk.
- L6-7: Minden névnél az eddigi darab plusz egy. Az első találkozáskor a `get` 0-t ad, így lesz belőle 1.
- L8: Az első előfordulás sorrendjében.
- L10: A `Counter` ugyanezt a számlálást egy hívással végzi el.
- L11: A `most_common(2)` a két leggyakoribbat adja, (elem, darab) párok listájaként.
- L12: A `Counter` hiányzó kulcsra 0-t ad, nem hibát. Máskülönben úgy viselkedik, mint egy szótár.
:::

A [[csoportosítás]] ugyanez a minta, csak a szám helyén egy lista gyűlik:

```python id=ex9 level=2
import collections

szerverek = [("web01", "Győr"), ("db01", "Pécs"), ("web02", "Győr"), ("mail01", "Pécs")]

telephely = {}
for nev, hely in szerverek:
    telephely.setdefault(hely, []).append(nev)
for hely, nevek in telephely.items():
    print(f"{hely}: {len(nevek)} szerver ({', '.join(nevek)})")

csoport = collections.defaultdict(list)
for nev, hely in szerverek:
    csoport[hely].append(nev)
print(csoport["Győr"])
print(csoport["Szeged"], list(csoport.keys()))
```

```output for=ex9
Győr: 2 szerver (web01, web02)
Pécs: 2 szerver (db01, mail01)
['web01', 'web02']
[] ['Győr', 'Pécs', 'Szeged']
```

:::explain for=ex9
- L1: A `defaultdict` is a `collections` modulban van.
- L3: Név és telephely párok.
- L5: Az eredmény: telephely → nevek listája.
- L6: Párokat csomagolunk ki.
- L7: A `setdefault` a kulcs értékét adja; ha a kulcs hiányzik, előbb felveszi az üres listával. Az `append` már biztosan listát kap.
- L8: A kész csoportok bejárása.
- L9: Darabszám és felsorolás.
- L11: A `defaultdict(list)` olyan szótár, amely hiányzó kulcsnál magától létrehoz egy üres listát.
- L12-13: Ugyanaz a bejárás, de a `setdefault` elmarad.
- L14: Ugyanaz a csoport.
- L15: Itt a buktató: a `csoport["Szeged"]` olvasása is létrehozta a kulcsot.
:::

:::concept id=fo-szamlalas covers="meth:setdefault mod:collections meth:most_common" title="Számlálás, csoportosítás, Counter"
**Milyen problémát old meg?** Naplóból, leltárból, jegyrendszerből ugyanaz a kérdés jön: hány van belőle, és melyek tartoznak össze. Minden lehetséges értékhez külön változó kellene, de előre nem tudod, milyen értékek jönnek.

**Hogyan működik?** Egyetlen végigmenetelben minden elemhez kiszámolod a kulcsát, és a kulcshoz tartozó értéket frissíted. Számlálásnál az érték egy szám (`d[k] = d.get(k, 0) + 1`), csoportosításnál egy lista (`d.setdefault(k, []).append(x)`), összegzésnél egy részösszeg (`d[k] = d.get(k, 0) + osszeg`). A `collections.Counter` a számlálás kész változata, a `most_common(n)` a leggyakoribbakat adja.

**Mire használjuk?** Leggyakoribb hibaüzenet, kérések állapotkódonként, költség osztályonként, szerverek telephelyenként.

**Mire figyelj?** A legfontosabb döntés a **kulcs**: ez fordítja le a kérdést. „Melyik címről jön a legtöbb hiba?” esetén a cím, „melyik nevet támadják?” esetén a név. Ha a `web01` és a `Web01` külön kulcs lesz, a számok szétesnek, ezért a kulcsot előbb egységesítsd (`strip`, `lower`). A `defaultdict` a `d[kulcs]` olvasásakor is létrehozza a hiányzó kulcsot, a `d.get(kulcs)` viszont nem: az `None`-t ad, és a szótár nem változik. A `Counter` a hiányzó `c[kulcs]`-ra nullát ad, és szintén nem veszi fel.
:::

:::claim id=c-counter
A `Counter` a szótárhoz hasonlóan használható, de hiányzó elemre `KeyError` helyett nullát ad. A `most_common` az azonos darabszámú elemeket az első előfordulás sorrendjében adja.
:::

:::claim id=c-defaultdict
Ha a `defaultdict` alapérték-készítője nem `None`, hiányzó kulcsnál a Python argumentum nélkül meghívja, és az eredményt be is szúrja a szótárba.
:::

## Egy dolog minden adata: rekord

Az előző fejezetben egy szerver egy tuple volt, a mezőit a helyük azonosította. Ha a mezőknek nevük van, a program magát magyarázza. Az ilyen összetartozó, nevesített adat a [[rekord]].

```python id=ex10 level=2
szerver = {"nev": "db01", "szerep": "adatbázis", "cimek": ["10.0.0.5", "10.0.1.5"]}
print(szerver["nev"], szerver["cimek"][0])

leltar = {
    "web01": {"szerep": "web", "lemez": 73},
    "db01": {"szerep": "adatbázis", "lemez": 91},
}
leltar["db01"]["lemez"] = 84
leltar["mail01"] = {"szerep": "levelezés", "lemez": 40}
for nev, adat in leltar.items():
    print(f"{nev:<8}{adat['szerep']:<11}{adat['lemez']:>3}%")
print(leltar.get("dns01", {}).get("lemez", "nincs adat"))
```

```output for=ex10
db01 10.0.0.5
web01   web         73%
db01    adatbázis   84%
mail01  levelezés   40%
nincs adat
```

:::explain for=ex10
- L1: Egy szerver három nevesített adattal. Az érték bármi lehet, itt az egyik egy lista.
- L2: Két lépés: előbb a `cimek` lista, abból a 0. elem.
- L4-5: [[beágyazott szerkezet|Beágyazott szerkezet]]: a külső szótár kulcsa a szerver neve, az értéke egy belső szótár a szerver adataival.
- L6: Minden szervernél ugyanazok a belső kulcsok.
- L7: Itt zárul a külső szótár.
- L8: Balról jobbra olvasva: a leltárból a `db01`, abból a `lemez`, és ez kap új értéket.
- L9: Új szerver felvétele egyetlen értékadás.
- L10: A pár második tagja most egy szótár.
- L11: Az f-stringben a kulcs egyszeres idézőjelben áll, mert a szöveget dupla idézőjel határolja.
- L12: Hiányzó szerver biztonságos olvasása: az első `get` üres szótárt ad, a második ezen keresi a `lemez` kulcsot.
:::

Beágyazásnál visszatér a közös lista csapdája. Hasonlítsd össze a két ciklust:

```python id=ex11 level=2
meresek = [("web01", 73), ("db01", 91), ("mail01", 40)]

leltar = {}
adat = {}
for nev, lemez in meresek:
    adat["lemez"] = lemez
    leltar[nev] = adat
print(leltar)

leltar = {}
for nev, lemez in meresek:
    leltar[nev] = {"lemez": lemez}
print(leltar)
```

:::prediction id=pred-kozos objective=o4 for=ex11 lines=1
Mielőtt futtatod: az `adat = {}` sor a ciklus **előtt** áll. Mi lesz az első kiírt sor?
:::

```output for=ex11
{'web01': {'lemez': 40}, 'db01': {'lemez': 40}, 'mail01': {'lemez': 40}}
{'web01': {'lemez': 73}, 'db01': {'lemez': 91}, 'mail01': {'lemez': 40}}
```

:::explain for=ex11
- L1: Három mérés.
- L3: Az eredmény helye.
- L4: Egyetlen belső szótár jön létre, a ciklus előtt.
- L5-7: Minden körben ugyanazt az egy szótárt írjuk át, és mindhárom névhez ugyanazt kötjük.
- L8: Ezért mindenhol az utolsó érték, a 40 látszik.
- L10: Újrakezdjük.
- L11: Ugyanaz a bejárás.
- L12: A `{…}` a ciklusban minden körben **új** szótárt hoz létre.
- L13: Mindenki a saját értékével szerepel. A **Lépésenként** gomb az első változatnál kiírja, hogy a nevek ugyanarra a szótárra mutatnak.
:::

A szabály: ami elemenként külön adat, azt a cikluson belül hozd létre.

## Halmaz: mi van benne, és mi hiányzik

A [[halmaz]] olyan, mint egy szótár értékek nélkül: csak azt jegyzi meg, mi van benne. Minden elem egyszer szerepel, sorrend nincs.

```python id=ex12 level=2
kerok = ["10.0.0.7", "10.0.0.9", "10.0.0.7", "10.0.0.7"]
egyedi = set(kerok)
print(len(kerok), "kérés,", len(egyedi), "különböző címről")

egyedi.add("10.0.0.12")
egyedi.add("10.0.0.9")
print(len(egyedi), "10.0.0.9" in egyedi)
print(sorted(egyedi))
print(type({"10.0.0.7"}), type({}), type(set()))
```

```output for=ex12
4 kérés, 2 különböző címről
3 True
['10.0.0.12', '10.0.0.7', '10.0.0.9']
<class 'set'> <class 'dict'> <class 'set'>
```

:::explain for=ex12
- L1: Négy kérés, a címek ismétlődnek.
- L2: A `set(...)` halmazt készít: az ismétlődés eltűnik.
- L3: A lista megmaradt, így mindkét szám megvan.
- L5: Az `add` új elemet vesz fel.
- L6: Ez már benne volt, ezért nem történik semmi, hiba sincs.
- L7: Három elem lett; az `in` ugyanúgy működik, mint máshol.
- L8: A halmaznak nincs sorrendje. Ha kiírod, rendezd: a `sorted` listát ad. (A címek itt szövegként rendeződnek, ezért áll a `10.0.0.12` a `10.0.0.7` előtt.)
- L9: Kapcsos zárójel elemekkel: halmaz. Üresen viszont **szótár**; üres halmazt a `set()` ad.
:::

A halmaz igazi ereje két állapot összehasonlítása. A leltár szerint léteznek bizonyos szerverek, a figyelőrendszer pedig figyel valamennyit. Egyezik a kettő?

```python id=ex13 level=2
leltar = {"web01", "web02", "db01", "mail01"}
figyelt = {"web01", "db01", "teszt7"}

print("Rendben:", sorted(leltar.intersection(figyelt)))
print("Nem figyeljük:", sorted(leltar.difference(figyelt)))
print("Nincs a leltárban:", sorted(figyelt.difference(leltar)))
print("Bármilyen eltérés:", sorted(leltar.symmetric_difference(figyelt)))
print("Összes ismert gép:", len(leltar.union(figyelt)))
```

```output for=ex13
Rendben: ['db01', 'web01']
Nem figyeljük: ['mail01', 'web02']
Nincs a leltárban: ['teszt7']
Bármilyen eltérés: ['mail01', 'teszt7', 'web02']
Összes ismert gép: 5
```

:::explain for=ex13
- L1: Aminek lennie kell.
- L2: Amit a figyelőrendszer ténylegesen lát.
- L4: [[metszet|Metszet]]: ami mindkettőben benne van.
- L5: [[különbség|Különbség]]: ami a leltárban van, de a figyeltek között nincs. Ezekről nem jönne riasztás.
- L6: A másik irány más kérdés: amit figyelünk, de a leltár nem ismer.
- L7: Ami pontosan az egyikben van benne. Ha ez üres, a két állapot egyezik.
- L8: [[unió|Unió]]: ami legalább az egyikben szerepel, egyszer számolva.
:::

:::figure id=f-halmazok src=halmazok.svg alt="Két egymásba érő kör. A bal kör a leltár, a jobb a figyelt gépek. Csak a balban: web02 és mail01, felirata leltar.difference(figyelt). A közös részben: web01 és db01, felirata intersection. Csak a jobban: teszt7, felirata figyelt.difference(leltar)."
Ugyanaz a két halmaz, három rész. Az unió a három rész együtt, a szimmetrikus különbség a két szélső. Mindegyik résznek más a teendője: a bal oldalit be kell kötni a figyelésbe, a jobb oldalit fel kell venni a leltárba, vagy le kell kapcsolni.
:::

:::concept id=fo-halmaz covers="set bi:set meth:add meth:intersection meth:difference meth:symmetric_difference meth:union" title="A halmaz"
**Milyen problémát old meg?** Két kérdésre ad gyors választ: „volt már ilyen?” és „miben tér el ez a két lista?”. Listákkal ehhez ciklus kell a ciklusban.

**Hogyan működik?** Az elemek hash alapján tárolódnak, mint a szótár kulcsai, ezért itt is csak hashelhető érték lehet elem. Az `add` felvesz, a `remove` töröl. A műveletek új halmazt adnak, az eredetiek nem változnak:

| Kérdés | Metódus | Rövid jel |
| --- | --- | --- |
| mindkettőben benne van | `a.intersection(b)` | `a & b` |
| `a`-ban igen, `b`-ben nem | `a.difference(b)` | `a - b` |
| legalább az egyikben | `a.union(b)` | `a \| b` |
| pontosan az egyikben | `a.symmetric_difference(b)` | `a ^ b` |

**Mire használjuk?** Ismétlődés kiszűrésére; elvárt és tényleges állapot összevetésére (jogosultságok, telepített csomagok, nyitott portok, mentett adatbázisok).

**Mire figyelj?** A sorrend nem számít és nem is garantált: kiíráshoz `sorted`. Nem indexelhető, a `halmaz[0]` hiba. A különbség nem szimmetrikus: `a.difference(b)` és `b.difference(a)` két külön kérdés. Ha az is számít, hányszor fordult elő valami, nem halmaz kell, hanem számláló.
:::

:::claim id=c-set
A halmaz ismétlődés nélküli elemek rendezetlen gyűjteménye. Tipikus használata a tartalmazás vizsgálata és az ismétlődések kiszűrése; támogatja az unió, metszet, különbség és szimmetrikus különbség műveletet.
:::

:::claim id=c-emptyset
Üres halmazt a `set()` hívással hozunk létre, mert a `{}` üres szótárt jelent.
:::

:::claim id=c-difference
A `difference` olyan új halmazt ad, amelyben a halmaz azon elemei vannak, amelyek a többiben nem szerepelnek.
:::

## A gyakorlatban

:::practice id=pr-konfig kind=sysadmin
**Mi változott a szerveren?** Tegnap még működött, ma nem, és „senki nem nyúlt hozzá”. Ha van egy tegnapi és egy mai állapot a beállításokról, a különbség percek alatt megvan. Három kérdés: mi új, mi tűnt el, és mi az, ami megvan, de más az értéke? Az első kettőhöz a kulcsok halmaza elég, a harmadikhoz a közös kulcsok értékeit kell összevetni.
:::

```python id=ex14 level=3
def elteres(regi, uj):
    """Rövid, rendezett lista arról, mi változott két állapot között."""
    sorok = []
    for kulcs in sorted(set(regi).union(uj)):
        if kulcs not in regi:
            sorok.append(f"+ {kulcs} = {uj[kulcs]}")
        elif kulcs not in uj:
            sorok.append(f"- {kulcs} (volt: {regi[kulcs]})")
        elif regi[kulcs] != uj[kulcs]:
            sorok.append(f"~ {kulcs}: {regi[kulcs]} -> {uj[kulcs]}")
    return sorok

tegnap = {"PermitRootLogin": "no", "Port": "22", "MaxAuthTries": "3", "X11Forwarding": "no"}
ma = {"PermitRootLogin": "yes", "Port": "22", "X11Forwarding": "no", "AllowTcpForwarding": "yes"}
for sor in elteres(tegnap, ma):
    print(sor)
print("Változatlan összehasonlítása:", elteres(ma, ma))
```

```output for=ex14
+ AllowTcpForwarding = yes
- MaxAuthTries (volt: 3)
~ PermitRootLogin: no -> yes
Változatlan összehasonlítása: []
```

:::explain for=ex14
- L1: Két szótárt kap, a sorrendjük számít.
- L2: A leírás.
- L3: A jelentés sorai.
- L4: A `set(regi)` a kulcsok halmaza. Az unió minden kulcsot tartalmaz, amely bármelyik állapotban szerepel; a rendezéstől a jelentés mindig ugyanolyan sorrendű.
- L5-6: Ami a régiben nem volt, az új beállítás.
- L7-8: Ami az újban nincs, az eltűnt; a régi értéke még kiolvasható.
- L9-10: Ami mindkettőben megvan, de eltér, annál a két érték kell.
- L11: A változatlan kulcs egyik ágba sem jut be, ezért nem szerepel.
- L13: Egy távoli elérés beállításai tegnap.
- L14: Ma: a rendszergazdai belépés engedélyezve lett, és eltűnt a próbálkozások korlátja.
- L15-16: Minden eltérés egy sor. Biztonsági szempontból a harmadik a legsürgősebb: rendszergazdaként távolról is be lehet lépni.
- L17: Ellenőrzés: önmagához képest semmi nem változott.
:::

:::practice id=pr-koltseg kind=enterprise
**Melyik csapat mennyit költ?** A felhőszolgáltató havi számlája erőforrásonként sorol fel tételeket. A vezetőt az érdekli, melyik csapat mennyit költött, és melyik tételnek nincs gazdája. A címke nélküli tételt nem szabad csendben kihagyni: a jelentés végösszege akkor nem egyezne a számláéval, és éppen a gazdátlan gép az, amelyet le lehetne kapcsolni.
:::

```python id=ex15 level=3
tetelek = [
    {"nev": "vm-web", "csapat": "webshop", "eur": 210.5},
    {"nev": "vm-teszt", "eur": 88.0},
    {"nev": "db-rendeles", "csapat": "webshop", "eur": 340.0},
    {"nev": "riport", "csapat": "pénzügy", "eur": 95.25},
    {"nev": "lemez-regi", "eur": 41.0},
]

csapatok = {}
for tetel in tetelek:
    csapat = tetel.get("csapat", "(gazdátlan)")
    adat = csapatok.setdefault(csapat, {"eur": 0, "nevek": []})
    adat["eur"] += tetel["eur"]
    adat["nevek"].append(tetel["nev"])

for csapat, adat in sorted(csapatok.items(), key=lambda par: par[1]["eur"], reverse=True):
    print(f"{csapat:<13}{adat['eur']:>8.2f} EUR  {', '.join(adat['nevek'])}")
szamla = sum(tetel["eur"] for tetel in tetelek)
felosztva = sum(adat["eur"] for adat in csapatok.values())
print(f"Számla: {szamla:.2f}, felosztva: {felosztva:.2f}")
```

```output for=ex15
webshop        550.50 EUR  vm-web, db-rendeles
(gazdátlan)    129.00 EUR  vm-teszt, lemez-regi
pénzügy         95.25 EUR  riport
Számla: 774.75, felosztva: 774.75
```

:::explain for=ex15
- L1: A számla: rekordok listája.
- L2-3: Az elsőnek van csapata, a másodiknak a `csapat` kulcsa hiányzik.
- L4-6: Egy adatbázis, egy riportkészítő, és még egy gazdátlan tétel.
- L7: A lista vége.
- L9: Az eredmény kulcsa a csapat.
- L10-11: Tételenként a csapat neve, hiánynál egy jól látható helyettesítő. Itt a hiánynak van értelmes jelentése, ezért jó a `get`.
- L12: Az első találkozáskor új rekord készül: 0 euró és üres névsor. Utána a meglévőt kapjuk vissza.
- L13: Az összeg gyűlik. Itt szögletes zárójel áll: ha egy tételnek nincs ára, az hiba, és derüljön ki.
- L14: A tétel neve is megmarad, hogy utána lehessen nézni.
- L16: Költség szerint csökkenő sorrend; a `par[1]` a csapat rekordja.
- L17: Egy csapat egy sor.
- L18: Az eredeti számla összege.
- L19: A csoportok összege.
- L20: A kettőnek egyeznie kell. Csoportosítás után mindig érdemes ezt megnézni: kiderül, ha egy tétel kimaradt.
:::

:::alternatives id=alt-szerkezet
| Szerkezet | Példa | Mit tud jól? | Mire nem való? | Kérdés, amelyre illik |
| --- | --- | --- | --- | --- |
| Lista | `["web01", "db01"]` | sorrend, ismétlődés, rendezés | név szerinti keresés | Milyen sorrendben? Mi az első három? |
| Tuple | `("web01", 443)` | rögzített, kis adat; lehet kulcs | sok mező | Mi ennek a két-három értéknek az együttese? |
| Szótár | `{"db01": 91}` | keresés kulcs alapján, nevesített mezők | érték szerinti keresés | Mi tartozik ehhez a névhez? |
| `Counter` | `Counter(nevek)` | számlálás, leggyakoribbak | egyéb adat tárolása | Melyikből hány van? |
| Halmaz | `{"web01", "db01"}` | egyediség, összehasonlítás | sorrend, darabszám | Benne van? Mi hiányzik? |
| Rekordok listája | `[{"nev": …}, …]` | sok egyforma dolog, rendezhető | gyakori név szerinti keresés | táblázatszerű adat |
| Rekordok szótára | `{"db01": {…}}` | sok egyforma dolog, azonnal megtalálható | ha a név ismétlődhet | leltár, amelyben név szerint keresel |
:::

:::misconception id=m-in-ertek
**Tévhit:** A `22 in portok` megmondja, használatban van-e a 22-es port. **Valójában:** az `in` a kulcsok között keres. **Miért fontos:** nincs hibaüzenet, csak mindig hamis a válasz. Értékhez `22 in portok.values()` kell.
:::

:::misconception id=m-get-mindig
**Tévhit:** A `get` biztonságosabb, ezért mindig azt érdemes használni. **Valójában:** a `get` a hiányt elrejti. **Miért fontos:** ha egy elgépelt kulcsnál (`"lemz"`) `None` jön vissza hiba helyett, a program távolabb, érthetetlen helyen bukik el, vagy hibátlannak látszó rossz jelentést ír. Kötelező adatnál a `d["lemez"]` a jó.
:::

:::misconception id=m-ures-halmaz
**Tévhit:** A `{}` üres halmaz. **Valójában:** üres szótár. **Miért fontos:** az `add` hívásánál `AttributeError` jön, mert a szótárnak nincs ilyen metódusa. Üres halmaz: `set()`.
:::

:::misconception id=m-kozos-rekord
**Tévhit:** Ha a ciklusban átírom a belső szótárt, minden név a saját adatát kapja. **Valójában:** egyetlen közös szótár van, sok névvel. **Miért fontos:** a lista hossza és a nevek jók, csak az értékek egyformák, és ez kevés próbaadatnál könnyen elkerüli a figyelmet.
:::

## Feladatok

:::worked id=mo-belepes
**A feladat** Egy belépési napló soraiból azt kell megmondani, honnan próbálkoznak jelszótöréssel. Bemenet: soronként időpont, név, cím, eredmény (`siker` vagy `hiba`). Gyanús az a cím, ahonnan legalább három hibás kísérlet jött. A legsürgősebb az, ahonnan a hibák után a belépés **sikerült** is.

**Terv** Csoportosítás, tehát a döntő kérdés a kulcs. Kézenfekvőnek látszik a felhasználónév: kinél volt sok hiba?

**Megvalósítás** Az első változat így számol:

```python runnable=false
import collections

nevenkent = collections.Counter(sor.split()[1] for sor in naplo.split("\n") if sor.endswith("hiba"))
print([nev for nev, db in nevenkent.items() if db >= 3])
```

Az eredmény üres lista, pedig a naplóban látszik a támadás. A támadó minden névvel csak egyszer próbálkozik, éppen azért, hogy a nevenkénti korlát ne vegye észre; ezt a módszert *password sprayingnek* hívják. A név tehát rossz kulcs. A kísérleteket a **cím** köti össze, ezért címenként gyűjtünk, és mivel három dolgot kell tudni egy címről, az érték egy rekord:

```python id=ex16 level=3
naplo = """08:00:01 anna 10.0.0.7 siker
08:00:05 root 203.0.113.9 hiba
08:00:06 admin 203.0.113.9 hiba
08:00:07 bela 203.0.113.9 hiba
08:00:09 csilla 203.0.113.9 siker
08:01:30 bela 10.0.0.8 hiba
08:01:41 bela 10.0.0.8 siker"""

def cimek(szoveg, hatar=3):
    """Címenként: hibák száma, próbált nevek, és kinek a nevében sikerült utána."""
    eredmeny = {}
    for sor in szoveg.split("\n"):
        ido, nev, cim, kimenetel = sor.split()
        adat = eredmeny.setdefault(cim, {"hibak": 0, "nevek": set(), "bejutott": []})
        if kimenetel == "hiba":
            adat["hibak"] += 1
            adat["nevek"].add(nev)
        elif adat["hibak"] >= hatar:
            adat["bejutott"].append(nev)
    return eredmeny

for cim, adat in cimek(naplo).items():
    if adat["hibak"] >= 3:
        print(f"{cim}: {adat['hibak']} hiba, {len(adat['nevek'])} névvel")
        print("  SÜRGŐS, bejutott:", ", ".join(adat["bejutott"]) or "senki")
```

```output for=ex16
203.0.113.9: 3 hiba, 3 névvel
  SÜRGŐS, bejutott: csilla
```

**Ellenőrzés** Kézzel: a `203.0.113.9` címről három hiba, három különböző névvel, és utána `csilla` belépett. A `10.0.0.8` egy elgépelt jelszó, egy hibával, nem gyanús. A `10.0.0.7` hibátlan. A tanulság: (1) a csoportosítás kulcsa a kérdés fordítása, és ha rossz, a program hibaüzenet nélkül ad téves megnyugvást; (2) ha egy kulcshoz több adat kell, az érték legyen rekord; (3) a nevek halmazban vannak, mert az számít, hány **különböző** nevet próbáltak.
:::

:::explain for=ex16
- L1-5: Hét sor. Egy rendes belépés, aztán egy külső címről gyors egymásutánban három hiba, majd egy siker.
- L6-7: Valaki elgépelte a jelszavát, és másodjára belépett.
- L9: A határ paraméter, mert rendszerenként más lehet.
- L10: A leírás a rekord mezőit is felsorolja.
- L11: A kulcs a cím lesz.
- L12-13: Soronként négy mező.
- L14: Új címnél kezdő rekord készül. A `{…}` minden híváskor új szótár, ezért nem lesz közös.
- L15-17: Hibás kísérlet: nő a darab, és a név bekerül a halmazba; ismétlődésnél nem változik.
- L18: Siker, de csak akkor érdekes, ha előtte már elég hiba volt.
- L19: Kinek a nevében jutott be.
- L20: A címenkénti rekordok.
- L22-23: Végigmegyünk a címeken, és csak a gyanúsakat írjuk ki.
- L24: Darabszám és a különböző nevek száma.
- L25: Az `or` akkor adja a `"senki"` szöveget, ha a felsorolás üres.
:::

:::claim id=c-spraying
A password spraying során a támadó egy vagy néhány gyakori jelszót próbál ki sok különböző fiókon, hogy elkerülje a fiókok zárolását.
:::

:::exercise id=gy-beallitas objective="o1 o5" kind=program ladder=guided check=gy_beallitas
**Beállítások összerakása.** Egy szolgáltatás beállításai egy sorban érkeznek: `port=9000; naplozas=debug`. Ami nincs megadva, ott az alapérték érvényes. Az elgépelt kulcsot jelezni kell, mert különben a felhasználó azt hiszi, hogy a beállítása él. A lépések:

1. A `beolvas(szoveg)` adjon vissza szótárt. A párok között `;`, a kulcs és az érték között az **első** `=` áll; az értékben is lehet `=`. A kulcs és az érték körüli szóközök nem számítanak. Minden érték szöveg marad.
2. Üres szövegre üres szótár az eredmény.
3. A `kiegeszit(sajat, alap)` adjon vissza egy **új** szótárt: minden alapérték benne van, és ahol van saját érték, az győz. Az `alap` és a `sajat` nem változhat.
4. Az `ismeretlen(sajat, alap)` adja vissza azoknak a kulcsoknak a rendezett listáját, amelyek a `sajat`-ban szerepelnek, de az `alap`-ban nem.
:::

```python starter=gy-beallitas
# 1-2. Szövegből szótár.
def beolvas(szoveg):
    return {}


# 3. Új szótár: alapértékek, felülírva a saját értékekkel.
def kiegeszit(sajat, alap):
    return sajat


# 4. Azok a kulcsok, amelyeket a program nem ismer.
def ismeretlen(sajat, alap):
    return []


ALAP = {"port": "8080", "naplozas": "info", "cel": ""}
sajat = beolvas("port=9000; naplzas=debug; cel=http://10.0.0.5/?q=1")
print(kiegeszit(sajat, ALAP))
print("Ismeretlen beállítás:", ismeretlen(sajat, ALAP))
```

```python solves=gy-beallitas
def beolvas(szoveg):
    """Szótár a 'kulcs=érték; kulcs=érték' alakú szövegből."""
    beallitas = {}
    if not szoveg.strip():
        return beallitas
    for resz in szoveg.split(";"):
        kulcs, ertek = resz.split("=", 1)
        beallitas[kulcs.strip()] = ertek.strip()
    return beallitas


def kiegeszit(sajat, alap):
    """Új szótár: az alapértékek, felülírva a saját értékekkel."""
    eredmeny = dict(alap)
    eredmeny.update(sajat)
    return eredmeny


def ismeretlen(sajat, alap):
    """A program által nem ismert kulcsok, rendezve."""
    return sorted(set(sajat).difference(alap))


ALAP = {"port": "8080", "naplozas": "info", "cel": ""}
sajat = beolvas("port=9000; naplzas=debug; cel=http://10.0.0.5/?q=1")
print(kiegeszit(sajat, ALAP))
print("Ismeretlen beállítás:", ismeretlen(sajat, ALAP))
```

:::hint for=gy-beallitas level=1
Az első függvénynél előbb a `;`, majd minden darabnál az `=` mentén vágj, és egy üres szótárt tölts fel. Nézd meg, mit csinál a `split` második argumentuma a [6. fejezetben](chapter:P6). A `kiegeszit` ugyanaz a minta, mint a [4. példa](example:ex4) eleje. Az utolsó kérdés halmazkülönbség: melyik irányban?
:::

:::hint for=gy-beallitas level=2
A ciklusban: `kulcs, ertek = resz.split("=", 1)`, majd `beallitas[kulcs.strip()] = ertek.strip()`. Az üres szöveget a ciklus előtt kezeld. A `kiegeszit` három sor: `eredmeny = dict(alap)`, `eredmeny.update(sajat)`, `return eredmeny`. Az `ismeretlen`: `sorted(set(sajat).difference(alap))`.
:::

:::solution for=gy-beallitas
A három függvény három külön kérdés: mit írt a felhasználó, mi érvényes, és mi gyanús. A `kiegeszit` sorrendje számít: előbb az alap másolata, arra kerül rá a saját érték. A példában a `naplzas` elgépelés: a naplózás szintje `info` maradt, és ezt a harmadik függvény jelzi.

Tipikus hibák: (1) `eredmeny = alap` másolás nélkül, ekkor az első hívás átírja a program alapértékeit; (2) fordított sorrendű `update`, ekkor az alapérték győz; (3) `split("=")` a `split("=", 1)` helyett, amely az `=` jelet tartalmazó értéknél `ValueError`; (4) az üres szöveg nincs kezelve; (5) `alap.difference(sajat)` irányban a kihagyott, nem az ismeretlen kulcsokat kapod.
:::

:::exercise id=gy-leltar objective="o3 o4" kind=debug ladder=independent check=gy_leltar
**Minden szerver egyforma?** A leltárkészítő program három különböző szervert kap, mégis mindegyiknél ugyanaz az adat jelenik meg. A szerepkörök összesítésében egyetlen szerepkör látszik, egy géppel, pedig két webszerver és egy adatbázis van. Hibaüzenet nincs. Két hiba van, függvényenként egy. Fogalmazd meg előbb, mit vártál és mit kaptál, aztán keresd meg az okot. A függvények neve és paraméterei maradjanak.
:::

```python starter=gy-leltar
def leltar(sorok):
    """Név -> {"szerep": ..., "lemez": ...} szótár."""
    eredmeny = {}
    adat = {}
    for nev, szerep, lemez in sorok:
        adat["szerep"] = szerep
        adat["lemez"] = lemez
        eredmeny[nev] = adat
    return eredmeny


def szerepek(gepek):
    """Szerepkör -> hány gépnek ez a szerepe."""
    darab = {}
    for adat in gepek.values():
        darab[adat["szerep"]] = 1
    return darab


sorok = [("web01", "web", 73), ("web02", "web", 41), ("db01", "adatbázis", 91)]
gepek = leltar(sorok)
print(gepek)
print(szerepek(gepek))
```

```python solves=gy-leltar
def leltar(sorok):
    """Név -> {"szerep": ..., "lemez": ...} szótár."""
    eredmeny = {}
    for nev, szerep, lemez in sorok:
        eredmeny[nev] = {"szerep": szerep, "lemez": lemez}
    return eredmeny


def szerepek(gepek):
    """Szerepkör -> hány gépnek ez a szerepe."""
    darab = {}
    for adat in gepek.values():
        darab[adat["szerep"]] = darab.get(adat["szerep"], 0) + 1
    return darab


sorok = [("web01", "web", 73), ("web02", "web", 41), ("db01", "adatbázis", 91)]
gepek = leltar(sorok)
print(gepek)
print(szerepek(gepek))
```

:::hint for=gy-leltar level=1
Az első hibához futtasd **Lépésenként**, és figyeld az `adat` és az `eredmeny` sorát: hány különböző belső szótár van? A másodikhoz írd le papíron a `darab` értékét az első és a második webszerver után.
:::

:::hint for=gy-leltar level=2
Az `adat = {}` a ciklus előtt áll, ezért egyetlen szótár van, és mindhárom név erre mutat. Hozd létre a ciklusban. A számlálásnál az `= 1` minden alkalommal felülírja az eddigit; az előző értékhez kell egyet adni, és az első találkozáskor 0-ból indulni.
:::

:::solution for=gy-leltar
**Tünet:** mindenhol a `db01` adatai állnak. **Hipotézis:** egyetlen közös belső szótár van. **Ellenőrzés:** `gepek["web01"] is gepek["db01"]` értéke `True`. **Javítás:** a belső szótár a cikluson belül jön létre.

**A második hiba** csak ezután látszik: a kimenet `{'web': 1, 'adatbázis': 1}`, pedig két webszerver van. **Ok:** az értékadás felülír, nem számol. **Javítás:** `darab.get(szerep, 0) + 1`.

Érdemes megfigyelni, hogy a két hiba takarja egymást: amíg a leltár rossz, a szerepkörök összesítése is értelmetlen (`{'adatbázis': 1}`), akármilyen jó a számlálás. Több hibánál az adat keletkezésének helyétől haladj a kiírás felé, és minden javítás után futtass újra.
:::

:::exercise id=gy-jogok objective="o4 o5 o6" kind=program ladder=transfer check=gy_jogok
**Jogosultságok felülvizsgálata.** Félévente össze kell vetni, kinek milyen csoporttagságra van szüksége a munkájához, és mije van valójában. Írj egy `felulvizsgal(kell, van)` függvényt. Mindkét szótárban a kulcs a felhasználó neve, az érték a csoportjai **listája**; a listában előfordulhat ismétlődés, és egy felhasználó hiányozhat bármelyik szótárból (új belépő, illetve már kilépett munkatárs).

Az eredmény egy szótár, amelyben csak azok a felhasználók szerepelnek, akiknél eltérés van. Az értékük egy két kulcsos szótár: a `"hiányzik"` azoknak a csoportoknak a rendezett listája, amelyek kellenének, de nincsenek meg; a `"fölös"` azoké, amelyek megvannak, de nem kellenek. A kapott adatok nem változhatnak meg. A fejezet ezt a feladatot így nem mutatta meg; előbb döntsd el, milyen szerkezet illik az egyes lépésekhez.
:::

```python starter=gy-jogok
def felulvizsgal(kell, van):
    """Felhasználó -> {"hiányzik": [...], "fölös": [...]}, csak ahol eltérés van."""
    return {}


kell = {"anna": ["vpn", "pénzügy"], "bela": ["vpn"], "dani": ["vpn"]}
van = {"anna": ["vpn", "admin"], "bela": ["vpn"], "csilla": ["vpn", "admin"]}
for nev, adat in felulvizsgal(kell, van).items():
    print(nev, adat)
```

```python solves=gy-jogok
def felulvizsgal(kell, van):
    """Felhasználó -> {"hiányzik": [...], "fölös": [...]}, csak ahol eltérés van."""
    eredmeny = {}
    for nev in sorted(set(kell).union(van)):
        szukseges = set(kell.get(nev, []))
        tenyleges = set(van.get(nev, []))
        if szukseges != tenyleges:
            eredmeny[nev] = {
                "hiányzik": sorted(szukseges.difference(tenyleges)),
                "fölös": sorted(tenyleges.difference(szukseges)),
            }
    return eredmeny


kell = {"anna": ["vpn", "pénzügy"], "bela": ["vpn"], "dani": ["vpn"]}
van = {"anna": ["vpn", "admin"], "bela": ["vpn"], "csilla": ["vpn", "admin"]}
for nev, adat in felulvizsgal(kell, van).items():
    print(nev, adat)
```

:::hint for=gy-jogok level=1
Két szint van. Kívül: kiket kell megnézni? Nem elég az egyik szótáron végigmenni, mert akkor vagy az új belépők, vagy a kilépettek kimaradnak. Belül: egy embernél két felsorolást hasonlítasz össze, és az ismétlődés nem számít. Melyik szerkezet való erre?
:::

:::hint for=gy-jogok level=2
A nevek: `set(kell).union(van)`. Egy névnél `szukseges = set(kell.get(nev, []))` és `tenyleges = set(van.get(nev, []))`; a `get` alapértéke kezeli, aki az egyikből hiányzik. Ha a két halmaz egyenlő, nincs teendő. Különben a két irányú `difference`, `sorted`-dal listává alakítva.
:::

:::solution for=gy-jogok
A nevek uniója biztosítja, hogy senki nem marad ki: a `dani` csak az elvárt, a `csilla` csak a tényleges oldalon szerepel. Egy embernél a kérdés halmazkülönbség, mindkét irányban. A `get(nev, [])` itt indokolt: aki az egyik oldalon hiányzik, annak ott valóban nincs egyetlen csoportja sem.

Tipikus hibák: (1) csak a `kell` bejárása: a kilépett munkatárs megmaradt jogai, a legveszélyesebb eset, nem derülnek ki; (2) a két irány felcserélése; (3) listák összehasonlítása `==`-vel: más sorrend vagy ismétlődés is eltérésnek látszik; (4) az eltérés nélküliek is bekerülnek, két üres listával, és elfedik a lényeget.

A `fölös` oldal a fontosabb: a legkisebb jogosultság elve szerint mindenkinek csak annyi hozzáférése legyen, amennyi a feladatához kell.
:::

:::claim id=c-leastprivilege
A legkisebb jogosultság elve szerint a rendszer a felhasználók hozzáférését a kijelölt feladatokhoz szükséges minimumra korlátozza.
:::

## Ellenőrző kérdések

:::check id=k-kulcs-felulir objective=o1
Mi lesz a `d` értéke?

```python runnable=false
d = {"web01": 73}
d["web01"] = 80
d["db01"] = 91
```

- [ ] `{"web01": 73, "web01": 80, "db01": 91}`
  Egy kulcs csak egyszer szerepelhet.
- [x] `{"web01": 80, "db01": 91}`
  A meglévő kulcs értéke lecserélődik, az új kulcs bekerül.
- [ ] Hiba, mert a `db01` még nem létezett.
  Írásnál a hiányzó kulcs létrejön; hiba csak olvasásnál van.
:::

:::solution for=k-kulcs-felulir
`{"web01": 80, "db01": 91}`.

Ugyanaz az írásmód hoz létre és ír felül. Ha számít, hogy új-e a kulcs, előbb kérdezd meg: `if "web01" in d:`.
:::

:::check id=k-in-kulcs objective=o1
A `portok = {"ssh": 22, "https": 443}` után mit ad a `443 in portok`?

- [ ] `True`
  A 443 érték, az `in` pedig a kulcsokat nézi.
- [x] `False`
  Értékhez `443 in portok.values()` kellene.
- [ ] `KeyError`
  Az `in` soha nem ad `KeyError` hibát.
:::

:::solution for=k-in-kulcs
`False`.

Ha gyakran a portszám alapján keresel, fordítsd meg a szótárt: legyen a port a kulcs, és a szolgáltatás neve az érték.
:::

:::check id=k-get-vagy-zarojel objective=o1
Egy fizetési program a `tetel` szótárból olvassa az összeget, amelynek minden tételnél kötelező szerepelnie. Melyik a jobb?

- [ ] `tetel.get("osszeg", 0)`
  A hiányzó összeg csendben 0 lesz, és rossz végösszeg készül.
- [x] `tetel["osszeg"]`
  Ha hiányzik, a program azonnal, a hiányzó kulcs nevével jelez.
- [ ] Mindegy, a kettő ugyanaz.
  Hiányzó kulcsnál egészen másképp viselkednek.
:::

:::solution for=k-get-vagy-zarojel
A `tetel["osszeg"]`.

A `get` ott jó, ahol a hiánynak van értelmes jelentése, például a „gazdátlan” csapatnál. Kötelező adatnál a hangos hiba olcsóbb, mint a csendes tévedés.
:::

:::check id=k-items objective=o2
Mit ír ki a program?

```python runnable=false
lemez = {"web01": 73, "db01": 91}
for x in lemez:
    print(x)
```

- [x] A két nevet: `web01` és `db01`.
  A `for` a szótáron a kulcsokat adja.
- [ ] A két számot: `73` és `91`.
  Ehhez `lemez.values()` kell.
- [ ] A két párt, zárójelben.
  Ehhez `lemez.items()` kell.
:::

:::solution for=k-items
A két nevet, a beszúrás sorrendjében.

Ha a név és a szám is kell: `for nev, szazalek in lemez.items():`.
:::

:::check id=k-bejaras-torles objective=o2
Egy szótárból ki kell venni a 30 percnél régebbi munkameneteket. Melyik a jó megoldás?

- [ ] `for k in d:` és benne `del d[k]`, ha a feltétel teljesül
  Az első törlés után `RuntimeError` jön.
- [x] `d = {k: v for k, v in d.items() if v <= 30}`
  Új szótár készül azokból, amelyek maradnak.
- [ ] `for k in d.keys():` és benne `del d[k]`
  A `keys()` ugyanazt a szótárt mutatja, a hiba ugyanaz.
:::

:::solution for=k-bejaras-torles
A második.

Másik jó út, ha a kulcsokat előbb listába másolod: `for k in list(d):`. Ekkor a ciklus a másolaton megy végig, a törlés pedig az eredetiből történik.
:::

:::check id=k-szamlalo objective=o3
Mi hiányzik ebből a számlálásból?

```python runnable=false
darab = {}
for kod in [200, 404, 200]:
    darab[kod] = darab[kod] + 1
```

- [ ] Semmi, a végén `{200: 2, 404: 1}` lesz.
  Az első körben még nincs 200-as kulcs.
- [x] Az első előfordulás kezelése: `darab.get(kod, 0) + 1`.
  Enélkül az első kör `KeyError: 200` hibával leáll.
- [ ] A kulcs nem lehet szám.
  Lehet, a szám hashelhető.
:::

:::solution for=k-szamlalo
Az első előfordulás kezelése.

A jobb oldal előbb olvas, és akkor a kulcs még nem létezik. A `collections.Counter` ezt magától megoldja.
:::

:::check id=k-jo-kulcs objective=o3
Azt szeretnéd tudni, **melyik napszakban** jön a legtöbb hibajegy. Mi legyen a számlálás kulcsa?

- [ ] A hibajegy azonosítója
  Az minden jegynél más, minden darabszám 1 lenne.
- [ ] A bejelentő neve
  Ez azt mondaná meg, ki jelent a legtöbbet.
- [x] A bejelentés időpontjából vett óra
  A kulcs az, ami szerint a csoportokat látni akarod.
:::

:::solution for=k-jo-kulcs
Az óra.

A kulcs a kérdés fordítása. Ugyanabból az adatból más kulccsal egészen más jelentés készül.
:::

:::check id=k-beagyazott objective=o4
Hogyan olvasod ki a `db01` első IP-címét?

```python runnable=false
leltar = {"db01": {"cimek": ["10.0.0.5", "10.0.1.5"]}}
```

- [ ] `leltar["cimek"]["db01"][0]`
  A külső szótárban a gép neve a kulcs, nem a `cimek`.
- [x] `leltar["db01"]["cimek"][0]`
  Kívülről befelé haladva: gép, mező, a lista első eleme.
- [ ] `leltar["db01"][0]`
  A `leltar["db01"]` szótár, ebben nincs 0 kulcs.
:::

:::solution for=k-beagyazott
`leltar["db01"]["cimek"][0]`.

Hosszabb láncnál írd ki a részeredményeket: `print(leltar["db01"])` megmutatja, mi az, amiből tovább kell menni.
:::

:::check id=k-kozos-rekord objective=o4
Egy leltárban minden gépnél ugyanaz az adat látszik, mindig az utolsóként beolvasott. Mi a valószínű ok?

- [ ] A kulcsok megegyeznek.
  Akkor csak egyetlen gép volna a leltárban.
- [x] A belső szótár a ciklus előtt jött létre, és minden név erre mutat.
  Egy közös szótárt írt át minden kör.
- [ ] A szótár csak az utolsó értéket jegyzi meg.
  Különböző kulcsokhoz külön érték tartozik.
:::

:::solution for=k-kozos-rekord
A közös belső szótár.

Ellenőrizni így lehet: `leltar["web01"] is leltar["db01"]`. Ha `True`, egyetlen objektumról van szó.
:::

:::check id=k-kulonbseg objective=o5
Az `elvart` azoknak az adatbázisoknak a halmaza, amelyekről mentésnek kell készülnie, a `mentett` azoké, amelyekről ma készült. Melyik adja azokat, amelyekről **nem** készült?

- [x] `elvart.difference(mentett)`
  Ami az elvártban van, de a mentettben nincs.
- [ ] `mentett.difference(elvart)`
  Ez azokat adja, amelyek mentését senki nem kérte.
- [ ] `elvart.intersection(mentett)`
  Ezek a rendben lévők.
:::

:::solution for=k-kulonbseg
`elvart.difference(mentett)`.

Mondd ki a mondatot: „ami az **elvártban** megvan, **de** a mentettben nincs”. Az első halmaz kerül előre. A másik irány is hasznos kérdés, de nem erre felel.
:::

:::check id=k-halmaz-vagy-szamlalo objective="o5 o6"
Egy naplóból azt kell megmondani, hány **különböző** felhasználó lépett be ma. Melyik a legegyszerűbb jó megoldás?

- [ ] `len(belepesek)`, ahol a `belepesek` a nevek listája
  Aki kétszer lépett be, kétszer számít.
- [x] `len(set(belepesek))`
  A halmazban minden név egyszer van.
- [ ] Rendezni a listát, és megszámolni a váltásokat
  Működik, de sokkal hosszabb, és könnyebb elrontani.
:::

:::solution for=k-halmaz-vagy-szamlalo
`len(set(belepesek))`.

Ha az is kérdés, ki hányszor lépett be, a halmaz már kevés: arra a `Counter` való, és annak a hossza egyben a különböző nevek száma is.
:::

:::check id=k-melyik-szerkezet objective=o6
Kétezer eszköz adatait tárolod, és naponta sokszor keresel leltári szám alapján, amely minden eszköznél más. Melyik illik rá legjobban?

- [ ] Tuple-ök listája, a leltári szám az első mező
  Minden kereséshez végig kell menni a listán.
- [ ] A leltári számok halmaza
  Megmondja, létezik-e, de az adatokat nem tárolja.
- [x] Szótár, amelynek kulcsa a leltári szám, értéke az eszköz rekordja
  Egy lépésben megvan, és a mezőknek nevük van.
:::

:::solution for=k-melyik-szerkezet
A rekordok szótára.

A döntést két kérdés viszi: mi alapján keresek, és ismétlődhet-e az. Ha a leltári szám ismétlődhetne, a második eszköz csendben felülírná az elsőt.
:::

## Vizsgafeladat

:::exam id=v-szoftver objective="o1 o2 o3 o5 o6" check=v_szoftver
**Melyik szoftver hol van fent?** A leltárprogram géplistát ad: soronként a gép neve, kettőspont, és vesszővel elválasztva a telepített szoftverek. A biztonsági csapat viszont szoftver szerint kérdez: ha egy termékben hibát találnak, mely gépeket kell frissíteni? Írj három függvényt:

1. `beolvas(szoveg)`: gép → szoftverek halmaza. Olyan gép is lehet, amelyen nincs semmi.
2. `szoftverenkent(gepek)`: szoftver → gépek rendezett listája.
3. `hianyos(gepek, kotelezo)`: azok a gépek, amelyekről legalább egy kötelező szoftver hiányzik; gép → a hiányzók rendezett listája.

A főprogram írja ki a szoftvereket aszerint csökkenő sorrendben, hogy hány gépen vannak fent (egyezésnél név szerint), majd a hiányos gépeket. Az ellenőrzés a három függvényt próbálja ki; a főprogram kiírását a mintamegoldáshoz hasonlítva te nézd át.
:::

:::solution for=v-szoftver
A második függvény megfordítja a szótárt: ami érték volt, kulcs lesz. Mivel egy szoftver több gépen is fent lehet, az új érték lista, vagyis ez is csoportosítás.

```python id=ex17 level=3
leltar = """pc01: openssl, putty, vedelem
pc02: vedelem
pc03: openssl
pc04:"""

def beolvas(szoveg):
    """Gép -> telepített szoftverek halmaza."""
    gepek = {}
    for sor in szoveg.split("\n"):
        nev, lista = sor.split(":", 1)
        gepek[nev.strip()] = {sz.strip() for sz in lista.split(",") if sz.strip()}
    return gepek

def szoftverenkent(gepek):
    """Szoftver -> a gépek rendezett listája."""
    eredmeny = {}
    for nev in sorted(gepek):
        for szoftver in gepek[nev]:
            eredmeny.setdefault(szoftver, []).append(nev)
    return eredmeny

def hianyos(gepek, kotelezo):
    """Gép -> a hiányzó kötelező szoftverek, csak ahol hiányzik valami."""
    hiany = {nev: sorted(set(kotelezo).difference(van)) for nev, van in gepek.items()}
    return {nev: lista for nev, lista in hiany.items() if lista}

gepek = beolvas(leltar)
for szoftver, hol in sorted(szoftverenkent(gepek).items(), key=lambda par: (-len(par[1]), par[0])):
    print(f"{szoftver:<9}{len(hol)} gépen: {', '.join(hol)}")
for nev, lista in hianyos(gepek, ["vedelem"]).items():
    print(f"{nev}: hiányzik: {', '.join(lista)}")
```

```output for=ex17
openssl  2 gépen: pc01, pc03
vedelem  2 gépen: pc01, pc02
putty    1 gépen: pc01
pc03: hiányzik: vedelem
pc04: hiányzik: vedelem
```

A `pc04` a buktató: nincs rajta semmi, a `"".split(",")` mégis egy üres szöveget ad. Szűrés nélkül egy névtelen szoftver jelenne meg a jelentésben.

Értékelési szempontok: (1) az üres gép kezelve van, és a hiányosak között szerepel; (2) a megfordításnál több gép is gyűlik egy szoftverhez, nem írja felül egyik a másikat; (3) a halmazt kiírás előtt rendezted; (4) a rendezés két szempontú; (5) a függvények nem írnak a képernyőre; (6) a kapott adatok nem változnak.
:::

:::explain for=ex17
- L1-4: Négy gép: az elsőn három szoftver, a következő kettőn egy-egy, az utolsón semmi.
- L6: Szövegből szerkezet.
- L7: A leírás a kulcsot és az értéket nevezi meg.
- L8: Üres szótár.
- L9-10: Soronként az első kettőspontnál vágunk.
- L11: Halmazértelmezés: mint a szótárértelmezés, de csak elemekkel. Az üres darabok kimaradnak.
- L12: Kész.
- L14: A megfordítás.
- L15: A leírás.
- L16: Üres szótár.
- L17: Ha a gépeket rendezve járjuk be, a listák maguktól rendezettek lesznek.
- L18-19: A gép minden szoftverénél a szoftver csoportjába kerül a gép neve.
- L20: Kész.
- L22: Az ellenőrzés.
- L23: A leírás kimondja, hogy a rendben lévők kimaradnak.
- L24: Halmazkülönbség gépenként; a `difference` irányát a kérdés dönti el.
- L25: Az üres lista hamisnak számít, ezért csak a hiányosak maradnak.
- L27-28: Egyszer olvasunk be, és darabszám szerint csökkenő, azon belül név szerinti sorrendben járjuk be a szoftvereket.
- L29: Egy szoftver, egy sor.
- L30-31: A hiányos gépek és ami hiányzik róluk.
:::

## A saját programod

:::project id=pj-monitor builds_on="P6" thread=monitor check=pj_monitor
**A szervermonitor, 7. változat.** A [6. fejezet](chapter:P6) programja minden szervert egyforma mércével mér, pedig egy adatbázisnál a 85% már vészhelyzet, egy mentésszervernél a 85% hétköznapi. A monitor mostantól tudja, melyik szerver mire való.

**Mit tudjon a program?** Ami eddig, és ezek:

- A név után kérdezze meg a **szerepkört**, utána jön a négy szám a megszokott sorrendben. A szerepkör kisbetűvel tárolódjon; ha üres, `egyéb` legyen.
- A határértékek szerepkörtől függnek: `adatbázis` esetén 70%-tól FIGYELEM, 85%-tól KRITIKUS; `mentés` esetén 90 és 95; minden más esetben a megszokott 80 és 90.
- Ha egy szerver nevét másodszor is megadják, az új adatok lépjenek a régiek helyére. A program jelezze ezt egy sorral, amelyben szerepel a `frissít` szó. A jelentésben a szerver csak egyszer legyen.
- A táblázatban elöl a KRITIKUS, utána a FIGYELEM, végül az OK szerverek álljanak; ezen belül a rosszabbik érték szerint csökkenő, egyezésnél név szerinti sorrendben.
- Az összesítés után szerepkörönként egy sor, név szerint rendezve, ebben a formában: `web: 2 szerver, FIGYELEM`. Az állapot a szerepkör legrosszabb szerveréé.
- Az átlag, a `Teendő` sor és az üres bevitel kezelése nem változik.

**Amit te döntesz el:** mi lesz a szerkezet kulcsa, és mi tartozik egy szerverhez; hol tárolod a határértékeket. Jó próbakő a tervhez: ha holnap a `levelezés` szerepkör is saját határt kap, hány sort kell átírni? Ha egynél többet, gondold át újra.
:::

:::hint for=pj-monitor level=1
Az első döntés az adat alakja. A „másodszor is megadják” követelmény elárulja, mi legyen a kulcs. Kezdd azzal, hogy a tuple helyén szótár van, és minden függvény a mező nevét használja; a jelentés ekkor még ugyanaz, mint eddig. Csak ha ez működik, jöjjön a szerepkör, aztán a határértékek, végül az összesítés. A szerepkörönkénti sorhoz ez a fejezet csoportosító mintája kell.
:::

:::hint for=pj-monitor level=2
A szerkezet: `szerverek[nev] = {"szerep": …, "lemez": …, "memoria": …}`. A határok egy szótárban: `HATAROK = {"adatbázis": (70, 85), "mentés": (90, 95)}`, az olvasásuk `HATAROK.get(szerep, ALAP_HATAR)`. A sorrendhez az állapotnak szám kell: `SULY = {"KRITIKUS": 0, "FIGYELEM": 1, "OK": 2}`, a kulcs pedig `(SULY[allapot(adat)], -rosszabbik(adat), nev)`. Csoportosítás: `setdefault(adat["szerep"], []).append(allapot(adat))`, a legrosszabb állapot ebből `min(allapotok, key=lambda a: SULY[a])`.
:::

:::solution for=pj-monitor
A szerkezet szótár a szótárban: a kulcs a név, az érték a szerver rekordja. A frissítés ettől magától működik, mert egy kulcs csak egyszer szerepelhet; csak a jelzést kell hozzátenni, egy `in` vizsgálattal az értékadás **előtt**.

A határértékek adatként, egy szótárban állnak, nem elágazásokban. Ez a döntés sokszor visszatér majd: ha egy szabály adat, új eset felvétele egy sor, és nem kell hozzá a program logikájához nyúlni. A [23. fejezettől](chapter:P10) ez a szótár egy konfigurációs fájlból jön.

Hasonlítsd össze a 6. változatoddal: hány helyen állt `szerver[1]` vagy `szerver[2]`? Ha egy ötödik adatot is fel kell venni, melyik változatban könnyebb?
:::

## Önálló program: eszköznyilvántartó

Ezzel a fejezettel lezárul a tanulási út második szakasza. Az alábbi programhoz nincs kiinduló kód, nincsenek megadott függvények, és a fejezetben sem szerepelt hasonló. Csak azt tudod, mit várnak tőle, ahogy a munkában is lenni szokott. Minden, ami kell hozzá, az első hét fejezetben megvan.

:::project id=pj-eszkozok builds_on="P4 P5 P6" check=pj_eszkozok
**Ki mit vitt el?** Egy kis IT-csapat kölcsönadható eszközeit (laptopok, kivetítők, dokkolók) eddig egy füzetben vezették. Írj programot, amely parancsokat olvas, soronként egyet, és üres sorra befejezi. A szavak között több szóköz is lehet.

| Parancs | Mit csinál? | Mit ír ki? |
| --- | --- | --- |
| `ki laptop07 Kiss Anna` | kiadja az eszközt; a név több szóból is állhat | `KIADVA laptop07: Kiss Anna` |
| ugyanez, de az eszköz már kint van | semmit nem változtat | `FOGLALT laptop07: Kiss Anna` (akinél éppen van) |
| `vissza laptop07` | visszaveszi | `VISSZA laptop07: Kiss Anna` (akinél volt) |
| ugyanez, de nincs kint | semmit nem változtat | `NINCS KINT laptop07` |
| `lista` | a kint lévő eszközök név szerint rendezve, soronként egy | `laptop07: Kiss Anna`, vagy `Minden eszköz bent van.` |
| `emberek` | kinél hány eszköz van most; a legtöbbel kezdve, egyezésnél név szerint | `Kiss Anna - 2 db`, vagy `Minden eszköz bent van.` |
| bármi más, vagy hiányos parancs (`ki Kiss`: nincs meg a név vagy az eszköz) | semmit nem változtat | olyan sor, amelyben szerepel: `Nem értem` |

Az üres sor után két sor zárja a programot: `Kiadások összesen: 5` (a sikeres kiadások száma) és `Kint maradt: 2`.

**Amit te döntesz el:** minden mást. Milyen szerkezet tárolja, mi van kint? Hogyan bontod részekre a sort és a programot? Milyen sorrendben építed fel, hogy minden lépés után legyen valami, ami már fut? A tervhez játszd végig papíron ezt a négy sort, és írd mellé, mi van a szerkezetedben mindegyik után: `ki laptop07 Kiss Anna`, `ki laptop07 Nagy Béla`, `vissza laptop07`, `lista`.
:::

:::hint for=pj-eszkozok level=1
Ha nem tudod, hol kezdd: írj olyan programot, amely csak a `ki` parancsot ismeri, minden másra annyit ír, hogy `Nem értem`, és üres sorra megáll. Futtasd le. Utána vedd fel egyesével a többit; minden új parancs egy új ág. Ami egynél több parancsban előkerül, abból lehet függvény. A mit-hol-tárolok kérdéshez nézd meg, mi alapján keres a `ki` és a `vissza`.
:::

:::hint for=pj-eszkozok level=2
Egyetlen szótár elég: eszköz → akinél van. A visszahozott eszközt a `pop` ki is veszi, és meg is mondja, kinél volt. A sor felbontása: `reszek = sor.split(maxsplit=2)`, így a név egyben marad, és a dupla szóköz sem zavar; a parancs a `reszek[0]`, és a `len(reszek)` megmutatja, hiányos-e. Az `emberek` a szótár értékeinek megszámlálása, és egy két szempontú rendezés. A kiadások számát külön gyűjtsd, mert a visszahozott eszközök már nincsenek a szótárban.
:::

:::solution for=pj-eszkozok
A döntő kérdés, hogy mi a kulcs. A `ki` és a `vissza` is eszköz alapján keres, és egy eszköz egyszerre csak egy embernél lehet, tehát az eszköz a kulcs, az ember az érték. Az „ember → eszközök listája” is működne, de ott a `vissza` parancshoz végig kellene nézni mindenkit, és semmi nem akadályozná meg, hogy egy eszköz két embernél legyen. A jó szerkezet a hibás állapotot sem engedi létrejönni.

A minta minden parancsnak külön függvényt ad, amely **visszaadja** a kiírandó sorokat. A főciklus így csak olvas, választ és kiír. A feltételek sorrendje számít: előbb azt nézi, értelmes-e a parancs, és csak utána nyúl az adathoz.

Nézd meg a saját megoldásodat ezekkel a kérdésekkel: melyik részét tudnád billentyűzet nélkül kipróbálni? Ha holnap a kiadás dátuma is kellene, mi változna? Van-e olyan sor, amelyet kétszer írtál le? És a legfontosabb: mennyit változott a terved, amíg elkészült? Ez nem hiba, így készülnek a programok.
:::

```python solves=pj-eszkozok
import collections


def kiad(kint, eszkoz, ember):
    """Kiadja az eszközt, ha bent van; a kiírandó sort adja vissza."""
    if eszkoz in kint:
        return f"FOGLALT {eszkoz}: {kint[eszkoz]}"
    kint[eszkoz] = ember
    return f"KIADVA {eszkoz}: {ember}"


def visszavesz(kint, eszkoz):
    """Visszaveszi az eszközt, ha kint van."""
    if eszkoz not in kint:
        return f"NINCS KINT {eszkoz}"
    return f"VISSZA {eszkoz}: {kint.pop(eszkoz)}"


def lista(kint):
    """A kint lévő eszközök, soronként egy."""
    if not kint:
        return "Minden eszköz bent van."
    return "\n".join([f"{eszkoz}: {kint[eszkoz]}" for eszkoz in sorted(kint)])


def emberek(kint):
    """Kinél hány eszköz van, a legtöbbel kezdve."""
    darab = collections.Counter(kint.values())
    parok = sorted(darab.items(), key=lambda par: (-par[1], par[0]))
    return "\n".join([f"{ember} - {db} db" for ember, db in parok]) or "Minden eszköz bent van."


kint = {}  # eszköz -> akinél van
kiadasok = 0

while True:
    sor = input("> ").strip()
    if not sor:
        break
    reszek = sor.split(maxsplit=2)
    parancs = reszek[0]
    if parancs == "ki" and len(reszek) == 3:
        valasz = kiad(kint, reszek[1], reszek[2].strip())
        if valasz.startswith("KIADVA"):
            kiadasok += 1
    elif parancs == "vissza" and len(reszek) == 2:
        valasz = visszavesz(kint, reszek[1])
    elif sor == "lista":
        valasz = lista(kint)
    elif sor == "emberek":
        valasz = emberek(kint)
    else:
        valasz = f"Nem értem: {sor}"
    print(valasz)

print("Kiadások összesen:", kiadasok)
print("Kint maradt:", len(kint))
```

:::summary
- A szótár kulcshoz értéket rendel. A `d[k]` hiányzó kulcsnál `KeyError`, a `d.get(k, alap)` alapértéket ad. Kötelező adathoz az első való, értelmes hiányhoz a második.
- Kulcs csak hashelhető érték lehet: szöveg, szám, vagy olyan tuple, amelynek minden eleme hashelhető. Az `in` a kulcsokat nézi.
- Bejárás: `items()` párok, `values()` értékek, magában a kulcsok. Bejárás közben ne adj hozzá és ne törölj; készíts új szótárt.
- Számlálás: `d[k] = d.get(k, 0) + 1` vagy `Counter`. Csoportosítás: `d.setdefault(k, []).append(x)`. A kulcs választása maga a kérdés.
- Egy dolog adatai: rekord, nevesített mezőkkel. Több dologé: rekordok szótára vagy listája. A belső szótárt a cikluson belül hozd létre.
- A halmaz egyedi elemeket tárol, sorrend nélkül. Elvárt és tényleges állapot összevetése: `difference` mindkét irányban. Üres halmaz: `set()`.
- Szerkezetet a kérdés alapján válassz: mi alapján keresek, számít-e a sorrend, ismétlődhet-e, és tartozik-e hozzá más adat.
- Következik a [8. fejezet](chapter:F1): hogyan működik a számítógép. A programjaid adatai eddig a memóriában éltek, és a kilépéssel elvesztek; kiderül, miért.
:::
