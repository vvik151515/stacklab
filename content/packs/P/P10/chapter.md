---
id: P10
title: "JSON, CSV és konfigurációs fájlok"
title_en: "JSON, CSV and configuration files"
standard: 2
status: complete
objectives:
  - {id: o1, text: "CSV-fájlt olvasol be és írsz ki úgy, hogy a mezőkben lévő elválasztó jel, idézőjel és ékezet ne rontsa el.", competency: python, writes: true}
  - {id: o2, text: "Adatot mentesz JSON-fájlba és olvasol vissza, és előre megmondod, mi változik meg közben.", competency: python, writes: true}
  - {id: o3, text: "Beágyazott adatban leírod az utat egy értékhez, és kezeled, ha valamelyik szint hiányzik.", competency: python, writes: true}
  - {id: o4, text: "Megkülönbözteted a hibás alakú fájlt a hibás tartalmútól, és olyan üzenetet adsz, amely megmutatja a hiba helyét.", competency: python, writes: true}
  - {id: o5, text: "A program beállításait fájlból veszed, alapértékekkel, és az elírt vagy hibás beállítást jelzed.", competency: python}
  - {id: o6, text: "Egy feladathoz fájlformátumot választasz, és megmondod, mit veszítene az adat egy másikban.", competency: python, writes: false}
  - {id: o7, text: "A saját mappádban adatot viszel át egyik formátumból a másikba, és ami nem vihető át, azt nem hagyod ki csendben.", competency: python, own_work: true}
terms: [CSV, elválasztó jel, JSON, sorosítás, beágyazott adat, adatút, hibás alak, hibás tartalom, konfigurációs fájl, TOML, JSON Lines]
exempt: {}
---

# JSON, CSV és konfigurációs fájlok

A [20. fejezet](chapter:P8) óta a programjaid fájlokból dolgoznak, és eddig mindig **te** találtad ki, hogyan nézzen ki egy sor: `web;70;85`, `Anna;Győr;12`. Ez addig jó, amíg a fájlt csak a te programod olvassa.

Most képzeld el, hogy a raktáros táblázatkezelőből küldi az adatot, a webshop egy másik programból, a főnököd pedig a kész listát Excelben szeretné megnyitni. Mindenkinek nem magyarázhatod el a saját sorformádat. Szerencsére nem is kell: erre vannak **közös megállapodások**, és ebben a fejezetben hármat ismersz meg.

- **CSV:** táblázat szövegben. Ezt érti az Excel és minden adatbázis.
- **JSON:** listák és szótárak szövegben. Így beszélgetnek egymással a programok az interneten.
- **TOML:** egy program beállításai, amelyeket ember ír és ember olvas.

Mindhárom olvasása egyetlen sor lesz. A nehezebb kérdések a többiek: *mi veszik el, amikor elmentek valamit? Hogyan találok meg egy értéket három szinttel lejjebb? Mit tegyek, ha a fájl szabályos, de butaság van benne?* A fejezet nagy része ezekről szól.

:::prereq chapter=P7
A [7. fejezetből](chapter:P7): egy dolog adatai szótárban, több dologé listában vagy másik szótárban állnak. A hiányzó kulcs `KeyError`, a `get` viszont alapértéket ad.
:::

:::prereq chapter=P8
A [20. fejezetből](chapter:P8): a fájlt a kódolásával együtt nyitjuk meg, `with` alatt, és soronként dolgozzuk fel. A hibás sort a sorszámával jelezzük.
:::

:::prereq chapter=P9
A [21. fejezetből](chapter:P9): a függvény `ValueError` kivétellel szól, ha rossz adatot kapott. Hibaüzenetnél négy kérdés jön sorban: mi történt, hol, milyen értékkel, és jó-e az az érték.
:::

:::prereq chapter=D3
A [22. fejezetből](chapter:D3): az időpont és a nap saját érték, nem szöveg. ISO-alakú szövegből a `fromisoformat` készít időpontot, vissza az `isoformat` írja ki, és a nem létező napra `ValueError` jön.
:::

## Bemelegítés

Ez a fejezet sok régi tudásra épül, ezért mielőtt új dolog jönne, nézd meg, mennyi van meg belőle. Ha valamelyik nem megy, az nem baj: a segítség megmondja, hová érdemes visszalapozni.

:::exercise id=pb-emlek objective=o3 kind=predict ladder=try check=pb_emlek recalls="P7.o4 P6.o6 F3.o2"
**Mit ad?** Futtatás nélkül írd be, mi lesz mindegyik kifejezés értéke. Ha a sor hibával állna meg, a hiba nevét írd be szövegként, például `"IndexError"`.
:::

```python starter=pb-emlek
# termek = {"nev": "lámpa", "ar": 5400, "szinek": ["fehér", "kék"]}
masodik_szin = "?"      # termek["szinek"][1]
suly = "?"              # termek["suly"]
keszlet = "?"           # termek.get("keszlet", 0)

# sor = "Kiss Anna;Fő utca 2.;"
mezok_szama = "?"       # len(sor.split(";"))

szam = "?"              # int("12,5")
bajtok_szama = "?"      # len("kör".encode("utf-8"))
```

```python solves=pb-emlek
masodik_szin = "kék"
suly = "KeyError"
keszlet = 0
mezok_szama = 3
szam = "ValueError"
bajtok_szama = 4
```

:::hint for=pb-emlek level=1
A `split` a jelek **között** darabol, a sor végén álló `;` után is van egy mező. A `len(….encode("utf-8"))` nem betűket számol, hanem bájtokat.
:::

:::hint for=pb-emlek level=2
A szótárakról és a beágyazott adatról a [7. fejezet](chapter:P7) szól, a mezőkre bontásról a [6. fejezet](chapter:P6), a betűk és a bájtok különbségéről a [10. fejezet](chapter:F3).
:::

:::solution for=pb-emlek
A `termek["szinek"]` a lista, abból az 1-es sorszámú a második elem. A `termek["suly"]` nem létező kulcs. A `get` erre az alapértéket adja.

A sor végén álló `;` után egy üres szöveg jön, ezért a mezők száma három, nem kettő. Az `int` nem fogad el tizedesvesszőt. A `kör` három betű, de az `ö` két bájton fér el, így összesen négy.

Mind a hat visszatér ebben a fejezetben. A legtöbbször az első: beágyazott adatból kivenni egy értéket.
:::

## Egy cím, amely elcsúsztatja az oszlopokat

Egy sportegyesület tagjai egy szövegfájlban vannak, `név;cím;kor` alakban. A program a [6. fejezet](chapter:P6) módszerével darabol:

```python id=ex1 level=1
with open("tagok.txt", encoding="utf-8") as f:
    for sor in f:
        mezok = sor.rstrip("\n").split(";")
        print(f"{mezok[0]} ({mezok[2]} éves), {mezok[1]}")
```

```file name=tagok.txt for=ex1
Kiss Anna;Fő utca 2.;30
Nagy Béla;Kossuth tér 4.;45
Varga Cili;Petőfi út 11.; II. emelet;27
```

```output for=ex1
Kiss Anna (30 éves), Fő utca 2.
Nagy Béla (45 éves), Kossuth tér 4.
Varga Cili ( II. emelet éves), Petőfi út 11.
```

:::explain for=ex1
- L1-2: Soronként haladunk a fájlon.
- L3: A sort a pontosvesszőknél vágjuk szét.
- L4: Név, zárójelben a kor, aztán a cím: a harmadik mező a kor, a második a cím.
:::

Varga Cili kora ` II. emelet` lett. Nézd meg a fájl harmadik sorát: a címben is van pontosvessző, ezért három helyett négy mező keletkezett, és minden utána álló adat egy hellyel arrébb csúszott.

A rosszabb hír az, hogy **nem jött hibaüzenet**. Ha a program a kort csak kiírja, senki nem veszi észre. Ha átlagot számol belőle, akkor is csak az `int` akad meg rajta, és az üzenet a számra panaszkodik, pedig a cím a hibás.

Mielőtt tovább olvasol, gondold végig: te hogyan oldanád meg? Három ötlet szokott előkerülni.

1. *Válasszunk ritkább elválasztó jelet, például `|`.* Ez csak késlelteti a bajt. Egyszer valaki azt is begépeli.
2. *Tiltsuk meg a pontosvesszőt a címekben.* Akkor az adat igazodik a programhoz, pedig fordítva kellene lennie.
3. *Jelöljük meg valahogy, hol kezdődik és hol ér véget egy mező.* Így a mezőn belül már bármi állhat.

A harmadik ötlet a jó, és ezt mások már régen megállapodásba foglalták.

## CSV: táblázat szövegben

A [[CSV]] (*comma-separated values*, vesszővel elválasztott értékek) egy táblázat szövegfájlban. Minden sor a táblázat egy sora, az oszlopokat [[elválasztó jel]] választja el. Három szabály teszi megbízhatóvá:

| Szabály | Példa a fájlban | A mező értéke |
| --- | --- | --- |
| Ha egy mezőben elválasztó jel van, a mező idézőjelbe kerül. | `"Fő u. 2., Győr"` | `Fő u. 2., Győr` |
| Ha egy mezőben idézőjel van, a mező idézőjelbe kerül, és a benne lévő idézőjel **megduplázódik**. | `"A ""Kék"" ház"` | `A "Kék" ház` |
| Idézőjelek között sorvége is állhat. | `"első⏎második"` | két sorból álló szöveg |

A szabályokat nem neked kell megírnod. A `csv` modul ismeri őket:

```python id=ex2 level=1
import csv

with open("tagok.csv", encoding="utf-8", newline="") as f:
    for mezok in csv.reader(f):
        print(mezok)
```

```file name=tagok.csv for="ex2 ex4"
nev,cim,kor
Kiss Anna,"Fő utca 2., Győr",30
Nagy Béla,"A ""Kék"" udvar 4., Pécs",45
Varga Cili,"Petőfi út 11., II. emelet",27
```

```output for=ex2
['nev', 'cim', 'kor']
['Kiss Anna', 'Fő utca 2., Győr', '30']
['Nagy Béla', 'A "Kék" udvar 4., Pécs', '45']
['Varga Cili', 'Petőfi út 11., II. emelet', '27']
```

:::explain for=ex2
- L1: A `csv` modul a Python része, nem kell külön telepíteni.
- L3: A `newline=""` a CSV-fájloknál mindig kell. Hogy miért, az írásnál látszik majd igazán.
- L4: A `csv.reader` a megnyitott fájlból mezőkre bontott sorokat ad, egyenként. Alapból vessző az elválasztó jel.
- L5: Minden sor egy lista, benne szövegek.
:::

A címekben ott a vessző, mégis három mező van mindenhol. A külső idézőjelek eltűntek, mert azok nem az adathoz tartoznak: csak azt jelölték, hol kezdődik és hol ér véget a mező. A `"Kék"` körüli idézőjelek viszont megmaradtak, egyszer.

Két dolgot érdemes még észrevenni. Az első sor nem adat, hanem a **fejléc**, az oszlopok neve. És a kor is **szöveg**: `'30'`. A CSV-ben nincsenek számok, csak betűk, amelyekből te csinálsz számot.

:::claim id=c-csv-szoveg
A `csv.reader` minden sort szövegek listájaként ad vissza. Magától semmit nem alakít számmá, hacsak külön nem kéred.
:::

:::claim id=c-csv-szabvany
A CSV-nek nincs kötelező szabványa. Az RFC 4180 azt írja le, amit a legtöbb program követ: a vesszőt, idézőjelet vagy sorvégét tartalmazó mező idézőjelbe kerül, a belső idézőjel megduplázódik.
:::

:::exercise id=pb-mezok objective=o1 kind=predict ladder=try check=pb_mezok
**Hány mező, és mi van bennük?** Egy vesszővel tagolt CSV-fájl négy sorát látod megjegyzésben. Írd be mindegyikhez a mezők **listáját** úgy, ahogy a `csv.reader` adná.
:::

```python starter=pb-mezok
# alma,120,kg
elso = []

# "körte, vilmos",890,kg
masodik = []

# szilva,,kg
harmadik = []

# "15""-os monitor",42000,db
negyedik = []
```

```python solves=pb-mezok
elso = ["alma", "120", "kg"]
masodik = ["körte, vilmos", "890", "kg"]
harmadik = ["szilva", "", "kg"]
negyedik = ['15"-os monitor', "42000", "db"]
```

:::hint for=pb-mezok level=1
Haladj jelenként, és mindig tudd, hogy éppen idézőjelek **között** vagy, vagy azokon kívül. Csak a kívül álló vessző választ el.
:::

:::hint for=pb-mezok level=2
A negyedik sorban az első idézőjel kinyitja a mezőt. A kettő egymás után nem zárja be, hanem egyetlen idézőjelet jelent. Ha a szövegben idézőjel van, Pythonban aposztrófok közé írhatod: `'15"-os monitor'`.
:::

:::solution for=pb-mezok
A harmadikban két vessző áll egymás mellett: a köztük lévő mező üres szöveg, nem hiányzó mező. Ezért ott is három elem van.

A számok mindenhol szövegek. A `"120"` és a `120` nem egyenlő, és ha ezt elfelejted, a `sum` vagy a rendezés majd emlékeztet rá.
:::

### Hogyan dönti el, melyik vessző számít?

A `csv` modult használni egyszerű. Megérteni sem nehéz, és megéri, mert ugyanezzel a gondolattal olvas minden program tagolt szöveget. A `split` egyszerre nézi az egész sort, és minden vesszőnél vág. Az értelmező ehelyett **jelenként** halad, és közben megjegyez egy dolgot: *most idézőjelek között vagyok?*

```python id=ex3 level=2
def mezok(sor):
    kesz = []
    mezo = ""
    idezve = False
    for jel in sor:
        if jel == '"':
            idezve = not idezve
        elif jel == "," and not idezve:
            kesz.append(mezo)
            mezo = ""
        else:
            mezo += jel
    kesz.append(mezo)
    return kesz


print(mezok('Pál,"Fő, 2"'))
```

```output for=ex3
['Pál', 'Fő, 2']
```

:::explain for=ex3
- L1: Egy sorból a mezők listáját adja.
- L2-3: A `kesz` a befejezett mezőket gyűjti, a `mezo` azt az egyet, amelyik éppen épül.
- L4: Ez az egyetlen dolog, amelyre emlékezni kell: idézőjelek között vagyunk-e.
- L5: Egyszerre egy jelet nézünk.
- L6-7: Az idézőjel nem adat, hanem kapcsoló. A `not` igazból hamisat, hamisból igazat csinál.
- L8-10: Ez a vessző **elválaszt**: a mező elkészült, és egy új, üres kezdődik.
- L11-12: Minden más jel a mezőhöz tartozik, az idézőjelek közötti vessző is.
- L13-14: A sor végén nincs vessző, ezért az utolsó mezőt itt kell eltenni.
- L17: Az idézőjelek között lévő vessző a címben maradt.
:::

Kövesd végig azt a részt, ahol a két vessző különválik. Előbb mindig döntsd el, melyik ágba megy a jel, és csak utána nézd meg a sort:

:::trace id=kt-idezve for=ex3 watch="jel, idezve, mezo, kesz" line=5
A `Pál` után álló vesszőnél az `idezve` hamis, ezért a név elkészül. A `Fő` után álló vesszőnél igaz, ezért az a mezőbe kerül. Ugyanaz a jel, két különböző jelentéssel, és egyetlen igaz-hamis érték dönti el, melyik érvényes.
:::

Ez a kis függvény tizennégy sor, és **nem jó**. Adj neki egy olyan sort, amelyben megduplázott idézőjel van, például `'"A ""Kék"" ház",12'`, és nézd meg, mi hiányzik az eredményből. (A példát szerkesztheted és futtathatod.) Aztán gondold végig, mit kellene még tudnia: elég hozzá az az egy jel, amelyiknél éppen tart?

Nem elég. Ha idézőjelhez ér, meg kell néznie a **következőt** is. Ha az is idézőjel, akkor egy idézőjelet kell a mezőbe írni; ha más, akkor a mező véget ért. A `csv` modul ezt is tudja, meg a mezőn belüli sorvégét is. Ezért használjuk azt, és nem a sajátunkat: nem azért, mert nem tudnánk megírni, hanem mert a ritka eseteket már kipróbálták helyettünk.

### Név szerint: DictReader

A `mezok[2]` semmit nem mond arról, mi van benne. Pedig a fájl első sorában ott állnak az oszlopok nevei. A `csv.DictReader` ezeket használja kulcsnak, és minden sorból egy szótárt ad:

```python id=ex4 level=2
import csv

with open("tagok.csv", encoding="utf-8", newline="") as f:
    tagok = list(csv.DictReader(f))

print(tagok[0])
print(sum([int(tag["kor"]) for tag in tagok]) / len(tagok))
```

```output for=ex4
{'nev': 'Kiss Anna', 'cim': 'Fő utca 2., Győr', 'kor': '30'}
34.0
```

:::explain for=ex4
- L1: Ugyanaz a modul kell.
- L3-4: A `DictReader` az első sort fejlécnek veszi, a többiből szótár lesz. A `list` mindet beolvassa, ezért a fájl bezárása után is megvannak.
- L6: Egy tag adatai, az oszlopok nevével.
- L7: Az átlagéletkor. A kor szöveg, ezért előbb `int` kell.
:::

A [7. fejezetben](chapter:P7) ezt a szerkezetet **rekordok listájának** hívtuk. Minden, amit ott tanultál, használható rajta: szűrés, rendezés, számlálás, csoportosítás.

:::exercise id=pb-kolcsonzes objective=o1 kind=program ladder=try check=pb_kolcsonzes recalls="P7.o3"
**A három legkeresettebb könyv.** Egy könyvtár minden kölcsönzést egy sorba ír a `kolcsonzesek.csv` fájlba: `datum,cim,tag`. Írd ki a három legtöbbször kivitt könyv címét és a darabszámot, a legkeresettebbel kezdve, ilyen alakban: `Egri csillagok: 3`. Ha két könyvet ugyanannyiszor vittek ki, az álljon előbb, amelyiket előbb kölcsönözték ki a fájl szerint.
:::

```python starter=pb-kolcsonzes
import csv

with open("kolcsonzesek.csv", encoding="utf-8", newline="") as f:
    kolcsonzesek = list(csv.DictReader(f))
```

```file name=kolcsonzesek.csv for=pb-kolcsonzes
datum,cim,tag
2026-09-01,Egri csillagok,Anna
2026-09-01,"Ég, föld, tenger",Béla
2026-09-02,Tüskevár,Cili
2026-09-03,Egri csillagok,Dani
2026-09-04,"Ég, föld, tenger",Anna
2026-09-04,Abigél,Béla
2026-09-05,Egri csillagok,Cili
2026-09-06,Abigél,Dani
```

```python solves=pb-kolcsonzes
import collections
import csv

with open("kolcsonzesek.csv", encoding="utf-8", newline="") as f:
    kolcsonzesek = list(csv.DictReader(f))

darab = collections.Counter([k["cim"] for k in kolcsonzesek])
for cim, db in darab.most_common(3):
    print(f"{cim}: {db}")
```

```python solves=pb-kolcsonzes alt="Szótárral és rendezéssel"
import csv

darab = {}
with open("kolcsonzesek.csv", encoding="utf-8", newline="") as f:
    for sor in csv.DictReader(f):
        darab[sor["cim"]] = darab.get(sor["cim"], 0) + 1

sorrend = sorted(darab, key=lambda cim: -darab[cim])
for cim in sorrend[:3]:
    print(f"{cim}: {darab[cim]}")
```

:::hint for=pb-kolcsonzes level=1
Bontsd ketté: előbb tudd meg minden címről, hányszor szerepel, és csak utána keresd a legnagyobbakat. A beolvasás már kész, a `kolcsonzesek` szótárak listája.
:::

:::hint for=pb-kolcsonzes level=2
A „melyikből hány” kérdésre a [7. fejezetben](chapter:P7) két eszközt is láttál: a `get` alapértékével számláló szótárt, és egy kész számlálót, amely a leggyakoribbakat is meg tudja mondani.
:::

:::solution for=pb-kolcsonzes
A CSV csak a beolvasást változtatta meg, a kérdés ugyanaz, mint a pizzáknál volt: melyikből hány. Ha a `Counter` nem jutott eszedbe, de szótárral megoldottad, az is teljes értékű megoldás. Egyforma darabszámnál mindkettő megtartja az első előfordulás sorrendjét: a `most_common` leírása ezt mondja, a `sorted` pedig az egyenlőket nem cseréli meg.

Az `Ég, föld, tenger` a próbakő. A `split(",")` ebből három mezőt csinált volna.
:::

### Amikor egy sor rövidebb vagy hosszabb

Kézzel szerkesztett táblázatokban gyakran marad ki mező. A `DictReader` ilyenkor nem áll meg. Nézd meg előbb a fájlt: Béla és Cili sora is eltér a fejléctől. Tippelj, mi lesz Bélánál a `kor` értéke, és hová kerül Cili negyedik mezője:

```python id=ex5 level=2 expect=error
import csv

with open("hianyos.csv", encoding="utf-8", newline="") as f:
    tagok = list(csv.DictReader(f))

print(tagok[1])
print(tagok[2])
print(int(tagok[1]["kor"]))
```

```file name=hianyos.csv for=ex5
nev,cim,kor
Kiss Anna,Győr,30
Nagy Béla,Pécs
Varga Cili,Eger,27,új tag
```

```output for=ex5
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'NoneType'
```

:::explain for=ex5
- L1: Kell a modul.
- L3-4: Minden sor beolvasása sikerül.
- L6: Béla sora rövidebb a fejlécnél. A hiányzó mező értéke `None`.
- L7: Cili sora hosszabb. A felesleges mezők egy listába kerülnek, és a kulcsuk `None`.
- L8: Béla korából nem lehet számot csinálni.
:::

A kiírás első két sora a két szótár: `{'nev': 'Nagy Béla', 'cim': 'Pécs', 'kor': None}` és `{'nev': 'Varga Cili', 'cim': 'Eger', 'kor': '27', None: ['új tag']}`. A harmadik `print` már megállt.

Most te jössz: a [21. fejezet](chapter:P9) programjai a hibás sorokat `except ValueError` ággal kapták el. Itt megfogná?

Nem. Az üzenet eleje `TypeError`, mert az `int` nem rossz **szöveget** kapott, hanem egyáltalán nem szöveget. Ezért CSV-nél a sor hosszát érdemes **az átalakítás előtt** megnézni, és nem a kivételre várni: `if None in sor or None in sor.values()`. Az első fele a hosszabb sort veszi észre (van `None` nevű kulcs), a második a rövidebbet (van `None` érték).

:::exercise id=pb-hianyos objective="o1 o4" kind=program ladder=try check=pb_hianyos
**Melyik sor hiányos?** A `meroallas.csv` oszlopai: `lakas,ora,allas`. Írj programot, amely összeadja a jó sorok állását, és a végén kiírja: `Összesen: 1230`. Ha egy sorban nem pontosan három mező van, vagy az állás nem egész szám, ezt írja ki: `Hibás sor: 3`, ahol a szám a sor helye **a fájlban**. A fejléc az 1. sor. Feltételezheted, hogy egyik mezőben sincs sorvége.
:::

```python starter=pb-hianyos
import csv

with open("meroallas.csv", encoding="utf-8", newline="") as f:
    for sor in csv.DictReader(f):
        print(sor)
```

```file name=meroallas.csv for=pb-hianyos
lakas,ora,allas
A1,víz,430
A2,víz
B1,"víz, hideg",800
B2,víz,nem olvasható
```

```python solves=pb-hianyos
import csv

osszes = 0
with open("meroallas.csv", encoding="utf-8", newline="") as f:
    for szam, sor in enumerate(csv.DictReader(f), start=2):
        if None in sor or None in sor.values():
            print("Hibás sor:", szam)
            continue
        try:
            osszes += int(sor["allas"])
        except ValueError:
            print("Hibás sor:", szam)
print("Összesen:", osszes)
```

```python solves=pb-hianyos alt="csv.reader"
import csv

osszes = 0
with open("meroallas.csv", encoding="utf-8", newline="") as f:
    for szam, mezok in enumerate(csv.reader(f), start=1):
        if szam == 1:
            continue
        try:
            lakas, ora, allas = mezok
            osszes += int(allas)
        except ValueError:
            print("Hibás sor:", szam)
print("Összesen:", osszes)
```

:::hint for=pb-hianyos level=1
Előbb a sorszám: a `DictReader` a fejlécet már elfogyasztotta, tehát az első szótár a fájl **második** sora. Honnan induljon az `enumerate`?
:::

:::hint for=pb-hianyos level=2
Két külön bajt kell észrevenni. A mezők számát az átalakítás előtt nézd meg, a számot pedig `try` alatt alakítsd át, ahogy a [21. fejezet](chapter:P9) soronkénti hibakezelésénél.
:::

:::solution for=pb-hianyos
A két megoldás máshol ügyes. A második azért rövidebb, mert a kicsomagolás (`lakas, ora, allas = mezok`) rossz mezőszámnál `ValueError` kivételt ad, így egyetlen ág mindkét bajt elkapja. Az első viszont névvel hivatkozik az oszlopra, ezért akkor is jó marad, ha valaki új oszlopot szúr be középre.

Az üres sorokat mindkét olvasó átugorja vagy üres listaként adja: a `DictReader` kihagyja őket, a `csv.reader` `[]` értéket ad. Ezért ha a fájlban üres sorok is lehetnek, a sorszám a `DictReader` mellett elcsúszhat. Ilyenkor az olvasó `line_num` értéke segít, amely mindig a fájl sorát mondja.
:::

:::concept id=fo-csv covers="mod:csv" title="CSV olvasása"
**Milyen problémát old meg?** Táblázatot kell átadni egy másik programnak úgy, hogy a mezőkben bármi állhat: vessző, idézőjel, sorvége. A `split` ezt nem tudja, és hibaüzenet nélkül elcsúsztatja az oszlopokat.

**Hogyan működik?** A `csv.reader(f)` soronként a mezők listáját adja, a `csv.DictReader(f)` a fejléc neveivel szótárt. Az elválasztó jelet a `delimiter=";"` állítja át. Mindkettő jelenként olvas, és tudja, mikor van idézőjelek között.

**Miről ismered fel?** Táblázatkezelőből jön vagy oda megy az adat; a kiterjesztés `.csv`; a sorok elején fejléc áll. Akkor is ez kell, ha a fájlban idézőjeleket látsz a mezők körül.

**Mire figyelj?** Minden érték **szöveg**. A megnyitáshoz kódolás és `newline=""` tartozik. A `DictReader` a rövidebb sornál `None` értéket, a hosszabbnál `None` kulcsot ad, és nem szól.
:::

### Írás, és a dupla üres sorok

Írni ugyanilyen egyszerű. A `csv.writer` magától idézőjelbe teszi, amit kell:

```python id=ex6 level=2
import csv

sorok = [("lámpa", "fehér, állítható", 5400), ('15"-os monitor', "", 42000)]
with open("arlista.csv", "w", encoding="utf-8", newline="") as f:
    iro = csv.writer(f)
    iro.writerow(["termek", "leiras", "ar"])
    for sor in sorok:
        iro.writerow(sor)

with open("arlista.csv", encoding="utf-8") as f:
    print(f.read())
```

```output for=ex6
termek,leiras,ar
lámpa,"fehér, állítható",5400
"15""-os monitor",,42000
```

:::explain for=ex6
- L1: Kell a modul.
- L3: Két termék. Az elsőnek vessző van a leírásában, a másodiknak idézőjel a nevében.
- L4: Írásra nyitjuk meg, itt is `newline=""` mellett.
- L5: Az író a megnyitott fájlhoz kapcsolódik.
- L6: A fejléc is csak egy sor.
- L7-8: Soronként egy lista vagy tuple. A számot az író alakítja szöveggé.
- L10-11: Visszaolvassuk egyszerű szövegként, hogy lássuk, mi került a lemezre.
:::

Csak az a két mező kapott idézőjelet, amelyiknek szüksége volt rá.

Most hagyd el a `newline=""` részt. Az alábbi program ugyanazt a sort kétszer írja ki, és mindkétszer megnézi a fájl **bájtjait**:

```python id=ex7 level=2
import csv
from pathlib import Path

with open("jo.csv", "w", encoding="utf-8", newline="") as f:
    csv.writer(f).writerow(["alma", 120])
with open("rossz.csv", "w", encoding="utf-8", newline="\r\n") as f:
    csv.writer(f).writerow(["alma", 120])

print(Path("jo.csv").read_bytes())
print(Path("rossz.csv").read_bytes())
```

```output for=ex7
b'alma,120\r\n'
b'alma,120\r\r\n'
```

:::explain for=ex7
- L1-2: A `Path` a bájtok megnézéséhez kell.
- L4-5: A helyes megnyitás. Az író maga teszi a sor végére a `\r\n` jeleket.
- L6-7: Így viselkedik Windowson a `newline` nélküli megnyitás: minden `\n` helyére `\r\n` kerül.
- L9: A sor végén egy `\r\n` áll, ahogy kell.
- L10: Itt `\r\r\n` lett belőle, eggyel több `\r`.
:::

Mi történt? A `csv` író `\r\n` jelet írt. A Windowson szöveges módban megnyitott fájl a `\n` helyére `\r\n` jelet tesz ([20. fejezet](chapter:P8)). Így a kettő összeadódott: `\r` és `\r\n`. A táblázatkezelő ezt két sorvégének látja, és minden sor után egy **üres sort** mutat. Ha valaha ilyen fájlt kapsz, már tudod, mit felejtett el a készítője.

:::claim id=c-newline
A `csv` modul leírása szerint a fájlt `newline=''` mellett kell megnyitni. Enélkül a mezőkben lévő sorvégék rosszul olvasódnak vissza, és ahol `\r\n` a sorvége, íráskor egy felesleges `\r` kerül a fájlba.
:::

Ha szótáraid vannak, a `DictWriter` a párja a `DictReader`-nek. Neki meg kell mondani az oszlopok sorrendjét, a fejlécet pedig külön kéréssel írja ki: `csv.DictWriter(f, fieldnames=["nev", "kor"])`, aztán `iro.writeheader()`, végül soronként `iro.writerow(szotar)`. Ha a szótárban olyan kulcs van, amely nincs az oszlopok között, `ValueError` kivétellel szól: `dict contains fields not in fieldnames: 'cim'`. Ez jó hír, mert így nem veszik el csendben egy oszlop.

:::exercise id=pb-kiiras objective=o1 kind=program ladder=try check=pb_kiiras
**Nyeremények a táblázatkezelőnek.** A `nyertesek` lista szótárakból áll. Írd ki a `nyertesek.csv` fájlba, `nev`, `varos`, `nyeremeny` oszlopokkal, ebben a sorrendben, fejléccel. Az elválasztó jel pontosvessző legyen. A sorok a nyeremény szerint csökkenő sorrendben álljanak.
:::

```python starter=pb-kiiras
nyertesek = [
    {"varos": "Győr", "nev": "Kiss Anna", "nyeremeny": 5000},
    {"varos": "Pécs; Kertváros", "nev": 'Nagy "Bumba" Béla', "nyeremeny": 20000},
    {"varos": "Eger", "nev": "Varga Cili", "nyeremeny": 8000},
]
```

```python solves=pb-kiiras
import csv

nyertesek = [
    {"varos": "Győr", "nev": "Kiss Anna", "nyeremeny": 5000},
    {"varos": "Pécs; Kertváros", "nev": 'Nagy "Bumba" Béla', "nyeremeny": 20000},
    {"varos": "Eger", "nev": "Varga Cili", "nyeremeny": 8000},
]
with open("nyertesek.csv", "w", encoding="utf-8", newline="") as f:
    iro = csv.DictWriter(f, fieldnames=["nev", "varos", "nyeremeny"], delimiter=";")
    iro.writeheader()
    for nyertes in sorted(nyertesek, key=lambda ny: -ny["nyeremeny"]):
        iro.writerow(nyertes)
```

:::hint for=pb-kiiras level=1
Három lépés: rendezés, megnyitás, írás. A rendezést a fájltól függetlenül is ki tudod próbálni, csak írasd ki a rendezett listát.
:::

:::hint for=pb-kiiras level=2
A `DictWriter` az oszlopok sorrendjét a `fieldnames` listából veszi, tehát mindegy, hogy a szótárban milyen sorrendben állnak a kulcsok. A `delimiter=";"` ugyanott adható meg.
:::

:::solution for=pb-kiiras
Nézd meg a kész fájlt egy szövegszerkesztőben is. A `Pécs; Kertváros` idézőjelbe került, mert most a pontosvessző az elválasztó jel. A vesszőre ilyenkor nem kell idézőjel.

Az oszlopok sorrendje a `fieldnames` listától függ, nem a szótártól. Ez azért hasznos, mert a fájl alakja akkor sem változik meg, ha a program más részében valaki más sorrendben tölti ki a szótárt.
:::

### A fájl, amelyet az Excel mentett

Egy magyar beállítású Excel CSV-fájljával három meglepetés szokott jönni. Mindhárom benne van ebben:

```python id=ex8 level=2 expect=error
import csv

with open("arak.csv", encoding="utf-8", newline="") as f:
    termekek = list(csv.DictReader(f, delimiter=";"))

print(termekek[0]["nev"])
```

```file name=arak.csv for="ex8 ex9 pb-excel" encoding=utf-8-sig
nev;cikkszam;ar
kábel;00417;12,5
csavar;00950;3,25
```

```output for=ex8
KeyError: 'nev'
```

:::explain for=ex8
- L1: Kell a modul.
- L3-4: Az elválasztó jel itt pontosvessző, ezért a `delimiter` kell.
- L6: Az első termék neve.
:::

`KeyError: 'nev'`. A fájlt megnyitva az első szó tisztán láthatóan `nev`. Mit tennél most?

A négy kérdés közül a harmadik segít: *milyen értékkel?* Ne azt nézd, aminek ott **kellene** lennie, hanem azt, ami ott **van**. A `print(list(termekek[0]))` ezt mutatja: `['\ufeffnev', 'cikkszam', 'ar']`. Az első kulcs elején egy láthatatlan jel áll. Ez a BOM, amellyel a [10. fejezetben](chapter:F3) már találkoztál: az Excel „CSV UTF-8” mentése teszi a fájl elejére. A javítás a kódolás neve:

```python id=ex9 level=2
import csv

with open("arak.csv", encoding="utf-8-sig", newline="") as f:
    termekek = list(csv.DictReader(f, delimiter=";"))

for termek in termekek:
    ar = float(termek["ar"].replace(",", "."))
    print(termek["nev"], termek["cikkszam"], ar * 2)
```

```output for=ex9
kábel 00417 25.0
csavar 00950 6.5
```

:::explain for=ex9
- L1: Kell a modul.
- L3-4: Az `utf-8-sig` lenyeli a BOM-ot, ha van, és nem zavarja, ha nincs.
- L6: Terméktől termékig haladunk.
- L7: A magyar Excel tizedesvesszőt ír, a `float` pontot vár. Előbb cserélünk, aztán alakítunk.
- L8: A cikkszám szöveg maradt, így a két nulla is megvan az elején.
:::

A három meglepetés tehát:

| Mit látsz? | Miért? | Mit teszel? |
| --- | --- | --- |
| minden sor egyetlen mező | a magyar Windows listaelválasztó jele `;` | `delimiter=";"` |
| `KeyError` az **első** oszlopra | BOM a fájl elején | `encoding="utf-8-sig"` |
| `ValueError: could not convert string to float: '12,5'` | tizedesvessző | `.replace(",", ".")` a `float` előtt |

A cikkszámmal vigyázz: a `00417` **nem szám**, hanem név, amely véletlenül számjegyekből áll. Ha `int` lesz belőle, `417` marad, és a raktárban ilyen cikkszám nincs. Ugyanez a helyzet a telefonszámmal, az irányítószámmal és az adóazonosítóval. A szabály egyszerű: ha nem számolsz vele, hagyd szövegnek.

:::claim id=c-excel
Az Excel CSV-mentéskor alapból vesszőt használ, de a Windows területi beállításaiban megadott listaelválasztó jel ezt felülírja. Megnyitáskor maga dönti el, milyen adat van egy oszlopban, és a szám elején álló nullákat elhagyja.
:::

:::exercise id=pb-excel objective=o1 kind=debug ladder=try check=pb_excel
**A leltár, amely nem áll össze.** A program az `arak.csv` minden termékéhez a cikkszámot és az árat írná ki, a végén pedig az árak összegét két tizedesre. Három dolog romlott el benne. Futtasd, olvasd el az üzenetet, javíts **egy** dolgot, és futtasd újra.
:::

```python starter=pb-excel
import csv

osszes = 0
with open("arak.csv", encoding="utf-8", newline="") as f:
    for sor in csv.DictReader(f):
        ar = float(sor["ar"])
        print(int(sor["cikkszam"]), ar)
        osszes += ar
print(f"Összesen: {osszes:.2f}")
```

```python solves=pb-excel
import csv

osszes = 0
with open("arak.csv", encoding="utf-8-sig", newline="") as f:
    for sor in csv.DictReader(f, delimiter=";"):
        ar = float(sor["ar"].replace(",", "."))
        print(sor["cikkszam"], ar)
        osszes += ar
print(f"Összesen: {osszes:.2f}")
```

:::hint for=pb-excel level=1
Az első üzenet `KeyError: 'ar'`. Mielőtt bármit átírnál, írasd ki a ciklus elején a teljes `sor` szótárt. Hány kulcsa van?
:::

:::hint for=pb-excel level=2
A harmadik hibához nem tartozik üzenet. Vesd össze a kiírt cikkszámokat a fájllal.
:::

:::solution for=pb-excel
Az elválasztó jel és a tizedesvessző üzenettel jelentkezett. A cikkszám nem: a `417` hihetőnek látszik, csak nem létezik. **A csendes hibát az eredeti adattal való összevetés találja meg**, nem az üzenet.

A BOM ebben a programban nem okozott hibát, mert az első oszlopot (`nev`) senki nem kérdezte. Az `utf-8-sig` mégis jobb, mert a következő módosításnál előjönne. Ha kihagytad, a program most is jól működik, de a baj ott maradt benne.
:::

:::concept id=fo-csvir covers="meth:writerow meth:writeheader" title="CSV írása"
**Milyen problémát old meg?** Az eredményt más programnak vagy táblázatkezelőnek kell átadni úgy, hogy az oszlopok a helyükön maradjanak.

**Hogyan működik?** A `csv.writer(f)` a `writerow` hívással egy sort ír, és magától idézőjelez. A `csv.DictWriter(f, fieldnames=[…])` szótárakat ír a megadott oszlopsorrendben, a fejlécet a `writeheader()` teszi ki.

**Miről ismered fel?** „Küldd át Excelben”, „töltsd be a rendszerbe”, „kell belőle táblázat”. A sorok egyformák, mindegyikben ugyanazok az adatok.

**Mire figyelj?** `newline=""` nélkül Windowson minden sor után üres sor jelenik meg. Magyar Excelhez `delimiter=";"` és `encoding="utf-8-sig"` a szokásos páros: a BOM-ról ismeri fel, hogy a szöveg UTF-8.
:::

## Amikor a táblázat már nem elég

A CSV addig jó, amíg az adat valóban táblázat: minden sornak ugyanazok az oszlopai vannak, és egy mezőben egy adat áll. Nézd meg ezt a szervert:

```text
név:       db01
felelős:   Nagy Éva, éjjel és nappal hívható
lemezek:   rendszer 100 GB, adat 2000 GB
címkék:    éles, mentett
```

Hány oszlop kellene? A lemezek száma gépenként más. Lehetne `lemez1`, `lemez2`, `lemez3` oszlop, és a legtöbb üresen állna. Vagy lehetne az összes lemez egyetlen mezőben, `rendszer:100|adat:2000` alakban, de akkor megint saját megállapodást találtál ki, amelyet senki más nem ismer.

Pythonban nem okoz gondot: szótár, benne lista, benne szótárak. Olyan formátum kell tehát, amelyik **ezt** tudja szövegként leírni.

## JSON: szerkezet szövegben

A [[JSON]] pontosan ez: listák, szótárak, szövegek, számok, igaz-hamis értékek és a „nincs” leírva szövegként. A neve a JavaScript nyelvből jön, de ma már minden nyelv érti. Ha egy weboldal adatot kér a szervertől, szinte biztosan JSON-t kap.

```python id=ex10 level=2
import json

szoveg = '{"nev": "db01", "cimkek": ["éles", "mentett"], "aktiv": true, "felelos": null}'
szerver = json.loads(szoveg)
print(type(szoveg), type(szerver))
print(szerver["cimkek"][1])
print(szerver)
```

```output for=ex10
<class 'str'> <class 'dict'>
mentett
{'nev': 'db01', 'cimkek': ['éles', 'mentett'], 'aktiv': True, 'felelos': None}
```

:::explain for=ex10
- L1: A `json` modul is a Python része.
- L3: Egyetlen hosszú **szöveg**. Kapcsos zárójel van benne, de ettől még nem szótár.
- L4: A `loads` értelmezi a szöveget, és Python-értékeket épít belőle.
- L5: Előtte `str` volt, utána `dict`.
- L6: Mostantól úgy használod, mint bármelyik szótárt.
- L7: A `true` értékből `True` lett, a `null` értékből `None`.
:::

A művelet neve onnan jön, hogy *load string*: betöltés szövegből. A párja a `dumps`: kiírás szövegbe. Azt a lépést, amikor a memóriában lévő adatból tárolható vagy elküldhető szöveg lesz, [[sorosítás]]nak hívják.

A JSON nagyon hasonlít a Pythonra, és éppen ez a veszélyes benne. Öt eltérés van, amely miatt a kézzel írt JSON hibás szokott lenni:

| Python | JSON | Megjegyzés |
| --- | --- | --- |
| `True`, `False` | `true`, `false` | kisbetűvel |
| `None` | `null` | |
| `'szöveg'` vagy `"szöveg"` | csak `"szöveg"` | aposztróf nem lehet |
| `{"a": 1, "b": 2,}` | `{"a": 1, "b": 2}` | az utolsó elem után nem állhat vessző |
| `# megjegyzés` | nincs | a JSON nem ismer megjegyzést |

:::exercise id=pb-tipusok objective=o2 kind=predict ladder=try check=pb_tipusok
**Mi lesz belőle?** A `json.loads` ezeket a szövegeket kapja. Írd be, milyen **Python-értéket** ad vissza. Ha a szöveg nem szabályos JSON, ezt írd: `"hiba"`.
:::

```python starter=pb-tipusok
a = "?"      # json.loads('[1, 2.0, "3"]')
b = "?"      # json.loads('{"kesz": false}')
c = "?"      # json.loads("{'kesz': false}")
d = "?"      # json.loads('null')
e = "?"      # json.loads('"alma"')
f = "?"      # json.loads('alma')
```

```python solves=pb-tipusok
a = [1, 2.0, "3"]
b = {"kesz": False}
c = "hiba"
d = None
e = "alma"
f = "hiba"
```

:::hint for=pb-tipusok level=1
A Python külső idézőjelei nem tartoznak a JSON-hoz. Előbb vedd le őket fejben, és azt nézd, ami marad. Szabályos az úgy, a táblázat öt sora szerint?
:::

:::hint for=pb-tipusok level=2
Az `e` és az `f` között egyetlen különbség van: a JSON-szövegen **belül** van-e idézőjel. Idézőjel nélkül csak szám, `true`, `false` és `null` állhat ott.
:::

:::solution for=pb-tipusok
Az `1` egész marad, a `2.0` tört, a `"3"` szöveg: a JSON megőrzi, melyik szám és melyik szöveg. Ez nagy különbség a CSV-hez képest, ahol mind a három szöveg volna.

Az `e` mutatja, hogy a legkülső érték nem csak szótár vagy lista lehet. A `d` pedig azt, hogy `None` rendes válasz is lehet: ettől még a beolvasás sikerült.
:::

### Kiírás, hogy ember is olvassa

```python id=ex11 level=2
import json

tag = {"nev": "Szőke Ádám", "sportok": ["úszás", "futás"], "fizetett": True}
print(json.dumps(tag))
print(json.dumps(tag, ensure_ascii=False, indent=2))
```

```output for=ex11
{"nev": "Sz\u0151ke \u00c1d\u00e1m", "sportok": ["\u00fasz\u00e1s", "fut\u00e1s"], "fizetett": true}
{
  "nev": "Szőke Ádám",
  "sportok": [
    "úszás",
    "futás"
  ],
  "fizetett": true
}
```

:::explain for=ex11
- L1: Kell a modul.
- L3: Egy tag adatai, listával és igaz-hamis értékkel.
- L4: Egyetlen sor lesz, és az ékezetek helyén `\u…` kódok állnak.
- L5: Az `indent=2` új sorokba tördel, szintenként két szóközzel. Az `ensure_ascii=False` meghagyja az ékezeteket.
:::

A `\u0151` nem hiba. Ez ugyanaz az `ő`, csak a kódpontjával leírva ([10. fejezet](chapter:F3)), és a `loads` mindkettőből ugyanazt a betűt olvassa ki. Azért ez az alapbeállítás, mert így a szöveg olyan rendszeren is átmegy, amelyik csak az angol betűket ismeri. Ha a fájlt ember is olvassa, kapcsold ki.

:::claim id=c-ascii
A `json.dumps` alapból minden nem ASCII jelet `\u…` alakban ír ki. Az `ensure_ascii=False` ezt kikapcsolja, a JSON jelentése ettől nem változik.
:::

:::exercise id=pb-ismeretlen objective=o2 kind=program ladder=try check=pb_ismeretlen recalls="D3.o5"
**Egy paraméter, amelyet még nem láttál.** Két gép ugyanazt a beállítást tárolja, de a kulcsok más sorrendben kerültek a szótárba, ezért a két fájl szövege különbözik. Így nem lehet ránézésre eldönteni, van-e valódi eltérés.

A `dumps` hivatalos leírásában ez áll: *sort_keys (bool) – If True, dictionaries will be outputted sorted by key. Default False.*

Írj egy `szabvanyos(adat)` függvényt, amely az adat JSON-szövegét adja vissza úgy, hogy egyforma adatból mindig egyforma szöveg legyen, a kulcsok sorrendjétől függetlenül. Az ékezetek maradjanak olvashatók, tördelés ne legyen.
:::

```python starter=pb-ismeretlen
import json


def szabvanyos(adat):
    return json.dumps(adat)


egyik = {"port": 8080, "nev": "főoldal"}
masik = {"nev": "főoldal", "port": 8080}
print(szabvanyos(egyik) == szabvanyos(masik))
```

```python solves=pb-ismeretlen
import json


def szabvanyos(adat):
    return json.dumps(adat, sort_keys=True, ensure_ascii=False)


egyik = {"port": 8080, "nev": "főoldal"}
masik = {"nev": "főoldal", "port": 8080}
print(szabvanyos(egyik) == szabvanyos(masik))
```

:::hint for=pb-ismeretlen level=1
A leírás megmondja, mit vár (`bool`), és mi történik, ha nem adod meg (`Default False`). Először csak ezt az egyet kapcsold be, és írasd ki a két szöveget.
:::

:::hint for=pb-ismeretlen level=2
Ismeretlen paraméternél ugyanaz a négy kérdés segít, mint a [22. fejezetben](chapter:D3) az ismeretlen műveletnél: min hívom, mit kér, mit ad, mikor lep meg. Próbáld ki egymásba ágyazott szótáron is: ott is rendez?
:::

:::solution for=pb-ismeretlen
A `sort_keys=True` minden szinten rendezi a kulcsokat. A listák sorrendjéhez nem nyúl, és ez jó, mert egy listában a sorrend is adat.

Ennek a Gitben is haszna van. Ha egy program mindig más sorrendben menti a beállításait, minden mentés hatalmas változásnak látszik. Rendezett kulcsokkal csak az a sor változik, amelyik tényleg más lett.
:::

### Fájlba és vissza

Fájlhoz a `dump` és a `load` tartozik, az `s` betű nélkül. Az egyik a megnyitott fájlba ír, a másik abból olvas:

```python id=ex12 level=2
import json
from pathlib import Path

fajl = Path("allapot.json")
if fajl.exists():
    with open(fajl, encoding="utf-8") as f:
        allapot = json.load(f)
else:
    allapot = {"inditasok": 0, "utolso": None}

allapot["inditasok"] += 1
allapot["utolso"] = "sikeres"

with open(fajl, "w", encoding="utf-8") as f:
    json.dump(allapot, f, ensure_ascii=False, indent=2)
print(allapot)
```

```file name=allapot.json for=ex12
{
  "inditasok": 4,
  "utolso": "megszakadt"
}
```

```output for=ex12
{'inditasok': 5, 'utolso': 'sikeres'}
```

:::explain for=ex12
- L1-2: A JSON mellett az útvonal is kell, hogy megnézzük, létezik-e a fájl.
- L4: A program itt tárolja, amit két futás között meg akar jegyezni.
- L5-7: Ha van korábbi állapot, azt olvassuk be. A `load` egyből szótárt ad.
- L8-9: Első indításkor még nincs fájl, ilyenkor kezdőértékek kellenek.
- L11-12: Az adat módosítása. Ez a rész semmit nem tud a fájlról.
- L14-15: Az egészet újra kiírjuk, a régi tartalom helyére.
- L16: A fájlban négy indítás állt, most öt van.
:::

Ettől a néhány sortól egy program **emlékezni** kezd. Eddig minden futás tiszta lappal indult, most folytatja, ahol abbahagyta. Beolvasás, módosítás, kiírás: ezt a három lépést a legtöbb program valahol megteszi.

Ha a mentés félbeszakad, a fájl csonka marad. Az eszköz ellene a [21. fejezet](chapter:P9) óta megvan: írj egy `allapot.uj` fájlba, és ha kész, a `replace` tegye a régi helyére.

### Ugyanaz jön vissza?

A `loads(dumps(x))` elvben visszaadja az `x` értéket. Nézd meg, mikor nem:

```python id=ex13 level=2
import json

eredeti = {"pont": (3, 4), "helyezes": {1: "Anna", 2: "Béla"}}
masolat = json.loads(json.dumps(eredeti, ensure_ascii=False))
print(masolat)
print(eredeti == masolat)
print(masolat["helyezes"].get(1), masolat["helyezes"].get("1"))
```

```output for=ex13
{'pont': [3, 4], 'helyezes': {'1': 'Anna', '2': 'Béla'}}
False
None Anna
```

:::explain for=ex13
- L1: Kell a modul.
- L3: Egy tuple, és egy szótár, amelynek egész számok a kulcsai.
- L4: Kiírjuk szövegbe, és rögtön vissza is olvassuk.
- L5: A tuple helyén lista van, a kulcsok idézőjelbe kerültek.
- L6: A kettő már nem egyenlő.
- L7: Az `1` kulcs nincs többé. A `"1"` van helyette.
:::

A JSON-ban csak egyféle felsorolás van, ezért a tuple-ből lista lesz. A kulcs pedig csak szöveg lehet, ezért az `1` kulcsból `"1"`. A második a veszélyesebb: a program elmenti az eredményt, másnap betölti, és a `helyezes[1]` `KeyError` hibát ad, pedig „tegnap még működött”.

Vannak értékek, amelyeket a JSON egyáltalán nem tud leírni. Az alábbi szótárban kettő is van. Melyikre panaszkodik az üzenet, és miért nem a másikra?

```python id=ex14 level=2 expect=error
import json
from datetime import datetime

mentes = {"mikor": datetime(2026, 3, 28, 23, 40), "fajlok": {"a.txt", "b.txt"}}
print(json.dumps(mentes))
```

```output for=ex14
TypeError: Object of type datetime is not JSON serializable
```

:::explain for=ex14
- L1-2: A JSON és az időpont.
- L4: Egy időpont és egy halmaz, vagyis két olyan érték, amelynek a JSON-ban nincs párja.
- L5: Az első ilyennél megáll.
:::

Az üzenet: `Object of type datetime is not JSON serializable`. *Serializable* az, ami sorosítható, vagyis szöveggé alakítható. A kérdés most is ugyanaz: jó az érték? Jó, csak neked kell megmondanod, **milyen alakban** kerüljön a fájlba.

:::exercise id=pb-mentheto objective=o2 kind=program ladder=try check=pb_mentheto recalls="D3.o2 P7.o5"
**Tedd menthetővé.** Írj két függvényt:

- a `szovegge(naplo)` egy szótárt kap, benne `mikor` (`datetime`) és `latogatok` (nevek halmaza), és JSON-szöveget ad;
- a `vissza(szoveg)` ebből pontosan az **eredeti** szótárt állítja elő: megint `datetime` és halmaz legyen benne.

A szövegben az időpont a szabványos ISO-alakban álljon, a nevek ábécérendben.
:::

```python starter=pb-mentheto
import json
from datetime import datetime


def szovegge(naplo):
    return json.dumps(naplo, ensure_ascii=False)


def vissza(szoveg):
    return json.loads(szoveg)


naplo = {"mikor": datetime(2026, 5, 4, 18, 30), "latogatok": {"Cili", "Anna"}}
print(szovegge(naplo))
print(vissza(szovegge(naplo)) == naplo)
```

```python solves=pb-mentheto
import json
from datetime import datetime


def szovegge(naplo):
    leirhato = {"mikor": naplo["mikor"].isoformat(), "latogatok": sorted(naplo["latogatok"])}
    return json.dumps(leirhato, ensure_ascii=False)


def vissza(szoveg):
    adat = json.loads(szoveg)
    return {"mikor": datetime.fromisoformat(adat["mikor"]), "latogatok": set(adat["latogatok"])}


naplo = {"mikor": datetime(2026, 5, 4, 18, 30), "latogatok": {"Cili", "Anna"}}
print(szovegge(naplo))
print(vissza(szovegge(naplo)) == naplo)
```

:::hint for=pb-mentheto level=1
Oldd meg külön a két értéket. Milyen JSON-párja lehet egy halmaznak? És egy időpontnak? Mindkettőre van olyan művelet, amelyet már használtál, oda és vissza is.
:::

:::hint for=pb-mentheto level=2
Az időpont szöveggé és vissza alakítása a [22. fejezetben](chapter:D3) volt, a halmaz és a lista közötti átalakítás a [7. fejezetben](chapter:P7).
:::

:::solution for=pb-mentheto
A mentés és a betöltés **pár**: amit az egyik átalakít, azt a másiknak vissza kell alakítania. A legjobb próba is ebből jön: `vissza(szovegge(x)) == x`. Ezt minden adatra kipróbálhatod, és egyetlen kiszámolt várt eredmény sem kell hozzá.

A halmaz azért megy át rendezve, mert a halmaznak nincs sorrendje. A `list(naplo["latogatok"])` is működne, csak a fájl futásról futásra más sorrendben állna.

Figyeld meg, hogy a `szovegge` **új** szótárt épít. Ha a kapott `naplo` elemeit írná át, a hívó változójában is szöveg lenne az időpont.
:::

:::claim id=c-kulcs
JSON-ban a kulcs mindig szöveg. A Python-szótár más kulcsait a `dumps` szöveggé alakítja, ezért ilyenkor `loads(dumps(x)) != x`.
:::

:::concept id=fo-json covers="mod:json" title="JSON"
**Milyen problémát old meg?** Egymásba ágyazott adatot kell fájlba tenni vagy másik programnak átadni úgy, hogy a szerkezete és a számok típusa megmaradjon.

**Hogyan működik?** `dumps`: értékből szöveg. `loads`: szövegből érték. Az `s` nélküli `dump` és `load` megnyitott fájllal dolgozik. Szótár, lista, szöveg, szám, `True`, `False` és `None` írható le, más nem.

**Miről ismered fel?** Az adat nem táblázat: van benne lista a szótárban, vagy a rekordoknak nem egyformák a mezői. Weboldalak, API-k és sok program beállításai ilyenek. A szöveg `{` vagy `[` jellel kezdődik.

**Mire figyelj?** A tuple lista lesz, a szám kulcs szöveg lesz, a halmaz és az időpont hibát ad. Az időpontot ISO-alakban, a halmazt rendezett listaként mentsd. Olvasható magyar szöveghez `ensure_ascii=False` és `encoding="utf-8"` kell.
:::

## Merre van az érték?

Egy webes szolgáltatás vagy egy leltárprogram válasza ritkán egyszintű. Itt egy kisebb, amelyben már el lehet tévedni. A [[beágyazott adat]] minden értékéhez vezet egy **út**: hol kulccsal, hol sorszámmal lépsz egy szinttel beljebb.

:::viz id=v-ut kind=jsonpath
```json
{"title": "Merre van az érték?", "name": "adat", "start": "adat", "value": {
  "telephely": "Győr",
  "szerverek": [
    {"nev": "web01", "port": 8080, "aktiv": true, "lemezek": [{"nev": "rendszer", "gb": 100}], "felelos": {"nev": "Kis Pál", "telefon": "1201"}},
    {"nev": "db01", "port": 5432, "aktiv": true, "lemezek": [{"nev": "rendszer", "gb": 100}, {"nev": "adat", "gb": 2000}], "felelos": null}
  ],
  "terheles": 0.75
}, "goals": [
  {"text": "Juss el egy értékhez, amelyhez legalább négy lépés vezet.", "met": "deep"},
  {"text": "Keress egy helyet, ahol None áll.", "met": "none"},
  {"text": "Kérdezz olyan kulcsot, amely nincs ott.", "met": "missing"},
  {"text": "Lépj be oda, ahová nem lehet: írj kulcsot, ahol sorszám kell, vagy fordítva.", "met": "type"}
]}
```

Kattints bármelyik értékre: alul megjelenik az út, és lépésenként az is, mi van ott. Utána írd át kézzel az utat, és nézd meg, meddig jut el. Az üzenetek ugyanazok, amelyeket a Python ad.
:::

Az út olvasásához egyetlen szokás kell: **minden zárójelnél kérdezd meg, mi van most a kezedben.** Ha szótár, kulcsot kér. Ha lista, sorszámot. Ha szám vagy szöveg, nincs beljebb.

| Hol tartasz? | Mi van a kezedben? | Hogyan mehetsz tovább? |
| --- | --- | --- |
| `adat` | szótár | kulccsal |
| `adat["szerverek"]` | lista | sorszámmal, vagy `for` ciklussal végig |
| `adat["szerverek"][1]` | szótár | kulccsal |
| `adat["szerverek"][1]["lemezek"]` | lista | sorszámmal |
| `adat["szerverek"][1]["lemezek"][1]` | szótár | kulccsal |
| `adat["szerverek"][1]["lemezek"][1]["gb"]` | a `2000` szám | sehogy, megérkeztél |

A hibaüzenet is ugyanerről beszél, csak a másik oldalról. A `list indices must be integers or slices, not str` azt jelenti: listánál álltál, és kulcsot adtál neki. Vagyis **kihagytál egy sorszámot**. Próbáld ki az ábrán: `adat["szerverek"]["nev"]`.

:::exercise id=pb-utak objective=o3 kind=program ladder=try check=pb_utak
**Írd le az utat.** A `rendeles` egy webshop egyik rendelése. A csillagok helyére írd be az utat mind a négy értékhez. A megoldásnak akkor is jónak kell lennie, ha a nevek, az árak és a darabszámok mások.
:::

```python starter=pb-utak
rendeles = {
    "szam": 1042,
    "vevo": {"nev": "Tóth Lili", "cim": {"varos": "Szeged", "utca": "Tisza u. 5."}},
    "tetelek": [
        {"nev": "teáskanna", "db": 1, "ar": 7200},
        {"nev": "bögre", "db": 4, "ar": 1900, "szinek": ["kék", "zöld"]},
    ],
}

varos = "*"               # a vevő városa
masodik_nev = "*"         # a második tétel neve
bogre_elso_szine = "*"    # a második tétel első színe
elso_ara = "*"            # az első tétel összesen: darab szorozva árral
```

```python solves=pb-utak
rendeles = {
    "szam": 1042,
    "vevo": {"nev": "Tóth Lili", "cim": {"varos": "Szeged", "utca": "Tisza u. 5."}},
    "tetelek": [
        {"nev": "teáskanna", "db": 1, "ar": 7200},
        {"nev": "bögre", "db": 4, "ar": 1900, "szinek": ["kék", "zöld"]},
    ],
}

varos = rendeles["vevo"]["cim"]["varos"]
masodik_nev = rendeles["tetelek"][1]["nev"]
bogre_elso_szine = rendeles["tetelek"][1]["szinek"][0]
elso_ara = rendeles["tetelek"][0]["db"] * rendeles["tetelek"][0]["ar"]
```

:::hint for=pb-utak level=1
Építsd fel lépésenként, és közben írasd ki: előbb `print(rendeles["tetelek"])`, aztán `print(rendeles["tetelek"][1])`. Minden kiírás megmondja, mi jöhet utána.
:::

:::hint for=pb-utak level=2
Az utolsóhoz két út kell, mindkettő az első tételhez vezet, csak a végén tér el. Ha hosszúnak találod, vedd ki előbb a tételt egy változóba: `elso = rendeles["tetelek"][0]`.
:::

:::solution for=pb-utak
Kövesd végig a harmadikat: `rendeles` szótár, a `["tetelek"]` után lista van a kezedben, az `[1]` után megint szótár, a `["szinek"]` után megint lista, és a `[0]` adja a szöveget. Minden lépésnél a kezedben lévő érték típusa dönti el, hogy kulcs vagy sorszám jön.

A hosszú utak nehezen olvashatók, és ha ugyanaz a kezdet többször szerepel, érdemes nevet adni neki: `elso = rendeles["tetelek"][0]`, és utána `elso["db"] * elso["ar"]`. Az eredmény ugyanaz, de a hiba esélye kisebb, mert a sorszámot csak egy helyen kell eltalálni.
:::

### Végigmenni minden szinten

Egyetlen értékhez az út elég. Ha **mindegyik** kell, minden listához egy ciklus tartozik. Az a kérdés, mennyi lemez van összesen a két szerverben:

```python id=ex15 level=2
import json

with open("telephely.json", encoding="utf-8") as f:
    adat = json.load(f)

osszes = 0
for szerver in adat["szerverek"]:
    sajat = 0
    for lemez in szerver["lemezek"]:
        sajat += lemez["gb"]
    print(szerver["nev"], sajat)
    osszes += sajat
print("Összesen:", osszes)
```

```file name=telephely.json for="ex15"
{
  "telephely": "Győr",
  "szerverek": [
    {"nev": "web01", "lemezek": [{"nev": "rendszer", "gb": 100}]},
    {"nev": "db01", "lemezek": [{"nev": "rendszer", "gb": 100}, {"nev": "adat", "gb": 2000}]}
  ]
}
```

```output for=ex15
web01 100
db01 2100
Összesen: 2200
```

:::explain for=ex15
- L1: Kell a modul.
- L3-4: A teljes fájl egyetlen szótárként érkezik.
- L6: Az egész telephely összege, ezért a külső ciklus előtt indul.
- L7: A külső lista elemei a szerverek. A `szerver` egy szótár.
- L8: Egy szerver összege, ezért minden szervernél nulláról indul.
- L9-10: A belső lista az **éppen soron lévő** szerver lemezei.
- L11: A belső ciklus után, de még a külsőn belül: egy szerver kész.
- L12: A szerver összege bekerül a nagyba.
- L13: Mindkét ciklus után jön a végösszeg.
:::

Két összegzés fut egymásban, és mindkettőnél ugyanaz a kérdés: **hol induljon nulláról?** Ha a `sajat = 0` a ciklusok elé kerülne, a `db01` 2200 GB-ot mutatna, mert a `web01` száz gigabájtját is magával vinné.

:::trace id=kt-lemez for=ex15 watch="lemez, sajat, osszes" line=8
A `sajat` kétszer indul nulláról, az `osszes` csak egyszer. Nézd meg, melyik sorban nő az egyik, és melyikben a másik.
:::

Ha a belső ciklus csak összegez, a [6. fejezet](chapter:P6) rövidebb alakja is elég: `sajat = sum([lemez["gb"] for lemez in szerver["lemezek"]])`. Olvasd belülről: vedd a szerver lemezeit, mindegyikből a `gb` értéket, és add össze. A külső ciklus így is marad.

:::exercise id=pb-tanora objective=o3 kind=program ladder=try check=pb_tanora
**Ki hány órát tart?** Egy iskola órarendje JSON-fájlban van: napok listája, naponta órák listája, minden óránál a tanár neve. Írd ki tanáronként az órák számát, a tanárok ábécérendjében: `Kis Pál: 3`.
:::

```python starter=pb-tanora
import json

with open("orarend.json", encoding="utf-8") as f:
    orarend = json.load(f)
```

```file name=orarend.json for=pb-tanora
{
  "osztaly": "9.B",
  "napok": [
    {"nap": "hétfő", "orak": [{"targy": "matek", "tanar": "Kis Pál"}, {"targy": "ének", "tanar": "Nagy Éva"}, {"targy": "fizika", "tanar": "Kis Pál"}]},
    {"nap": "kedd", "orak": []},
    {"nap": "szerda", "orak": [{"targy": "matek", "tanar": "Kis Pál"}, {"targy": "töri", "tanar": "Bán Zoé"}]}
  ]
}
```

```python solves=pb-tanora
import json

with open("orarend.json", encoding="utf-8") as f:
    orarend = json.load(f)

orak = {}
for nap in orarend["napok"]:
    for ora in nap["orak"]:
        orak[ora["tanar"]] = orak.get(ora["tanar"], 0) + 1
for tanar in sorted(orak):
    print(f"{tanar}: {orak[tanar]}")
```

:::hint for=pb-tanora level=1
Rajzold fel a szinteket: az órarendben napok, a napban órák, az órában egy tanár. Két listán kell végigmenni, tehát két ciklus kell.
:::

:::hint for=pb-tanora level=2
A számláló szótár a ciklusok **előtt** jön létre, mert az egész hétre szól. A kiírás a ciklusok után következik.
:::

:::solution for=pb-tanora
A kedd üres listája miatt nem kell külön elágazás: üres listán a ciklus egyszer sem fut le.

A számlálás ugyanaz, mint egyszintű adatnál. Csak az változott, hogy két ciklussal jutsz el ahhoz, amit számolsz. Ha elakadtál, előbb írasd ki a belső ciklusban csak a tanárt, és ha minden név megjelenik, akkor jöhet a számlálás.
:::

### Amikor egy szint hiányzik

A `db01` szervernek nincs felelőse, a `felelos` értéke `None`. Ki kellene írni minden felelős telefonszámát, és a [7. fejezet](chapter:P7) óta tudod, hogy a hiányzó adatra a `get` való:

```python id=ex16 level=2 expect=error
szerverek = [
    {"nev": "web01", "felelos": {"nev": "Kis Pál", "telefon": "1201"}},
    {"nev": "bk01"},
    {"nev": "db01", "felelos": None},
]
for szerver in szerverek:
    print(szerver["nev"], szerver.get("felelos", {}).get("telefon", "nincs"))
```

```output for=ex16
AttributeError: 'NoneType' object has no attribute 'get'
```

:::explain for=ex16
- L1-5: Három gép: az elsőnek van felelőse, a másodiknál a kulcs is hiányzik, a harmadiknál a kulcs megvan, de `None` áll mellette.
- L6-7: Két `get` egymás után: a felelős szótára, abból a telefonszám.
:::

A képernyőn ez jelent meg, mielőtt a program megállt:

```text
web01 1201
bk01 nincs
```

A második gép átment, a harmadik nem. Mi a különbség kettejük között? Próbáld megválaszolni, mielőtt tovább olvasol: mit ad a `szerver.get("felelos", {})` a `bk01`, és mit a `db01` esetén?

A `get` alapértéke csak akkor jön, ha a **kulcs hiányzik**. A `db01` szótárában a kulcs ott van, tehát a `get` a mellette álló értéket adja: `None`. A következő `.get` már ezen a `None` értéken fut, és neki ilyen művelete nincs. JSON-ban ez a két eset, a hiányzó kulcs és a `null`, állandóan keveredik, mert a küldő program dönt róla.

A megoldás az, hogy előbb megnézed, van-e mibe belépni:

```python id=ex17 level=2
szerverek = [
    {"nev": "web01", "felelos": {"nev": "Kis Pál", "telefon": "1201"}},
    {"nev": "bk01"},
    {"nev": "db01", "felelos": None},
]
for szerver in szerverek:
    felelos = szerver.get("felelos")
    if felelos is None:
        print(szerver["nev"], "nincs felelős")
    else:
        print(szerver["nev"], felelos.get("telefon", "nincs telefon"))
```

```output for=ex17
web01 1201
bk01 nincs felelős
db01 nincs felelős
```

:::explain for=ex17
- L1-5: Ugyanaz a három gép.
- L6: Egyenként vesszük őket.
- L7: Alapérték nélkül a `get` hiányzó kulcsnál is `None` értéket ad. Így a két eset eggyé válik.
- L8-9: Egyetlen vizsgálat elég mindkettőre.
- L10-11: Itt már biztosan szótár van a kezünkben, tehát lehet belőle kérdezni.
:::

Találkozni fogsz egy tömörebb alakkal is: `(szerver.get("felelos") or {}).get("telefon", "nincs")`. Szedd szét belülről:

1. `szerver.get("felelos")` a felelős szótára vagy `None`;
2. `… or {}`: ha a bal oldal `None`, az `or` a jobb oldalt adja, vagyis egy üres szótárt;
3. ezen a `.get("telefon", "nincs")` már biztosan működik.

Rövidebb, de elmos valamit: nem derül ki belőle, hogy **felelős** nincs, vagy csak **telefonszáma**. Ha a kettőre más választ kell adni, az `if` a jó.

:::exercise id=pb-ertekeles objective=o3 kind=debug ladder=try check=pb_ertekeles
**A vélemény nélküli film.** A program minden filmhez kiírja az első vélemény szövegét. Az első filmnél jó, a másodiknál megáll. A leírás szerint a `velemenyek` hiányozhat, lehet `null`, és lehet üres lista is: mindhárom esetben `(nincs vélemény)` jelenjen meg.
:::

```python starter=pb-ertekeles
filmek = [
    {"cim": "Csillagpor", "velemenyek": [{"szoveg": "Kétszer is megnéztem.", "pont": 9}]},
    {"cim": "Hosszú út", "velemenyek": []},
    {"cim": "Néma tó", "velemenyek": None},
    {"cim": "Kék óra"},
]


def elso_velemeny(film):
    return film["velemenyek"][0]["szoveg"]


for film in filmek:
    print(f"{film['cim']}: {elso_velemeny(film)}")
```

```python solves=pb-ertekeles
filmek = [
    {"cim": "Csillagpor", "velemenyek": [{"szoveg": "Kétszer is megnéztem.", "pont": 9}]},
    {"cim": "Hosszú út", "velemenyek": []},
    {"cim": "Néma tó", "velemenyek": None},
    {"cim": "Kék óra"},
]


def elso_velemeny(film):
    velemenyek = film.get("velemenyek")
    if not velemenyek:
        return "(nincs vélemény)"
    return velemenyek[0]["szoveg"]


for film in filmek:
    print(f"{film['cim']}: {elso_velemeny(film)}")
```

:::hint for=pb-ertekeles level=1
Három különböző kivétel jönne egymás után, filmenként egy. Mielőtt mindegyikre külön ágat írnál, keresd meg, mi a közös a három esetben.
:::

:::hint for=pb-ertekeles level=2
Az üres lista és a `None` feltételben egyaránt hamisnak számít. A hiányzó kulcsból a `get` csinál `None` értéket.
:::

:::solution for=pb-ertekeles
Három hiányzó eset, egyetlen feltétel: `if not velemenyek`. A `get` a hiányzó kulcsra és a `null` értékre is `None` értéket ad, az üres lista pedig a feltételben szintén hamisnak számít.

Egy `try` blokk `except (IndexError, TypeError, KeyError)` ággal is lefutna, de rosszabb volna. Ha a véleményből a `szoveg` hiányozna, azt is „nincs vélemény” üzenettel takarná el, pedig az egy hibás rekord.
:::

:::concept id=fo-ut title="Út a beágyazott adatban"
**Milyen problémát old meg?** Az adat több szinten van egymásban, és egy értékhez el kell jutni, vagy az összeset be kell járni.

**Hogyan működik?** Az [[adatút]] lépésekből áll. Szótárnál a lépés egy kulcs, listánál egy sorszám. Ha minden elem kell, az adott lista helyére egy `for` ciklus kerül. Listánként egy ciklus.

**Miről ismered fel?** A kérdésben egymásba ágyazott birtokos szerkezet van: *a második szerver első lemezének a mérete*. Olvasd elölről, és megkapod az út lépéseit: `["szerverek"][1]`, `["lemezek"][0]`, `["gb"]`.

**Mire figyelj?** Minden lépésnél tudd, mi van a kezedben. A `not str` végű üzenet kihagyott sorszámot jelent, a `'NoneType'` kezdetű azt, hogy egy szinttel feljebb nem volt adat. Egy `null` mellett a `get` alapértéke nem jön.
:::

## Hibás alak vagy hibás tartalom?

Eddig minden fájl jó volt. A valóságban a fájlt kézzel szerkesztik, félbeszakad a letöltése, vagy egy másik program ír bele mást, mint amit ígért. Kétféle baj lehet, és egészen másképp kell kezelni őket:

- [[hibás alak]]: a szöveg nem szabályos JSON, ezért **el sem lehet olvasni**. Ezt az értelmező észreveszi, és kivétellel szól.
- [[hibás tartalom]]: a szöveg szabályos, csak **nem az van benne, ami kellene**. Ezt senki nem veszi észre helyetted.

### Az alak: hová mutat az üzenet?

Valaki új címet írt egy beállításfájlba, és azóta a program nem indul:

```python id=ex18 level=3 expect=error
import json

with open("halozat.json", encoding="utf-8") as f:
    beallitas = json.load(f)
```

```file name=halozat.json for="ex18 ex19"
{
  "port": 8080,
  "cimek": ["10.0.0.5", "10.0.1.5"],
}
```

```output for=ex18
json.decoder.JSONDecodeError: Expecting property name enclosed in double quotes: line 4 column 1 (char 55)
```

:::explain for=ex18
- L1: Kell a modul.
- L3-4: A beolvasás közben áll meg, tehát nem a fájl hiányzik, hanem a szövegével van baj.
:::

Olvassuk el együtt. *Expecting property name enclosed in double quotes*: idézőjelek közé írt kulcsnevet vártam. *line 4 column 1*: a negyedik sor első jelénél. Nézd meg a fájlt: a negyedik sorban egyetlen `}` áll. Azzal mi a baj?

Azzal semmi. Az értelmező ott jelzett, ahol **nem tudta folytatni**, nem ott, ahol a hiba keletkezett. A harmadik sor végén vessző áll, és a vessző azt ígéri, hogy jön még egy kulcs. Jött helyette a `}`. A felesleges vessző tehát egy sorral feljebb van.

Ez a legfontosabb szokás az ilyen üzeneteknél: **nézd meg a jelzett helyet, aztán menj visszafelé.** A leggyakoribb üzenetek és okaik:

| Üzenet | Mit várt? | Mit keress? |
| --- | --- | --- |
| `Expecting property name enclosed in double quotes` | kulcsot | felesleges vessző az előző elem végén; aposztróf az idézőjel helyett |
| `Expecting ',' delimiter` | vesszőt vagy zárójelet | hiányzó vessző az **előző** elem után; le nem zárt lista |
| `Expecting value` a fájl közepén | értéket | `True`, `None` vagy idézőjel nélküli szöveg |
| `Expecting value: line 1 column 1` | bármit | üres fájl, vagy a tartalma egyáltalán nem JSON |
| `Extra data` | a fájl végét | két JSON egymás után ugyanabban a fájlban |
| `Unexpected UTF-8 BOM` | BOM nélküli szöveget | `encoding="utf-8-sig"` kell |

A Python újabb változatai a felesleges vesszőre már külön üzenetet adnak. A gondolatmenet ugyanaz marad.

:::exercise id=pb-negyhiba objective=o4 kind=debug ladder=try check=pb_negyhiba
**Négy hiba, egyesével.** A `szoveg` egy kávézó adatait írja le, de négy helyen nem szabályos JSON. Az üzenet mindig csak az elsőt mutatja meg. Javíts egyet, futtasd újra, és haladj így végig. A program többi részéhez ne nyúlj.
:::

```python starter=pb-negyhiba
import json

szoveg = """{
  "nev": "Kék Kávézó",
  'nyitva': True,
  "asztalok": [4, 4, 2]
  "wifi": null,
}"""
kavezo = json.loads(szoveg)
print(kavezo["nev"], sum(kavezo["asztalok"]), "szék")
```

```python solves=pb-negyhiba
import json

szoveg = """{
  "nev": "Kék Kávézó",
  "nyitva": true,
  "asztalok": [4, 4, 2],
  "wifi": null
}"""
kavezo = json.loads(szoveg)
print(kavezo["nev"], sum(kavezo["asztalok"]), "szék")
```

:::hint for=pb-negyhiba level=1
Az üzenet sorszáma a `szoveg` sorait számolja, nem a programét. Az első sora a `{`.
:::

:::hint for=pb-negyhiba level=2
A harmadik üzenet az 5. sor elejére mutat. Ott nincs hiba. Mit várt volna **előtte**?
:::

:::solution for=pb-negyhiba
Sorban: aposztróf idézőjel helyett (3. sor), `True` a `true` helyett (3. sor), hiányzó vessző a lista után (4. sor), felesleges vessző a `null` után (5. sor). Az utolsó kettőnél az üzenet a **következő** sorra mutatott.

A négyből három olyan, amelyet a Python megengedne. Ezért hibázik, aki JSON-t ír, de Pythonban gondolkodik. Ha a programod készíti a JSON-t, soha ne szövegből rakd össze: a `json.dumps` ezeket nem rontja el.
:::

A saját programodban ez az üzenet még kevés, mert nem derül ki belőle, **melyik fájlról** van szó. A `JSONDecodeError` a `ValueError` egyik fajtája, és az adatai külön is elérhetők: `lineno` a sor, `colno` a jel, `msg` a magyarázat.

```python id=ex19 level=3
import json


def betolt(fajl):
    """A JSON-fájl tartalma; hibás alaknál ValueError, a hiba helyével."""
    with open(fajl, encoding="utf-8") as f:
        szoveg = f.read()
    try:
        return json.loads(szoveg)
    except json.JSONDecodeError as hiba:
        sor = szoveg.splitlines()[hiba.lineno - 1]
        raise ValueError(f"{fajl}, {hiba.lineno}. sor ({sor}): {hiba.msg}")


try:
    betolt("halozat.json")
except ValueError as hiba:
    print(hiba)
```

```output for=ex19
halozat.json, 4. sor (}): Expecting property name enclosed in double quotes
```

:::explain for=ex19
- L1: Kell a modul.
- L4-5: A függvény vagy adatot ad, vagy kivétellel szól.
- L6-7: Előbb szövegként olvassuk be, mert a hibás sort meg akarjuk mutatni.
- L8-9: Csak az értelmezés áll a `try` alatt.
- L10: A `json` modul saját kivétele. A `ValueError` is elkapná, de ez pontosabb.
- L11: A sorok számozása egytől indul, a listáé nullától.
- L12: Három adat az üzenetben: melyik fájl, hányadik sor, mi áll ott.
- L15-18: A hívó egyszerű `ValueError` kivételt kap, a JSON részleteiről nem kell tudnia.
:::

Üres fájlnál a `splitlines()` üres listát ad, és a `[0]` megállna. Ezt is kezelni kell majd: a feladatoknál visszatérünk rá.

:::claim id=c-decode
A `json.JSONDecodeError` a `ValueError` alosztálya. A `lineno` és a `colno` azt a helyet adja meg, ahol az értelmezés elakadt.
:::

### A tartalom: szabályos, mégis rossz

Most minden vessző a helyén van. A programnak a `port` és a `max` értéke kell, egész számként:

```python id=ex20 level=3
import json

beallitas = json.loads('{"port": "8080", "max": true}')
for kulcs, ertek in beallitas.items():
    print(kulcs, repr(ertek), isinstance(ertek, int))
print(beallitas["max"] + 1)
```

```output for=ex20
port '8080' False
max True True
2
```

:::explain for=ex20
- L1: Kell a modul.
- L3: Szabályos JSON, a `loads` szó nélkül beolvassa.
- L4-5: Mindkét értéknél megkérdezzük, egész szám-e.
- L6: És számolni is tudunk vele.
:::

Az első érték szöveg: `'8080'`. A program ettől nem áll meg itt, csak később, ott, ahol számként használná, és akkor az üzenet már nem a beállításfájlról fog szólni. Ezért kell a tartalmat **beolvasás után azonnal** ellenőrizni.

A második még furcsább. A `True` a Python szerint **egész szám**, és `True + 1` értéke 2. Ennek történeti oka van, és ritkán számít, itt viszont igen: a `"max": true` átcsúszik egy `isinstance(ertek, int)` vizsgálaton. Ha a `true` nem elfogadható, külön ki kell zárni: `isinstance(ertek, int) and not isinstance(ertek, bool)`.

:::claim id=c-bool
A `bool` a Pythonban az `int` egyik altípusa, ezért az `isinstance(True, int)` igaz.
:::

:::exercise id=pb-alak objective=o4 kind=design ladder=try check=pb_alak
**Alak vagy tartalom?** Egy árlista egy eleme ilyen: `{"nev": "bögre", "ar": 1900}`. Az ár pozitív egész szám. Írd be mindegyikhez: `"alak"`, ha már a beolvasás megáll; `"tartalom"`, ha beolvasható, de az ellenőrzésnek kell megfognia; `"jó"`, ha rendben van.
:::

```python starter=pb-alak
a = "?"     # {"nev": "bögre", "ar": -1900}
b = "?"     # {"nev": "bögre", "ar": 1900,}
c = "?"     # {"nev": "bögre", "ar": "1900"}
d = "?"     # {"nev": "bögre", "ar": 1900, "megjegyzes": null}
e = "?"     # {"nev": "bögre", "ar": 1 900}
f = "?"     # [{"nev": "bögre", "ar": 1900}]
g = "?"     # {"nev": "bögre"
```

```python solves=pb-alak
a = "tartalom"     # {"nev": "bögre", "ar": -1900}
b = "alak"         # {"nev": "bögre", "ar": 1900,}
c = "tartalom"     # {"nev": "bögre", "ar": "1900"}
d = "jó"           # {"nev": "bögre", "ar": 1900, "megjegyzes": null}
e = "alak"         # {"nev": "bögre", "ar": 1 900}
f = "tartalom"     # [{"nev": "bögre", "ar": 1900}]
g = "alak"         # {"nev": "bögre"
```

:::hint for=pb-alak level=1
A kérdést mindig ugyanúgy tedd fel: ezt a szöveget a `json.loads` be tudja olvasni? Ha igen, akkor az alakja jó, bármekkora butaság áll is benne.
:::

:::hint for=pb-alak level=2
Az `f` szabályos JSON. De a program szótárt vár, és mit kap?
:::

:::solution for=pb-alak
A döntés első kérdése: be tudja-e olvasni a `json.loads`? Ha nem, az alak hibás, és ezt az értelmező jelzi. Ha igen, akkor a program elvárásaihoz kell mérni, és azt már neked kell megnézned.

A `d` azért jó, mert egy ismeretlen, de ártalmatlan mező nem hiba. Az `f` könnyen elsiklik: szabályos, minden adat jó benne, csak egy listába van csomagolva. Az `adat["ar"]` ilyenkor `list indices must be integers or slices, not str` üzenettel áll meg, és ez megtévesztő, mert az ár rendben van. Ezért az ellenőrzés első kérdése mindig a **legkülső** szint: szótár ez egyáltalán?
:::

### Az ellenőrző függvény, amely mindent elmond

A [21. fejezetben](chapter:P9) a függvény az első hibánál `ValueError` kivétellel szólt. Egy fájlnál, amelyet ember javít ki, van jobb: gyűjtsd össze **az összes** hibát, és mondd el egyszerre. Különben tíz hibánál tízszer kell elindítani a programot.

A másik fontos rész a hely. Egy JSON-fájl tartalmánál nincs értelme a sorszámnak, mert a beolvasás után az elveszett. Van viszont út: `szerverek[1].lemez`. Ezt az olvasó meg tudja keresni.

```python id=ex21 level=3
def egesz(ertek):
    return isinstance(ertek, int) and not isinstance(ertek, bool)


def hibak(adat):
    """A tartalmi hibák listája; üres lista, ha minden rendben."""
    if not isinstance(adat, dict) or not isinstance(adat.get("szerverek"), list):
        return ["szerverek: lista kell"]
    talalt = []
    for i, szerver in enumerate(adat["szerverek"]):
        hely = f"szerverek[{i}]"
        if not isinstance(szerver, dict):
            talalt.append(f"{hely}: szótár kell, ez jött: {szerver!r}")
            continue
        for kulcs in ("lemez", "memoria"):
            ertek = szerver.get(kulcs)
            if not egesz(ertek) or ertek <= 0:
                talalt.append(f"{hely}.{kulcs}: pozitív egész szám kell, ez jött: {ertek!r}")
    return talalt


adat = {"szerverek": [{"lemez": 500, "memoria": 16}, {"lemez": "sok", "memoria": True}, "db01"]}
for hiba in hibak(adat):
    print(hiba)
```

```output for=ex21
szerverek[1].lemez: pozitív egész szám kell, ez jött: 'sok'
szerverek[1].memoria: pozitív egész szám kell, ez jött: True
szerverek[2]: szótár kell, ez jött: 'db01'
```

:::explain for=ex21
- L1-2: Külön függvény, mert több helyen kell, és a `bool` kizárását könnyű elfelejteni.
- L5-6: A függvény nem kivétellel, hanem listával válaszol.
- L7-8: Kívülről befelé haladunk. Ha a legkülső szint rossz, a többit meg sem lehet nézni.
- L9: Ebbe gyűlnek az üzenetek.
- L10-11: Az `enumerate` adja a sorszámot, abból épül az út eleje.
- L12-14: Ha az elem nem szótár, a mezőit nem kérdezhetjük meg. A `continue` a következő elemre lép, a függvény tehát fut tovább.
- L15-16: A két mezőre ugyanaz a szabály, ezért ciklus. A `get` a hiányzó mezőnél `None` értéket ad, és az sem egész szám.
- L17-18: Minden üzenetben ott az út, az elvárás és a kapott érték.
- L19: Üres lista: nincs hiba.
- L22: Egy jó, egy kétszeresen hibás és egy teljesen más alakú elem.
- L23-24: Egyetlen futás, mind a három hiba látszik.
:::

Figyeld meg a feltételek sorrendjét a belső `if` sorban: `not egesz(ertek) or ertek <= 0`. Ha az érték szöveg, a bal oldal igaz, és az `or` a jobb oldalt **már nem vizsgálja**. Fordított sorrendben a `"sok" <= 0` összehasonlítás `TypeError` hibával állna meg, éppen az ellenőrző függvényben.

:::exercise id=pb-foglalas objective=o4 kind=program ladder=try check=pb_foglalas recalls="D3.o2"
**Az éttermi foglalás ellenőre.** Egy weboldal szótárakat küld. Írj egy `hibak(foglalas)` függvényt, amely a hibák listáját adja, ebben a sorrendben és pontosan ezekkel a szövegekkel:

- `nev: hiányzik`, ha nincs név, `None`, vagy csak szóközökből áll;
- `letszam: 1 és 8 közötti egész szám kell`, ha nem az;
- `nap: nem létező nap`, ha hiányzik, vagy nem év-hónap-nap alakú, létező nap (`"2026-05-04"`).

Feltételezheted, hogy a `nev` és a `nap`, ha ott van és nem `None`, akkor szöveg. Rendben lévő foglalásra üres lista jöjjön.
:::

```python starter=pb-foglalas
def hibak(foglalas):
    return []


print(hibak({"nev": "Kiss Anna", "letszam": 4, "nap": "2026-05-04"}))
print(hibak({"nev": "  ", "letszam": "4", "nap": "2026-02-30"}))
```

```python solves=pb-foglalas
from datetime import date


def hibak(foglalas):
    talalt = []
    if not (foglalas.get("nev") or "").strip():
        talalt.append("nev: hiányzik")
    letszam = foglalas.get("letszam")
    if not isinstance(letszam, int) or isinstance(letszam, bool) or not 1 <= letszam <= 8:
        talalt.append("letszam: 1 és 8 közötti egész szám kell")
    try:
        date.fromisoformat(foglalas.get("nap") or "")
    except ValueError:
        talalt.append("nap: nem létező nap")
    return talalt


print(hibak({"nev": "Kiss Anna", "letszam": 4, "nap": "2026-05-04"}))
print(hibak({"nev": "  ", "letszam": "4", "nap": "2026-02-30"}))
```

```python solves=pb-foglalas alt="Lépésenként"
from datetime import datetime


def letezo_nap(szoveg):
    if szoveg is None:
        return False
    try:
        datetime.strptime(szoveg, "%Y-%m-%d")
    except ValueError:
        return False
    return True


def hibak(foglalas):
    talalt = []
    nev = foglalas.get("nev")
    if nev is None or nev.strip() == "":
        talalt.append("nev: hiányzik")
    letszam = foglalas.get("letszam")
    if type(letszam) != int or letszam < 1 or letszam > 8:
        talalt.append("letszam: 1 és 8 közötti egész szám kell")
    if not letezo_nap(foglalas.get("nap")):
        talalt.append("nap: nem létező nap")
    return talalt


print(hibak({"nev": "Kiss Anna", "letszam": 4, "nap": "2026-05-04"}))
print(hibak({"nev": "  ", "letszam": "4", "nap": "2026-02-30"}))
```

:::hint for=pb-foglalas level=1
Három független vizsgálat, egymás után, és mindegyik ugyanabba a listába tesz. Ne `elif` legyen köztük, mert akkor az első hiba elrejtené a többit.
:::

:::hint for=pb-foglalas level=2
Azt, hogy a február 30. nem létezik, nem neked kell kiszámolnod. A [22. fejezetben](chapter:D3) volt olyan művelet, amely szövegből napot csinál, és rossz napnál szól. A hiányzó értéknél vigyázz: a `None` nem szöveg.
:::

:::solution for=pb-foglalas
A második megoldás `type(letszam) != int` alakja rögtön kizárja a `True` értéket is, mert annak a típusa `bool`. Az első `isinstance` párosa hosszabb, viszont a kettőt külön mondja ki.

A `(foglalas.get("nev") or "")` ugyanaz a fogás, mint a hiányzó felelősnél: `None` helyett egy olyan értéket ad, amelyen a következő művelet működik.
:::

:::concept id=fo-tartalom title="Alak és tartalom"
**Milyen problémát old meg?** Másoktól kapott fájlnál tudni kell, hogy a szövegét nem lehet elolvasni, vagy el lehet, csak rossz adat van benne. Más a javítása, és más, ki tud segíteni rajta.

**Hogyan működik?** Az alakot az értelmező ellenőrzi: `JSONDecodeError`, sorral és oszloppal. A tartalmat a saját függvényed, kívülről befelé: jó-e a legkülső típus, megvan-e a kulcs, jó-e a típusa, értelmes-e az értéke.

**Miről ismered fel?** Ha a hiba a `load` sorában keletkezik, az alakkal van baj. Ha jóval később, egy számolásnál, akkor a tartalom rossz, és hiányzott az ellenőrzés.

**Mire figyelj?** Az alak hibájánál a jelzett helytől **visszafelé** keress. A tartalom hibájánál az utat írd az üzenetbe, és egyszerre mutasd meg az összeset. A `True` átmegy az `isinstance(x, int)` vizsgálaton.
:::

## A program beállításai

A [22. fejezetben](chapter:D3) a szervermonitor elején ez a sor állt: `CSEND = timedelta(minutes=15)`. Ha valaki húsz percet szeretne, a programot kell átírnia. Két gépen két érték kell? Akkor két különböző program lesz belőle, és egy hibát kétszer kell kijavítani.

Az ilyen értékek helye egy külön fájl, a [[konfigurációs fájl]], röviden konfig. Ami benne van, azt **az üzemeltető** állítja. Ami a programban marad, azt a programozó. A kérdés tehát mindig ez: *ki és milyen gyakran akarja ezt átírni?*

Lehetne JSON is, és sok program úgy is csinálja. De JSON-ba nem lehet megjegyzést írni, és egy lemaradt vagy felesleges vessző megállítja a programot. Embernek készült formátum kell. Ilyen a [[TOML]]:

```python id=ex22 level=3
import tomllib

with open("figyelo.toml", "rb") as f:
    beallitas = tomllib.load(f)

print(beallitas)
print(beallitas["szerepek"]["adatbázis"]["figyelem"])
```

```file name=figyelo.toml for=ex22
# A figyelő beállításai. Módosítás után indítsd újra.
csend_perc = 20
gepek = ["web01", "db01"]

[alap]
figyelem = 80      # százalék
kritikus = 90

[szerepek."adatbázis"]
figyelem = 70
```

```output for=ex22
{'csend_perc': 20, 'gepek': ['web01', 'db01'], 'alap': {'figyelem': 80, 'kritikus': 90}, 'szerepek': {'adatbázis': {'figyelem': 70}}}
70
```

:::explain for=ex22
- L1: A `tomllib` a Python 3.11 óta része a nyelvnek.
- L3: Az `"rb"` bájtként nyitja meg a fájlt, kódolás nélkül.
- L4: Egyetlen szótár lesz belőle, ahogy a JSON-nál.
- L6-7: A `[tábla]` egy belső szótár, a pont még egy szinttel beljebb visz.
:::

A szabályok nagy részét a fájlból kiolvashatod:

| A fájlban | Mit jelent? |
| --- | --- |
| `kulcs = érték` | egy beállítás; a szöveg idézőjelben, a `true` és `false` kisbetűvel |
| `# …` | megjegyzés, a sor végéig |
| `[alap]` | innentől minden az `alap` nevű belső szótárba kerül, a következő `[…]` sorig |
| `[szerepek.web]` | szótár a szótárban: `beallitas["szerepek"]["web"]` |
| `"adatbázis"` | idézőjel kell a kulcs köré, ha nem csak angol betű, számjegy, `_` és `-` van benne |

Kettőre külön figyelj. A `csend_perc` azért áll **az első tábla előtt**, mert ami a `[alap]` sor után jön, az már az `alap` része. És a `TOML`-ban egy kulcs csak egyszer szerepelhet: ha kétszer írod le, `Cannot overwrite a value` hibát kapsz, míg a JSON-nál csendben a második győz.

Miért kell az `"rb"`? Ha elfelejted, a Python megmondja: `File must be opened in binary mode, e.g. use open('foo.toml', 'rb')`. A TOML-fájl a szabvány szerint mindig UTF-8, ezért nem kell és nem is lehet mást megadni neki. A `tomllib` maga alakítja szöveggé a bájtokat, és így nem lehet rossz kódolással megnyitni.

:::claim id=c-toml
A TOML megjegyzést is enged, a fájl kódolása mindig UTF-8. Idézőjel nélküli kulcsban csak ASCII betű, számjegy, aláhúzás és kötőjel állhat. A `tomllib` csak olvasni tud, írni nem.
:::

:::exercise id=pb-szallitas objective=o5 kind=program ladder=try check=pb_szallitas
**A szállítási díj a fájlból jön.** A webshop programjába két szám van beírva: 15 000 Ft felett ingyenes a szállítás, alatta 1 490 Ft. Alakítsd át a programot úgy, hogy mindkettő a `bolt.toml` `[szallitas]` táblájából jöjjön. A kiírás formája maradjon a mostani. Ha a kosár értéke **eléri** a határt, a szállítás már ingyenes.
:::

```python starter=pb-szallitas
kosarak = [12000, 15000, 31500]
for ertek in kosarak:
    if ertek >= 15000:
        dij = 0
    else:
        dij = 1490
    print(f"{ertek} Ft + {dij} Ft szállítás")
```

```file name=bolt.toml for=pb-szallitas
nev = "Teázó"

[szallitas]
ingyenes_felett = 20000
dij = 1790
```

```python solves=pb-szallitas
import tomllib

with open("bolt.toml", "rb") as f:
    szallitas = tomllib.load(f)["szallitas"]

kosarak = [12000, 15000, 31500]
for ertek in kosarak:
    if ertek >= szallitas["ingyenes_felett"]:
        dij = 0
    else:
        dij = szallitas["dij"]
    print(f"{ertek} Ft + {dij} Ft szállítás")
```

:::hint for=pb-szallitas level=1
Előbb csak olvasd be a fájlt, és írasd ki a szótárt. Melyik út vezet a két számhoz?
:::

:::hint for=pb-szallitas level=2
A beolvasás a ciklus **elé** való: a beállítás nem változik kosaranként. A ciklusban csak a két számot kell kicserélni.
:::

:::solution for=pb-szallitas
Mostantól a díjat az állítja, akinek dolga: egy szövegfájlban, megjegyzésekkel. A program egy sora sem változik, amikor az ár igen.

A `kosarak` lista bent maradt a programban, mert az itt csak próbaadat. Nem minden szám beállítás. Ha mindent kiteszel a fájlba, az olvashatatlan lesz, és senki nem tudja, melyikhez nyúlhat hozzá.
:::

### Alapértékek, és ami a fájlból hiányzik

Kényelmes, ha a fájlba csak az eltérést kell beírni, minden másnak van alapértéke. A [7. fejezetben](chapter:P7) ezt egyszintű szótárral már megcsináltad: másolat az alapértékekről, aztán `update`. Nézd meg, mi történik két szinttel:

```python id=ex23 level=3 expect=error
ALAP = {"csend_perc": 15, "alap": {"figyelem": 80, "kritikus": 90}}
fajlbol = {"alap": {"kritikus": 95}}

beallitas = dict(ALAP)
beallitas.update(fajlbol)
print(beallitas["csend_perc"])
print(beallitas["alap"]["figyelem"])
```

```output for=ex23
KeyError: 'figyelem'
```

:::explain for=ex23
- L1: Az alapértékek, benne egy belső szótárral.
- L2: Az üzemeltető egyetlen értéket akart átírni.
- L4-5: Másolat, majd rá a fájlból jött értékek.
- L6: Ez rendben van, 15 marad.
- L7: Ez viszont már nincs meg.
:::

A `figyelem` alapértéke eltűnt. Mielőtt tovább olvasol, írd le egy papírra, mi a `beallitas` értéke az `update` után.

`{"csend_perc": 15, "alap": {"kritikus": 95}}`. Az `update` csak a **legkülső** szinten dolgozik: az `alap` kulcs mellé az új szótár került, a régi egészében kiesett. Belső szótáraknál táblánként kell összerakni:

```python id=ex24 level=3
ALAP = {"csend_perc": 15, "alap": {"figyelem": 80, "kritikus": 90}}


def osszerak(alap, sajat):
    """Az alapértékek, a saját értékekkel felülírva, a belső szótárakban is."""
    kesz = dict(alap)
    for kulcs, ertek in sajat.items():
        if isinstance(ertek, dict) and isinstance(alap.get(kulcs), dict):
            belso = dict(alap[kulcs])
            belso.update(ertek)
            kesz[kulcs] = belso
        else:
            kesz[kulcs] = ertek
    return kesz


print(osszerak(ALAP, {"alap": {"kritikus": 95}}))
print(osszerak(ALAP, {"csend_perc": 20}))
print(ALAP)
```

```output for=ex24
{'csend_perc': 15, 'alap': {'figyelem': 80, 'kritikus': 95}}
{'csend_perc': 20, 'alap': {'figyelem': 80, 'kritikus': 90}}
{'csend_perc': 15, 'alap': {'figyelem': 80, 'kritikus': 90}}
```

:::explain for=ex24
- L1: Az alapértékek a program elején maradnak.
- L4-5: Két szótárból egy harmadik.
- L6: Másolatból indulunk, az alapértékekhez nem nyúlunk.
- L7: Csak azon megyünk végig, amit az üzemeltető megadott.
- L8: Mindkét oldalon szótár áll? Akkor nem cserélünk, hanem összerakunk.
- L9-11: Másolat a belső szótárról, rá az új értékek. A `dict(alap[kulcs])` nélkül az eredeti `ALAP` változna meg.
- L12-13: Egyszerű értéknél a saját érték érvényes.
- L14: Az új szótár a válasz.
- L17: A `figyelem` megmaradt, a `kritikus` 95 lett.
- L18: Itt a másik szint változott.
- L19: Az eredeti alapértékek érintetlenek.
:::

A `belso = dict(alap[kulcs])` sor könnyen kimarad, és a hiba napokig rejtve maradhat. Erről szól a következő feladat.

:::exercise id=pb-ketbolt objective=o5 kind=debug ladder=try check=pb_ketbolt recalls="P6.o2"
**A második bolt is olcsóbb lett.** Egy cég két boltja ugyanazt a programot használja. A győri bolt 10 százalék kedvezményt állított be, a pécsi semmit. A program mindkettőnek 10 százalékot ad. Az `ALAP` értékéhez a programban senki nem nyúl, legalábbis látszólag. Keresd meg, hol változik meg mégis, és javítsd ki a `beallitas` függvényt.
:::

```python starter=pb-ketbolt
ALAP = {"penznem": "Ft", "ar": {"kedvezmeny": 0, "kerekites": 5}}


def beallitas(sajat):
    kesz = dict(ALAP)
    for kulcs, ertek in sajat.items():
        if isinstance(ertek, dict):
            kesz[kulcs].update(ertek)
        else:
            kesz[kulcs] = ertek
    return kesz


gyor = beallitas({"ar": {"kedvezmeny": 10}})
pecs = beallitas({})
print("Győr:", gyor["ar"]["kedvezmeny"], "%")
print("Pécs:", pecs["ar"]["kedvezmeny"], "%")
```

```python solves=pb-ketbolt
ALAP = {"penznem": "Ft", "ar": {"kedvezmeny": 0, "kerekites": 5}}


def beallitas(sajat):
    kesz = dict(ALAP)
    for kulcs, ertek in sajat.items():
        if isinstance(ertek, dict):
            belso = dict(ALAP.get(kulcs, {}))
            belso.update(ertek)
            kesz[kulcs] = belso
        else:
            kesz[kulcs] = ertek
    return kesz


gyor = beallitas({"ar": {"kedvezmeny": 10}})
pecs = beallitas({})
print("Győr:", gyor["ar"]["kedvezmeny"], "%")
print("Pécs:", pecs["ar"]["kedvezmeny"], "%")
```

```python solves=pb-ketbolt alt="Előbb minden belső szótár másolata"
ALAP = {"penznem": "Ft", "ar": {"kedvezmeny": 0, "kerekites": 5}}


def beallitas(sajat):
    kesz = {}
    for kulcs, ertek in ALAP.items():
        kesz[kulcs] = dict(ertek) if isinstance(ertek, dict) else ertek
    for kulcs, ertek in sajat.items():
        if isinstance(ertek, dict):
            kesz.setdefault(kulcs, {}).update(ertek)
        else:
            kesz[kulcs] = ertek
    return kesz


gyor = beallitas({"ar": {"kedvezmeny": 10}})
pecs = beallitas({})
print("Győr:", gyor["ar"]["kedvezmeny"], "%")
print("Pécs:", pecs["ar"]["kedvezmeny"], "%")
```

:::hint for=pb-ketbolt level=1
Írasd ki az `ALAP` értékét az első hívás előtt és után. Megváltozott? Pedig a `kesz` másolat. Miről készült másolat, és miről nem?
:::

:::hint for=pb-ketbolt level=2
Két név, ugyanaz az adat: ezt a helyzetet a [6. fejezet](chapter:P6) mutatta meg listákkal. A `dict(ALAP)` a külső szótárt másolja, a benne lévő szótárak közösek maradnak.
:::

:::solution for=pb-ketbolt
A `dict(ALAP)` másolata új doboz, de a belsejében ugyanaz az `ar` szótár van. A `kesz["ar"].update(…)` ezért az `ALAP` belsejét is átírta, és a pécsi bolt már a megváltozott alapértékből indult.

A lépésenkénti nézetben (a **Lépésenként** gombbal) a két nyíl ugyanarra a szótárra mutat. A hiba azért alattomos, mert egyetlen bolttal soha nem jön elő. Ezért érdemes a próbákban **kétszer egymás után** hívni azt a függvényt, amelyik alapértékekkel dolgozik.
:::

### Az elírt beállítás

Az üzemeltető `csend_prec = 5` sort írt a fájlba. A program elindul, nem panaszkodik, és tizenöt perccel dolgozik tovább. Ez az egyik legbosszantóbb hiba, mert a fájlban ott van az érték, csak senki nem olvassa.

Az ellenszere: a program szóljon minden olyan kulcsnál, amelyet nem ismer. Hogy mik az ismert kulcsok, azt már tudja, hiszen ott vannak az alapértékek között.

:::exercise id=pb-elirt objective="o5 o4" kind=program ladder=try check=pb_elirt recalls="P7.o5"
**Szólj, ha elírták.** Írj egy `ismeretlen(alap, sajat)` függvényt, amely az üzemeltető szótárából azoknak a beállításoknak az útját adja vissza, amelyek az alapértékek között nem szerepelnek. A legkülső szinten az út a kulcs, a belső szótárakban `tábla.kulcs`. A lista ábécérendben álljon.

Az `ismeretlen({"perc": 15, "alap": {"kritikus": 90}}, {"prec": 5, "alap": {"kritkus": 95}})` válasza tehát `["alap.kritkus", "prec"]`. Ha egy egész tábla ismeretlen, elég a tábla neve. Két szintnél mélyebb szótárral nem kell foglalkoznod.
:::

```python starter=pb-elirt
def ismeretlen(alap, sajat):
    return []


ALAP = {"perc": 15, "alap": {"figyelem": 80, "kritikus": 90}}
print(ismeretlen(ALAP, {"prec": 5, "alap": {"kritkus": 95}}))
```

```python solves=pb-elirt
def ismeretlen(alap, sajat):
    utak = list(set(sajat) - set(alap))
    for kulcs in set(sajat) & set(alap):
        if isinstance(sajat[kulcs], dict) and isinstance(alap[kulcs], dict):
            for belso in set(sajat[kulcs]) - set(alap[kulcs]):
                utak.append(f"{kulcs}.{belso}")
    return sorted(utak)


ALAP = {"perc": 15, "alap": {"figyelem": 80, "kritikus": 90}}
print(ismeretlen(ALAP, {"prec": 5, "alap": {"kritkus": 95}}))
```

```python solves=pb-elirt alt="Két ciklussal"
def ismeretlen(alap, sajat):
    utak = []
    for kulcs, ertek in sajat.items():
        if kulcs not in alap:
            utak.append(kulcs)
        elif isinstance(ertek, dict) and isinstance(alap[kulcs], dict):
            for belso in ertek:
                if belso not in alap[kulcs]:
                    utak.append(f"{kulcs}.{belso}")
    return sorted(utak)


ALAP = {"perc": 15, "alap": {"figyelem": 80, "kritikus": 90}}
print(ismeretlen(ALAP, {"prec": 5, "alap": {"kritkus": 95}}))
```

:::hint for=pb-elirt level=1
Oldd meg előbb egy szinten, belső szótár nélkül: melyik kulcs van meg az egyikben, és nincs meg a másikban? Ha ez kész, ugyanezt a kérdést tedd fel minden közös táblára.
:::

:::hint for=pb-elirt level=2
„Megvan az egyikben, nincs meg a másikban”: ezt a kérdést a [7. fejezet](chapter:P7) két állapot összehasonlításánál tetted fel, egy olyan szerkezettel, amelyben minden elem egyszer szerepel.
:::

:::solution for=pb-elirt
A két megoldás ugyanaz a gondolat. A halmazos rövidebb, és szinte a kérdést írja le: *a saját kulcsok, az ismertek nélkül*. A ciklusos változatnál könnyebb közben mást is csinálni, például a típust ellenőrizni. Egyik sem jobb mindenben; ha te a másodikat írtad, nem kell átírnod.

Ha igazán segíteni akarsz, a program azt is megmondhatja, melyik ismert névhez hasonlít az elírt. Ehhez a `difflib.get_close_matches` való. Nézd meg a leírását, ha van kedved: `help(difflib.get_close_matches)`.
:::

### Ami nem való a beállításfájlba

A jelszó és a hozzáférési kulcs is beállítás, de a fájl a program mellett van, a program pedig verziókezelésben. A [15. fejezetben](chapter:O7a) láttad, mi következik ebből: ami egyszer bekerült egy commitba, az a törlése után is ott marad az előzményben.

A bevált megoldás két fájl. Az egyik a `beallitas.minta.toml`: benne minden kulcs, magyarázattal és ártalmatlan értékekkel. Ez bekerül a repóba, és aki új gépre telepít, ebből indul. A másik a valódi `beallitas.toml`, amely csak a gépen létezik, és a `.gitignore` felsorolja.

:::concept id=fo-konfig covers="mod:tomllib" title="Beállítások fájlban"
**Milyen problémát old meg?** Vannak értékek, amelyek gépenként vagy időnként változnak. Ha a programban állnak, minden változáshoz programozó kell, és minden gépen más program fut.

**Hogyan működik?** A `tomllib.load(f)` a `"rb"` módban megnyitott TOML-fájlból szótárt ad. A program az alapértékeiből indul, erre kerülnek a fájl értékei, belső szótáranként. Ami ismeretlen vagy hibás, azt indulás előtt jelzi.

**Miről ismered fel?** Olyan érték van a program elején, amelyet nem a programozó akar átírni, vagy két gépen két különböző érték kell.

**Mire figyelj?** Az `update` csak a külső szinten egyesít. Másold a belső szótárakat is, különben az alapérték változik meg. Az elírt kulcs csendben hatástalan, ha nem ellenőrzöd. Jelszó ne kerüljön verziókezelt fájlba.
:::

## Melyiket válaszd?

Három formátumot ismersz, és egy negyedik is megéri a figyelmet. Képzeld el, hogy a programod naplót ír: minden esemény egy szótár, és naponta több ezer jön. Ha egyetlen nagy JSON-lista volna, minden új eseményhez az egész fájlt be kellene olvasni és újra kiírni, mert a lista végén ott a `]`.

A [[JSON Lines]] ezt oldja meg: **soronként egy** önálló JSON, a fájl egésze viszont nem az. Új eseményhez elég a végére írni egy sort. És ha a gép írás közben leáll, legfeljebb az utolsó sor vész el:

```python id=ex25 level=3
import json

esemenyek = []
with open("belepes.jsonl", encoding="utf-8") as f:
    for szam, sor in enumerate(f, start=1):
        try:
            esemenyek.append(json.loads(sor))
        except json.JSONDecodeError:
            print("Sérült sor:", szam)

print(len(esemenyek), "ép esemény, az utolsó:", esemenyek[-1]["ki"])
```

```file name=belepes.jsonl for=ex25
{"mikor": "2026-05-04T08:01:12+02:00", "ki": "anna", "siker": true}
{"mikor": "2026-05-04T08:01:40+02:00", "ki": "béla", "siker": false}
{"mikor": "2026-05-04T08:02:03+02:00", "ki": "cili", "siker": true}
{"mikor": "2026-05-04T08:02:55+02:00", "ki": "an
```

```output for=ex25
Sérült sor: 4
3 ép esemény, az utolsó: cili
```

:::explain for=ex25
- L1: Kell a modul.
- L3: Az ép események gyűjtője.
- L4-5: Soronként olvasunk, mert minden sor külön JSON.
- L6-7: A `loads` egyetlen sort kap.
- L8-9: Egy sérült sor csak saját magát viszi el. Megmondjuk, melyik az.
- L11: Három esemény megmaradt.
:::

Ha ugyanez egyetlen nagy lista lett volna, a félbeszakadt írás után a `json.load` semmit nem adott volna vissza.

:::claim id=c-jsonl
A JSON Lines minden sorában egy önálló, érvényes JSON-érték áll. Naplófájlokhoz ajánlják, mert rekordonként feldolgozható.
:::

### Mit veszít az adat?

A választásnál a legjobb kérdés nem az, melyik a szebb, hanem az, hogy **mi veszik el**. Tedd ugyanazt a rekordot egy CSV-be, és olvasd vissza:

```python id=ex26 level=3
import csv

rekord = {"nev": "db01", "gb": 2000, "aktiv": False, "cimkek": ["éles", "mentett"], "felelos": None}
with open("proba.csv", "w", encoding="utf-8", newline="") as f:
    iro = csv.DictWriter(f, fieldnames=list(rekord))
    iro.writeheader()
    iro.writerow(rekord)

with open("proba.csv", encoding="utf-8", newline="") as f:
    vissza = list(csv.DictReader(f))[0]
for kulcs in rekord:
    print(f"{kulcs}: {rekord[kulcs]!r} -> {vissza[kulcs]!r}")
print(bool(vissza["aktiv"]))
```

```output for=ex26
nev: 'db01' -> 'db01'
gb: 2000 -> '2000'
aktiv: False -> 'False'
cimkek: ['éles', 'mentett'] -> "['éles', 'mentett']"
felelos: None -> ''
True
```

:::explain for=ex26
- L1: Kell a modul.
- L3: Öt különböző típusú érték.
- L4-7: Kiírjuk, fejléccel együtt. Hibaüzenet nem jön.
- L9-10: Visszaolvassuk az egyetlen sort.
- L11-12: Minden érték előtte és utána. A `!r` miatt látszik, melyik szöveg.
- L13: A `False` helyén a `'False'` szöveg áll, és a nem üres szöveg feltételben igaz.
:::

Nézd végig a listát: a szám szöveg lett, a `False` egy olyan szöveg, amely **igaznak** számít, a lista kiírt alakja egyetlen mezőbe került, a `None` helyén pedig üres szöveg áll, és már nem tudni, üres volt-e vagy hiányzott. Ez nem a CSV hibája. A CSV táblázat, és ez az adat nem az.

:::exercise id=pb-formatum objective=o6 kind=design ladder=try check=pb_formatum
**Hat feladat, hat döntés.** Írd be mindegyikhez, melyiket választanád: `"CSV"`, `"JSON"`, `"TOML"` vagy `"JSON Lines"`. Előbb mindig ezt a négy kérdést tedd fel: ki olvassa? Minden rekord egyforma? Ember írja kézzel? Folyamatosan nő?
:::

```python starter=pb-formatum
# A könyvelő minden hónapban megkapja a számlák listáját, és táblázatkezelőben szűr benne.
szamlak = "?"

# A mentőprogram tudja, melyik mappát mikor mentse. Az üzemeltető állítja, és oda akarja írni, miért.
mentes = "?"

# Egy játék elmenti az állást: pálya, életek, a táskában lévő tárgyak a tulajdonságaikkal.
jatek = "?"

# A beléptető kapu minden nyitást feljegyez, évekig, megállás nélkül.
kapu = "?"

# Két program egymásnak küldi a termékeket. A cipőnek mérete van, a könyvnek szerzője, mindkettőnek több képe.
termekek = "?"

# Három év napi hőmérséklete: nap, minimum, maximum. Egy adatbázisba kell betölteni.
homerseklet = "?"
```

```python solves=pb-formatum
# A könyvelő minden hónapban megkapja a számlák listáját, és táblázatkezelőben szűr benne.
szamlak = "CSV"

# A mentőprogram tudja, melyik mappát mikor mentse. Az üzemeltető állítja, és oda akarja írni, miért.
mentes = "TOML"

# Egy játék elmenti az állást: pálya, életek, a táskában lévő tárgyak a tulajdonságaikkal.
jatek = "JSON"

# A beléptető kapu minden nyitást feljegyez, évekig, megállás nélkül.
kapu = "JSON Lines"

# Két program egymásnak küldi a termékeket. A cipőnek mérete van, a könyvnek szerzője, mindkettőnek több képe.
termekek = "JSON"

# Három év napi hőmérséklete: nap, minimum, maximum. Egy adatbázisba kell betölteni.
homerseklet = "CSV"
```

:::hint for=pb-formatum level=1
Próbáld meg mindegyiket táblázatként lerajzolni. Ha minden sornak ugyanazok az oszlopai vannak, és egy cellában egy adat áll, akkor táblázat.
:::

:::hint for=pb-formatum level=2
Ha nem táblázat, a következő kérdés az, ki írja. Ha ember, aki megjegyzést is szeretne, az egyik kiesik. Ha program, akkor az dönt, egyszerre készül-e el, vagy örökké bővül.
:::

:::solution for=pb-formatum
- **Számlák, hőmérséklet:** egyforma sorok, egy cellában egy adat, és a fogadó program táblázatot vár. CSV.
- **Mentés:** ember állítja, és meg akarja indokolni. A JSON-ba nem írhatna megjegyzést. TOML.
- **Játékállás:** program írja, program olvassa, egymásba ágyazott, és mindig az egész cserélődik. JSON.
- **Kapu:** a rekordok végtelen sora. Egy lista soha nem érne véget. JSON Lines.
- **Termékek:** nem egyforma mezők, listák a rekordban. JSON.

A való életben nem mindig te választasz, mert a másik fél formátuma adott. Akkor is érdemes feltenni a négy kérdést: abból derül ki, **mi fog elveszni** az átalakításnál.
:::

:::alternatives id=alt-formatum
| Formátum | Mikor jó? | Mit veszítesz vele? | Mivel olvasod? |
| --- | --- | --- | --- |
| CSV | egyforma sorok, táblázatkezelő, adatbázis | a típusokat, a `None` értéket, a beágyazást | `csv.DictReader` |
| JSON | beágyazott adat, két program között | a megjegyzést, a tuple-t, a nem szöveg kulcsot, az időpont típusát | `json.load` |
| JSON Lines | napló, folyamatosan érkező rekordok | az egészben olvasható szerkezetet | soronként `json.loads` |
| TOML | beállítás, amelyet ember ír | nem tud `None` értéket, és a Python alapból csak olvasni tudja | `tomllib.load` |
| saját sorforma | egy kis fájl, amelyet csak a te programod olvas | mindenki mást | `split`, soronkénti ellenőrzéssel |
:::

## Két beolvasás, mindkettő jó. Meddig?

A [20. fejezetben](chapter:P8) kezdett kérdés most is megéri: két program ugyanazt írja ki, melyiket tartanád meg? Mindkettő egy bolt napi bevételét adja össze:

```python id=exszam level=3
import csv

osszes = 0
with open("napi.csv", encoding="utf-8", newline="") as f:
    sorok = list(csv.reader(f, delimiter=";"))
for mezok in sorok[1:]:
    osszes += int(mezok[2]) * int(mezok[3])
print("Bevétel:", osszes)
```

```file name=napi.csv for="exszam exnev"
ido;termek;db;ar
08:12;kifli;10;90
08:15;kakaó;2;420
09:40;kifli;4;90
```

```output for=exszam
Bevétel: 2100
```

:::explain for=exszam
- L1: Kell a modul.
- L3: Az összeg a ciklus előtt indul.
- L4-5: Minden sor egyszerre, mezők listájaként.
- L6: Az első sor a fejléc, ezért a másodiktól indulunk.
- L7: A harmadik mező a darabszám, a negyedik az ár.
- L8: Végül az összeg jelenik meg.
:::

```python id=exnev level=3
import csv

osszes = 0
with open("napi.csv", encoding="utf-8", newline="") as f:
    for sor in csv.DictReader(f, delimiter=";"):
        osszes += int(sor["db"]) * int(sor["ar"])
print("Bevétel:", osszes)
```

```output for=exnev
Bevétel: 2100
```

:::explain for=exnev
- L1: Kell a modul.
- L3: Az összeg a ciklus előtt indul.
- L4-5: A fejlécet a `DictReader` magától feldolgozza.
- L6: A két mezőt a nevükön kérjük.
- L7: Ugyanaz az összeg.
:::

:::compare id=ke-oszlop of="exszam exnev" names="Sorszámmal | Névvel"
Mielőtt választasz, képzeld el, hogy a pénztárgép új változata a `termek` után egy `vonalkod` oszlopot is ír. Mit tesz a két program?

- **Átlátható** B: A `sor["db"]` elmondja, mit szoroz. A `mezok[2]` értelméhez meg kell nyitni a fájlt, és számolni nullától.
- **Karbantartható** B: Ha az oszlopok sorrendje változik, a másodikhoz nem kell nyúlni. Az elsőben minden sorszámot át kell írni, és egyet sem szabad kihagyni.
- **Bővíthető** B: Egy új oszlop használata a másodikban egy név. Az elsőben ki kell számolni a helyét.
- **Hatékony** A: Megmértük: százezer sornál az első 0,03, a második 0,09 másodperc alatt végez, mert minden sorból szótárt épít. Egy napi fájlnál ezt nem lehet észrevenni.
- **Megbízható** B: Új oszlopnál az első a vonalkódot szorozza meg a darabszámmal, és **hibaüzenet nélkül** kiír egy óriási bevételt. A második jól számol, vagy ha átnevezték az oszlopot, `KeyError` kivétellel megáll.

A megbízhatóság itt mindent eldönt. Egy rossz szám, amely jónak látszik, többe kerül, mint egy program, amelyik megáll. Az első alaknak akkor van helye, ha a fájlnak nincs fejléce, vagy ha tényleg sok millió sort kell olvasni.
:::

## A gyakorlatban

:::practice id=pr-vesszo kind=sysadmin
**Az utolsó vessző.** Egy szerver három hónapja hibátlanul fut. Éjszaka újraindul egy frissítés miatt, és a szolgáltatás nem jön vissza. Az ok egy beállításfájl, amelyet két hete szerkesztett valaki, és felesleges vesszőt hagyott benne. A szolgáltatás csak **induláskor** olvassa a fájlt, ezért két hétig semmi nem látszott. Szokj hozzá, hogy mentés után azonnal ellenőrzöd az alakot. JSON-nál ehhez program sem kell: a `python -m json.tool beallitas.json` kiírja rendezett formában, vagy megmutatja a hiba helyét.
:::

```terminal id=t1 level=3 start=konfig
> python -m json.tool halozat.json
Expecting property name enclosed in double quotes: line 4 column 1 (char 55)
> python -m json.tool jo.json
{
    "port": 8080,
    "cimek": [
        "10.0.0.5"
    ]
}
```

:::explain for=t1
- L1-2: A hibás fájlnál ugyanazt az üzenetet kapod, mint a programodban.
- L3-9: Jó fájlnál rendezett, tördelt formában jelenik meg a tartalma. A fájl nem változik.
:::

:::practice id=pr-genek kind=enterprise
**A gének, amelyekből dátum lett.** A `SEPT2` és a `MARCH1` emberi gének neve volt. Az Excel megnyitáskor dátumnak nézte őket, és `2-Sep`, `1-Mar` lett belőlük. Egy 2016-os vizsgálat szerint a vezető folyóiratok génlistát is közlő cikkeinek körülbelül az ötödében volt ilyen hiba. Végül a géneket nevezték át: 2019 óta `SEPTIN2` és `MARCHF1` a nevük. A tanulság nem az, hogy az Excel rossz, hanem az, hogy a CSV-ben nincs típus, ezért **minden megnyitó program találgat**. Ha egy oszlop azonosító, ne nyisd meg és mentsd el kézzel útközben, és az átadás után vesd össze néhány sorát az eredetivel.
:::

:::claim id=c-genek
Egy 2016-os vizsgálat szerint a kiegészítő Excel-génlistát tartalmazó cikkek nagyjából egyötödében voltak hibásan átalakított génnevek. A hivatalos génnyilvántartás szerint a `SEPT2` és a `MARCH1` neve 2019-ben változott meg.
:::

:::misconception id=m-split
**Tévhit:** A CSV beolvasásához elég a `split(",")`. **Valójában:** csak addig, amíg egyetlen mezőben sincs vessző, idézőjel vagy sorvége. **Miért fontos:** az első ilyen mezőnél az oszlopok elcsúsznak, és ezt semmi nem jelzi.
:::

:::misconception id=m-ervenyes
**Tévhit:** Ha a `json.load` hiba nélkül lefutott, az adat jó. **Valójában:** csak az alakja jó. A hiányzó kulcs, a szövegként érkező szám és a mínusz ötszáz forintos ár ettől még benne lehet. **Miért fontos:** a hiba később, egészen máshol jelentkezik, vagy soha.
:::

:::misconception id=m-szotar
**Tévhit:** A JSON egy Python-szótár. **Valójában:** a JSON szöveg. Szótár akkor lesz belőle, amikor beolvastad. **Miért fontos:** a `szoveg["nev"]` ezért ad `string indices must be integers, not 'str'` hibát: kimaradt a `loads`.
:::

:::misconception id=m-korkor
**Tévhit:** Amit elmentek és visszatöltök, az ugyanaz marad. **Valójában:** a CSV minden típust elveszít, a JSON a tuple-t, a nem szöveg kulcsot és az időpontot. **Miért fontos:** a program az első futáskor jól működik, a másodiknál, a visszatöltött adattal, már nem. Próbáld ki mindig az oda-vissza utat is.
:::

## Feladatok

:::worked id=mo-leltar
**A feladat** Egy iskola eszközleltára Excelben készült, és `leltar.csv` néven mentették el. Az új leltárprogram JSON-t vár, **termenként** csoportosítva. A táblázatot évekig többen szerkesztették, tehát nem biztos, hogy minden sora jó.

**Terv** Először megnyitom a fájlt egy szövegszerkesztőben, és kérdéseket teszek fel. Kódot még nem írok.

1. *Milyen a fájl alakja?* Pontosvessző választ el, tehát magyar Excel mentette. Akkor valószínűleg BOM is van az elején. `utf-8-sig`, `delimiter=";"`.
2. *Mi lesz egy sorból?* Egy eszköz: neve, darabszáma, a beszerzés napja. A terem nem az eszköz része, hanem az, ami szerint csoportosítok.
3. *Milyen típusú az egyes érték?* A darabszám szám, mert összegezni fogom. A nap dátum, de JSON-ba ISO-szövegként kerül. A terem **szöveg marad**: a `012` terem nem a 12-es.
4. *Mi lehet rossz egy sorban?* Kevesebb mező, nem szám a darabszám, nem létező nap. Mindegyik csak azt az egy sort érinti.

Kézzel is megcsinálom az első terem eredményét, hogy legyen mihez hasonlítani: a `012` teremben 1 projektor és 24 szék van, összesen 25 darab.

A program három részből fog állni: egy függvény **egy sort** alakít át, vagy szól; a ciklus gyűjti a jókat, és számozza a rosszakat; a végén mentés, és rögtön visszaolvasás.

**Megvalósítás**

```python id=ex27 level=3
import csv
import json
from datetime import date


def eszkoz(sor):
    """(terem, az eszköz adatai) egy táblázatsorból; hibás sornál ValueError, az okkal."""
    if None in sor or None in sor.values():
        raise ValueError("nem négy mezőből áll")
    if not sor["db"].isdecimal():
        raise ValueError(f"nem darabszám: {sor['db']}")
    try:
        nap = date.fromisoformat(sor["beszerzes"])
    except ValueError:
        raise ValueError(f"nem létező nap: {sor['beszerzes']}")
    return sor["terem"], {"nev": sor["eszkoz"], "db": int(sor["db"]), "beszerzes": nap.isoformat()}


# beolvasás: a jó sorok termenként, a rosszak a képernyőre
termek = {}
with open("leltar.csv", encoding="utf-8-sig", newline="") as f:
    for szam, sor in enumerate(csv.DictReader(f, delimiter=";"), start=2):
        try:
            terem, adat = eszkoz(sor)
        except ValueError as hiba:
            print(f"Kimaradt, {szam}. sor: {hiba}")
            continue
        termek.setdefault(terem, []).append(adat)

# mentés
with open("leltar.json", "w", encoding="utf-8") as f:
    json.dump(termek, f, ensure_ascii=False, indent=2)

# ellenőrzés: ugyanaz jön vissza?
with open("leltar.json", encoding="utf-8") as f:
    vissza = json.load(f)
for terem, eszkozok in vissza.items():
    print(f"{terem}: {sum([e['db'] for e in eszkozok])} db")
print("Ugyanaz jött vissza:", vissza == termek)
```

```output for=ex27
Kimaradt, 4. sor: nem darabszám: sok
Kimaradt, 6. sor: nem négy mezőből áll
Kimaradt, 7. sor: nem létező nap: 2023-02-30
012: 25 db
103: 30 db
Ugyanaz jött vissza: True
```

**Ellenőrzés** A `012` teremben 25 darab van, ahogy kézzel számoltam, és a nulla is megvan az elején. A három kimaradt sor megjelent, mindegyik az okával. Az utolsó sor azt bizonyítja, hogy a mentett fájlból tényleg ugyanaz jön vissza: szándékosan csak olyan értékeket tettem bele, amelyeket a JSON is ismer. Ha a `nap` maradt volna `date`, a mentés `TypeError` hibával állt volna meg.

Marad egy kérdés, amelyre a program nem tud válaszolni: a kimaradt sorokkal valakinek foglalkoznia kell. Ezért jelennek meg, és ezért van a sorszám a fájl szerint, hogy az Excelben is meg lehessen keresni.
:::

```file name=leltar.csv for=ex27 encoding=utf-8-sig
terem;eszkoz;db;beszerzes
012;projektor;1;2021-09-01
012;szék;24;2015-08-20
103;"asztal; kihajtható";sok;2015-08-20
103;szék;30;2015-08-20
103;tábla;1
tornaterem;labda;12;2023-02-30
```

:::explain for=ex27
- L1-3: Táblázat, JSON és dátum.
- L6-7: Minden szabály, amely egyetlen sorra vonatkozik, itt van.
- L8-9: A mezők száma az első kérdés, mert a többi vizsgálat már feltételezi, hogy van érték.
- L10-11: A darabszámot átalakítás előtt nézzük meg, hogy a saját mondatunk jelenjen meg.
- L12-15: A nem létező napot a `date` veszi észre, mi csak érthetőbben mondjuk tovább.
- L16: A terem külön, mert az lesz a kulcs. A dátum itt már biztosan jó, szövegként kerül az adatok közé.
- L19: Az első rész a beolvasás.
- L20: Terem → eszközök listája.
- L21-22: Az első adatsor a fájl második sora, ezért indul a számozás kettőről.
- L23-24: Csak az állhat a `try` alatt, ami elbukhat.
- L25-27: A rossz sor megjelenik, a jók mennek tovább.
- L28: Csoportosítás, ahogy a szervereknél a telephely szerint.
- L30: A második rész a mentés.
- L31-32: Az egész szerkezet egyetlen hívással.
- L34: A harmadik rész a bizonyíték.
- L35-36: Visszaolvasunk mindent a kész fájlból.
- L37-38: A terem összes darabszáma. Az összegzés már a visszaolvasott adatból dolgozik.
- L39: A két szerkezet egyenlősége minden értéket összehasonlít, minden szinten.
:::

**Ismerős a váza?** Soronkénti beolvasás, egy függvény, amely egy sorból rekordot ad vagy szól, egy ciklus, amely a jókat gyűjti, a rosszakat számozza, és a végén egy kiírás. Keresd meg a szervermonitorodban ugyanezt a négy részt. Ott más a sor alakja, más az ellenőrzés, és más a kimenet, a **váz** mégis azonos. Ha legközelebb azt kérik tőled, hogy „olvasd be ezt, és csinálj belőle azt”, ezzel a vázzal indulj.

:::exercise id=gy-rendeles objective="o3 o1" kind=program ladder=guided check=gy_rendeles
**Rendelésekből táblázat.** Egy webshop a `rendelesek.json` fájlba menti a rendeléseit: a lista minden eleme egy rendelés, benne a vevő és a tételek. A könyvelő táblázatot kér. Készítsd el a `rendelesek.csv` fájlt pontosvesszővel tagolva, `szam;vevo;db;osszeg` fejléccel:

- soronként egy rendelés: a száma, a vevő neve, az összes darabszám és a végösszeg forintban;
- a legnagyobb végösszeggel kezdve, egyenlőségnél a kisebb rendelésszám áll előbb.

A képernyőre egyetlen sor kerüljön: `3 rendelés, 32500 Ft`.

Haladj ebben a sorrendben, és minden lépés után futtasd le:

1. Olvasd be a fájlt, és írasd ki egyetlen rendelés végösszegét. Hány szintet kell bejárnod hozzá?
2. Írd meg a `tablazatsor` függvényt: egy rendelésből egy lapos szótár lesz.
3. Hívd meg minden rendelésre, és rendezd a kapott sorokat.
4. Írd ki a táblázatot és az összesítő sort. Nyisd meg a kész fájlt, és nézd meg a pontosvesszős nevet.
:::

```python starter=gy-rendeles
import csv
import json


def tablazatsor(rendeles):
    """Egy rendelésből a táblázat egy sora, szótárként."""
    # 1. a darabszámok összege a tételeken
    # 2. a végösszeg: tételenként darab szorozva árral
    # 3. a négy érték egy szótárban
    return {}


# beolvasás

# átalakítás: minden rendelésből egy sor, utána rendezés

# kiírás CSV-be, és az összesítő sor a képernyőre
```

```file name=rendelesek.json for=gy-rendeles
[
  {"szam": 1042, "vevo": {"nev": "Tóth Lili", "varos": "Szeged"},
   "tetelek": [{"nev": "teáskanna", "db": 1, "ar": 7200}, {"nev": "bögre", "db": 4, "ar": 1900}]},
  {"szam": 1041, "vevo": {"nev": "Kék Kávézó; Eger", "varos": "Eger"},
   "tetelek": [{"nev": "csésze", "db": 10, "ar": 1480}]},
  {"szam": 1043, "vevo": {"nev": "Bán Zoé", "varos": "Győr"},
   "tetelek": [{"nev": "kanál", "db": 6, "ar": 450}, {"nev": "szűrő", "db": 1, "ar": 200}]}
]
```

```python solves=gy-rendeles
import csv
import json


def tablazatsor(rendeles):
    """Egy rendelésből a táblázat egy sora, szótárként."""
    db = 0
    osszeg = 0
    for tetel in rendeles["tetelek"]:
        db += tetel["db"]
        osszeg += tetel["db"] * tetel["ar"]
    return {"szam": rendeles["szam"], "vevo": rendeles["vevo"]["nev"], "db": db, "osszeg": osszeg}


with open("rendelesek.json", encoding="utf-8") as f:
    rendelesek = json.load(f)

sorok = [tablazatsor(rendeles) for rendeles in rendelesek]
sorok.sort(key=lambda sor: (-sor["osszeg"], sor["szam"]))

with open("rendelesek.csv", "w", encoding="utf-8", newline="") as f:
    iro = csv.DictWriter(f, fieldnames=["szam", "vevo", "db", "osszeg"], delimiter=";")
    iro.writeheader()
    for sor in sorok:
        iro.writerow(sor)
print(f"{len(sorok)} rendelés, {sum([sor['osszeg'] for sor in sorok])} Ft")
```

:::hint for=gy-rendeles level=1
Kezdd a függvénnyel, és próbáld ki egyetlen, kézzel beírt rendelésen. A fájlokhoz csak akkor nyúlj, ha ez jó számot ad.
:::

:::hint for=gy-rendeles level=2
A vevő neve két lépésre van: `rendeles["vevo"]["nev"]`. A tételek listáján egy ciklus megy végig, benne két összegzés, mindkettő a ciklus előtt indul nulláról.
:::

:::hint for=gy-rendeles level=3
Ha a sorok szótárak, a `DictWriter` a `fieldnames` sorrendjében írja ki őket. A rendezés kulcsa egy tuple: `(-osszeg, szam)`.
:::

:::solution for=gy-rendeles
A beágyazott adatból itt lett táblázat, és közben valami **elveszett**: a tételek neve és ára. Ez most rendben van, mert a könyvelő csak a végösszeget kérte. De a CSV-ből a rendelés már nem állítható vissza, ezért az eredeti JSON-t meg kell őrizni.

A `Kék Kávézó; Eger` nevet az író idézőjelbe tette. Nyisd meg a kész fájlt, és keresd meg.
:::

:::exercise id=gy-kedvezmeny objective="o3 o4" kind=modify follows=gy-rendeles ladder=independent check=gy_kedvezmeny
**A webshop továbbfejlődött.** A te programod a mellékelt fájllal most is lefut, de a kedvezményt nem veszi észre, és az új rendelésekben más is előfordulhat. Alakítsd át a saját megoldásodat:

- egy rendelésben lehet `kedvezmeny`, százalékban, egész számként; ha hiányzik vagy `null`, nincs kedvezmény. A kedvezményes összeget egész forintra **lefelé** kerekítsd;
- a `vevo` lehet `null`, mert vendégként is lehet vásárolni; ilyenkor a vevő neve `vendég`;
- előfordul, hogy egy tételnek nincs `ar` mezője. Az ilyen rendelés ne kerüljön a táblázatba, hanem jelenjen meg a képernyőn: `Hiányos rendelés: 1044`. Az összesítő sor csak a táblázatba került rendeléseket számolja.

A hiányos rendelések a fájl sorrendjében jelenjenek meg, az összesítő sor maradjon az utolsó.

A mellékelt fájlban vendég és hiányos rendelés még nincs. Az ilyen adat így néz ki; tedd bele a saját próbaesetedbe:

```text
{"szam": 1044, "vevo": {"nev": "Kis Pál"}, "tetelek": [{"nev": "tálca", "db": 1}, {"nev": "kanál", "db": 2, "ar": 450}]}
{"szam": 1045, "vevo": null, "tetelek": [{"nev": "csésze", "db": 2, "ar": 1480}]}
```
:::

```python starter=gy-kedvezmeny
import csv
import json


def tablazatsor(rendeles):
    """Egy rendelésből a táblázat egy sora, szótárként."""
    db = 0
    osszeg = 0
    for tetel in rendeles["tetelek"]:
        db += tetel["db"]
        osszeg += tetel["db"] * tetel["ar"]
    return {"szam": rendeles["szam"], "vevo": rendeles["vevo"]["nev"], "db": db, "osszeg": osszeg}


with open("rendelesek.json", encoding="utf-8") as f:
    rendelesek = json.load(f)

sorok = [tablazatsor(rendeles) for rendeles in rendelesek]
sorok.sort(key=lambda sor: (-sor["osszeg"], sor["szam"]))

with open("rendelesek.csv", "w", encoding="utf-8", newline="") as f:
    iro = csv.DictWriter(f, fieldnames=["szam", "vevo", "db", "osszeg"], delimiter=";")
    iro.writeheader()
    for sor in sorok:
        iro.writerow(sor)
print(f"{len(sorok)} rendelés, {sum([sor['osszeg'] for sor in sorok])} Ft")
```

```file name=rendelesek.json for=gy-kedvezmeny
[
  {"szam": 1042, "vevo": {"nev": "Tóth Lili"}, "kedvezmeny": 15,
   "tetelek": [{"nev": "teáskanna", "db": 1, "ar": 7210}, {"nev": "bögre", "db": 4, "ar": 1900}]},
  {"szam": 1043, "vevo": {"nev": "Bán Zoé"}, "kedvezmeny": null,
   "tetelek": [{"nev": "kanál", "db": 6, "ar": 450}]}
]
```

```python solves=gy-kedvezmeny
import csv
import json


def tablazatsor(rendeles):
    """Egy rendelésből a táblázat egy sora; ha egy tételnek nincs ára, ValueError."""
    db = 0
    osszeg = 0
    for tetel in rendeles["tetelek"]:
        if tetel.get("ar") is None:
            raise ValueError(f"nincs ára: {tetel['nev']}")
        db += tetel["db"]
        osszeg += tetel["db"] * tetel["ar"]
    kedvezmeny = rendeles.get("kedvezmeny") or 0
    vevo = rendeles.get("vevo") or {"nev": "vendég"}
    return {"szam": rendeles["szam"], "vevo": vevo["nev"], "db": db, "osszeg": osszeg * (100 - kedvezmeny) // 100}


with open("rendelesek.json", encoding="utf-8") as f:
    rendelesek = json.load(f)

sorok = []
for rendeles in rendelesek:
    try:
        sorok.append(tablazatsor(rendeles))
    except ValueError:
        print("Hiányos rendelés:", rendeles["szam"])
sorok.sort(key=lambda sor: (-sor["osszeg"], sor["szam"]))

with open("rendelesek.csv", "w", encoding="utf-8", newline="") as f:
    iro = csv.DictWriter(f, fieldnames=["szam", "vevo", "db", "osszeg"], delimiter=";")
    iro.writeheader()
    for sor in sorok:
        iro.writerow(sor)
print(f"{len(sorok)} rendelés, {sum([sor['osszeg'] for sor in sorok])} Ft")
```

:::hint for=gy-kedvezmeny level=1
Mindhárom változás egyetlen rendelésről szól. Ha a régi programodban ezt egy függvény végezte, akkor majdnem minden módosítás abban marad.
:::

:::hint for=gy-kedvezmeny level=2
A hiányzó árról a függvény nem tud dönteni, csak szólni. Ki dönti el, hogy a rendelés kimarad? Az összegnél pedig előbb szorozz, és csak a végén ossz: `osszeg * (100 - kedvezmeny) // 100`.
:::

:::solution for=gy-kedvezmeny
Mennyit kellett átírni a régi programodban? Ha a számolás, a rendezés és a kiírás külön volt, akkor a CSV-író rész egyetlen betűje sem változott. Ha minden egyetlen ciklusban állt, most több helyen kellett belenyúlni. Ez a különbség a következő módosításnál megint előjön majd.

A hiányzó ár jó példa arra, mikor **nem** szabad alapértéket adni. A `tetel.get("ar", 0)` hiba nélkül lefutna, és a rendelés a valódinál olcsóbb lenne.
:::

:::exercise id=gy-kviz objective="o2 o1" kind=debug ladder=independent check=gy_kviz
**A kvízest elfelejti az előző fordulót.** A `pontok.json` csapatszámonként tárolja az eddigi pontokat, a `fordulo.csv` a mostani forduló eredménye. A programnak az új pontokat hozzá kell adnia az eddigiekhez, elmentenie, és kiírnia az állást: a legtöbb ponttal kezdve, egyenlőségnél a kisebb csapatszám elöl, `3. csapat: 24 pont` alakban.

Az első fordulón még jól működött. A másodikon a csapatok pontjai rosszak, és néhány csapat kétszer szerepel. Hibaüzenet nincs. Keresd meg az okot, és javítsd ki.
:::

```python starter=gy-kviz
import csv
import json

with open("pontok.json", encoding="utf-8") as f:
    pontok = json.load(f)

with open("fordulo.csv", encoding="utf-8", newline="") as f:
    for sor in csv.DictReader(f):
        csapat = int(sor["csapat"])
        pontok[csapat] = pontok.get(csapat, 0) + int(sor["pont"])

with open("pontok.json", "w", encoding="utf-8") as f:
    json.dump(pontok, f)

for csapat in sorted(pontok, key=lambda cs: -pontok[cs]):
    print(f"{csapat}. csapat: {pontok[csapat]} pont")
```

```file name=pontok.json for=gy-kviz
{"3": 14, "10": 9, "2": 11}
```

```file name=fordulo.csv for=gy-kviz
csapat,pont
2,8
3,5
10,10
7,6
```

```python solves=gy-kviz
import csv
import json

pontok = {}
with open("pontok.json", encoding="utf-8") as f:
    for csapat, pont in json.load(f).items():
        pontok[int(csapat)] = pont

with open("fordulo.csv", encoding="utf-8", newline="") as f:
    for sor in csv.DictReader(f):
        csapat = int(sor["csapat"])
        pontok[csapat] = pontok.get(csapat, 0) + int(sor["pont"])

with open("pontok.json", "w", encoding="utf-8") as f:
    json.dump(pontok, f)

for csapat in sorted(pontok, key=lambda cs: (-pontok[cs], cs)):
    print(f"{csapat}. csapat: {pontok[csapat]} pont")
```

```python solves=gy-kviz alt="A kulcs szöveg marad"
import csv
import json

with open("pontok.json", encoding="utf-8") as f:
    pontok = json.load(f)

with open("fordulo.csv", encoding="utf-8", newline="") as f:
    for sor in csv.DictReader(f):
        csapat = sor["csapat"]
        pontok[csapat] = pontok.get(csapat, 0) + int(sor["pont"])

with open("pontok.json", "w", encoding="utf-8") as f:
    json.dump(pontok, f)

for csapat in sorted(pontok, key=lambda cs: (-pontok[cs], int(cs))):
    print(f"{csapat}. csapat: {pontok[csapat]} pont")
```

:::hint for=gy-kviz level=1
Írasd ki a `pontok` szótárt a CSV feldolgozása után, a `print(pontok)` hívással. Hányféle kulcsot látsz benne?
:::

:::hint for=gy-kviz level=2
Az első fordulón a fájl még üres `{}` volt, ezért nem jött elő a hiba. Mi történik egy egész számmal, ha kulcsként JSON-fájlba kerül, és visszaolvasod?
:::

:::hint for=gy-kviz level=3
Ha a kulcsokat mindenhol szövegként hagyod, a rendezésnél jön a következő meglepetés: szövegként a `"10"` a `"2"` előtt áll.
:::

:::solution for=gy-kviz
A betöltött szótár kulcsai `"3"`, `"10"`, `"2"`, a CSV-ből viszont `3`, `10`, `2` jött. A Python szerint ezek különböző kulcsok, ezért minden csapat új bejegyzést kapott. A mentett fájlban utána kétszer szerepelt a `"3"`, és a következő betöltéskor csak az egyik maradt meg.

Két jó javítás van. Vagy a betöltéskor lesz a kulcsból szám, vagy sehol. A rossz megoldás a keverék, amikor néhol `int`, néhol `str`. Hogy melyiket választod, mindegy, csak **egy helyen** dőljön el. A legjobb hely a fájl széle: a betöltésnél alakíts, és onnantól a program többi része biztos lehet a típusban.
:::

:::exercise id=gy-ketbolt objective="o1 o2 o3" kind=program ladder=transfer check=gy_ketbolt recalls="P7.o5"
**Hol olcsóbb?** Két bolt küldte el az árait, mindkettő a saját formájában. Az `a_bolt.csv` magyar Excelből jött: `termek;ar`, tizedesvesszővel, és a fájl elején BOM lehet. A `b_bolt.json` egy szótár, benne a bolt neve és az árucikkek: `{"bolt": "B", "aruk": [{"nev": "csavar", "ar": 2.9}, …]}`.

Írj programot, amely kiírja:

1. minden olyan termékhez, amely **mindkét** boltban kapható, hol olcsóbb és mennyi, ábécérendben: `csavar: B, 2.90 Ft`; egyforma árnál `kábel: mindegy, 12.50 Ft`;
2. utolsó sorként azokat, amelyeket **csak az egyik** boltban árulnak, ábécérendben: `Csak egy helyen: anya, zár`. Ha nincs ilyen, ez a sor elmarad.

A termékek nevét kis- és nagybetűtől függetlenül hasonlítsd össze, és kisbetűvel írd ki.
:::

```file name=a_bolt.csv for=gy-ketbolt encoding=utf-8-sig
termek;ar
Csavar;3,25
kábel;12,5
"zár; lakat";2400
```

```file name=b_bolt.json for=gy-ketbolt
{"bolt": "B", "aruk": [
  {"nev": "kábel", "ar": 12.5},
  {"nev": "csavar", "ar": 2.9},
  {"nev": "anya", "ar": 1.1}
]}
```

```python solves=gy-ketbolt
import csv
import json


def a_arak(fajl):
    """termék -> ár a táblázatból"""
    with open(fajl, encoding="utf-8-sig", newline="") as f:
        return {sor["termek"].lower(): float(sor["ar"].replace(",", ".")) for sor in csv.DictReader(f, delimiter=";")}


def b_arak(fajl):
    """termék -> ár a JSON-fájlból"""
    with open(fajl, encoding="utf-8") as f:
        return {aru["nev"].lower(): aru["ar"] for aru in json.load(f)["aruk"]}


a = a_arak("a_bolt.csv")
b = b_arak("b_bolt.json")

for termek in sorted(set(a) & set(b)):
    if a[termek] == b[termek]:
        hol = "mindegy"
    elif a[termek] < b[termek]:
        hol = "A"
    else:
        hol = "B"
    print(f"{termek}: {hol}, {min(a[termek], b[termek]):.2f} Ft")

egyik = sorted(set(a) ^ set(b))
if egyik:
    print("Csak egy helyen:", ", ".join(egyik))
```

:::hint for=gy-ketbolt level=1
A két fájl csak a beolvasásig különbözik. Milyen közös szerkezetbe érdemes mindkettőt betölteni, hogy utána egy név alapján azonnal meglegyen az ár?
:::

:::hint for=gy-ketbolt level=2
„Mindkettőben benne van”, „csak az egyikben van benne”: két ilyen állapotot a [7. fejezetben](chapter:P7) már összehasonlítottál. Ott a kérdésekhez táblázat is tartozik.
:::

:::solution for=gy-ketbolt
A program kulcsa az a döntés, hogy mindkét forrásból **ugyanolyan** szótár lesz: termék → ár. Onnantól az összehasonlítás nem tud arról, hogy az egyik Excelből jött, a másik nem. Ha jön egy harmadik bolt, megint más formátummal, egy új beolvasó függvény kell hozzá, és semmi más.

A `set(a) ^ set(b)` azokat adja, amelyek pontosan az egyikben vannak benne. A `symmetric_difference` ugyanez névvel, és ugyanilyen jó az is, ha két különbséget raktál össze.
:::

:::exercise id=gy-nevjegyek objective="o7 o1 o2 o4" kind=program ladder=independent check=gy_nevjegyek place=folder start=nevjegyek
**Névjegyek költöztetése, a saját mappádban.** A kiinduló mappában egy régi telefonkönyv van, `nevjegyek.csv` néven, magyar Excelből mentve: pontosvessző, a fájl elején BOM. Az új program JSON-t vár. Készíts egy `koltoztet.py` programot, amely elkészíti a `nevjegyek.json` fájlt: egy listát, soronként egy névjeggyel, a táblázat sorrendjében. Egy névjegy ilyen:

```text
{"nev": "Kiss Anna", "telefon": "06301234567", "csoportok": ["család", "úszás"], "szuletett": "1990-05-04"}
```

- a `telefon` szöveg marad, a szóközök és a kötőjelek nélkül; csak számjegy és az elején `+` lehet benne, különben a sor hibás;
- a `csoportok` a táblázatban egyetlen mező, vesszővel elválasztva; üres mezőből üres lista lesz;
- a `szuletett` üres mezőből `null` lesz; ha nem létező nap, a sor hibás;
- a név nem lehet üres, és a sornak pontosan négy mezője van;
- a hibás sor kimarad, és így jelenik meg: `Kimaradt, 5. sor: Nagy Béla`, a fájl sorszámával és a nevével (ha nincs neve, a kettőspont után `?` áll);
- a végén ez áll: `12 névjegy kész, 2 kimaradt`. A kilépési kód 0, ha minden sor átment, és 1, ha maradt ki;
- ha nincs meg a `nevjegyek.csv`, egy mondattal álljon le a program, a kilépési kód 1.

Egy sor átalakítása külön fájlban legyen: `nevjegy.py`, benne egy `nevjegy(sor)` függvénnyel, amely a `DictReader` egy szótárából elkészíti az új szótárt, hibás sornál pedig `ValueError` kivételt ad. Tartozzon hozzá `teszt_nevjegy.py`, legalább négy állítással, köztük olyannal, amelyik a kivételt várja.
:::

:::hint for=gy-nevjegyek level=1
A `nevjegy.py` fájllal kezdd, és egyetlen kézzel írt szótárral próbáld ki. Fájl még nem kell hozzá. Ha egy sor jó, a rosszak következnek: hányféleképpen lehet rossz?
:::

:::hint for=gy-nevjegyek level=2
A `"család, úszás"` szétvágása után az elemek elején szóköz maradhat. Az üres mező külön eset: az üres szöveg `split` után is ad egy elemet. A `+36` kezdetű szám ellenőrzéséhez előbb vedd le az elejéről a `+` jelet.
:::

:::hint for=gy-nevjegyek level=3
A kilépési kódot a `raise SystemExit(1)` adja ([21. fejezet](chapter:P9)), de csak a fájl megírása **után**. A sorszámhoz `enumerate(…, start=2)` való, mert a fejléc az első sor.
:::

:::solution for=gy-nevjegyek
Ellenőrizd a sajátodat három próbával. Írj át egy születésnapot február 30-ra: a sornak meg kell jelennie, a többi névjegynek el kell készülnie, és a `$LASTEXITCODE` értéke legyen 1. Nevezd át a CSV-t: egy mondat jöjjön, ne hosszú hibaüzenet. Végül a `python -m json.tool nevjegyek.json` mutassa meg, hogy a kész fájl szabályos.

Gondold végig azt is, mi veszett el. A telefonszámokból eltűntek a szóközök: ezt mi akartuk, de visszafelé már nem állítható elő az eredeti írásmód. Ezért egy költöztetés után az eredeti fájlt **nem törlöd**, hanem elteszed, amíg az új program be nem vált.

Az eredményt előbb egy `nevjegyek.uj` fájlba írni, és csak a végén átnevezni itt is jó szokás: ha közben megszakad, a régi eredmény megmarad.
:::

## Ellenőrző kérdések

:::check id=k-vesszo objective=o1
A fájlban ez a sor áll: `"Fő u. 2., Győr",30`. Mit ad rá a `csv.reader`?

- [ ] Három mezőt, mert két vessző van benne.
  A `split` adna hármat. A `csv` tudja, hogy az első vessző idézőjelek között áll.
- [x] Két mezőt: `Fő u. 2., Győr` és `30`, mindkettő szöveg.
  A külső idézőjelek nem részei az értéknek.
- [ ] Két mezőt, a második a `30` szám.
  A CSV-ben nincs típus, minden mező szövegként érkezik.
:::

:::solution for=k-vesszo
Két szöveget.

Az idézőjel azt jelöli, hol kezdődik és hol ér véget a mező. Ami közte van, az adat, a vessző is.
:::

:::check id=k-bom objective=o1 kind=choose
Egy Excelből mentett fájlra a programod `KeyError: 'nev'` hibát ad, pedig a `nev` az első oszlop fejléce. A többi oszloppal nincs gond. Mit teszel először?

- [ ] Az oszlopnév köré `strip()` hívást teszek.
  A `strip` a szóközöket veszi le. Előbb azt kellene tudni, mi áll ott valójában.
- [x] Kiíratom a kulcsok listáját, és `utf-8-sig` kódolással nyitom meg, ha az első elején `\ufeff` áll.
  Ez a BOM. Csak a legelső mezőt rontja el, és a tünet pont ilyen.
- [ ] A `DictReader` helyett `csv.reader` kell.
  Az elrejtené a tünetet, a láthatatlan jel ott maradna a fejlécben.
:::

:::solution for=k-bom
Megnézni, mi van ott, aztán `utf-8-sig`.

Azt a jelet, amely csak a legelső mezőben van benne, a fájl elejére tette valami. Ez a két tény együtt szinte biztosan a BOM.
:::

:::check id=k-szoveg objective=o1
Egy program CSV-ből olvassa az árakat, és a legdrágábbat keresi: `max([sor["ar"] for sor in sorok])`. Az árak: 900, 1200, 850. Mit ír ki?

- [ ] `1200`
  Ehhez számokat kellene összehasonlítani.
- [x] `900`
  Szövegként a `'9'` nagyobb az `'1'` jelnél, a hossz nem számít.
- [ ] Hibát ad.
  Szövegek között is van legnagyobb, ezért nem jön üzenet.
:::

:::solution for=k-szoveg
`900`, és ez a legrosszabb fajta hiba.

A betűrend szerinti legnagyobb hihető árnak látszik. A beolvasás után rögtön alakítsd át, amivel számolni fogsz.
:::

:::check id=k-kulcs objective=o2
Mit ad a `json.loads(json.dumps({1: "a"}))`?

- [ ] `{1: "a"}`
  A JSON-ban a kulcs csak szöveg lehet, ezért nem maradhat szám.
- [x] `{"1": "a"}`
  A kulcsból szöveg lett, és visszaolvasáskor már senki nem tudja, hogy szám volt.
- [ ] `TypeError` hibát, mert az 1 nem szöveg.
  Számkulcsnál a `dumps` szó nélkül átalakít. Hibát például a tuple kulcs ad.
:::

:::solution for=k-kulcs
`{"1": "a"}`.

Az átalakítás csendben történik, ezért nehéz észrevenni. Az a program bukik el rajta, amelyik betöltés után számmal keres.
:::

:::check id=k-datum objective=o2
A `json.dumps` ezt írja ki: `Object of type datetime is not JSON serializable`. Mi a jó megoldás?

- [x] Az időpontot `isoformat()` hívással szöveggé alakítom, betöltéskor `fromisoformat` alakítja vissza.
  Az ISO-alak szabványos, más program is érti, és pontosan visszaolvasható.
- [ ] Az egészet `str()` hívással teszem a fájlba.
  Az nem JSON lenne, és a `loads` nem tudná visszaolvasni.
- [ ] A hibát elkapom, és az időpontot kihagyom.
  Akkor éppen az az adat veszik el, amelyet menteni akartál.
:::

:::solution for=k-datum
`isoformat()` oda, `fromisoformat` vissza.

A mentés és a betöltés pár. A kettőt együtt írd meg, és együtt próbáld ki: ugyanaz jön vissza?
:::

:::check id=k-ekezet objective=o2
A mentett JSON-fájlban `"Sz\u0151ke"` áll a `Szőke` helyett. Elromlott az adat?

- [ ] Igen, rossz kódolással nyitottam meg a fájlt.
  Akkor `SzÅ‘ke` vagy hasonló állna benne.
- [x] Nem. A `\u0151` az `ő` másik írásmódja, a `loads` ugyanazt a betűt olvassa ki belőle.
  Ha embernek is olvashatónak kell lennie, `ensure_ascii=False` kell.
- [ ] Nem, de visszaolvasás után is `\u0151` lesz benne.
  Az értelmező visszaalakítja a betűt.
:::

:::solution for=k-ekezet
Az adat ép.

A `\u` után a betű kódpontja áll, tizenhatos számrendszerben. A mentő program választotta ezt az írásmódot, nem elrontotta.
:::

:::check id=k-lista objective=o3
A `valasz["szerverek"]["nev"]` ezt adja: `list indices must be integers or slices, not str`. Mi hiányzik?

- [ ] A `nev` kulcs hiányzik az adatból.
  Akkor `KeyError: 'nev'` jönne.
- [x] Egy sorszám a `["szerverek"]` után, mert ott egy lista áll.
  Vagy egy ciklus, ha minden szerver neve kell.
- [ ] A `json.loads` maradt ki.
  Akkor `string indices must be integers` lenne az üzenet, már az első lépésnél.
:::

:::solution for=k-lista
Egy lépés a listán át.

Az üzenet megmondja, mi volt a kezedben (`list`) és mit adtál neki (`str`). A két szóból kiderül, melyik zárójelnél jár a program.
:::

:::check id=k-null objective=o3
Mit ad az `adat.get("cim", {})`, ha az `adat` értéke `{"cim": None}`?

- [ ] `{}`
  Az alapérték csak akkor jön, ha a kulcs hiányzik. Itt megvan.
- [x] `None`
  A kulcs létezik, és `None` tartozik hozzá.
- [ ] `KeyError` hibát.
  A `get` nem ad `KeyError` kivételt.
:::

:::solution for=k-null
`None`.

JSON-ból érkező adatnál a hiányzó kulcs és a `null` két külön eset. Ha mindkettőre ugyanaz a válasz, előbb kérdezd le alapérték nélkül, és egyetlen `is None` vizsgálattal kezeld.
:::

:::check id=k-hol objective=o4
Az üzenet: `Expecting ',' delimiter: line 7 column 3`. A 7. sor teljesen rendben van. Hol keresed a hibát?

- [x] Az előző sor végén: valószínűleg onnan hiányzik a vessző.
  Az értelmező ott jelez, ahol elakadt, és ez a következő elem eleje.
- [ ] A 7. sor 3. jelénél, mert a hely pontos.
  A hely az elakadásé, nem a hibáé.
- [ ] A fájl végén, mert egy zárójel maradt nyitva.
  Akkor a fájl utolsó sorára mutatna az üzenet.
:::

:::solution for=k-hol
Eggyel feljebb.

Vesszőt várt, és helyette egy új kulcs kezdődött. A vesszőnek tehát **előtte** kellett volna állnia.
:::

:::check id=k-melyik objective=o4 kind=choose
Egy partner naponta küld egy JSON-fájlt. Ma a programod a számolás közben állt meg: `can't multiply sequence by non-int of type 'float'`. A beolvasás sikerült. Mi a jó lépés?

- [ ] Megkérem a partnert, hogy javítsa ki a fájl szintaxisát.
  Ha a beolvasás sikerült, az alakja jó.
- [ ] A számolást `try` alá teszem, és a hibás tételt kihagyom.
  Így senki nem tudja meg, hogy hiányzik belőle valami.
- [x] Beolvasás után ellenőrzöm a tartalmat, és kiírom az utat meg a kapott értéket.
  Valahol szám helyett szöveg jött. Az üzenetből a partner is megtalálja.
:::

:::solution for=k-melyik
Tartalmi ellenőrzés, a hely megnevezésével.

Az `aruk[17].ar: szám kell, ez jött: '1 200'` üzenettel a másik fél egy perc alatt kijavítja. A Python eredeti üzenetéből azt sem tudná, melyik termékről van szó.
:::

:::check id=k-igaz objective=o4
Mit ad az `isinstance(True, int)`?

- [x] `True` értéket, mert a `bool` az `int` egyik fajtája.
  Ezért ha igaz-hamis értéket nem fogadhatsz el, külön ki kell zárnod.
- [ ] `False` értéket, mert a `True` nem szám.
  A Python számol vele: `True + 1` értéke 2.
- [ ] `TypeError` hibát.
  Az `isinstance` bármilyen értékre válaszol.
:::

:::solution for=k-igaz
`True`.

Egy `"darab": true` ezért átmegy az `int` vizsgálaton, és a program egynek veszi. Számot váró mezőnél érdemes a `bool` típust is kizárni.
:::

:::check id=k-update objective=o5
Az alapérték `{"alap": {"figyelem": 80, "kritikus": 90}}`, a fájlból `{"alap": {"kritikus": 95}}` jön. Egy `update` után mi lesz az `alap` értéke?

- [ ] `{"figyelem": 80, "kritikus": 95}`
  Ehhez a belső szótárt külön kellene összerakni.
- [x] `{"kritikus": 95}`
  Az `update` a külső szinten cserél, a teljes belső szótár kicserélődik.
- [ ] `{"figyelem": 80, "kritikus": 90}`
  Az `update` felülírja a meglévő kulcsot.
:::

:::solution for=k-update
Csak a `kritikus` marad.

A hiányzó `figyelem` később, a használatakor ad `KeyError` hibát. Belső szótáranként kell összerakni, a belső szótárak másolatával.
:::

:::check id=k-elirt objective=o5 kind=choose
Az üzemeltető szerint „a program nem veszi figyelembe a beállítást”. A fájlban ez áll: `csend_prec = 5`. Hogyan előzöd meg, hogy ez még egyszer előforduljon?

- [ ] A leírásban vastagon szedem a kulcsok nevét.
  Segít, de elgépelni ettől még lehet.
- [x] A program indításkor kiírja azokat a kulcsokat, amelyeket nem ismer.
  Az elírt név azonnal látszik, a helyes kulcsok listája pedig úgyis ott van az alapértékek között.
- [ ] A program álljon le, ha egy kulcs hiányzik a fájlból.
  A hiányzó kulcs nem hiba, arra való az alapérték. Itt az ismeretlen a baj.
:::

:::solution for=k-elirt
Szóljon az ismeretlen kulcsra.

Aki beállít valamit, és nem látja a hatását, az a programot fogja hibásnak hinni. Egyetlen sor a képernyőn órákat takarít meg.
:::

:::check id=k-naplo objective=o6 kind=choose
Egy program másodpercenként ír egy eseményt, hónapokig. Minden esemény egy szótár, más-más mezőkkel. Melyik formátum a legjobb?

- [ ] Egyetlen JSON-lista.
  Minden új eseménynél az egész fájlt újra kellene írni.
- [ ] CSV.
  A mezők eseményenként mások, tehát nincs közös fejléc.
- [x] JSON Lines, soronként egy eseménnyel.
  Az új sor a fájl végére kerül, és egy félbeszakadt írás csak az utolsó sort rontja el.
:::

:::solution for=k-naplo
JSON Lines.

Két dolog együtt döntötte el: a rekordok nem egyformák, és folyamatosan jönnek.
:::

:::check id=k-veszteseg objective=o6
Egy rekordban `"aktiv": False` áll. CSV-be írod, visszaolvasod, és ez a sor fut: `if sor["aktiv"]:`. Mi történik?

- [ ] Az ág nem fut le, mert az érték hamis.
  A CSV-ből már nem `False`, hanem a `'False'` szöveg jön.
- [x] Az ág lefut, mert a nem üres szöveg igaznak számít.
  A típus az írásnál elveszett, és erről semmi nem szólt.
- [ ] `ValueError` jön, mert a szövegből nem lehet igaz-hamis értéket csinálni.
  Feltételben bármilyen érték állhat.
:::

:::solution for=k-veszteseg
Lefut, pedig nem kellene.

CSV-nél a fogadó oldalon neked kell kimondani, mi számít igaznak: `sor["aktiv"] == "True"`. JSON-nál a `false` visszaolvasva is `False`.
:::

:::check id=k-kimaradt objective=o7 kind=choose
Kétezer rekordot viszel át egyik formátumból a másikba, és hét sor hibás. Mit csináljon a program?

- [ ] Álljon le az elsőnél, hogy ne készüljön hiányos eredmény.
  Akkor hét futtatás kell, mire kiderül az összes hiba.
- [x] A jókat vigye át, a hetet sorolja fel a sorszámukkal, és a kilépési kód jelezze, hogy nem volt teljes.
  Így egy futásból kiderül minden, és egy másik program is észreveszi, hogy maradt teendő.
- [ ] Hagyja ki őket, és írja ki, hogy kész.
  Az eredmény teljesnek látszik, és hónapok múlva derül ki, hogy nem az.
:::

:::solution for=k-kimaradt
Átvinni a jókat, megnevezni a rosszakat, és jelezni a hiányt.

A középső lépés a legfontosabb. A kimaradt sor addig nem veszett el, amíg valaki tud róla.
:::

:::check id=k-bizonyitek objective=o7
Elkészült az átalakított fájl. Mi bizonyítja a legjobban, hogy jó?

- [ ] A program hiba nélkül lefutott.
  Az elcsúszott oszlop és a szöveggé vált szám sem ad hibát.
- [ ] A fájl megnyitható, és ránézésre rendben van.
  Kétezer sorból ránézésre csak az elejét látod.
- [x] Visszaolvasom, és összevetem az eredetivel: a rekordok számát és az értékeket is.
  Ez minden sort megnéz, és azt is, ami hibaüzenet nélkül veszne el.
:::

:::solution for=k-bizonyitek
Az oda-vissza próba.

Ha a teljes összevetés nem lehetséges, mert az átalakítás szándékosan elhagy valamit, akkor is van mit összevetni: a rekordok számát, egy összeget mindkét oldalon, és néhány kézzel kiválasztott sort.
:::

## Vizsgafeladat

:::exam id=v-szerviz objective="o1 o2 o3 o4 o5" check=v_szerviz
**A kerékpárszerviz számlái.** A `munkak.json` egy lista, minden eleme egy elvégzett munka:

```text
{"vevo": "Kiss Anna", "perc": 45, "alkatreszek": [{"nev": "belső", "ar": 1800}, {"nev": "fékpofa", "ar": 3200}]}
```

Az `alkatreszek` hiányozhat, és `null` is lehet. A program a `szamlak.csv` fájlt készíti el, pontosvesszővel tagolva, `vevo;osszeg` fejléccel, a munkák sorrendjében.

- Egy számla összege: az óradíj arányos része (`oradij * perc // 60`) és az alkatrészek ára.
- Ha ez **eléri** a kedvezmény határát, a megadott százalékkal kevesebb lesz, egész forintra lefelé kerekítve.
- A beállítások a `szerviz.toml` fájlból jönnek. Az alapértékek: `oradij = 6000`, és a `[kedvezmeny]` táblában `hatar = 20000`, `szazalek = 10`. A fájl hiányozhat, és bármelyik érték kimaradhat belőle.
- Ismeretlen beállításnál a program szól, de folytatja: `Ismeretlen beállítás: kedvezmeny.szazlek`. Ha több van, ábécérendben jelenjenek meg.
- Hibás a munka, ha a `perc` nem pozitív egész szám. Az ilyen kimarad, és így jelenik meg: `Hibás munka: munkak[2].perc`, ahol a szám a listabeli sorszám, nullától.
- Ha a `munkak.json` alakja hibás, a program álljon le, és az üzenete így kezdődjön: `munkak.json, 3. sor:`. Ilyenkor a korábbi `szamlak.csv` maradjon érintetlen.
- Az utolsó sor: `2 számla, 30200 Ft`.
:::

```file name=munkak.json for="v-szerviz ex28"
[
  {"vevo": "Kiss Anna", "perc": 45, "alkatreszek": [{"nev": "belső", "ar": 1800}, {"nev": "fékpofa", "ar": 3200}]},
  {"vevo": "Nagy \"Bringa\" Béla", "perc": 100, "alkatreszek": [{"nev": "kerék; hátsó", "ar": 11500}]},
  {"vevo": "Varga Cili", "perc": "fél óra", "alkatreszek": null}
]
```

```file name=szerviz.toml for="v-szerviz ex28"
oradij = 6600

[kedvezmeny]
szazlek = 20
```

:::solution for=v-szerviz
Öt külön kérdés van a leírásban, és mindegyik kaphat egy saját helyet: a beállítások összerakása, az ismeretlen kulcsok, a fájl alakja, egy munka ellenőrzése és egy munka ára. Ha ezt a listát a program előtt írod fel, a főprogram már csak sorba rakja őket.

```python id=ex28 level=3
import csv
import json
import tomllib

ALAP = {"oradij": 6000, "kedvezmeny": {"hatar": 20000, "szazalek": 10}}


def beallitasok(fajl):
    """(beállítások, ismeretlen kulcsok); hiányzó fájlnál az alapértékek."""
    try:
        with open(fajl, "rb") as f:
            sajat = tomllib.load(f)
    except FileNotFoundError:
        sajat = {}
    kesz = {"oradij": sajat.get("oradij", ALAP["oradij"]), "kedvezmeny": dict(ALAP["kedvezmeny"])}
    kesz["kedvezmeny"].update(sajat.get("kedvezmeny", {}))
    ismeretlen = [kulcs for kulcs in sajat if kulcs not in ALAP]
    ismeretlen += [f"kedvezmeny.{kulcs}" for kulcs in kesz["kedvezmeny"] if kulcs not in ALAP["kedvezmeny"]]
    return kesz, sorted(ismeretlen)


def osszeg(munka, beallitas):
    """Egy munka végösszege forintban."""
    kesz = beallitas["oradij"] * munka["perc"] // 60
    for alkatresz in munka.get("alkatreszek") or []:
        kesz += alkatresz["ar"]
    if kesz >= beallitas["kedvezmeny"]["hatar"]:
        kesz = kesz * (100 - beallitas["kedvezmeny"]["szazalek"]) // 100
    return kesz


def jo_perc(perc):
    return isinstance(perc, int) and not isinstance(perc, bool) and perc > 0


beallitas, ismeretlen = beallitasok("szerviz.toml")
for ut in ismeretlen:
    print("Ismeretlen beállítás:", ut)

try:
    with open("munkak.json", encoding="utf-8") as f:
        munkak = json.load(f)
except json.JSONDecodeError as hiba:
    raise SystemExit(f"munkak.json, {hiba.lineno}. sor: {hiba.msg}")

szamlak = []
for i, munka in enumerate(munkak):
    if jo_perc(munka.get("perc")):
        szamlak.append((munka["vevo"], osszeg(munka, beallitas)))
    else:
        print(f"Hibás munka: munkak[{i}].perc")

with open("szamlak.csv", "w", encoding="utf-8", newline="") as f:
    iro = csv.writer(f, delimiter=";")
    iro.writerow(["vevo", "osszeg"])
    for szamla in szamlak:
        iro.writerow(szamla)
print(f"{len(szamlak)} számla, {sum([ar for vevo, ar in szamlak])} Ft")
```

```output for=ex28
Ismeretlen beállítás: kedvezmeny.szazlek
Hibás munka: munkak[2].perc
2 számla, 30200 Ft
```

Értékelési szempontok:

- a hiányzó `hatar` megkapja az alapértéket akkor is, ha a `[kedvezmeny]` tábla ott van a fájlban;
- a hiányzó és a `null` alkatrészlista ugyanúgy működik;
- az `osszeg` függvény nem nyúl fájlhoz, ezért önmagában kipróbálható;
- a hibás alakú fájl még az írásra megnyitás **előtt** megállítja a programot, így a régi eredmény megmarad;
- az üzenetekből ki lehet indulni: melyik fájl, hol, mi a baj.

A negyediket könnyű elrontani. Ha a `szamlak.csv` megnyitása a program elejére kerül, a `"w"` mód azonnal kiüríti, és egy elírt vessző eltünteti a tegnapi számlákat.
:::

:::explain for=ex28
- L1-3: A fejezet mindhárom modulja.
- L5: Az alapértékek egy helyen. Ezek adják az ismert kulcsok listáját is.
- L8-9: Két eredmény jár együtt: mi érvényes, és mi volt felesleges.
- L10-14: A beállításfájl nem kötelező. A hibás TOML-t viszont nem nyeljük el.
- L15-16: A belső szótár másolatból indul, erre kerülnek a fájl értékei.
- L17-18: Ismeretlen a külső szinten, aztán a kedvezmény táblájában.
- L19: Rendezve, hogy mindig ugyanabban a sorrendben jelenjenek meg.
- L22-23: Egy munka, egy szám. Fájl itt nem szerepel.
- L24: A munkadíj egész forintra lefelé kerekítve.
- L25-26: A `None` és a hiányzó lista helyett üres lista áll, azon a ciklus egyszer sem fut le.
- L27-28: A határ elérése már kedvezmény.
- L29: A kész összeg.
- L32-33: A `True` egész számnak számítana, ezért külön kizárjuk.
- L36: Előbb a beállítások, mert minden más ezekből dolgozik.
- L37-38: Az elírt kulcs látszik, a program folytatódik.
- L40-42: Csak a beolvasás áll a `try` alatt.
- L43-44: Hibás alaknál nincs mit számolni. Az eredményfájlhoz eddig nem nyúltunk.
- L46: A kész számlák gyűjtője.
- L47-49: Csak ellenőrzött munkának számoljuk ki az árát.
- L50-51: A hiba helye ugyanolyan út, amelyet a programban is írnál.
- L53-57: Az eredmény csak most kerül a lemezre.
- L58: Darabszám és végösszeg.
:::

## A saját programod

:::project id=pj-monitor builds_on="D3" thread=monitor check=pj_monitor wording=own
**A szervermonitor, 11. változat.** Eddig a határok egy saját formátumú fájlban voltak, a csend hossza pedig a programban állt. Mostantól minden állítható érték egyetlen beállításfájlban van, és a jelentést más programok is el tudják olvasni.

**Mit tudjon a program?** A 10. változat minden szabálya marad, ezekkel az eltérésekkel:

- A `hatarok.txt` megszűnik. A beállítások a `monitor.toml` fájlból jönnek, a lenti alakban. A fájl nem kötelező. Ami hiányzik belőle, ott a beépített érték marad: a csend 15 perc, az `alap` határai 80 és 90, az adatbázisé 70 és 85, a mentésé 90 és 95. Ha egy **új** szerepkörnél csak az egyik határ van megadva, a másik az `alap` értéke.
- Az ismeretlen kulcsokról a program szól, és folytatja: `Ismeretlen beállítás: szerepek.web.kritkus`. Bármelyik szinten lehet ilyen; ábécérendben jelenjenek meg, minden más kiírás előtt.
- Rossz értéknél még a mérések beolvasása előtt megáll, és megnevezi a helyét. Ilyen, ha egy határ nem egész szám, vagy nem igaz, hogy 0 < figyelem < kritikus <= 100, vagy a szerepkör neve után tábla helyett egyetlen szám áll (`web = 70`), vagy a csend nem pozitív egész szám. Az üzenet így kezdődjön: `monitor.toml, szerepek.web:`, illetve `monitor.toml, alap:` vagy `monitor.toml, csend_perc:`. Ha a TOML alakja hibás, `monitor.toml:` a kezdete. Ilyenkor a korábbi jelentések érintetlenek maradnak.
- A `jelentes.txt` mellett készüljön `jelentes.json` is, ugyanazokkal az adatokkal. A szerverek a táblázat sorrendjében álljanak, a százalékok egy tizedesre kerekítve, a `hallgat` lista üres is lehet.

Ez a mellékelt adatokból készült `jelentes.json`, csak a két listából itt egy-egy elem látszik:

```text
{"utolso_meres": "2027-03-03T07:35:00+00:00",
 "szerverek": [{"nev": "WEB02", "szerep": "web", "lemez": 84.0, "memoria": 50.0, "allapot": "FIGYELEM"}],
 "osszesites": {"OK": 1, "FIGYELEM": 3, "KRITIKUS": 0},
 "hallgat": [{"nev": "BK01", "perc": 30}]}
```

**Amit te döntesz el:** hogyan épüljön fel a beállítások szótára a programon belül, melyik függvény ellenőrizze, és hogyan ne legyen kétszer kiszámolva az, ami mindkét jelentésben szerepel.
:::

```file name=meresek.log for=pj-monitor
# időpont név szerepkör lemez foglalt memória foglalt
2027-03-03T08:10+01:00 web01 web 500 365 16384 9830
2027-03-03T07:05Z bk01 mentés 2000 1760 8192 1024
2027-03-03T07:35Z db01 adatbázis 1000 640 65536 41000
2027-03-03T08:30+01:00 web02 web 100 84 8192 4096
```

```file name=monitor.toml for=pj-monitor
# A szervermonitor beállításai. Ami innen hiányzik, annál a beépített érték marad.
csend_perc = 20

[szerepek.web]
figyelem = 70
kritikus = 85

[szerepek."adatbázis"]
figyelem = 60
```

:::hint for=pj-monitor level=1
Kezdd a beállításokkal, a monitor többi részétől külön. Egy függvény kapja meg a TOML-ból jött szótárt, és adja vissza a készet. Ezt néhány `assert` sorral fájl nélkül is ki tudod próbálni.
:::

:::hint for=pj-monitor level=2
A beépített értékeket is tedd ugyanolyan alakú szótárba, mint amilyen a fájlból jön: `csend_perc`, `alap`, `szerepek`. Így az összerakás és az ismeretlen kulcsok keresése is ugyanezen a szerkezeten halad. Vigyázz a belső szótárak másolatára.
:::

:::hint for=pj-monitor level=3
A két jelentés közös forrása legyen egyetlen szótár, a `jelentes.json` tartalma. A szöveges jelentés sorai ebből is előállíthatók, és akkor a kettő nem mondhat ellent egymásnak. Mindkét fájlt `.uj` néven írd meg, és csak a legvégén nevezd át.
:::

:::solution for=pj-monitor
A mintaadatban a `db01` lemeze 64, a memóriája 62,6 százalékon áll. A beépített 70-es határral még `OK` volna, de a fájlban 60 szerepel, ezért `FIGYELEM`. A `kritikus` hiányzik a fájlból, és marad a beépített 85. Ha a programod itt `KeyError` hibát ad, akkor a belső szótárat az `update` lecserélte ahelyett, hogy kiegészítette volna.

Miért áll meg a program rossz értéknél, és miért nem áll meg ismeretlen kulcsnál? Az ismeretlen kulcs mellett még minden értékről tudjuk, mennyi: ott az alapérték. Egy `figyelem = 95`, `kritikus = 85` párosról viszont nem lehet eldönteni, mit szeretett volna az üzemeltető, és egy rosszul riasztó monitor rosszabb, mint egy álló.

A `jelentes.json` haszna a következő szakaszokban látszik majd: egy weboldal vagy egy másik program ebből dolgozhat, anélkül hogy a szöveges táblázatot kellene szétszednie. Ha a jelentés szövegén változtatsz, azokat nem zavarja.
:::

:::summary
- A CSV egyforma sorok táblázata. A `csv` modul olvassa és írja, mert a mezőben is lehet elválasztó jel. Megnyitás: kódolás és `newline=""`.
- CSV-ben minden érték szöveg. A magyar Excel fájljához `delimiter=";"`, `utf-8-sig` és a tizedesvessző cseréje kell. Az azonosító maradjon szöveg.
- A JSON egymásba ágyazott listák és szótárak szövegként. `loads`, `dumps` szöveggel, `load`, `dump` fájllal.
- Oda-vissza a tuple lista lesz, a szám kulcs szöveg lesz, a halmaz és az időpont nem írható ki. Próbáld ki: `vissza(szovegge(x)) == x`.
- Beágyazott adatnál minden lépés előtt: mi van most a kezemben? Szótárhoz kulcs, listához sorszám vagy ciklus.
- A `get` alapértéke a hiányzó kulcsra jön, a `null` értékre nem.
- Hibás alak: az értelmező szól, a jelzett helytől visszafelé keress. Hibás tartalom: a saját ellenőrzésed szól, az úttal és a kapott értékkel.
- Beállítás az, amit nem a programozó akar átírni. Alapérték, rá a fájl, belső szótáranként. Az ismeretlen kulcsra szólj.
- Formátumválasztásnál azt kérdezd: ki olvassa, egyformák-e a rekordok, ember írja-e, folyamatosan nő-e, és mi veszne el.
- Következik a [24. fejezet](chapter:P11): keresés szövegben minta alapján.
:::
