---
id: F3
title: "Szövegkódolás: ASCII, Unicode, UTF-8"
title_en: "Text encoding: ASCII, Unicode, UTF-8"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Megmondod, milyen szám tartozik egy karakterhez, és mi a különbség karakter, kódpont és bájt között.", competency: computing-fundamentals}
  - {id: o2, text: "Szöveget bájtokká alakítasz és vissza, és bitekből is megmagyarázod, hogyan működik a UTF-8.", competency: computing-fundamentals}
  - {id: o3, text: "A hibás ékezetekből felismered, melyik kódolás keveredett össze, és eldöntöd, helyreállítható-e a szöveg.", competency: computing-fundamentals}
  - {id: o4, text: "Megtalálod az egyformának látszó, mégis különböző szövegek eltérését, és összehasonlítás előtt egységes alakra hozod őket.", competency: computing-fundamentals}
  - {id: o5, text: "Helyesen méred és vágod a szöveget, ha a korlát bájtban van megadva.", competency: computing-fundamentals}
terms: [karakter, kódpont, ASCII, Unicode, kódolás, UTF-8, kódlap, karakterkrikszkraksz, helyettesítő karakter, normalizálás, kombináló jel, láthatatlan karakter, BOM]
exempt: {}
---

# Szövegkódolás: ASCII, Unicode, UTF-8

A [9. fejezet](chapter:F2) végén kiderült, hogy a memóriában csak számok vannak, és mi döntjük el, hogyan olvassuk őket. A szöveg sem kivétel: a betű is szám. Amíg mindenki ugyanazt a táblázatot használja, erről tudni sem kell. Amikor nem, akkor lesz a `Győr` helyett `GyÅ‘r` vagy `Gyõr`, akkor nem talál meg a kereső egy nevet, amely ott van a szemed előtt, és akkor áll le egy program azzal, hogy `UnicodeDecodeError`.

Ezek a hibák rejtélyesnek látszanak, mert a képernyőn a **végeredményt** látod, nem az okot. Bájtok szintjén viszont mindegyik percek alatt megfejthető. A fejezet ezt a módszert tanítja meg.

A végén az adatvizsgálód szövegeket is boncol, így együtt lesz a teljes eszköz: méret, szám, szöveg. Utána pedig egy új, önálló programot tervezel: két helyről összemásolt névsort tisztítasz meg.

:::prereq chapter=F2
A [9. fejezetből](chapter:F2) ezekre lesz szükség:

- Egy bájt két tizenhatos jegy: `f"{szam:02X}"`; nyolc bit: `f"{szam:08b}"`.
- A maszk és az eltolás: `szam & 0b111111` az alsó hat bitet adja, `szam >> 6` a fölötte lévőket.
- Az a gondolat, hogy ugyanaz a bájt többféleképpen olvasható, és magából a bájtból nem derül ki, melyik olvasat a jó.

Korábbról: ciklus szöveg karakterein, listaértelmezés, `join`, szótár, függvény.
:::

## A betű is szám

Minden [[karakter|karakternek]] van egy sorszáma. A Python két függvénnyel fordít oda és vissza: az `ord` a karakter számát adja, a `chr` a számhoz tartozó karaktert.

```python id=ex1 level=1
for karakter in "Az ő!":
    print(repr(karakter), ord(karakter), f"U+{ord(karakter):04X}")
print(chr(65), chr(337), chr(0x20AC))
print(ord("a") - ord("A"), chr(ord("G") + 32))
```

```output for=ex1
'A' 65 U+0041
'z' 122 U+007A
' ' 32 U+0020
'ő' 337 U+0151
'!' 33 U+0021
A ő €
32 g
```

:::explain for=ex1
- L1: Öt karakter; a szóköz és a felkiáltójel is az.
- L2: A `repr` idézőjelek között mutatja a karaktert, így a szóköz is látszik. A szám a karakter [[kódpont|kódpontja]]; tizenhatosban, `U+` előtaggal szokás írni.
- L3: Visszafelé: 65 az `A`, 337 az `ő`, a 0x20AC pedig az euró jele.
- L4: A kis- és a nagybetű között mindig 32 a különbség, vagyis egyetlen bit. Ezt az 1960-as években szándékosan rendezték így.
:::

A táblázat első 128 helye az [[ASCII]]: az angol betűk, a számjegyek, az írásjelek és néhány vezérlő karakter, például a sorvége (10) és a tabulátor (9). Ehhez hét bit elég. A világ többi írásjele a [[Unicode]] táblázatában kapott számot, amelynek az első 128 helye változatlanul az ASCII.

```python id=ex2 level=1
for nev in ("0", "9", "A", "Z", "a", "z", "Á", "ő", "€"):
    print(f"{nev}: {ord(nev)}", end="  ")
print()
nevek = ["Zoltán", "aladár", "Ádám", "Béla"]
print(sorted(nevek))
print("10" < "9", ord("1") < ord("9"))
```

```output for=ex2
0: 48  9: 57  A: 65  Z: 90  a: 97  z: 122  Á: 193  ő: 337  €: 8364  
['Béla', 'Zoltán', 'aladár', 'Ádám']
True True
```

:::explain for=ex2
- L1: Néhány határ a táblázatból.
- L2: Az `end="  "` miatt egy sorba kerülnek. A sorrend: számjegyek, nagybetűk, kisbetűk, és mindezek után az ékezetesek.
- L3: Sorvége a felsorolás után.
- L4: Négy név, vegyes kezdőbetűkkel.
- L5: A `sorted` a kódpontokat hasonlítja, nem az ábécét. Ezért kerül a kisbetűs `aladár` a `Zoltán` mögé, az `Ádám` pedig a végére.
- L6: Ugyanez az oka annak, hogy szövegként a `"10"` kisebb a `"9"`-nél: már az első karakter eldönti.
:::

:::concept id=fo-kodpont covers="bi:ord bi:chr bi:ascii" title="Karakter és kódpont, ord, chr, ascii"
**Milyen problémát old meg?** A gép csak számot tud tárolni. Kell egy közös táblázat arról, melyik szám melyik írásjelet jelenti, különben két gép nem érti egymás szövegeit.

**Hogyan működik?** A Unicode minden karakternek kódpontot ad 0 és 0x10FFFF között. Az `ord("ő")` 337, a `chr(337)` `"ő"`. A Python szövege kódpontok sorozata: a `len` is ezeket számolja, és a `<` is ezeket hasonlítja össze.

**Mire használjuk?** Ha egy szöveg furcsán viselkedik, írasd ki a kódpontjait, vagy az egészet az `ascii(szoveg)` hívással: ez minden nem ASCII-karaktert a számával mutat. Amit a szem nem lát (láthatatlan jel, hasonló betű), az a számokból azonnal kiderül.

**Mire figyelj?** A kódpont még nem bájt. Azt mondja meg, **melyik** karakterről van szó, azt nem, hogyan kerül a fájlba. A `sorted` sorrendje nem a magyar ábécé.
:::

:::claim id=c-ord
Az `ord` egy karakter Unicode-kódpontját adja vissza egész számként; a `chr` ennek a fordítottja.
:::

:::claim id=c-ascii
Az ASCII 7 bites kód, amelyet nyolcbites bájtba ágyazva, nulla felső bittel szokás továbbítani.
:::

:::claim id=c-str
A Python szövegei Unicode-kódpontok megváltoztathatatlan sorozatai.
:::

## Hogyan lesz belőle bájt?

A kódpont 1 114 111-ig mehet, egy bájt viszont csak 255-ig. Kell egy szabály, amely a kódpontokból bájtokat készít: ez a [[kódolás]]. A ma általános szabály a [[UTF-8]]. Az ASCII-karaktereket egyetlen bájton hagyja, a többire kettőt, hármat vagy négyet használ.

```python id=ex3 level=1
for karakter in "Aő€😀":
    kodolt = karakter.encode("utf-8")
    hexa = " ".join([f"{b:02X}" for b in kodolt])
    print(f"{karakter} U+{ord(karakter):04X} -> {hexa} ({len(kodolt)} bájt)")

szoveg = "Győr"
adat = szoveg.encode("utf-8")
print(adat)
print(len(szoveg), "karakter,", len(adat), "bájt")
print(adat.decode("utf-8") == szoveg)
```

```output for=ex3
A U+0041 -> 41 (1 bájt)
ő U+0151 -> C5 91 (2 bájt)
€ U+20AC -> E2 82 AC (3 bájt)
😀 U+1F600 -> F0 9F 98 80 (4 bájt)
b'Gy\xc5\x91r'
4 karakter, 5 bájt
True
```

:::explain for=ex3
- L1: Négy karakter a táblázat négy részéből.
- L2: Az `encode` szövegből bájtokat készít.
- L3: A bájtsorozaton végighaladva **számokat** kapsz, 0 és 255 között. Ezért formázható tizenhatosként.
- L4: Egy, kettő, három és négy bájt.
- L6: Egy városnév, benne egy ékezetes betűvel.
- L7: Ez kerül a fájlba, az adatbázisba vagy a hálózatra.
- L8: A Python a bájtsorozatot `b'…'` alakban írja ki: ami ASCII, az betűként látszik, a többi `\x` után tizenhatosban.
- L9: Négy karakter, öt bájt. A hossz tehát attól függ, mit kérdezel.
- L10: A `decode` a fordított irány: ugyanazzal a szabállyal az eredeti szöveget adja vissza.
:::

:::figure id=f-utf8 src=utf8.svg alt="Az ő betű útja: karakter ő, kódpont U+0151, bitjei 101 010001. A két bájtos UTF-8 minta 110xxxxx 10xxxxxx, a helyekre beírt bitekkel 11000101 10010001, tizenhatosban C5 91. Alatta a minták táblázata egy, két, három és négy bájtra. Alul ugyanez a két bájt cp1252 kódlappal olvasva: Å és ‘."
Fent az `ő` betű átalakítása lépésenként, középen a négy bájtminta, lent ugyanaz a két bájt egy másik táblázattal olvasva.
:::

### A UTF-8 bitjei

A szabályban az a szép, hogy a bájtok **megmondják magukról**, hol tartunk. A `0`-val kezdődő bájt önálló karakter. A `110`, `1110`, `11110` kezdet egy két, három, négy bájtos karakter elejét jelzi. A `10` kezdetű bájt mindig folytatás.

```python id=ex4 level=2
def szerep(bajt):
    """Mit jelent egy bájt a UTF-8 szövegben?"""
    if bajt < 0b10000000:
        return "önálló karakter"
    if bajt < 0b11000000:
        return "folytatás"
    if bajt < 0b11100000:
        return "két bájtos karakter eleje"
    if bajt < 0b11110000:
        return "három bájtos karakter eleje"
    return "négy bájtos karakter eleje"

for bajt in "bő 5€".encode("utf-8"):
    print(f"{bajt:02X} {bajt:08b} {szerep(bajt)}")
```

```output for=ex4
62 01100010 önálló karakter
C5 11000101 két bájtos karakter eleje
91 10010001 folytatás
20 00100000 önálló karakter
35 00110101 önálló karakter
E2 11100010 három bájtos karakter eleje
82 10000010 folytatás
AC 10101100 folytatás
```

:::explain for=ex4
- L1: Egyetlen bájtról dönt, a szomszédai nélkül.
- L2: Leírás.
- L3: 0-val kezdődik:
- L4: ASCII.
- L5: `10`-val kezdődik:
- L6: egy korábban elkezdett karakter része.
- L7: `110`-val kezdődik:
- L8: még egy bájt jön utána.
- L9: `1110`-val kezdődik:
- L10: még kettő jön.
- L11: Ami maradt, `11110`-val kezdődik: még három jön.
- L13: Négy karakter és egy szóköz, összesen nyolc bájt.
- L14: Bárhol kezded olvasni, legfeljebb három bájtot kell visszalépned a karakter elejéig. A `10` kezdetű bájtok átugrásával karaktereket is számolhatsz.
:::

Most nézzük meg a két bájtos esetet kézzel, oda és vissza. Az `ő` kódpontja 337, kettes alakban `101010001`: kilenc bit. A két bájtos mintában (`110xxxxx 10xxxxxx`) tizenegy hely van, tehát elfér.

```python id=ex5 level=2
kod = ord("ő")
elso = 0b11000000 | kod >> 6
masodik = 0b10000000 | kod & 0b111111
print(f"{kod:011b} -> {elso:08b} {masodik:08b}")
print(bytes([elso, masodik]), bytes([elso, masodik]).decode("utf-8"))

vissza = (elso & 0b11111) << 6 | masodik & 0b111111
print(vissza, chr(vissza))
```

```output for=ex5
00101010001 -> 11000101 10010001
b'\xc5\x91' ő
337 ő
```

:::explain for=ex5
- L1: 337.
- L2: A felső bitek: hat bittel jobbra tolva, elé a `110` jelzés.
- L3: Az alsó hat bit maszkkal kivágva, elé a `10` jelzés.
- L4: A tizenegy jegyű alakot vágd ketté gondolatban: öt és hat jegy. Ezek látszanak a két bájt végén.
- L5: A `bytes` számok listájából bájtsorozatot készít. A beépített átalakító szerint is ez az `ő`.
- L7: Visszafelé: a jelzőbiteket maszkkal levágjuk, és a két részt összetoljuk.
- L8: Ugyanaz a szám, ugyanaz a betű.
:::

:::concept id=fo-bytes covers="bytes bi:bytes meth:encode meth:decode" title="Szöveg és bájtsorozat, encode, decode"
**Milyen problémát old meg?** A programban karakterekkel dolgozol, de a fájlban, a hálózaton és az adatbázisban bájtok vannak. A határon mindkét irányban át kell alakítani.

**Hogyan működik?** A `szoveg.encode("utf-8")` bájtsorozatot ad (`bytes`), az `adat.decode("utf-8")` szöveget. A bájtsorozat elemei számok: `b"A"[0]` értéke 65. Szeletelni, összefűzni, ciklussal bejárni lehet, módosítani nem.

**Mire használjuk?** Fájlolvasásnál, hálózati adatnál, tömörítésnél, ellenőrző összegnél mindig bájt az alap. Programon belül végig maradj a szövegnél: **beolvasáskor dekódolj, kiíráskor kódolj**.

**Mire figyelj?** A `b"alma" == "alma"` hamis, hibaüzenet nélkül. Összefűzni sem lehet őket. A kódolás nevét mindig add meg: ha a rendszer alapértelmezésére bízod, a programod más gépen máshogy viselkedhet.
:::

:::claim id=c-utf8
A UTF-8 a karaktereket 1–4 oktetten kódolja, és az ASCII-tartományt változatlanul megőrzi.
:::

:::claim id=c-bytes
A `bytes` objektum egyes bájtok megváltoztathatatlan sorozata.
:::

:::claim id=c-json
Zárt rendszeren kívül küldött JSON-szöveget kötelező UTF-8-ban kódolni.
:::

## Amikor rossz táblázattal olvasnak

A UTF-8 előtt minden régió saját, 256 helyes táblázatot használt, vagyis [[kódlap|kódlapot]]. A felső 128 helyen Nyugat-Európában más betűk álltak, mint nálunk. Ezek a fájlok máig velünk vannak: régi programok exportjai, archív levelek, mérőműszerek adatai.

```python id=ex6 level=2
adat = "Győr".encode("utf-8")
for kodlap in ("utf-8", "cp1252", "cp1250", "cp852"):
    print(f"{kodlap:>7}: {adat.decode(kodlap)}")

print("ő kódja:", "ő".encode("cp1250"), "ő".encode("cp852"), "ő".encode("utf-8"))
regi = "Győr, fűtés".encode("cp1250")
print(regi.decode("cp1252"))
```

```output for=ex6
  utf-8: Győr
 cp1252: GyÅ‘r
 cp1250: GyĹ‘r
  cp852: Gy┼Ĺr
ő kódja: b'\xf5' b'\x8b' b'\xc5\x91'
Gyõr, fûtés
```

:::explain for=ex6
- L1: Öt bájt, UTF-8 szabállyal.
- L2: Négy különböző olvasat. A `cp1252` a nyugat-európai, a `cp1250` a közép-európai Windows táblázata, a `cp852` a régi magyar DOS-é.
- L3: Csak az első helyes. A többi egy bájtot egy karakternek vesz, ezért lett az egy `ő` betűből kettő.
- L5: Ugyanaz a betű három táblázatban, három különböző bájttal.
- L6: A fordított eset: régi fájl,
- L7: nyugati táblázattal olvasva. Ebből lesz a jól ismert `õ` és `û`.
:::

Az eredmény a [[karakterkrikszkraksz]] (mojibake). A külseje elárulja az okát:

| Amit látsz | Mi történt? | Helyreállítható? |
| --- | --- | --- |
| `GyÅ‘r`, `SzabÃ³` (egy betűből kettő lett) | UTF-8 adatot egybájtos kódlappal olvastak | igen, amíg minden bájt megvan |
| `Gyõr`, `fûtés` (hullám és kalap) | cp1250 adatot cp1252-vel olvastak | igen |
| `Gy�r` (rombusz kérdőjellel) | egybájtos adatot UTF-8-ként olvastak | nem: az eredeti bájt elveszett |
| `Gy?r` | olyan kódlapba írták, amelyben nincs ilyen betű | nem |

A harmadik eset azért más, mert a UTF-8 szabályait nem minden bájtsorozat teljesíti. A Python ilyenkor alapból megáll:

```python id=ex7 level=2 expect=error
regi = "Győr".encode("cp1250")
print(regi)
print(regi.decode("utf-8"))
```

```output for=ex7
UnicodeDecodeError: 'utf-8' codec can't decode byte 0xf5 in position 2: invalid start byte
```

:::explain for=ex7
- L1: Négy bájt: az `ő` itt egyetlen bájt, az `F5`.
- L2: Még kiírható.
- L3: Az `F5` binárisan `11110101`; ilyen bájt érvényes UTF-8 szövegben soha nem fordul elő. A hibaüzenet megmondja a bájtot (`0xf5`) és a helyét (2, nullától számolva).
:::

Ez a hiba **segítség**: azt mondja, hogy az adat nem az, aminek hitted. Az `errors` argumentummal lehet mást kérni helyette:

```python id=ex8 level=2
regi = "Győr".encode("cp1250")
print(regi.decode("utf-8", errors="replace"))
print(regi.decode("utf-8", errors="ignore"))
print(regi.decode("cp1250"))

print("Győr".encode("ascii", errors="replace"))
elrontott = "Győr".encode("utf-8").decode("cp1252")
print(elrontott, "->", elrontott.encode("cp1252").decode("utf-8"))
```

```output for=ex8
Gy�r
Gyr
Győr
b'Gy?r'
GyÅ‘r -> Győr
```

:::explain for=ex8
- L1: Ugyanaz a négy bájt.
- L2: A `replace` a hibás bájt helyére a [[helyettesítő karakter|helyettesítő karaktert]] (U+FFFD) teszi. Látszik, hogy baj van, de az eredeti bájt elveszett.
- L3: Az `ignore` nyom nélkül eldobja. Ez a legveszélyesebb: a `Gyr` hibátlannak látszó, hamis adat.
- L4: A valódi megoldás: a megfelelő táblázat.
- L6: Kódoláskor a `replace` kérdőjelet ír.
- L7: Előállítunk egy tipikus krikszkrakszot,
- L8: és visszacsináljuk: ugyanazzal a táblázattal vissza bájtokká, majd helyesen dekódolva. Ez azért sikerül, mert egyetlen bájt sem veszett el.
:::

:::claim id=c-replace
Dekódoláskor az `errors="replace"` a hibás adatot U+FFFD helyettesítő karakterre cseréli, kódoláskor kérdőjelre.
:::

:::claim id=c-ignore
Az `errors="ignore"` a hibás adatot további jelzés nélkül kihagyja.
:::

### Meg lehet állapítani a kódolást?

Biztosan nem, de a UTF-8 jól felismerhető. A szabályai olyan szigorúak, hogy egy magyar szöveg régi kódlapban szinte soha nem teljesíti őket véletlenül *(egyszerűsítés: rövid szövegnél előfordulhat)*. Ha a bájtok érvényes UTF-8-at adnak, elfogadhatod. Ha nem, a kódlapot a **tartalomból** kell kitalálni: melyik olvasat ad értelmes magyar szöveget?

Néha a fájl eleje is segít. A [[BOM]] (bájtsorrend-jel) az U+FEFF karakter a szöveg legelején. Egyes Windows-programok a UTF-8 fájlok elé is odaírják.

```python id=ex9 level=2
def ervenyes_utf8(adat):
    """Igaz, ha az adat hibátlan UTF-8."""
    return adat.decode("utf-8", errors="ignore").encode("utf-8") == adat

for adat in (b"Gy\xc5\x91r", b"Gy\xf5r", b"Gyor"):
    print(adat, ervenyes_utf8(adat))

fajl = "név;kor".encode("utf-8-sig")
print(fajl)
print(repr(fajl.decode("utf-8")))
print(repr(fajl.decode("utf-8-sig")))
```

```output for=ex9
b'Gy\xc5\x91r' True
b'Gy\xf5r' False
b'Gyor' True
b'\xef\xbb\xbfn\xc3\xa9v;kor'
'\ufeffnév;kor'
'név;kor'
```

:::explain for=ex9
- L1: Kérdés, igen–nem válasszal.
- L2: Leírás.
- L3: Ha volt hibás bájt, az `ignore` kihagyta, és visszakódolva rövidebb adatot kapunk. Itt a kihagyás nem rejt el semmit, mert éppen azt nézzük, történt-e.
- L5: UTF-8, cp1250 és tiszta ASCII.
- L6: Az ASCII is érvényes UTF-8, tehát ott nincs mit eldönteni.
- L8: Az `utf-8-sig` kódolás a szöveg elé BOM-ot ír.
- L9: Az első három bájt: `EF BB BF`.
- L10: Sima UTF-8-ként olvasva a jel a szövegben marad. Az első oszlop neve `\ufeffnév` lesz, és a program szerint „nincs név oszlop”.
- L11: Az `utf-8-sig` olvasáskor le is veszi. Ha nincs BOM, az sem baj.
:::

:::claim id=c-bom
A Microsoft által bevezetett, a Pythonban `utf-8-sig` nevű változat a fájl elejére az `EF BB BF` bájtokat írja.
:::

:::claim id=c-ervenytelen
A UTF-8 dekódolónak kötelező elutasítania az érvénytelen bájtsorozatokat.
:::

## Egyformának látszik, mégsem az

Az `é` kétféleképpen is leírható: egyetlen kódponttal, vagy egy `e` betűvel és egy utána írt [[kombináló jel|kombináló jellel]], amely ráteszi az ékezetet. A képernyőn nincs különbség.

```python id=ex10 level=2
import unicodedata

egyben = "Éva"
bontva = "E\u0301va"
print(egyben, bontva, egyben == bontva, len(egyben), len(bontva))
for karakter in bontva:
    print(f"U+{ord(karakter):04X} {unicodedata.name(karakter)}")

print(unicodedata.normalize("NFC", bontva) == egyben)
print(len(unicodedata.normalize("NFD", egyben)))
```

```output for=ex10
Éva Éva False 3 4
U+0045 LATIN CAPITAL LETTER E
U+0301 COMBINING ACUTE ACCENT
U+0076 LATIN SMALL LETTER V
U+0061 LATIN SMALL LETTER A
True
4
```

:::explain for=ex10
- L1: A `unicodedata` a Python beépített Unicode-táblázata.
- L3: Ahogy a billentyűzeted írja.
- L4: A `\u0301` egy karakter a kódpontjával megadva: a kombináló éles ékezet. Így érkezhet például egy Mac-ről másolt fájlnév.
- L5: Két azonosnak látszó név, amely nem egyenlő, és a hosszuk is más.
- L6: Karakterenként
- L7: a név is lekérdezhető; ebből kiderül, mi az a láthatatlan különbség.
- L9: A [[normalizálás]] NFC alakja összevonja, amit lehet. Ezután már egyenlők.
- L10: Az NFD alak szétbontja. A két alak közül bármelyik jó, ha **mindkét** oldalon ugyanazt használod.
:::

:::concept id=fo-normalizalas covers="mod:unicodedata" title="Normalizálás, unicodedata"
**Milyen problémát old meg?** Ugyanaz az írásjel több kódpontsorozattal is leírható. Az `==` a kódpontokat hasonlítja össze, ezért két azonos név különbözőnek számíthat.

**Hogyan működik?** A `unicodedata.normalize("NFC", szoveg)` egységes, összevont alakra hozza a szöveget, az `"NFD"` betűre és jelre bontja. A `unicodedata.name(kar)` a karakter hivatalos nevét, a `unicodedata.combining(kar)` kombináló jelnél nem nulla számot ad.

**Mire használjuk?** Összehasonlítás, keresés, szótárkulcs, ismétlődésszűrés előtt. A szokásos sorrend: NFC, szóközök rendbe tétele, kisbetűsítés, és csak utána `==`.

**Mire figyelj?** A normalizált alak **összehasonlításra** való; a kiíráshoz tartsd meg az eredetit. A normalizálás nem javít krikszkrakszot, és nem veszi le az ékezetet. Jelszót és aláírt adatot soha ne alakíts át, mert ott minden bájt számít.
:::

:::claim id=c-normalize
A `normalize` olyan egységes alakra hozza a szöveget, amelyben a betű és az utána álló kombináló jel egyetlen karakterré válhat, így az összehasonlítás nem jelez hamis eltérést.
:::

:::claim id=c-canonical
Kanonikusan egyenértékűek azok a karaktersorozatok, amelyek ugyanazt az elvont karaktert jelölik, és helyesen megjelenítve mindig ugyanúgy néznek ki.
:::

A másik gyakori ok a [[láthatatlan karakter]]. A leggyakoribbak:

| Kódpont | Neve | Honnan jön? |
| --- | --- | --- |
| U+00A0 | nem törhető szóköz | weboldalról, Wordből másolt szöveg |
| U+200B | nulla szélességű szóköz | weboldal, csevegőprogram |
| U+00AD | feltételes elválasztójel | tördelt dokumentum |
| U+FEFF | BOM | fájl eleje |

## Hány karakter fér bele?

A korlátot sok rendszer **bájtban** adja meg: adatbázismező, hálózati csomag, fájlnév. Ha karakterben számolsz, az angol tesztadat átmegy, az első ékezetes név elbukik. És ha a bájtoknál vágsz, kettévághatsz egy karaktert.

```python id=ex11 level=2
nev = "Tűzoltó Őrs"
print(len(nev), "karakter,", len(nev.encode("utf-8")), "bájt")

nyers = nev.encode("utf-8")
print(nyers[:2], nyers[:2].decode("utf-8", errors="replace"))
for hossz in (2, 3, 8):
    print(hossz, repr(nyers[:hossz].decode("utf-8", errors="ignore")))
```

```output for=ex11
11 karakter, 14 bájt
b'T\xc5' T�
2 'T'
3 'Tű'
8 'Tűzolt'
```

:::explain for=ex11
- L1: Tizenegy karakter, három ékezetes betűvel.
- L2: Minden magyar ékezetes betű egy bájttal többet kér.
- L4: Bájtban mérünk, tehát bájtokat is vágunk.
- L5: A második bájt után az `ű` fele maradt: a csonka karakterből helyettesítő jel lesz.
- L6: Három vágási hossz.
- L7: A csonka véget itt eldobjuk. Ez az `ignore` egyik helyes használata: tudjuk, hogy csak az általunk levágott karakter maradéka veszhet el. A 8 bájtos vágás a `Tűzolt` szónál áll meg, mert az `ó` már nem fér el egészben.
:::

## A gyakorlatban

:::practice id=pr-masolt-parancs kind=sysadmin
**„De hát ott van!”** Egy kolléga a belső tudásbázisból másolta be a gépnevet a figyelő beállításai közé. A figyelő szerint a gép ismeretlen, pedig a két név betűről betűre azonosnak látszik. Újragépelve működik. Az újragépelés megoldja az esetet, de nem mondja meg az okot, és holnap valaki megint másolni fog.
:::

```python id=ex12 level=3
import unicodedata

def gyanus(szoveg):
    """Láthatatlan vagy szokatlan karakterek: (hely, kódpont, név)."""
    talalatok = []
    for hely, karakter in enumerate(szoveg):
        if karakter in "\u00a0\u200b\u00ad\ufeff" or unicodedata.combining(karakter):
            talalatok.append((hely, f"U+{ord(karakter):04X}", unicodedata.name(karakter)))
    return talalatok

ismert = {"srv-db01", "srv-web01"}
masolt = "srv-db01\u200b"
print(masolt, masolt in ismert, len(masolt))
print(gyanus(masolt))
print(gyanus("srv\u00adweb01"))
print(ascii(masolt))
```

```output for=ex12
srv-db01​ False 9
[(8, 'U+200B', 'ZERO WIDTH SPACE')]
[(3, 'U+00AD', 'SOFT HYPHEN')]
'srv-db01\u200b'
```

:::explain for=ex12
- L1: A karakterek nevéhez.
- L3: Bármilyen szövegre használható vizsgáló.
- L4: Leírás.
- L5: Ide gyűlnek a találatok.
- L6: A hely is kell, hogy a hibát meg lehessen keresni.
- L7: A négy gyakori láthatatlan karakter és minden kombináló jel.
- L8: Három adat egy tuple-ben.
- L9: A teljes lista, vagy üres lista.
- L11: A figyelő által ismert gépek.
- L12: A másolt név végén egy nulla szélességű szóköz ül.
- L13: Nyolc karakter látszik, de kilenc van. A `strip` nem segítene, mert ez a jel nem számít szóköznek.
- L14: Pontos diagnózis: hol van, és mi az.
- L15: A feltételes elválasztójel még ravaszabb, mert kötőjelnek látszhat.
- L16: A gyors módszer: az `ascii` minden nem ASCII-karaktert kiírva mutat meg.
:::

:::practice id=pr-partnerek kind=enterprise
**Hány partnerünk van?** A cég két rendszerből von össze partnerlistát. Az egyik szerint 3, a másik szerint 3 partner van, a közös listában 6 lett, pedig ugyanarról a három cégről van szó. Az eltérések: bontott ékezet, nem törhető szóköz, kis- és nagybetű. A megoldás egy **összehasonlító kulcs**: a megjelenített név marad az eredeti, a rendszer viszont a kulcs alapján dönt.
:::

```python id=ex13 level=3
import unicodedata

def kulcs(nev):
    """Összehasonlításra való alak; kiírni az eredetit kell."""
    egyseges = unicodedata.normalize("NFC", nev)
    return " ".join(egyseges.split()).lower()

szamlazo = ["Kövér és Társa Kft.", "Őri Bt.", "Alma Zrt."]
raktar = ["Ko\u0308ve\u0301r és Társa Kft.", "O\u030bri\u00a0Bt.", "ALMA  Zrt."]
print("Nyersen:", len(set(szamlazo + raktar)))

partnerek = {}
for nev in szamlazo + raktar:
    partnerek.setdefault(kulcs(nev), []).append(nev)
for nevek in partnerek.values():
    print(nevek[0], "-", len(nevek), "forrásban")
```

```output for=ex13
Nyersen: 6
Kövér és Társa Kft. - 2 forrásban
Őri Bt. - 2 forrásban
Alma Zrt. - 2 forrásban
```

:::explain for=ex13
- L1: A normalizáláshoz.
- L3: Egy helyen áll, hogy mit tekintünk azonosnak. Ha a szabály változik, csak ezt kell módosítani.
- L4: Leírás.
- L5: Előbb az ékezetek.
- L6: A `split` argumentum nélkül minden szóközfajtánál vág, a nem törhetőnél is; a `join` egyetlen szóközzel fűzi vissza.
- L8: Az egyik rendszer nevei.
- L9: A másiké, három különböző „láthatatlan” eltéréssel.
- L10: Hat különböző szöveg.
- L12: Kulcs → az eredeti nevek listája.
- L13: Mindkét lista egyben.
- L14: Az azonos kulcsú nevek egy helyre kerülnek.
- L15: Partnerenként
- L16: az első forrás írásmódja jelenik meg.
:::

:::alternatives id=alt-kodolas
| Helyzet | Jó választás | Miért? | Rossz választás |
| --- | --- | --- | --- |
| Új fájl, új rendszer | UTF-8 | minden írásjelet tud, ez a közös nyelv | helyi kódlap |
| CSV, amelyet Excelben nyitnak meg | `utf-8-sig` | a BOM-ból az Excel felismeri a kódolást | sima UTF-8, ha krikszkraksz lesz belőle |
| Ismeretlen eredetű fájl | előbb UTF-8 próba, utána kódlap a tartalom alapján | a UTF-8 szigorú, tévedni ritkán lehet | `errors="ignore"` |
| Hibás bájt egy fontos adatban | megállni és kivizsgálni | az adat nem az, aminek hitted | kérdőjelre cserélni és továbbmenni |
| Hibás bájt egy naplósorban | `errors="replace"` | egy sor miatt ne álljon le a figyelés | leállás |
| Azonosság eldöntése | normalizált, kisbetűs kulcs | nem zavarja a láthatatlan eltérés | nyers `==` |
:::

:::claim id=c-excel
A BOM-mal mentett UTF-8 CSV-fájlt az Excel közvetlenül, helyes ékezetekkel nyitja meg.
:::

:::misconception id=m-unicode-utf8
**Tévhit:** A Unicode és a UTF-8 ugyanaz. **Valójában:** a Unicode a táblázat (melyik karakter melyik szám), a UTF-8 az egyik szabály, amely a számokból bájtokat készít. **Miért fontos:** a hibák a kettő **között** keletkeznek. A kódpont jó, csak rossz szabállyal olvasták a bájtokat.
:::

:::misconception id=m-sima-szoveg
**Tévhit:** Ez „sima szöveges fájl”, nincs kódolása. **Valójában:** minden szöveges fájl bájtokból áll, és csak valamilyen szabállyal olvasható. **Miért fontos:** ha nem tudod a szabályt, a program találgat, és ékezetes betűknél téved.
:::

:::misconception id=m-csere
**Tévhit:** A krikszkrakszot cserékkel kell javítani: `Ã¡` helyett `á`, és így tovább. **Valójában:** ez a tünetet kezeli, és minden új betűnél kimarad valami. **Miért fontos:** a rossz olvasat egyetlen lépéssel visszacsinálható, az összes betűre egyszerre. Még jobb a forrásnál, a beolvasásnál javítani.
:::

:::misconception id=m-len
**Tévhit:** A `len(szoveg)` megmondja, mennyi helyet foglal. **Valójában:** kódpontokat számol. **Miért fontos:** a hely bájtban, a látható hossz írásjelekben számít, és ez a három szám egymástól is eltérhet.
:::

## Feladatok

:::worked id=mo-export
**A feladat** Egy raktárprogram havi kimutatást ad. A jelentésben a `Hűtőszekrény` szó `H�t�szekr�ny` alakban jelenik meg. A beolvasó sor így néz ki: `adat.decode("utf-8", errors="replace")`. Mi volt az eredeti kódolás, és hogyan kell olvasni?

**Terv** A rombuszos jelentésből nem lehet visszafelé dolgozni, mert ott a bájtok már elvesztek. Az eredeti adat kell. Utána: (1) megnézzük a nyers bájtokat; (2) kizárjuk a UTF-8-at; (3) végigpróbáljuk a szóba jövő kódlapokat, és a tartalom alapján döntünk.

**Megvalósítás** A döntést rábízhatjuk a szemünkre, de száz fájlnál ez nem megy. Kell valami, ami méri, „mennyire magyar” az eredmény. Egyszerű mérce: a nem ASCII-karakterek közül hány magyar ékezetes betű.

```python id=ex14 level=3
MAGYAR = "áéíóöőúüűÁÉÍÓÖŐÚÜŰ"
adat = b"H\xfbt\xf5szekr\xe9ny; 2 db"
print("Nem ASCII bájtok:", [f"{b:02X}" for b in adat if b > 127])

def pont(szoveg):
    """A nem ASCII-karakterek hányad része magyar betű (0 és 1 között)."""
    idegen = [k for k in szoveg if ord(k) > 127]
    if not idegen:
        return 1
    return sum([k in MAGYAR for k in idegen]) / len(idegen)

for kodlap in ("cp1252", "cp1250", "cp852"):
    szoveg = adat.decode(kodlap)
    print(f"{kodlap}: {pont(szoveg):.2f}  {szoveg}")
```

```output for=ex14
Nem ASCII bájtok: ['FB', 'F5', 'E9']
cp1252: 0.33  Hûtõszekrény; 2 db
cp1250: 1.00  Hűtőszekrény; 2 db
cp852: 0.67  Hűt§szekrÚny; 2 db
```

**Ellenőrzés** A `cp1250` minden betűje magyar, és a szó értelmes. A `cp1252` majdnem jó, éppen ezért csalóka: az `é` mindkettőben ugyanott van, csak az `ő` és az `ű` árulja el. A `cp852` 0,67 pontot kapott, pedig értelmetlen: a pontszám javaslat, a győztest szemmel is meg kell nézni. Ha a kimutatásban véletlenül csak `á` és `é` lett volna, a két olvasat azonos, és nem is lehetne dönteni. A tanulság: (1) mindig a nyers bájtoktól indulj, ne a megjelenített szövegtől; (2) a `replace` a beolvasásnál csendben tönkretette az adatot, hibaüzenettel az első napon kiderült volna; (3) a mérce becslés, ezért az eredményt valódi `ő` és `ű` betűt tartalmazó szövegen ellenőrizd.
:::

:::explain for=ex14
- L1: A tizennyolc magyar ékezetes betű.
- L2: A nyers bájtok egy sora, ahogy a fájlban vannak.
- L3: Három 127 fölötti bájt, és egyik sem `C3` vagy `C5`. A magyar szöveg UTF-8-ban tele van ezekkel, tehát ez nem az.
- L5: A mérce.
- L6: Leírás.
- L7: Csak ezek árulkodnak; az ASCII-betűk minden kódlapban azonosak.
- L8: Ha nincs ilyen,
- L9: nincs ellenérv.
- L10: Az igaz 1-nek, a hamis 0-nak számít az összegben.
- L12: A három szóba jövő táblázat.
- L13: Ugyanaz az adat mindegyikkel.
- L14: A pontszám és a szöveg együtt: a gép javasol, te döntesz.
:::

:::exercise id=gy-utf8 objective="o1 o2" kind=program ladder=guided check=gy_utf8
**Saját UTF-8 kódoló.** Írd meg az átalakítást az `encode` nélkül, bitműveletekkel. Az eredmény mindig számok listája. A minták:

| Kódpont | Bájtok |
| --- | --- |
| 0x7F-ig | `0xxxxxxx` |
| 0x7FF-ig | `110xxxxx 10xxxxxx` |
| 0xFFFF-ig | `1110xxxx 10xxxxxx 10xxxxxx` |
| efölött | `11110xxx 10xxxxxx 10xxxxxx 10xxxxxx` |

1. A `karakter_bajtjai(karakter)` egyetlen karakter bájtjait adja. Kezdd az egy- és a kétbájtos esettel (`ex5`), futtasd, és csak utána vedd fel a másik kettőt.
2. A `bajtok(szoveg)` a teljes szöveg bájtjait adja, egyetlen listában.
3. A `karakterek_szama(lista)` a kész bájtokból mondja meg, hány karakter van benne, visszaalakítás nélkül.

Ellenőrizd magad: `bytes(bajtok("Győr")) == "Győr".encode("utf-8")`.
:::

```python starter=gy-utf8
# 1. Egy karakter bájtjai.
def karakter_bajtjai(karakter):
    kod = ord(karakter)
    return [kod]


# 2. A teljes szöveg bájtjai.
def bajtok(szoveg):
    return []


# 3. Hány karakter van a bájtokban?
def karakterek_szama(lista):
    return len(lista)


for szoveg in ("A", "ő", "€", "😀"):
    print(szoveg, [f"{b:02X}" for b in karakter_bajtjai(szoveg)[:4] if b < 256])
print(karakterek_szama(bajtok("Győr")))
```

```python solves=gy-utf8
def karakter_bajtjai(karakter):
    """Egy karakter UTF-8 bájtjai."""
    kod = ord(karakter)
    if kod <= 0x7F:
        return [kod]
    if kod <= 0x7FF:
        return [0b11000000 | kod >> 6, 0b10000000 | kod & 0b111111]
    if kod <= 0xFFFF:
        return [
            0b11100000 | kod >> 12,
            0b10000000 | kod >> 6 & 0b111111,
            0b10000000 | kod & 0b111111,
        ]
    return [
        0b11110000 | kod >> 18,
        0b10000000 | kod >> 12 & 0b111111,
        0b10000000 | kod >> 6 & 0b111111,
        0b10000000 | kod & 0b111111,
    ]


def bajtok(szoveg):
    """A teljes szöveg UTF-8 bájtjai egy listában."""
    lista = []
    for karakter in szoveg:
        lista.extend(karakter_bajtjai(karakter))
    return lista


def karakterek_szama(lista):
    """Minden karakternek pontosan egy olyan bájtja van, amely nem folytatás."""
    return sum([bajt >> 6 != 0b10 for bajt in lista])


for szoveg in ("A", "ő", "€", "😀"):
    print(szoveg, [f"{b:02X}" for b in karakter_bajtjai(szoveg)])
print(karakterek_szama(bajtok("Győr")))
```

:::hint for=gy-utf8 level=1
A folytató bájtok mindig hat bitet visznek. Három bájtnál tehát a kódpontot 6 + 6 bitre és egy maradékra kell vágni: melyik rész mennyivel van eltolva? A harmadik függvényhez az `ex4` segít: melyik bájtfajtából van karakterenként pontosan egy?
:::

:::hint for=gy-utf8 level=2
Három bájt: `0b11100000 | kod >> 12`, majd `0b10000000 | (kod >> 6 & 0b111111)`, végül `0b10000000 | (kod & 0b111111)`. Négynél ugyanez 18-tól indul. Egy listát a másik végéhez az `extend` fűz. Folytató bájt az, amelyre `bajt >> 6 == 0b10`; a többit számold.
:::

:::solution for=gy-utf8
A négy ág ugyanazt csinálja, csak egyre több hatbites darabbal: a legfelső darab megkapja a hosszt jelző kezdetet, a többi a `10`-et.

Tipikus hibák: (1) kimarad a maszk a középső bájtoknál, és a felső bitek belelógnak a jelzésbe; (2) a határ `< 0x7FF`, ezért éppen a határon lévő karakter rossz ágra kerül; (3) `append` az `extend` helyett, és listák listája lesz belőle; (4) a karakterek számlálása a `bajt < 128` feltétellel, ami az ékezetes betűket kihagyja.

Ugyanezt a munkát az `encode` egy lépésben elvégzi. Saját programban azt használd; ezt azért volt érdemes megírni, mert mostantól a `C5 91` nem varázsszó.
:::

:::exercise id=gy-levag objective="o5" kind=debug ladder=independent check=gy_levag
**Eltűnő ügyfelek.** Egy régi rendszer névmezője **bájtban** korlátozott. A program előbb megnézi, belefér-e a név, és ha nem, levágja. Két bejelentés jött: egyes neveket a rendszer visszadob, mert „túl hosszú”, mások végén pedig `�` áll. Két hiba van, függvényenként egy. A levágott név a **leghosszabb** olyan eleje legyen az eredetinek, amely elfér, csonka karakter nélkül.
:::

```python starter=gy-levag
def belefer(szoveg, hely):
    """Igaz, ha a szöveg UTF-8-ban elfér ennyi bájton."""
    return len(szoveg) <= hely


def levag(szoveg, hely):
    """A szöveg leghosszabb eleje, amely elfér ennyi bájton."""
    return szoveg.encode("utf-8")[:hely].decode("utf-8", errors="replace")


for nev in ("Kiss Anna", "Őry Örs", "Szűcs Győző"):
    print(nev, belefer(nev, 9), repr(levag(nev, 9)))
```

```python solves=gy-levag
def belefer(szoveg, hely):
    """Igaz, ha a szöveg UTF-8-ban elfér ennyi bájton."""
    return len(szoveg.encode("utf-8")) <= hely


def levag(szoveg, hely):
    """A szöveg leghosszabb eleje, amely elfér ennyi bájton."""
    return szoveg.encode("utf-8")[:hely].decode("utf-8", errors="ignore")


for nev in ("Kiss Anna", "Őry Örs", "Szűcs Győző"):
    print(nev, belefer(nev, 9), repr(levag(nev, 9)))
```

:::hint for=gy-levag level=1
Írd ki az `Őry Örs` karaktereinek és bájtjainak számát, és vesd össze azzal, amit a `belefer` mond. A másodiknál nézd meg a levágott bájtokat **dekódolás előtt**: mi az utolsó bájt, és minek a része?
:::

:::hint for=gy-levag level=2
A korlát bájtban van, tehát a kódolt alak hosszát kell mérni. A levágásnál a csonka karakter maradékát el kell hagyni, nem helyettesíteni: az `errors` másik értéke ezt teszi. Gondold végig, miért nem veszhet el így más.
:::

:::solution for=gy-levag
**Az első hiba:** a `len(szoveg)` karaktert mér. **Ellenőrzés:** az `Őry Örs` 7 karakter, de 9 bájt. **Javítás:** `len(szoveg.encode("utf-8"))`.

**A második hiba:** a `replace` a kettévágott karakter helyére `�` jelet tesz, amely ráadásul **három** bájt, így az eredmény hosszabb lehet a megengedettnél. **Javítás:** `errors="ignore"`. Itt ez biztonságos, mert a bemenet érvényes szöveg volt, tehát hibás bájt csak a vágás helyén lehet.

Vigyázz a látszatmegoldással: a `szoveg[:hely]` karaktert vág, és ékezetes neveknél túl hosszú marad. A `szoveg[: hely // 2]` pedig mindig elfér, de fölöslegesen rövidít.
:::

:::exercise id=gy-kereso objective="o4" kind=program ladder=transfer check=gy_kereso
**Ékezet nélkül is megtalálja.** Egy könyvtár katalógusában a látogató telefonról keres, és sokszor ékezet nélkül ír: `arvizturo`. A találat ettől még kell. Írj két függvényt:

- A `kulcs(szoveg)` keresésre alkalmas alakot ad: kisbetűs, ékezetek nélkül, a szélein szóköz nincs, belül pedig minden szóközsorozat (a nem törhető is) egyetlen szóköz. A nulla szélességű szóköz (U+200B) és a feltételes elválasztójel (U+00AD) eltűnik.
- A `keres(cimek, minta)` azoknak a címeknek a listáját adja, **eredeti alakban** és sorrendben, amelyekben a minta bárhol szerepel. Üres vagy csak szóközből álló mintára üres lista.

A fejezet az ékezet elhagyását nem mutatta meg. Induljon ki a gondolat abból, mit csinál az NFD alak az `é` betűvel.
:::

```python starter=gy-kereso
import unicodedata


def kulcs(szoveg):
    """Keresésre alkalmas alak."""
    return szoveg


def keres(cimek, minta):
    """A mintát tartalmazó címek, eredeti alakban."""
    return []


cimek = ["Árvíztűrő tükörfúrógép", "Őszi kert", "Az öreg halász"]
print(kulcs("  Őszi   KERT "))
print(keres(cimek, "arvizturo"))
```

```python solves=gy-kereso
import unicodedata


def kulcs(szoveg):
    """Keresésre alkalmas alak: kisbetűs, ékezet és láthatatlan jelek nélkül."""
    bontott = unicodedata.normalize("NFD", szoveg)
    betuk = [k for k in bontott if not unicodedata.combining(k) and k not in "\u200b\u00ad"]
    return " ".join("".join(betuk).lower().split())


def keres(cimek, minta):
    """A mintát tartalmazó címek, eredeti alakban."""
    keresett = kulcs(minta)
    if not keresett:
        return []
    return [cim for cim in cimek if keresett in kulcs(cim)]


cimek = ["Árvíztűrő tükörfúrógép", "Őszi kert", "Az öreg halász"]
print(kulcs("  Őszi   KERT "))
print(keres(cimek, "arvizturo"))
```

:::hint for=gy-kereso level=1
Írasd ki az `"é"` NFD alakjának kódpontjait. Az ékezet külön karakter lett; ha azt kihagyod, a betű marad. A kereséshez a mintát és a címet is ugyanazon a függvényen vidd át, de az eredménybe az eredeti cím kerüljön.
:::

:::hint for=gy-kereso level=2
`unicodedata.combining(k)` az ékezeteknél nem nulla. Lépések: NFD; a kombináló jelek és a két láthatatlan karakter kihagyása; `lower()`; `" ".join(....split())`. A `keres` előre kiszámolja a minta kulcsát, és ha az üres, rögtön üres listát ad: az üres szöveg ugyanis minden szövegben benne van.
:::

:::solution for=gy-kereso
A kulcs itt szándékosan **többet** mos össze, mint a partnerlistánál: a `kor` és a `kór` is azonos lesz. Keresésnél ez hasznos, mert a látogató kiválasztja a jót. Azonosságnál (ugyanaz a partner-e?) hiba volna: `Kovács` és `Kovacs` lehet két ember. Mindig a feladat dönti el, mit tekintesz egyformának.

Tipikus hibák: (1) kézzel írt cseretábla, amelyből kimarad az `ű` vagy a nagybetűk; (2) az eredménybe a kulcs kerül az eredeti cím helyett; (3) üres mintára minden cím megjelenik; (4) csak a címet vagy csak a mintát alakítja át.
:::

## Ellenőrző kérdések

:::check id=k-ord objective=o1
Mennyi a `chr(ord("a") + 2)` értéke?

- [ ] `"a2"`
  A számokkal számolunk, nem szöveget fűzünk.
- [x] `"c"`
  Az `a` után két hellyel a `c` áll.
- [ ] 99
  Ez az `ord("c")`; a `chr` karaktert ad vissza.
:::

:::solution for=k-ord
`"c"`.

Az angol betűk kódpontjai egymás után jönnek, ezért lehet velük számolni. Az ékezeteseknél ez nem igaz: az `á` nincs az `a` mellett.
:::

:::check id=k-kodpont-bajt objective=o1
Melyik állítás igaz az `ő` betűre?

- [ ] A kódpontja `C5 91`.
  Ez a UTF-8 bájtsorozata.
- [x] A kódpontja U+0151, és ez UTF-8-ban két bájt.
  A táblázat és az átalakítási szabály két külön dolog.
- [ ] Egyetlen bájt, mert egyetlen betű.
  Egy régi kódlapban igen, UTF-8-ban nem.
:::

:::solution for=k-kodpont-bajt
U+0151, két bájt.

A kódpont mindig ugyanaz. A bájtok a kódolástól függnek: `C5 91`, `F5` vagy `8B`.
:::

:::check id=k-hossz objective=o2
Mennyi a `len("fűtő".encode("utf-8"))`?

- [ ] 4
  Ez a karakterek száma.
- [x] 6
  Két ASCII-betű egy-egy bájt, a két ékezetes kettő-kettő.
- [ ] 8
  Csak az ékezetes betűk foglalnak két bájtot.
:::

:::solution for=k-hossz
6 bájt.

A magyar ékezetes betűk mind kétbájtosak, ezért fejben is könnyű: karakterszám plusz az ékezetes betűk száma.
:::

:::check id=k-folytatas objective=o2
Egy bájt kettes alakja `10010001`. Mit tudsz róla, ha UTF-8 szövegből való?

- [ ] Ez egy önálló karakter.
  Az `0`-val kezdődne.
- [x] Egy több bájtos karakter folytatása.
  A `10` kezdet mindig folytatást jelez.
- [ ] Hibás adat.
  Magában állva az lenne, de egy karakter belsejében szabályos.
:::

:::solution for=k-folytatas
Folytató bájt.

Lépj vissza addig, amíg `10`-zel kezdődő bájtot látsz; ami előtte áll, az a karakter eleje.
:::

:::check id=k-mojibake objective=o3
Egy webáruház rendelésein `KovÃ¡cs` látszik `Kovács` helyett. Mi történt?

- [ ] A vevő rosszul írta be a nevét.
  Ilyet senki nem gépel, és minden ékezetes névnél ugyanaz a minta.
- [x] UTF-8 adatot egybájtos kódlappal olvastak.
  Egy betűből kettő lett: ez a jellegzetes nyoma.
- [ ] cp1250 adatot olvastak cp1252-vel.
  Abból egy betű helyén egy másik lenne, például `õ`.
:::

:::solution for=k-mojibake
UTF-8 bájtokat olvastak nyugat-európai kódlappal.

Az `á` két bájtja `C3 A1`; külön-külön olvasva `Ã` és `¡`. A javítás a beolvasásnál: a helyes kódolás megadása.
:::

:::check id=k-elveszett objective=o3
Melyik szövegből állítható vissza biztosan az eredeti név?

- [ ] `Gy�r�`
  A helyettesítő jel minden hibás bájt helyén ugyanaz, az eredeti bájt elveszett.
- [ ] `Gy?r?`
  Kérdőjel lett minden ismeretlen betűből.
- [x] `GyÅ‘rÅ‘`
  Minden bájt megvan, csak rossz táblázattal látod.
:::

:::solution for=k-elveszett
A harmadikból.

A krikszkraksz csúnyább, mégis jobb hír, mint a szép egyforma kérdőjelek. A másik kettőnél az eredeti forráshoz kell visszamenni.
:::

:::check id=k-ignore objective=o3
Egy számlázó importja `UnicodeDecodeError` hibával leáll. Mi a helyes első lépés?

- [ ] `errors="ignore"`, hogy lefusson
  A nevekből nyom nélkül eltűnnek betűk, és ez kerül a számlákra.
- [x] Megnézni a hibaüzenetben jelzett bájtot és a fájl eredetét.
  A hiba azt jelzi, hogy az adat kódolása más, mint amit feltételezel.
- [ ] Megkérni a partnert, hogy ne használjon ékezetet
  Ez nem az okot szünteti meg.
:::

:::solution for=k-ignore
Megkeresni az okot.

A hibaüzenetben ott a bájt és a helye. Ha például `0xf5` és magyar a forrás, jó tipp a cp1250.
:::

:::check id=k-normal objective=o4
Két fájlnév azonosnak látszik, de az `==` hamis. A hosszuk 9 és 10. Mi a legvalószínűbb ok?

- [ ] Az egyik kisbetűs.
  Az látszana, és a hossz nem változna.
- [x] Az egyikben bontott ékezet vagy láthatatlan karakter van.
  A többlet egy kódpont, amelyet a képernyő nem mutat meg külön.
- [ ] A Python hibás összehasonlítása
  Az `==` pontosan azt teszi, amit ígér: kódpontokat hasonlít.
:::

:::solution for=k-normal
Bontott ékezet vagy láthatatlan karakter.

Írasd ki `ascii(nev)` segítségével mindkettőt, és azonnal látszik, melyik az.
:::

:::check id=k-jelszo objective=o4
Hol **nem** szabad normalizálni és kisbetűsíteni?

- [ ] Partnernevek összevetésénél
  Ott éppen ez kell.
- [ ] Keresőmezőnél
  Ott is hasznos.
- [x] Jelszó ellenőrzésénél
  Ott a pontos egyezés a cél, és a változtatás gyengíti a védelmet.
:::

:::solution for=k-jelszo
Jelszónál.

Az összehasonlító kulcs mindig döntés arról, mit tekintünk egyformának. A jelszónál semmi mást, csak önmagát.
:::

:::check id=k-mezo objective=o5
Egy adatbázismező 20 bájtos. Hány **karakteres** magyar név fér el benne biztosan?

- [ ] 20
  Csak akkor, ha nincs benne ékezetes betű.
- [x] 10
  A legrosszabb esetben minden betű kétbájtos.
- [ ] 5
  Négybájtos karakterekkel ez volna a biztos határ, de magyar betű nincs ilyen.
:::

:::solution for=k-mezo
10.

A gyakorlatban ne karakterszabályt alkoss, hanem a kódolt hosszat mérd.
:::

:::check id=k-vagas objective=o5
Mi a baj ezzel: `nev.encode("utf-8")[:15].decode("utf-8")`?

- [ ] Semmi, ez a helyes levágás.
  Csak akkor, ha a vágás éppen karakterhatárra esik.
- [x] Ha a 15. bájt egy karakter közepére esik, `UnicodeDecodeError` jön.
  A csonka karakter nem érvényes UTF-8.
- [ ] Karaktert vág, nem bájtot.
  A szelet a kódolt alakon van, tehát bájtot vág.
:::

:::solution for=k-vagas
Kettévághat egy karaktert.

Az ilyen hiba ritkán jön elő, és mindig egy bizonyos névnél. Tesztadatnak ezért válassz sok ékezetes betűt.
:::

## Vizsgafeladat

:::exam id=v-felismero objective="o2 o3" check=v_felismero
**Milyen kódolású ez a fájl?** Egy levéltár több ezer szöveges fájlt kapott, harminc év anyagát. Mindegyikről el kell dönteni, hogyan olvasható. Magyar szövegek; a szóba jövő kódolások: ASCII, UTF-8, UTF-16 (BOM-mal), cp1250 és cp852.

1. Milyen sorrendben vizsgálnád őket, és miért pont abban?
2. Írj `kodolas(adat)` függvényt, amely a bájtok alapján a kódolás nevét adja: `"utf-8-sig"`, `"utf-16"`, `"ascii"`, `"utf-8"`, `"cp1250"` vagy `"cp852"`.
3. Melyik két eredményben bíznál meg teljesen, és melyikben csak részben? Hogyan szűrnéd ki, amit embernek kell megnéznie?
:::

:::solution for=v-felismero
A sorrend a bizonyosság sorrendje. A BOM egyértelmű jel, ezért az első. Az ASCII a UTF-8 előtt áll, mert minden ASCII-szöveg érvényes UTF-8 is. A UTF-8 szabályai szigorúak, tehát ha teljesülnek, elfogadjuk. A két kódlap marad a végére, mert ott minden bájtsorozat „érvényes”, és csak a tartalom dönt.

```python id=ex15 level=3
MAGYAR = "áéíóöőúüűÁÉÍÓÖŐÚÜŰ"

def kodolas(adat):
    """A legvalószínűbb kódolás neve."""
    if adat[:3] == b"\xef\xbb\xbf":
        return "utf-8-sig"
    if adat[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return "utf-16"
    if all(bajt < 128 for bajt in adat):
        return "ascii"
    if adat.decode("utf-8", errors="ignore").encode("utf-8") == adat:
        return "utf-8"
    return max(("cp1250", "cp852"), key=lambda nev: magyar_betuk(adat, nev))

def magyar_betuk(adat, nev):
    """Hány magyar ékezetes betű van ebben az olvasatban?"""
    return sum([k in MAGYAR for k in adat.decode(nev, errors="replace")])

for nev in ("ascii", "utf-8", "utf-8-sig", "utf-16", "cp1250", "cp852"):
    szoveg = "Leltar 1994" if nev == "ascii" else "Győri fűtőmű, 1994. április"
    print(f"{nev:>9} -> {kodolas(szoveg.encode(nev))}")
```

```output for=ex15
    ascii -> ascii
    utf-8 -> utf-8
utf-8-sig -> utf-8-sig
   utf-16 -> utf-16
   cp1250 -> cp1250
    cp852 -> cp852
```

A BOM-os és a UTF-8 eredményben lehet bízni, az ASCII-nál pedig mindegy, melyik táblázattal olvasod. A két kódlapnál a döntés becslés. Embernek azt érdemes megmutatni, ahol a két pontszám közel van egymáshoz, vagy ahol a jobbik olvasatban is maradt nem magyar betű. Fontos az is, hogy az **eredeti fájlok megmaradjanak**: ha a becslés téves volt, csak azokból lehet javítani.
:::

:::explain for=ex15
- L1: A mérce ugyanaz, mint a mintafeladatban.
- L3: Egyetlen döntés, több lépésben.
- L4: Leírás.
- L5: Három bájt a legelején.
- L6: Ezt szövegszerkesztő írta oda.
- L7: A UTF-16 BOM-ja két bájt; a sorrendjük a bájtsorrendet is elárulja.
- L8: A `decode("utf-16")` ezt magától figyelembe veszi.
- L9: Ha minden bájt 128 alatti,
- L10: minden szóba jövő olvasat azonos.
- L11: Oda-vissza alakítva változatlan?
- L12: Akkor érvényes UTF-8.
- L13: A maradéknál a több magyar betűt adó táblázat nyer.
- L15: A számláló külön függvény, mert önállóan is ellenőrizhető.
- L16: Leírás.
- L17: A `replace` itt csak a méréshez kell: a kódlapok néhány helye üres.
- L19: Mind a hat esetet kipróbáljuk.
- L20: ASCII-ban nincs ékezet, ezért ott más a szöveg.
- L21: Mindegyik sorban ugyanannak a névnek kell állnia kétszer.
:::

## A saját programod

:::project id=pj-vizsgalo builds_on="F1 F2" thread=inspector check=pj_vizsgalo
**Az adatvizsgáló, 3. változat.** A [8. fejezetben](chapter:F1) méreteket, a [9. fejezetben](chapter:F2) számokat vizsgált. Most a szöveg kerül sorra, mindkét irányból: karakterekből bájtok, bájtokból karakterek.

**Mit tudjon a program?** A méretek és a `szám` sorok kezelése változatlan. Két új sorfajta jön.

A `szöveg` (vagy `szoveg`) szó, egy szóköz, és utána **a sor végéig minden** a vizsgált szöveg, a végén lévő szóközökkel együtt:

| Sor eleje | Tartalma | `szöveg Győr` esetén |
| --- | --- | --- |
| `Karakterek:` | a kódpontok száma | `Karakterek: 4` |
| `Kódpontok:` | `U+` és legalább négy tizenhatos jegy | `Kódpontok: U+0047 U+0079 U+0151 U+0072` |
| `UTF-8:` | a bájtok és a számuk | `UTF-8: 47 79 C5 91 72 (5 bájt)` |
| `Rejtett:` | a láthatatlan és a kombináló jelek kódpontja, vagy `nincs` | `Rejtett: nincs` |

Rejtettnek számít az U+00A0, az U+00AD, az U+200B, az U+FEFF és minden kombináló jel, az előfordulás sorrendjében.

A `bájtok` (vagy `bajtok`) szó után kétjegyű tizenhatos számok állnak, szóközzel elválasztva:

| Sor eleje | Tartalma | `bájtok 47 79 F5 72` esetén |
| --- | --- | --- |
| `Kódolás:` | `ASCII`, `UTF-8` vagy `nem UTF-8` | `Kódolás: nem UTF-8` |
| `Szövegként:` | UTF-8-ként olvasva; ha nem az, `cp1250` szerint | `Szövegként: Győr` |

- A kulcsszó kis- vagy nagybetűje nem számít. Szöveg nélküli `szöveg`, bájt nélküli `bájtok` és hibás bájt (`5`, `1FF`, `ZZ`) esetén `Nem értem` jön, és a program tovább kérdez.
- A végén az eddigi két összesítő sor után: `Vizsgált szövegek: 2` (a két új sorfajta együtt).

**Amit te döntesz el:** hogyan választ a főciklus a most már négyféle sor között. Az előző változatban valószínűleg volt egy `strip` a beolvasás körül. Gondold végig, mit tesz ez a szöveg végén álló szóközzel és a nem törhető szóközzel.
:::

:::hint for=pj-vizsgalo level=1
Vedd fel egyesével a két sorfajtát, és mindkettőnél a függvényt írd meg előbb, amely a kiírandó sorokat adja vissza; ezt billentyűzet nélkül is ki tudod próbálni. A beolvasott sort hagyd meg érintetlenül egy változóban, és a tisztított alakot csak a döntéshez használd.
:::

:::hint for=pj-vizsgalo level=2
A szöveg kivágása: `nyers[len("szöveg ") :]`, mert a két írásmód ugyanolyan hosszú. A kulcsszó: `nyers.split(" ")[0].lower()`. Egy bájt akkor jó, ha pontosan két jegyű, és mindkét jegy szerepel a `0123456789abcdef` jegyek között; utána `bytes([...])`. A UTF-8 próba az `ex9` függvénye. A `cp1250` néhány helye üres, ezért ott `errors="replace"` kell.
:::

:::solution for=pj-vizsgalo
A program négyféle sort ismer, és mindegyikhez egy értelmező és egy jelentéskészítő függvény tartozik. A méretek és a számok függvényei változatlanok maradtak; a főciklusban a kulcsszó egy szótárból választja ki, melyik pár dolgozik. Egy ötödik sorfajta már csak egy új bejegyzés volna.

A legtöbb hibát a `strip` okozza: a Python a nem törhető szóközt is szóköznek veszi, ezért a sor végéről éppen azt vágná le, amit meg kellene mutatni.

Próbáld ki az eszközt valódi gyanúsítottakon: másolj be egy nevet egy weboldalról, egy PDF-ből és egy levélből. A [8. fejezetben](chapter:F1) megkezdett program ezzel kerek egész. Később, amikor már fájlokat is tudsz olvasni, bármelyik fájl elejét megnézheted vele.
:::

### Önálló program

A következő program nem folytatása semminek. Olvasd el a leírást, írd le a tervedet, és csak utána kezdj kódot írni.

:::project id=pj-nevsor builds_on="P5 P6 P7 F3" check=pj_nevsor
**Egy névsor két helyről.** Egy kórus titkára két listát másolt egymás alá: az egyik a telefonjáról jött, a másik egy régi program exportjából. Van, aki kétszer szerepel, de a listában nem látszik azonosnak; néhány névben krikszkraksz van; néhányban fölösleges szóköz. Ebből kell tiszta névsor és névtábla a fellépésre.

A program soronként egy nevet olvas, üres sorra befejezi, és ezt írja ki:

| Sor | Tartalma |
| --- | --- |
| a nevek | minden tag **egyszer**, az első előfordulás sorrendjében, soronként egy, tiszta alakban |
| `Tagok: 5` | ennyi különböző tag van |
| `Ismétlődés: 2` | ennyi beírt sor bizonyult ismétlésnek |
| `Javítva: 3` | ennyi beírt sorban volt krikszkraksz |
| `Nem fér ki: Szentgyörgyi-Horváth Annamária (30)` | a 24 karakternél hosszabb nevek, soronként egy, a látható karakterek számával |

A tiszta alak szabályai:

- A krikszkrakszot vissza kell alakítani. A régi program a UTF-8 bájtokat `latin-1` kódlappal olvasta: `Szabó` helyett `SzabÃ³` áll. A hibátlan neveket ez a lépés nem ronthatja el.
- Az ékezetes betűk egyetlen kódpontból állnak.
- A név szélein nincs szóköz, a szavak között pontosan egy van. A nem törhető szóköz is szóköz.
- Két név azonos, ha a tiszta alakjuk megegyezik; a kis- és nagybetű különbsége nem számít. A `Kovacs` és a `Kovács` viszont két különböző név.

**Amit te döntesz el:** minden mást. Milyen lépésekre bontod egy név útját? Számít a lépések sorrendje? Honnan tudja a program, hogy egy név krikszkrakszos? A tervhez vedd ezt a négy sort, és írd le mindegyik útját a tiszta alakig: `Szabó Kálmán`, `SzabÃ³ KÃ¡lmÃ¡n`, `SZABÓ  KÁLMÁN`, `Őri Örs`.
:::

:::hint for=pj-nevsor level=1
Kezdd azzal a programmal, amely csak beolvas, és minden nevet változatlanul kiír. Utána egyetlen név tisztítását írd meg külön függvényben, lépésenként, és minden lépést próbálj ki külön. A krikszkraksz felismeréséhez kérdezd meg: a javítás **sikerült-e**? Az `Őri` név betűi egyáltalán leírhatók `latin-1` kódlappal?
:::

:::hint for=pj-nevsor level=2
A `latin-1` a 0–255 kódpontokat ismeri. Ha a névben van ennél nagyobb, nem ilyen krikszkraksz. Különben: `vissza = nev.encode("latin-1").decode("utf-8", errors="replace")`; ha ebben `"\ufffd"` van, a név eredetileg is jó volt, maradjon. Ezt a lépést **a szóközök rendbe tétele előtt** végezd, mert az elrontott szövegben egy bájtból nem törhető szóköz is lehet. Az ismétlődéshez egy halmaz kell a kisbetűs alakokkal.
:::

:::solution for=pj-nevsor
Egy név útja: javítás, normalizálás, szóközök. A sorrend számít. Az `à` betű második bájtja `A0`, amely `latin-1` szerint nem törhető szóköz: ha előbb a szóközöket rendezed, a javításhoz szükséges bájt elvész. Általános szabály: előbb a **legalsó** szintet hozd rendbe (bájtok), aztán a karaktereket, és a végén a szavakat.

A felismerés trükkje, hogy a program nem mintákat keres (`Ã¡`, `Ã©`…), hanem **megpróbálja** a visszaalakítást, és megnézi, érvényes-e az eredmény. A helyes `Kovács` ezen elbukik, mert a magában álló `E1` bájt nem érvényes UTF-8, tehát a név érintetlen marad.

Kérdések a saját megoldásodhoz. Ki tudod próbálni egyetlen név tisztítását a teljes program nélkül? Mi történik, ha a lista első sora krikszkrakszos, és a tiszta változat csak később jön? Mit kellene módosítani, ha a titkár harmadik listája `cp1250`–`cp1252` keveredést tartalmazna (`Õri` az `Őri` helyett)? Ha ehhez egyetlen helyen kellene hozzányúlni, jól bontottad részekre.
:::

```python solves=pj-nevsor
import unicodedata

HELY = 24


def javit(nev):
    """Visszaalakítja a latin-1-ként olvasott UTF-8 szöveget; a hibátlant nem bántja."""
    if any(ord(karakter) > 255 for karakter in nev):
        return nev
    vissza = nev.encode("latin-1").decode("utf-8", errors="replace")
    return nev if "\ufffd" in vissza else vissza


def tisztit(nev):
    """Összevont ékezetek, a szavak között egy szóköz."""
    return " ".join(unicodedata.normalize("NFC", nev).split())


tagok = {}  # kisbetűs név -> kiírandó név
ismetlodes = 0
javitva = 0

while True:
    sor = input("Név (üres: vége): ")
    if not sor.strip():
        break
    javitott = javit(sor)
    if javitott != sor:
        javitva += 1
    nev = tisztit(javitott)
    if nev.lower() in tagok:
        ismetlodes += 1
    else:
        tagok[nev.lower()] = nev

print()
for nev in tagok.values():
    print(nev)
print(f"Tagok: {len(tagok)}")
print(f"Ismétlődés: {ismetlodes}")
print(f"Javítva: {javitva}")
for nev in tagok.values():
    if len(nev) > HELY:
        print(f"Nem fér ki: {nev} ({len(nev)})")
```

:::summary
- Három szint: karakter (amit látsz), kódpont (a száma), bájt (ahogy tárolják). `ord` és `chr` az első kettő, `encode` és `decode` a második kettő között fordít.
- A UTF-8 1–4 bájtot használ; az ASCII változatlan. A `10`-val kezdődő bájt folytatás.
- Beolvasáskor dekódolj, kiíráskor kódolj, és mindig add meg a kódolást.
- `Ã³`: UTF-8 rossz kódlappal, javítható. `õ`, `û`: cp1250 nyugati táblázattal. `�` és `?`: az eredeti elveszett.
- A `UnicodeDecodeError` jelzés, nem akadály. Az `errors="ignore"` nyom nélkül töröl.
- Összehasonlítás előtt: NFC, szóközök, kisbetű. Gyanús szövegnél `ascii(szoveg)`.
- A bájtban megadott korlátot a kódolt alakon mérd.
- Következik a [11. fejezet](chapter:F7): hogyan találsz választ magadtól a dokumentációban, a szabványokban és az RFC-kben.
:::
