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

Minden [[karakter|karakternek]] van egy sorszáma. A Python két függvénnyel fordít oda és vissza: az `ord` a karakterhez adja a számot, a `chr` a számhoz a karaktert.

```python id=ex1 level=1 vary="karakter:A|z|5|ő|€"
karakter = "ő"
kod = ord(karakter)
print(kod, f"U+{kod:04X}")
print(chr(kod))
print(chr(kod + 1))
```

```output for=ex1
337 U+0151
ő
Œ
```

:::explain for=ex1
- L2: Az `ord` a karakter [[kódpont|kódpontját]] adja: a sorszámát egy közös, világméretű táblázatban.
- L3: A kódpontot tizenhatosban szokás írni, `U+` előtaggal és legalább négy jeggyel.
- L4: A `chr` a fordított irány: a számhoz tartozó karaktert adja.
- L5: A táblázatban következő karakter. Ékezetes betűknél ez ritkán az ábécé következő betűje.
:::

Az angol betűk viszont sorban jönnek: az `A` után a `B`, az `a` után a `b`. Ezért lehet velük **számolni**:

```python id=ex16 level=1
print(ord("a"), ord("b"), ord("c"))
print(chr(ord("a") + 2))
print(ord("a") - ord("A"))
print(ord("7") - ord("0"))
```

```output for=ex16
97 98 99
c
32
7
```

:::explain for=ex16
- L2: Belülről kifelé: az `a` száma, kettővel nagyobb szám, és az ahhoz tartozó betű.
- L3: A kis- és a nagybetű között mindig 32 a különbség, vagyis egyetlen bit.
- L4: A `"7"` karakter kódja nem 7, hanem 55. A számjegyek is sorban állnak, ezért a `"0"` kódját levonva megkapod a jegy értékét.
:::

:::exercise id=pb-betu objective=o1 kind=predict ladder=try check=pb_betu
**Számolj betűkkel.** Az `A` kódpontja 65, a `0` karakteré 48. A többit ezekből számold ki, futtatás nélkül.
:::

```python starter=pb-betu
# ord("D")
a = 0

# chr(ord("a") + 4)
b = "?"

# ord("9")
c = 0
```

```python solves=pb-betu
a = 68
b = "e"
c = 57
```

:::hint for=pb-betu level=1
A `D` hány hellyel van az `A` után? Az `a` utáni negyedik betű: b, c, és így tovább.
:::

:::solution for=pb-betu
68, `"e"` és 57.

65 + 3 = 68; az `a` után b, c, d, **e**; 48 + 9 = 57. A `"9"` és a 9 tehát két külön dolog: az egyik egy írásjel, a másik egy szám.
:::

A táblázat első 128 helye az [[ASCII]]: az angol betűk, a számjegyek, az írásjelek és néhány vezérlő karakter, például a sorvége (10) és a tabulátor (9). Ehhez hét bit elég. A világ többi írásjele a [[Unicode]] táblázatában kapott számot, amelynek az első 128 helye változatlanul az ASCII. **Egy szöveg akkor ASCII, ha minden kódpontja 128 alatt van.** Ezt a határt még sokszor fogjuk használni.

```python id=ex2 level=1
for jel in ("0", "9", "A", "Z", "a", "z", "Á", "ő", "€"):
    kod = ord(jel)
    if kod < 128:
        print(jel, kod)
    else:
        print(jel, kod, "- nem ASCII")
```

```output for=ex2
0 48
9 57
A 65
Z 90
a 97
z 122
Á 193 - nem ASCII
ő 337 - nem ASCII
€ 8364 - nem ASCII
```

:::explain for=ex2
- L1: Néhány határ a táblázatból. A sorrend: számjegyek, nagybetűk, kisbetűk, és mindezek után az ékezetesek.
- L3: Hét biten 0 és 127 közötti szám fér el.
:::

A sorrendnek van egy kellemetlen következménye. A Python a szövegeket a kódpontok szerint hasonlítja össze, nem az ábécé szerint:

```python id=ex17 level=1
nevek = ["Zoltán", "aladár", "Ádám", "Béla"]
print(sorted(nevek))
print("10" < "9")
print(ord("1"), ord("9"))
```

```output for=ex17
['Béla', 'Zoltán', 'aladár', 'Ádám']
True
49 57
```

:::explain for=ex17
- L2: Minden nagybetű megelőzi a kisbetűket, ezért kerül az `aladár` a `Zoltán` mögé. Az `Á` kódpontja 193, tehát az `Ádám` a lista végén áll.
- L3-4: Szövegként a `"10"` kisebb, mert már az első karakter eldönti: 49 kisebb 57-nél. Ha számokat akarsz sorba rakni, előbb alakítsd őket számmá.
:::

:::exercise id=pb-elrejt objective=o1 kind=program ladder=try recalls="F2.o2 P2.o1" check=pb_elrejt
**Ne áruld el a végét!** Fórumokon a film végét úgy szokás elrejteni, hogy minden betű helyére az ábécében későbbi kerül, például 13 hellyel. Aki véletlenül ránéz, nem érti; aki kíváncsi, visszatolja. Ez nem titkosítás: 25 próbálkozással bárki megfejti.

Írj egy `elrejt(szoveg, lepes)` függvényt. Csak az angol betűket tolja el: a kisbetűből kisbetű, a nagybetűből nagybetű lesz, és a `z` után újra az `a` következik. Minden más karakter marad, az ékezetes betű is. Az `elrejt("Xena, 9 óra", 13)` értéke `"Kran, 9 óen"`. A `lepes` negatív is lehet, ezzel lehet visszafejteni.
:::

```python starter=pb-elrejt
rejtve = elrejt("Xena, 9 óra", 13)
print(rejtve)
print(elrejt(rejtve, -13))
```

```python solves=pb-elrejt
def elrejt(szoveg, lepes):
    """Az angol betűket eltolja az ábécében, a végén körbefordul."""
    eredmeny = ""
    for karakter in szoveg:
        if "a" <= karakter <= "z":
            elso = ord("a")
        elif "A" <= karakter <= "Z":
            elso = ord("A")
        else:
            eredmeny += karakter
            continue
        hely = (ord(karakter) - elso + lepes) % 26
        eredmeny += chr(elso + hely)
    return eredmeny


rejtve = elrejt("Xena, 9 óra", 13)
print(rejtve)
print(elrejt(rejtve, -13))
```

:::hint for=pb-elrejt level=1
Számold végig papíron az `x` betűt. Hányadik az ábécében, ha az `a` a nulladik? Mennyi lesz 13-mal több, és mit kellene kapnod helyette? Ugyanez a kérdés a [9. fejezetben](chapter:F2) is előkerült, amikor egy szám nem fért el, és elölről kezdődött. Ott 256 érték volt, itt mennyi?
:::

:::hint for=pb-elrejt level=2
Négy lépés egy betűre: a kódpontból kivonod az első betű kódpontját, hozzáadod a lépést, veszed a 26-tal vett maradékot, és visszaadod az első betű kódpontját. Az első betű kisbetűnél `a`, nagybetűnél `A`. Ha a kódpontok számításánál elakadsz, nézd meg újra a [2. példát](example:ex16); a szöveg és a szám közötti átalakítás a [2. fejezetben](chapter:P2) kezdődött.
:::

:::solution for=pb-elrejt
A trükk az, hogy a számolás idejére a betű **sorszámot** kap 0 és 25 között. Azon már működik a maradék: 23 + 13 = 36, és 36 % 26 = 10, vagyis a `k`. Ha a maradékot rögtön a kódponttal számolnád, a 26 más helyen fordulna körbe, és betű helyett írásjelet is kaphatnál.

A negatív lépéshez nem kell külön ág. A Python maradéka pozitív osztónál sosem negatív, ezért `(0 - 13) % 26` értéke 13. Az `ó` és az `ő` azért marad ki, mert a kódpontja a `z` után áll.
:::

:::exercise id=pb-idegen objective=o1 kind=program ladder=try check=pb_idegen
**Melyik karakter nem ASCII?** Egy régi rendszer csak ASCII-szöveget fogad el. Írj `idegenek(szoveg)` függvényt, amely a nem ASCII-karakterek kódpontjait adja listában, `"U+0151"` alakban, az előfordulás sorrendjében. Az `idegenek("Győr, Pécs")` eredménye `["U+0151", "U+00E9"]`, az `idegenek("Eger")` eredménye üres lista.
:::

```python starter=pb-idegen
def idegenek(szoveg):
    return []


print(idegenek("Győr, Pécs"))
print(idegenek("Eger"))
```

```python solves=pb-idegen
def idegenek(szoveg):
    talalt = []
    for karakter in szoveg:
        kod = ord(karakter)
        if kod >= 128:
            talalt.append(f"U+{kod:04X}")
    return talalt


print(idegenek("Győr, Pécs"))
print(idegenek("Eger"))
```

:::hint for=pb-idegen level=1
Menj végig a karaktereken, és mindegyiknek kérdezd le a számát. Melyik számtól kezdődik az, ami már nem ASCII? A kiírás formája az [1. példában](example:ex1) van.
:::

:::solution for=pb-idegen
A ciklus megkérdezi minden karaktertől a számát, és a 128-at elérőket gyűjti.

A határ kényes: a 127 még ASCII, a 128 már nem. A `>= 128` és a `> 127` ugyanaz, a `> 128` viszont kihagyna egyet.
:::

:::concept id=fo-kodpont covers="bi:ord bi:chr bi:ascii" title="Karakter és kódpont, ord, chr, ascii"
**Milyen problémát old meg?** A gép csak számot tud tárolni. Kell egy közös táblázat arról, melyik szám melyik írásjelet jelenti, különben két gép nem érti egymás szövegeit.

**Hogyan működik?** A Unicode minden karakternek kódpontot ad 0 és 0x10FFFF között. Az `ord("ő")` 337, a `chr(337)` `"ő"`. A Python szövege kódpontok sorozata: a `len` is ezeket számolja, és a `<` is ezeket hasonlítja össze.

**Miről ismered fel?** Egy szöveg furcsán viselkedik: nem egyenlő azzal, amivel kellene, vagy hosszabb a vártnál. Ilyenkor a kódpontokat kell megnézni. Az `ascii(szoveg)` az egész szöveget kiírja úgy, hogy minden nem ASCII-karakter helyén a száma áll.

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

A kódpont 1 114 111-ig mehet, egy bájt viszont csak 255-ig. Kell egy szabály, amely a kódpontokból bájtokat készít: ez a [[kódolás]]. A ma általános szabály a [[UTF-8]]. Írj be néhány szót, és figyeld, melyik karakterből hány bájt lesz:

:::viz id=v-bajtok kind=encoding
```json
{"title": "Karakter, kódpont, bájt", "samples": [{"label": "Győr", "text": "Győr"}, {"label": "20 €", "text": "20 €"}, {"label": "Kész 😀", "text": "Kész 😀"}]}
```
Felül a karakter, középen a kódpontja, alul a bájtok tizenhatos alakban. Három dolgot keress: hány bájt egy angol betű? Hány egy magyar ékezetes? És hány az euró jele?
:::

Az ASCII-karakterek egyetlen bájton maradnak, és a bájt értéke maga a kódpont. A többi kettőt, hármat vagy négyet kap. Pythonban az `encode` készít szövegből bájtokat, a `decode` pedig vissza:

```python id=ex3 level=1 vary="szoveg:Győr|Eger|20 €|fűtő"
szoveg = "Győr"
adat = szoveg.encode("utf-8")
print(adat)
print(len(szoveg), "karakter,", len(adat), "bájt")
print(adat.decode("utf-8"))
print(list(adat))
```

```output for=ex3
b'Gy\xc5\x91r'
4 karakter, 5 bájt
Győr
[71, 121, 197, 145, 114]
```

:::explain for=ex3
- L2: **Kódolás**: szövegből bájtok. Ez kerül a fájlba, az adatbázisba vagy a hálózatra.
- L3: A Python a bájtsorozatot `b'…'` alakban írja ki. Ami ASCII, az betűként látszik, a többi `\x` után két tizenhatos jeggyel.
- L4: A hossz attól függ, melyik szinten kérdezed.
- L5: **Dekódolás**: bájtokból szöveg, ugyanazzal a szabállyal.
- L6: A bájtsorozat elemei számok, 0 és 255 között.
:::

:::figure id=f-utf8 src=utf8.svg alt="Az ő betű útja: karakter ő, kódpont U+0151, bitjei 101 010001. A két bájtos UTF-8 minta 110xxxxx 10xxxxxx, a helyekre beírt bitekkel 11000101 10010001, tizenhatosban C5 91. Alatta a minták táblázata egy, két, három és négy bájtra. Alul ugyanez a két bájt cp1252 kódlappal olvasva: Å és ‘."
Fent az `ő` betű átalakítása lépésenként, középen a négy bájtminta, lent ugyanaz a két bájt egy másik táblázattal olvasva.
:::

:::exercise id=pb-bajtok objective=o2 kind=predict ladder=try check=pb_bajtok
**Hány bájt?** Számolj fejben, UTF-8 kódolással.
:::

```python starter=pb-bajtok
# len("tükör")
karakter = 0

# len("tükör".encode("utf-8"))
bajt = 0

# len("5 €".encode("utf-8"))
ar = 0
```

```python solves=pb-bajtok
karakter = 5
bajt = 7
ar = 5
```

:::hint for=pb-bajtok level=1
Minden ASCII-karakter egy bájt, a szóköz is. Minden magyar ékezetes betű kettő. Az euró jele három.
:::

:::solution for=pb-bajtok
5, 7 és 5.

t, k, r: három bájt; ü és ö: kettő-kettő. A harmadiknál 1 + 1 + 3.
:::

:::misconception id=m-unicode-utf8
**Tévhit:** A Unicode és a UTF-8 ugyanaz. **Valójában:** a Unicode a táblázat (melyik karakter melyik szám), a UTF-8 az egyik szabály, amely a számokból bájtokat készít. **Miért fontos:** a hibák a kettő **között** keletkeznek. A kódpont jó, csak rossz szabállyal olvasták a bájtokat.
:::

:::concept id=fo-bytes covers="bytes bi:bytes meth:encode meth:decode" title="Szöveg és bájtsorozat, encode, decode"
**Milyen problémát old meg?** A programban karakterekkel dolgozol, de a fájlban, a hálózaton és az adatbázisban bájtok vannak. A határon mindkét irányban át kell alakítani.

**Hogyan működik?** A `szoveg.encode("utf-8")` bájtsorozatot ad (`bytes`), az `adat.decode("utf-8")` szöveget. A bájtsorozat elemei számok: `b"A"[0]` értéke 65. Szeletelni, összefűzni, ciklussal bejárni lehet, módosítani nem.

**Miről ismered fel?** Fájlt olvasol, hálózatról kapsz adatot, tömörítesz vagy ellenőrző összeget számolsz: itt mindig bájt az alap. Programon belül viszont végig maradj a szövegnél: **beolvasáskor dekódolj, kiíráskor kódolj**.

**Mire figyelj?** A `b"alma" == "alma"` hamis, hibaüzenet nélkül. Összefűzni sem lehet őket. A kódolás nevét mindig add meg: ha a rendszer alapértelmezésére bízod, a programod más gépen máshogy viselkedhet.
:::

:::exercise id=pb-valasz objective=o2 kind=debug ladder=try check=pb_valasz
**Soha nincs rendben.** Egy figyelő a hálózaton kérdez meg egy szolgáltatást. A válasz bájtokban érkezik. A szolgáltatás működik, `OK` a válasza, a figyelő mégis mindig hibát jelez, és semmilyen hibaüzenet nincs. Javítsd ki.
:::

```python starter=pb-valasz
def rendben(valasz):
    return valasz == "OK"


print(rendben(b"OK"), rendben(b"HIBA"))
```

```python solves=pb-valasz
def rendben(valasz):
    return valasz.decode("utf-8") == "OK"


print(rendben(b"OK"), rendben(b"HIBA"))
```

:::hint for=pb-valasz level=1
Írasd ki a `valasz` típusát és az `"OK"` típusát. Lehet-e egyenlő két különböző típusú érték?
:::

:::solution for=pb-valasz
A `b"OK" == "OK"` mindig hamis: az egyik bájtsorozat, a másik szöveg. A Python nem szól érte, mert két különböző típusú értéket is szabad összehasonlítani.

Dekódolni kell a határon, ahol a bájt beérkezik. A `valasz == b"OK"` itt szintén jó volna, de ha a választ később ki is írod, vagy ékezetes szöveg is jöhet benne, úgyis szövegre lesz szükséged.
:::

:::misconception id=m-sima-szoveg
**Tévhit:** Ez „sima szöveges fájl”, nincs kódolása. **Valójában:** minden szöveges fájl bájtokból áll, és csak valamilyen szabállyal olvasható. **Miért fontos:** ha nem tudod a szabályt, a program találgat, és ékezetes betűknél téved.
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

### A UTF-8 bitjei

Honnan tudja a gép, hogy a `C5 91` egyetlen betű, és nem kettő? A bájtok eleje árulja el. Nézd meg ugyanezt bitenként; a kiemelt jegyek a jelzések, a többi a kódpont bitjei:

:::viz id=v-bitek kind=encoding
```json
{"title": "A bájtok megmondják, hol tartunk", "bits": true, "samples": [{"label": "bő", "text": "bő"}, {"label": "5 €", "text": "5 €"}, {"label": "😀", "text": "😀"}]}
```
Keresd meg a szabályt: mivel kezdődik az egybájtos karakter? Mivel egy kétbájtos, hárombájtos, négybájtos karakter első bájtja? És mivel kezdődik minden további bájt?
:::

| A bájt eleje | Jelentése |
| --- | --- |
| `0` | önálló karakter, ASCII |
| `10` | folytatás: egy korábban elkezdett karakter része |
| `110` | két bájtos karakter eleje |
| `1110` | három bájtos karakter eleje |
| `11110` | négy bájtos karakter eleje |

Pythonban ez határok sorozata, mert a kezdő bitek a szám nagyságát is megadják: minden `0`-val kezdődő bájt kisebb 128-nál, minden `10`-val kezdődő kisebb 192-nél, és így tovább.

```python id=ex4 level=2 vary="szoveg:bő 5€|Eger|😀"
def szerep(bajt):
    """Mit jelent egy bájt a UTF-8 szövegben?"""
    if bajt < 0b10000000:
        return "önálló karakter"
    if bajt < 0b11000000:
        return "folytatás"
    if bajt < 0b11100000:
        return "két bájtos eleje"
    if bajt < 0b11110000:
        return "három bájtos eleje"
    return "négy bájtos eleje"

szoveg = "bő 5€"
for bajt in szoveg.encode("utf-8"):
    print(f"{bajt:02X} {bajt:08b} {szerep(bajt)}")
```

```output for=ex4
62 01100010 önálló karakter
C5 11000101 két bájtos eleje
91 10010001 folytatás
20 00100000 önálló karakter
35 00110101 önálló karakter
E2 11100010 három bájtos eleje
82 10000010 folytatás
AC 10101100 folytatás
```

:::explain for=ex4
- L3-4: 0-val kezdődik. Ide a teljes ASCII tartozik.
- L5-6: Ha idáig eljut a program, a bájt már legalább `10000000`. Ezért elég a felső határt nézni: ez a `10` kezdetű tartomány.
- L11: Ami maradt, az `11110`-val kezdődik.
- L14: A bájtsorozat bejárásakor számokat kapsz, ezért hasonlíthatók és formázhatók.
:::

:::exercise id=pb-szerep objective=o2 kind=predict ladder=try check=pb_szerep
**Bájt a szöveg közepéből.** Három bájtot látsz UTF-8 szövegből, kettes alakban. Írd be mindegyikhez: `"önálló"`, `"folytatás"` vagy `"eleje"`.
:::

```python starter=pb-szerep
# 01000111
a = "?"

# 10010001
b = "?"

# 11100010
c = "?"
```

```python solves=pb-szerep
a = "önálló"
b = "folytatás"
c = "eleje"
```

:::hint for=pb-szerep level=1
Csak az első néhány bitet nézd: hány egyes áll az első nulla előtt?
:::

:::solution for=pb-szerep
Önálló, folytatás, eleje.

Egyes nélkül: önálló karakter. Egy egyes: folytatás. Kettő vagy több: egy karakter eleje, és az egyesek száma megadja, hány bájtos.
:::

Most rakjuk össze a két bájtot kézzel. Az `ő` kódpontja 337, kettes alakban `101010001`: kilenc bit. A két bájtos mintában (`110xxxxx 10xxxxxx`) tizenegy hely van, tehát elfér. A munka ugyanaz, mint a [9. fejezetben](chapter:F2) az óra és a perc csomagolása, csak most szétszedünk:

```python id=ex5 level=2 vary="karakter:ő|é|ű|Ö"
karakter = "ő"
kod = ord(karakter)
felso = kod >> 6
also = kod & 0b111111
print(f"{kod:011b} = {felso:05b} + {also:06b}")

elso = 0b11000000 | felso
masodik = 0b10000000 | also
print(f"{elso:08b} {masodik:08b}")
print(bytes([elso, masodik]).decode("utf-8"))
```

```output for=ex5
00101010001 = 00101 + 010001
11000101 10010001
ő
```

:::explain for=ex5
- L3: A felső öt bit: hat hellyel jobbra tolva az alsó hat kiesik.
- L4: Az alsó hat bit: a hat egyesből álló maszk a többit nullázza.
- L7-8: A `|` a két darab elé teszi a jelzést: `110` és `10`. A jelzésnél az adat bitjei nullák, ezért semmi nem íródik felül.
- L10: A `bytes` számok listájából bájtsorozatot készít. A beépített átalakító szerint is ez az eredeti betű: a kézi számolás jó.
:::

:::exercise id=pb-dekodol objective=o2 kind=predict ladder=try check=pb_dekodol
**Visszafelé, papíron.** Egy fájlban a `C3 A9` bájtok állnak: `11000011 10101001`. Vedd le a jelzéseket, tedd egymás mellé a maradék biteket, és számold ki a kódpontot.
:::

```python starter=pb-dekodol
# a kódpont tízes alakban
kodpont = 0

# melyik betű ez? (az ord("á") értéke 225, az ord("é") értéke 233)
betu = "?"
```

```python solves=pb-dekodol
kodpont = 233
betu = "é"
```

:::hint for=pb-dekodol level=1
Az elsőből öt bit marad: `00011`. A másodikból hat: `101001`. Az első az alsó hat bit fölé kerül, tehát 64-gyel szorozva számít.
:::

:::solution for=pb-dekodol
`00011` és `101001` együtt `00011101001` = 233, ez az `é`.

3 · 64 + 41 = 192 + 41 = 233.
:::

## Amikor rossz táblázattal olvasnak

A UTF-8 előtt minden régió saját, 256 helyes táblázatot használt, vagyis [[kódlap|kódlapot]]. A felső 128 helyen Nyugat-Európában más betűk álltak, mint nálunk. Ezek a fájlok máig velünk vannak: régi programok exportjai, archív levelek, mérőműszerek adatai.

A bájtokra viszont nincs ráírva, melyik táblázattal készültek. Játszd végig, mi történik, ha az író és az olvasó nem ugyanazt használja:

:::viz id=v-kodlap kind=encoding
```json
{"title": "Ugyanazok a bájtok, másik táblázat", "read": "cp1252", "samples": [{"label": "Győr", "text": "Győr"}, {"label": "fűtés", "text": "fűtés"}, {"label": "Pécs", "text": "Pécs"}]}
```
Próbáld ki sorban: UTF-8-ban írták, cp1252-vel olvassák; cp1250-ben írták, cp1252-vel olvassák; cp1250-ben írták, UTF-8-ként olvassák. Figyeld meg, melyik ad hibaüzenetet, és melyik ront el csendben. Aztán nézd meg a Pécs szót cp1250 és cp1252 között: miért nem látszik a hiba?
:::

Ez a [[karakterkrikszkraksz]] (mojibake). A külseje elárulja az okát:

| Amit látsz | Mi történt? | Helyreállítható? |
| --- | --- | --- |
| `GyÅ‘r`, `SzabÃ³` (egy betűből kettő lett) | UTF-8 adatot egybájtos kódlappal olvastak | igen, amíg minden bájt megvan |
| `Gyõr`, `fûtés` (hullám és kalap) | cp1250 adatot cp1252-vel olvastak | igen |
| `Gy�r` (rombusz kérdőjellel) | egybájtos adatot UTF-8-ként olvastak | nem: az eredeti bájt elveszett |
| `Gy?r` | olyan kódlapba írták, amelyben nincs ilyen betű | nem |

Pythonban ugyanez a kísérlet:

```python id=ex6 level=2
adat = "Győr".encode("utf-8")
for kodlap in ("utf-8", "cp1252", "cp1250", "cp852"):
    print(f"{kodlap:>7}: {adat.decode(kodlap)}")

for kodlap in ("cp1250", "cp852", "utf-8"):
    print(f"{kodlap:>7}:", "ő".encode(kodlap))
```

```output for=ex6
  utf-8: Győr
 cp1252: GyÅ‘r
 cp1250: GyĹ‘r
  cp852: Gy┼Ĺr
 cp1250: b'\xf5'
  cp852: b'\x8b'
  utf-8: b'\xc5\x91'
```

:::explain for=ex6
- L2-3: Öt bájt, négy olvasat. Csak az első helyes. A kódlapok minden bájtot egy karakternek vesznek, ezért lett az `ő` két bájtjából két jel.
- L5-6: Ugyanaz a betű három szabállyal, háromféle bájt. A kódpontja közben végig U+0151.
:::

:::exercise id=pb-tunet objective=o3 kind=predict ladder=try check=pb_tunet
**Vissza lehet hozni?** Négy sor egy hibás exportból. Írd be mindegyikhez: `"javítható"` vagy `"elveszett"`.
:::

```python starter=pb-tunet
# SzabÃ³
a = "?"

# Szab�
b = "?"

# Szab?
c = "?"

# Õrség (Őrség helyett)
d = "?"
```

```python solves=pb-tunet
a = "javítható"
b = "elveszett"
c = "elveszett"
d = "javítható"
```

:::hint for=pb-tunet level=1
Azt kérdezd: megvan-e még az eredeti bájt? Ha két különböző betűből is ugyanaz a jel lenne, akkor nincs.
:::

:::solution for=pb-tunet
Javítható, elveszett, elveszett, javítható.

A csúnyább szöveg a jobb hír. A `Ã³` és az `Õ` egy-egy konkrét bájtból jött, tehát visszafordítható. A `�` és a `?` minden hibás betű helyén ugyanaz.
:::

### Amikor a Python megáll

A UTF-8 szabályait nem minden bájtsorozat teljesíti. A Python ilyenkor alapból nem találgat, hanem hibával leáll. Futtasd, és az üzenetből válaszolj négy kérdésre, mielőtt a magyarázatot elolvasod:

1. Melyik irányban dolgozott: kódolt vagy dekódolt?
2. Melyik szabály szerint próbálta olvasni a bájtokat?
3. Melyik bájtnál akadt el, és hányadik az a sorban?
4. Mit várt azon a helyen? Az üzenet vége és az előbbi táblázat a bájtok elejéről együtt segít.

```python id=ex7 level=2 expect=error
regi = "Győr".encode("cp1250")
print(regi)
print(regi.decode("utf-8"))
```

```output for=ex7
UnicodeDecodeError: 'utf-8' codec can't decode byte 0xf5 in position 2: invalid start byte
```

:::explain for=ex7
- L1: Négy bájt: az `ő` ebben a táblázatban egyetlen bájt, az `F5`.
- L3: **Dekódolt**, mert `can't decode` áll benne, és a `'utf-8'` szabállyal próbálkozott. Az `F5` bájtnál (`0xf5`) akadt el, amely a 2. helyen áll, nullától számolva, vagyis a harmadik. Ott egy karakter **elejét** várta; ezt mondja az `invalid start byte`.
:::

A negyedik kérdésnél egy csapda is van. Az `F5` kettes alakban `11110101`, tehát a táblázat szerint négy bájtos karakter eleje lehetne. Csakhogy a belőle kijövő kódpont nagyobb volna az 1 114 111-es felső határnál, ezért az `F5` érvényes UTF-8 szövegben soha nem fordul elő.

Ugyanez a négy kérdés minden kódolási hibánál jó. A bájt és a helye együtt már sokat elárul a fájl eredetéről: magyar szövegben az `f5` a cp1250 szerinti `ő`, a legelső helyen álló `ff` pedig egészen másra utal, erről hamarosan szó lesz.

:::claim id=c-ervenytelen
A UTF-8 dekódolónak kötelező elutasítania az érvénytelen bájtsorozatokat.
:::

Ez a hiba **segítség**: azt mondja, hogy az adat nem az, aminek hitted. Az `errors` argumentummal lehet mást kérni helyette. Nézd meg, mit adnak a „gyors megoldások”:

```python id=ex8 level=2
regi = "Győr".encode("cp1250")
print(regi.decode("utf-8", errors="replace"))
print(regi.decode("utf-8", errors="ignore"))
print(regi.decode("cp1250"))
print("Győr".encode("ascii", errors="replace"))
```

```output for=ex8
Gy�r
Gyr
Győr
b'Gy?r'
```

:::explain for=ex8
- L2: A `replace` a hibás bájt helyére a [[helyettesítő karakter|helyettesítő karaktert]] (U+FFFD) teszi. Látszik, hogy baj van, de az eredeti bájt elveszett.
- L3: Az `ignore` nyom nélkül eldobja. **Ez a legveszélyesebb**: a `Gyr` hibátlannak látszó, hamis adat.
- L4: A valódi megoldás: a megfelelő táblázat.
- L5: Kódoláskor a `replace` kérdőjelet ír.
:::

:::claim id=c-replace
Dekódoláskor az `errors="replace"` a hibás adatot U+FFFD helyettesítő karakterre cseréli, kódoláskor kérdőjelre.
:::

:::claim id=c-ignore
Az `errors="ignore"` a hibás adatot további jelzés nélkül kihagyja.
:::

### A krikszkraksz visszafordítása

Ha minden bájt megvan, a rossz olvasat visszacsinálható. Gondolj egy fordítóra, aki rossz szótárt használt: ugyanazzal a rossz szótárral visszafelé fordítod, és megkapod az eredetit. Utána már a jó szótárral olvasod.

```python id=ex18 level=2
latszik = "GyÅ‘r"
bajtok = latszik.encode("cp1252")
print(bajtok)
helyes = bajtok.decode("utf-8")
print(helyes)
```

```output for=ex18
b'Gy\xc5\x91r'
Győr
```

:::explain for=ex18
- L2: Vissza bájtokká **azzal a táblázattal, amellyel rosszul olvasták**.
- L3: Ezek már az eredeti bájtok: a `\xc5\x91` a UTF-8 szerinti `ő`.
- L4: Olvasás a helyes szabállyal. Egyben: `latszik.encode("cp1252").decode("utf-8")`; balról jobbra olvasd.
:::

:::exercise id=pb-regi objective=o3 kind=modify ladder=try check=pb_regi
**A másik krikszkraksz.** Ez a függvény azt az esetet javítja, amikor UTF-8 adatot olvastak cp1252-vel. A te fájlodban viszont `õ` és `û` áll az `ő` és az `ű` helyén: régi, cp1250 kódolású adatot olvastak cp1252-vel. Írd át a függvényt erre: a `javit("Gyõri fûtõmû")` eredménye `"Győri fűtőmű"` legyen.
:::

```python starter=pb-regi
def javit(szoveg):
    bajtok = szoveg.encode("cp1252")
    return bajtok.decode("utf-8")


print(javit("GyÅ‘r"))
```

```python solves=pb-regi
def javit(szoveg):
    bajtok = szoveg.encode("cp1252")
    return bajtok.decode("cp1250")


print(javit("Gyõri fûtõmû"))
```

:::hint for=pb-regi level=1
Két kérdés van: melyik táblázattal olvasták rosszul, és mi volt az eredeti? A kettő közül melyik változott?
:::

:::solution for=pb-regi
Csak a második lépés más: `bajtok.decode("cp1250")`.

Az `encode` a **rossz olvasatot** csinálja vissza, ez most is a cp1252. A `decode` az **eredeti kódolás**: ez lett cp1250.
:::

:::misconception id=m-csere
**Tévhit:** A krikszkrakszot cserékkel kell javítani: `Ã¡` helyett `á`, és így tovább. **Valójában:** ez a tünetet kezeli, és minden új betűnél kimarad valami. **Miért fontos:** a rossz olvasat egyetlen lépéssel visszacsinálható, az összes betűre egyszerre. Még jobb a forrásnál, a beolvasásnál javítani.
:::

### Meg lehet állapítani a kódolást?

Biztosan nem, de a UTF-8 jól felismerhető. A szabályai olyan szigorúak, hogy egy magyar szöveg régi kódlapban szinte soha nem teljesíti őket véletlenül *(egyszerűsítés: rövid szövegnél előfordulhat)*. Ha a bájtok érvényes UTF-8-at adnak, elfogadhatod. Ha nem, a kódlapot a **tartalomból** kell kitalálni: melyik olvasat ad értelmes magyar szöveget?

```python id=ex9 level=2
def ervenyes_utf8(adat):
    """Igaz, ha az adat hibátlan UTF-8."""
    szoveg = adat.decode("utf-8", errors="ignore")
    vissza = szoveg.encode("utf-8")
    return vissza == adat

print(ervenyes_utf8(b"Gy\xc5\x91r"))
print(ervenyes_utf8(b"Gy\xf5r"))
print(ervenyes_utf8(b"Gyor"))
```

```output for=ex9
True
False
True
```

:::explain for=ex9
- L3: A hibás bájtokat kihagyjuk. Itt ez nem rejt el semmit, mert éppen azt akarjuk megtudni, volt-e ilyen.
- L4-5: Ha semmi nem maradt ki, visszakódolva ugyanazt kapjuk. Ha igen, az eredmény rövidebb.
- L7: A `b"…"` a programba írt bájtsorozat: az ASCII-betűket úgy írod, ahogy szoktad, a többi bájtot `\x` után tizenhatosban.
- L8: Az `F5` nem lehet érvényes UTF-8 része, ez a cp1250 szerinti `ő`.
- L9: Az ASCII is érvényes UTF-8, tehát ott nincs mit eldönteni.
:::

Néha a fájl eleje is segít. A [[BOM]] (bájtsorrend-jel) az U+FEFF karakter a szöveg legelején. Egyes Windows-programok a UTF-8 fájlok elé is odaírják. Aki nem számít rá, furcsa hibát kap:

```python id=ex19 level=2
fajl = "név;kor".encode("utf-8-sig")
print(fajl)
print(ascii(fajl.decode("utf-8")))
print(ascii(fajl.decode("utf-8-sig")))
```

```output for=ex19
b'\xef\xbb\xbfn\xc3\xa9v;kor'
'\ufeffn\xe9v;kor'
'n\xe9v;kor'
```

:::explain for=ex19
- L1: Az `utf-8-sig` kódolás a szöveg elé BOM-ot ír.
- L2: Az első három bájt: `EF BB BF`.
- L3: Sima UTF-8-ként olvasva a jel a szövegben marad. A képernyőn nem látszana, az `ascii` viszont megmutatja: `\ufeff`.
- L4: Az `utf-8-sig` olvasáskor le is veszi. Ha nincs BOM, az sem baj.
:::

:::claim id=c-bom
A Microsoft által bevezetett, a Pythonban `utf-8-sig` nevű változat a fájl elejére az `EF BB BF` bájtokat írja.
:::

Van egy szabály, amely nem fér bele a fenti képbe, pedig Windowson könnyen összefutsz vele. Az **UTF-16** a legtöbb karakternek két bájtot ad, az angol betűknek is. A Windows PowerShell például ilyen fájlt készít, ha egy parancs kimenetét a `>` jellel mented el. Mielőtt futtatod, tippelj: a `Győr` hány bájt lesz?

```python id=ex23 level=2
adat = "Győr".encode("utf-16")
print(adat)
print(len(adat), "bájt")
print(ascii(adat.decode("cp1250")))
print(adat.decode("utf-16"))
```

```output for=ex23
b'\xff\xfeG\x00y\x00Q\x01r\x00'
10 bájt
'\u02d9\u0163G\x00y\x00Q\x01r\x00'
Győr
```

:::explain for=ex23
- L2: Az első két bájt, az `FF FE`, itt is BOM. Utána karakterenként két bájt jön. Az `ő` kódpontja U+0151, a fájlban mégis `51 01` áll (az `51` éppen a `Q` betű kódja, ezért látszik `Q`): a **kisebb** helyi értékű bájt van elöl, ahogy a [9. fejezetben](chapter:F2) a PC-k memóriájában.
- L3: Négyszer kettő és a BOM.
- L4: Más táblázattal olvasva minden betű után egy nulla értékű karakter áll. A képernyőn sokszor szóköznek vagy semminek látszik, ezért nem találja meg a kereső a `Győr` szót.
- L5: Az `utf-16` a BOM-ból tudja a bájtok sorrendjét, és le is veszi.
:::

:::claim id=c-utf16
A UTF-16 bájtsorrendjét a szöveg elejére tett BOM alapján lehet felismerni.
:::

:::claim id=c-pwsh
A Windows PowerShellben az `Out-File` parancs és a `>` átirányítás UTF-16 (kisebb bájt elöl) kódolású fájlt készít.
:::

:::exercise id=pb-bom objective=o3 kind=debug ladder=try check=pb_bom
**Nincs név oszlop?** Egy program pontosvesszővel tagolt fájl első sorát olvassa, és megnézi, benne van-e a keresett oszlop. A táblázatkezelőből mentett fájlra azt mondja, hogy nincs `név` oszlop, pedig a képernyőn ott áll az elsőként. A többi oszlopot megtalálja. Javítsd ki úgy, hogy BOM-mal és anélkül is működjön.
:::

```python starter=pb-bom
def van_oszlop(adat, nev):
    """Igaz, ha a fejléc bájtjai között szerepel az oszlop."""
    fejlec = adat.decode("utf-8")
    return nev in fejlec.split(";")


tablazatbol = "név;kor".encode("utf-8-sig")
print(van_oszlop(tablazatbol, "név"), van_oszlop(tablazatbol, "kor"))
```

```python solves=pb-bom
def van_oszlop(adat, nev):
    """Igaz, ha a fejléc bájtjai között szerepel az oszlop."""
    fejlec = adat.decode("utf-8-sig")
    return nev in fejlec.split(";")


tablazatbol = "név;kor".encode("utf-8-sig")
print(van_oszlop(tablazatbol, "név"), van_oszlop(tablazatbol, "kor"))
```

:::hint for=pb-bom level=1
Írasd ki a feldarabolt fejlécet az `ascii` függvénnyel. Mi áll az első elem elején, és miért csak ott?
:::

:::solution for=pb-bom
Az első oszlop neve valójában `"\ufeffnév"`, ezért nem egyenlő a `"név"` szöveggel. A BOM a fájl legelején áll, így mindig csak az első oszlop tűnik el.

Az `utf-8-sig` leveszi, ha van, és nem zavarja, ha nincs.
:::

## Egyformának látszik, mégsem az

Két név azonosnak látszik a képernyőn, a program szerint mégis különbözik. Ennek két gyakori oka van, és mindkettő kiderül, ha a kódpontokat nézed, nem a képet:

:::viz id=v-rejtett kind=encoding
```json
{"title": "Amit a képernyő nem mutat meg", "names": true, "samples": [{"label": "Éva", "text": "Éva"}, {"label": "Éva (a másik)", "text": "E\u0301va"}, {"label": "db01", "text": "db01"}, {"label": "db01 (a másik)", "text": "db01\u200b"}]}
```
Hasonlítsd össze a két Évát, aztán a két gépnevet. A karakterek hivatalos angol neve is látszik. Másolj be ide szöveget egy weboldalról vagy egy levélből: lehet, hogy abban is van rejtett karakter.
:::

**Az első ok a bontott ékezet.** Az `É` kétféleképpen írható le: egyetlen kódponttal, vagy egy `E` betűvel és egy utána írt [[kombináló jel|kombináló jellel]], amely ráteszi az ékezetet. Ilyen szöveg érkezhet például egy Mac-ről másolt fájlnévben.

```python id=ex10 level=2
egyben = "Éva"
bontva = "E\u0301va"
print(egyben, bontva)
print(egyben == bontva)
print(len(egyben), len(bontva))
print(ascii(egyben), ascii(bontva))
```

```output for=ex10
Éva Éva
False
3 4
'\xc9va' 'E\u0301va'
```

:::explain for=ex10
- L2: A `\u` és négy tizenhatos jegy egyetlen karaktert jelöl a kódpontjával. Így olyat is beírhatsz, ami a billentyűzeten nincs: ez a kombináló éles ékezet.
- L4: Az `==` kódpontonként hasonlít, a képet nem ismeri.
- L6: Az `ascii` megmutatja a különbséget: az egyikben egyetlen `\xc9` áll, a másikban `E` és `\u0301`.
:::

:::exercise id=pb-hossz objective=o4 kind=predict ladder=try check=pb_hossz
**Hány karakter?** Az `"e\u0301"` a képernyőn `é`-nek látszik.
:::

```python starter=pb-hossz
# len("é"), a billentyűzetről beírva
egyben = 0

# len("e\u0301")
bontva = 0

# egyenlő-e a kettő? True vagy False
egyenlo = None
```

```python solves=pb-hossz
egyben = 1
bontva = 2
egyenlo = False
```

:::hint for=pb-hossz level=1
A `len` a kódpontokat számolja. A `\u0301` egyetlen kódpont, akkor is, ha a programban hat jellel írtuk le.
:::

:::solution for=pb-hossz
1, 2 és `False`.

Az egyik egy kódpont, a másik kettő. A hosszuk már elárulja, hogy nem lehetnek egyenlők.
:::

A megoldás a [[normalizálás]]: összehasonlítás előtt mindkét szöveget ugyanarra az alakra hozzuk. Ehhez a Python beépített Unicode-táblázata, az `unicodedata` kell.

```python id=ex20 level=2
import unicodedata

egyben = "Éva"
bontva = "E\u0301va"
osszevont = unicodedata.normalize("NFC", bontva)
print(osszevont == egyben, len(osszevont))

szetbontott = unicodedata.normalize("NFD", egyben)
print(szetbontott == bontva, len(szetbontott))
for karakter in szetbontott:
    print(unicodedata.name(karakter), unicodedata.combining(karakter))
```

```output for=ex20
True 3
True 4
LATIN CAPITAL LETTER E 0
COMBINING ACUTE ACCENT 230
LATIN SMALL LETTER V 0
LATIN SMALL LETTER A 0
```

:::explain for=ex20
- L1: Az `unicodedata` modul nem végez cserét a szövegeiden magától; te kéred meg egy-egy átalakításra vagy kérdezed meg egy karakterről.
- L5: Az NFC alak összevonja, amit lehet: betű és ékezet egy kódpont lesz.
- L8: Az NFD alak szétbontja. Bármelyik jó, ha **mindkét** oldalon ugyanazt használod; a szokásos az NFC.
- L11: A `name` a karakter hivatalos neve. A `combining` a kombináló jeleknél nem nulla, minden másnál nulla: erről ismered fel őket programból.
:::

:::concept id=fo-normalizalas covers="mod:unicodedata" title="Normalizálás, unicodedata"
**Milyen problémát old meg?** Ugyanaz az írásjel több kódpontsorozattal is leírható. Az `==` a kódpontokat hasonlítja össze, ezért két azonos név különbözőnek számíthat.

**Hogyan működik?** Az `unicodedata.normalize("NFC", szoveg)` egységes, összevont alakra hozza a szöveget, az `"NFD"` betűre és jelre bontja. Az `unicodedata.name(kar)` a karakter hivatalos nevét, az `unicodedata.combining(kar)` kombináló jelnél nem nulla számot ad.

**Miről ismered fel?** Két szöveg azonosnak látszik, de az `==` hamis, vagy a hosszuk eltér. Összehasonlítás, keresés, szótárkulcs és ismétlődésszűrés előtt érdemes megelőzni: előbb NFC, aztán a szóközök, utána kisbetű, és csak a végén `==`.

**Mire figyelj?** A normalizált alak **összehasonlításra** való; a kiíráshoz tartsd meg az eredetit. A normalizálás nem javít krikszkrakszot, és nem veszi le az ékezetet. Jelszót és aláírt adatot soha ne alakíts át, mert ott minden bájt számít.
:::

:::claim id=c-normalize
A `normalize` olyan egységes alakra hozza a szöveget, amelyben a betű és az utána álló kombináló jel egyetlen karakterré válhat, így az összehasonlítás nem jelez hamis eltérést.
:::

:::claim id=c-canonical
Kanonikusan egyenértékűek azok a karaktersorozatok, amelyek ugyanazt az elvont karaktert jelölik, és helyesen megjelenítve mindig ugyanúgy néznek ki.
:::

:::exercise id=pb-szinkron objective=o4 kind=program ladder=try recalls="P7.o5" check=pb_szinkron
**Tényleg hiányzik?** Egy mappát Mac-ről másoltak egy szerverre. Az ellenőrző program szerint a `köszöntő.docx` hiányzik a szerverről, és van ott egy ismeretlen `köszöntő.docx`. A két név ránézésre azonos.

Írj egy `osszevet(mac, szerver)` függvényt, amely két fájlnévlistát kap, és egy párt ad vissza: hány fájl van meg **mindkét** helyen, és melyek azok, amelyek csak az egyiken. Az utóbbi rendezett lista legyen, benne összevont ékezetű nevekkel.
:::

```python starter=pb-szinkron
mac = ["ko\u0308szo\u0308nto\u030b.docx", "a\u0301rlista.xlsx", "logo.png"]
szerver = ["köszöntő.docx", "logo.png", "régi.txt"]
print(osszevet(mac, szerver))
```

```python solves=pb-szinkron
import unicodedata


def egyseges(nevek):
    """A nevek halmaza, összevont ékezetekkel."""
    return {unicodedata.normalize("NFC", nev) for nev in nevek}


def osszevet(mac, szerver):
    """(közös fájlok száma, a csak egyik helyen lévők)"""
    itt = egyseges(mac)
    ott = egyseges(szerver)
    kozos = itt.intersection(ott)
    return len(kozos), sorted(itt.symmetric_difference(ott))


mac = ["ko\u0308szo\u0308nto\u030b.docx", "a\u0301rlista.xlsx", "logo.png"]
szerver = ["köszöntő.docx", "logo.png", "régi.txt"]
print(osszevet(mac, szerver))
```

:::hint for=pb-szinkron level=1
Két külön munka: előbb a neveket kell egyforma alakra hozni, utána két gyűjteményt összevetni. Az elsőhöz ebben a szakaszban van eszköz, a másodikhoz a [7. fejezetben](chapter:P7) láttál olyan szerkezetet, amely egyetlen művelettel megmondja, mi közös, és mi van csak az egyikben.
:::

:::solution for=pb-szinkron
Az eredmény `(2, ['régi.txt', 'árlista.xlsx'])`. A `köszöntő.docx` tehát megvan mindkét helyen, a valódi eltérés két másik fájl.

A normalizálásnak az összevetés **előtt** kell állnia, és mindkét listán. A `symmetric_difference` azokat adja, amelyek pontosan az egyik halmazban vannak; ugyanez a két irányú különbség egyesítve. Ha azt is tudni kell, **melyik** oldalon hiányzik a fájl, a két különbséget külön kell kiírni.

A `régi.txt` azért áll az `árlista.xlsx` előtt, mert a `sorted` a kódpontok szerint rendez, és az `á` a `z` után jön.
:::

**A második ok a [[láthatatlan karakter]].** A leggyakoribbak:

| Kódpont | Neve | Honnan jön? |
| --- | --- | --- |
| U+00A0 | nem törhető szóköz | weboldalról, Wordből másolt szöveg |
| U+200B | nulla szélességű szóköz | weboldal, csevegőprogram |
| U+00AD | feltételes elválasztójel | tördelt dokumentum |
| U+FEFF | BOM | fájl eleje |

Az első ravasz a leggyakoribb, és a szokásos tisztítás csak egy részét kezeli:

```python id=ex21 level=2
masolt = "Kiss\u00a0Anna\u200b"
print(masolt)
print(ascii(masolt))
print(ascii(masolt.strip()))
print(ascii(" ".join(masolt.split())))
```

```output for=ex21
Kiss Anna​
'Kiss\xa0Anna\u200b'
'Kiss\xa0Anna\u200b'
'Kiss Anna\u200b'
```

:::explain for=ex21
- L2: A képernyőn semmi nem látszik.
- L4: A `strip` nem vette le az U+200B-t, mert azt a Python nem tekinti szóköznek.
- L5: A `split` a nem törhető szóköznél is vág, így abból rendes szóköz lett. Az U+200B ez után is ott maradt: azt külön kell kivenni.
:::

:::exercise id=pb-takarit objective=o4 kind=program ladder=try check=pb_takarit
**Láthatatlanok ki.** Írj `takarit(szoveg)` függvényt, amely a nem törhető szóközt (U+00A0) rendes szóközre cseréli, a másik három láthatatlan karaktert (U+200B, U+00AD, U+FEFF) pedig elhagyja. Minden más maradjon, ahogy volt, a rendes szóközök is.
:::

```python starter=pb-takarit
def takarit(szoveg):
    return szoveg


print(ascii(takarit("srv\u00adweb01")))
print(ascii(takarit("Kiss\u00a0Anna\u200b")))
```

```python solves=pb-takarit
def takarit(szoveg):
    szoveg = szoveg.replace("\u00a0", " ")
    for rejtett in "\u200b\u00ad\ufeff":
        szoveg = szoveg.replace(rejtett, "")
    return szoveg


print(ascii(takarit("srv\u00adweb01")))
print(ascii(takarit("Kiss\u00a0Anna\u200b")))
```

:::hint for=pb-takarit level=1
A `replace` üres szövegre is cserélhet. Négy csere kell; három közülük ugyanolyan, tehát mehet ciklusban.
:::

:::solution for=pb-takarit
Egy csere szóközre, három csere üres szövegre.

A `" ".join(szoveg.split())` itt nem jó megoldás: a rendes szóközöket is összevonná, pedig a feladat szerint azoknak maradniuk kell. Előbb mindig a kérést olvasd el, aztán válassz eszközt.
:::

## Hány karakter fér bele?

A korlátot sok rendszer **bájtban** adja meg: adatbázismező, hálózati csomag, fájlnév. Ha karakterben számolsz, az angol tesztadat átmegy, az első ékezetes név elbukik.

```python id=ex11 level=2 vary="hely:11:16"
hely = 12
for nev in ("Tuzolto Ors", "Tűzoltó Őrs"):
    karakter = len(nev)
    bajt = len(nev.encode("utf-8"))
    print(f"{nev}: {karakter} karakter, {bajt} bájt")
    if bajt <= hely:
        print("   belefér")
    else:
        print("   nem fér be")
```

```output for=ex11
Tuzolto Ors: 11 karakter, 11 bájt
   belefér
Tűzoltó Őrs: 11 karakter, 14 bájt
   nem fér be
```

:::explain for=ex11
- L3-4: Ugyanaz a hossz karakterben. Bájtban minden magyar ékezetes betű eggyel többet kér.
- L6: **Ahol a korlát bájtban van, ott bájtban kell mérni.**
:::

:::misconception id=m-len
**Tévhit:** A `len(szoveg)` megmondja, mennyi helyet foglal. **Valójában:** kódpontokat számol. **Miért fontos:** a hely bájtban, a látható hossz írásjelekben számít, és ez a három szám egymástól is eltérhet.
:::

:::exercise id=pb-mezo objective=o5 kind=predict ladder=try check=pb_mezo
**Belefér?** A mező 12 bájtos, a név `Szűcs Győző`, UTF-8 kódolással.
:::

```python starter=pb-mezo
# hány karakter a név, a szóközzel együtt?
karakter = 0

# hány bájt?
bajt = 0

# belefér? "igen" vagy "nem"
belefer = "?"
```

```python solves=pb-mezo
karakter = 11
bajt = 14
belefer = "nem"
```

:::hint for=pb-mezo level=1
Számold meg a karaktereket, aztán adj hozzá egyet minden ékezetes betűért.
:::

:::solution for=pb-mezo
11 karakter, 14 bájt, nem fér bele.

Az ű és a két ő miatt három bájttal több. Aki `len(nev) <= 12`-t vizsgál, azt hiszi, hogy elfér.
:::

Ha vágni kell, a bájtokat vágjuk. Ekkor viszont kettévághatunk egy karaktert:

```python id=ex22 level=2 vary="hely:1:14"
nev = "Tűzoltó Őrs"
hely = 2
nyers = nev.encode("utf-8")[:hely]
print(nyers)
print(nyers.decode("utf-8", errors="replace"))
print(nyers.decode("utf-8", errors="ignore"))
```

```output for=ex22
b'T\xc5'
T�
T
```

:::explain for=ex22
- L3: A kódolt alakból tartjuk meg az első néhány bájtot.
- L5: Ha a vágás egy karakter közepére esett, a csonka darabból helyettesítő jel lesz.
- L6: A csonka véget eldobjuk. **Ez az `ignore` egyik helyes használata**: az eredeti szöveg hibátlan volt, tehát csak az a karakter eshet ki, amelyet mi vágtunk ketté.
:::

Húzd végig a `hely` értékét, és figyeld, hol jelenik meg a `�`. Ez a hiba ritkán jön elő, és mindig egy bizonyos névnél.

## A gyakorlatban

:::practice id=pr-masolt-parancs kind=sysadmin
**„De hát ott van!”** Egy kolléga a belső tudásbázisból másolta be a gépnevet a figyelő beállításai közé. A figyelő szerint a gép ismeretlen, pedig a két név betűről betűre azonosnak látszik. Újragépelve működik. Az újragépelés megoldja az esetet, de nem mondja meg az okot, és holnap valaki megint másolni fog.
:::

```python id=ex12 level=3
import unicodedata

def gyanus(szoveg):
    """Láthatatlan és kombináló karakterek: (hely, kódpont, név)."""
    talalatok = []
    for hely, karakter in enumerate(szoveg):
        rejtett = karakter in "\u00a0\u200b\u00ad\ufeff"
        if rejtett or unicodedata.combining(karakter):
            kod = f"U+{ord(karakter):04X}"
            talalatok.append((hely, kod, unicodedata.name(karakter)))
    return talalatok

ismert = {"srv-db01", "srv-web01"}
masolt = "srv-db01\u200b"
print(masolt, masolt in ismert, len(masolt))
print(gyanus(masolt))
print(gyanus("srv\u00adweb01"))
```

```output for=ex12
srv-db01​ False 9
[(8, 'U+200B', 'ZERO WIDTH SPACE')]
[(3, 'U+00AD', 'SOFT HYPHEN')]
```

:::explain for=ex12
- L6: A hely is kell, hogy a hibát meg lehessen keresni.
- L7-8: Két gyanús csoport: a négy gyakori láthatatlan karakter és minden kombináló jel.
- L9-10: Három adat egy tuple-ben, a jelentéshez.
- L15: Nyolc karakter látszik, de kilenc van, és a gép nincs az ismertek között.
- L16: Pontos diagnózis: hol van, és mi az.
- L17: A feltételes elválasztójel még ravaszabb, mert kötőjelnek látszhat.
:::

:::practice id=pr-partnerek kind=enterprise
**Hány partnerünk van?** A cég két rendszerből von össze partnerlistát. Az egyik szerint 3, a másik szerint 3 partner van, a közös listában 6 lett, pedig ugyanarról a három cégről van szó. Az eltérések: bontott ékezet, nem törhető szóköz, kis- és nagybetű. A megoldás egy **összehasonlító kulcs**: a megjelenített név marad az eredeti, a rendszer viszont a kulcs alapján dönt.
:::

```python id=ex13 level=3
import unicodedata

def kulcs(nev):
    """Összehasonlításra való alak; kiírni az eredetit kell."""
    egyseges = unicodedata.normalize("NFC", nev)
    szavak = egyseges.split()
    return " ".join(szavak).lower()

szamlazo = ["Kövér és Társa Kft.", "Őri Bt.", "Alma Zrt."]
raktar = [
    "Ko\u0308ve\u0301r és Társa Kft.",
    "O\u030bri\u00a0Bt.",
    "ALMA  Zrt.",
]
osszes = szamlazo + raktar
print("Nyersen:", len(set(osszes)))

partnerek = {}
for nev in osszes:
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
- L3: Egyetlen helyen áll, mit tekintünk azonosnak. Ha a szabály változik, csak ezt kell módosítani.
- L5-7: A sorrend: ékezetek, szóközök, kisbetű. A `split` argumentum nélkül minden szóközfajtánál vág, a nem törhetőnél is.
- L10-14: Ugyanaz a három cég, három különböző „láthatatlan” eltéréssel.
- L16: Hat különböző szöveg.
- L19-20: Kulcs szerint csoportosítunk, de a listába az **eredeti** név kerül.
- L22: Partnerenként az első forrás írásmódja jelenik meg.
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

## Nyomozás: hol romlott el?

Egy szöveg sok állomáson megy át, és mindegyik elronthatja:

```text
adatbázis -> export -> fájl -> beolvasás -> program -> képernyő
```

Aki a végén, a képernyőn látott szövegből próbálja kitalálni az okot, találgat. A gyorsabb út a hibakeresés általános szabálya: **állj meg a lánc közepén, és nézd meg, ott jó-e még az adat.** Ha jó, a hiba később van; ha nem, korábban. Ehhez mindig a nyers alakot nézd, ne a megjelenítettet:

- A **programban** lévő szöveget az `ascii(szoveg)` mutatja meg. A `Gy\u0151r` jó, a `Gy\xc5\u2018r` nem.
- A **fájlban** lévő bájtokat bájtként olvasva látod. UTF-8 szerint az `ő` két bájt: `C5 91`. A `3F` kérdőjel: a betű már az export előtt vagy közben elveszett.
- Ha a program szövege jó, de a képernyőn üres négyzet áll, csak a betűtípusból hiányzik a jel. Az adattal nincs teendő.

A javítás helye az az állomás, ahol elromlott. Aki később javít, annak minden új adatnál újra kell.

:::exercise id=pb-lanc objective=o3 kind=design ladder=try check=pb_lanc
**Melyik állomás a hibás?** Három bejelentés, mindegyiknél megnézték a láncot. Írd be, hol romlott el: `"export"`, `"beolvasás"` vagy `"megjelenítés"`. Az adatbázisban mindháromszor hibátlan volt a `Győr`.
:::

```python starter=pb-lanc
# a fájl bájtjai: 47 79 C5 91 72; a programban: 'Gy\xc5\u2018r'
a = "?"

# a fájl bájtjai: 47 79 3F 72; a programban: 'Gy?r'
b = "?"

# a fájl bájtjai: 47 79 C5 91 72; a programban: 'Gy\u0151r'; a kijelzőn: Gy□r
c = "?"
```

```python solves=pb-lanc
a = "beolvasás"
b = "export"
c = "megjelenítés"
```

:::hint for=pb-lanc level=1
Mindegyiknél haladj balról jobbra, és keresd meg az első állomást, ahol már nem jó az adat. A helyes bájtok: 47 79 C5 91 72.
:::

:::solution for=pb-lanc
Beolvasás, export, megjelenítés.

Az elsőnél a fájl jó, a programban már rossz: a beolvasás használt rossz táblázatot. A másodiknál már a fájlban is kérdőjel áll, tehát a program hiába próbálkozik. A harmadiknál minden adat jó, csak a kijelző nem tudja kirajzolni.
:::

## Feladatok

:::worked id=mo-export
**A feladat** Egy raktárprogram havi kimutatást ad. A jelentésben a `Hűtőszekrény` szó `H�t�szekr�ny` alakban jelenik meg. A beolvasó sor így néz ki: `adat.decode("utf-8", errors="replace")`. Mi volt az eredeti kódolás, és hogyan kell olvasni?

**Terv** A rombuszos jelentésből nem lehet visszafelé dolgozni, mert ott a bájtok már elvesztek. Az eredeti adat kell. Utána:

1. Megnézzük a nyers bájtokat.
2. Kizárjuk a UTF-8-at.
3. Végigpróbáljuk a szóba jövő kódlapokat, és a tartalom alapján döntünk.

**Megvalósítás** A döntést rábízhatjuk a szemünkre, de száz fájlnál ez nem megy. Kell valami, ami méri, „mennyire magyar” az eredmény. Egyszerű mérce: a nem ASCII-karakterek közül hány magyar ékezetes betű.

```python id=ex14 level=3
MAGYAR = "áéíóöőúüűÁÉÍÓÖŐÚÜŰ"
adat = b"H\xfbt\xf5szekr\xe9ny; 2 db"

def pont(szoveg):
    """A nem ASCII-karakterek hányad része magyar betű (0-1)."""
    idegen = 0
    magyar = 0
    for karakter in szoveg:
        if ord(karakter) >= 128:
            idegen += 1
            if karakter in MAGYAR:
                magyar += 1
    if idegen == 0:
        return 1
    return magyar / idegen

for kodlap in ("cp1252", "cp1250", "cp852"):
    szoveg = adat.decode(kodlap)
    print(f"{kodlap}: {pont(szoveg):.2f}  {szoveg}")
```

```output for=ex14
cp1252: 0.33  Hûtõszekrény; 2 db
cp1250: 1.00  Hűtőszekrény; 2 db
cp852: 0.67  Hűt§szekrÚny; 2 db
```

**Ellenőrzés** A `cp1250` minden betűje magyar, és a szó értelmes. A `cp1252` majdnem jó, éppen ezért csalóka: az `é` mindkettőben ugyanott van, csak az `ő` és az `ű` árulja el. A `cp852` 0,67 pontot kapott, pedig értelmetlen: a pontszám javaslat, a győztest szemmel is meg kell nézni. Ha a kimutatásban véletlenül csak `á` és `é` lett volna, a két olvasat azonos, és nem is lehetne dönteni.

A tanulság:

- mindig a nyers bájtoktól indulj, ne a megjelenített szövegtől;
- a `replace` a beolvasásnál csendben tönkretette az adatot, hibaüzenettel az első napon kiderült volna;
- a mérce becslés, ezért az eredményt valódi `ő` és `ű` betűt tartalmazó szövegen ellenőrizd.
:::

:::explain for=ex14
- L2: A nyers bájtok egy sora. Három van 127 fölött: `FB`, `F5` és `E9`. Egyik sem `C3` vagy `C5`, amelyekkel a magyar szöveg UTF-8-ban tele van; tehát ez nem az.
- L8-12: Két számláló egymásba ágyazva: hány karakter árulkodik, és ebből hány magyar. Az ASCII-betűk minden kódlapban azonosak, ezért nem számítanak.
- L13-14: Ha nincs mit nézni, nincs ellenérv. A nullával osztást is ez előzi meg.
- L17-19: Ugyanaz az adat három táblázattal. A gép javasol, te döntesz.
:::

:::exercise id=gy-utf8 objective="o1 o2" kind=program ladder=guided check=gy_utf8
**Saját UTF-8 kódoló.** Írd meg az átalakítást az `encode` nélkül, bitműveletekkel. Az eredmény mindig számok listája. A minták:

| Kódpont | Bájtok |
| --- | --- |
| 0x7F-ig | `0xxxxxxx` |
| 0x7FF-ig | `110xxxxx 10xxxxxx` |
| 0xFFFF-ig | `1110xxxx 10xxxxxx 10xxxxxx` |
| efölött | `11110xxx 10xxxxxx 10xxxxxx 10xxxxxx` |

1. A `karakter_bajtjai(karakter)` egyetlen karakter bájtjait adja. Kezdd az egy- és a kétbájtos esettel ([7. példa](example:ex5)), futtasd, és csak utána vedd fel a másik kettőt.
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
def folytatas(szam):
    """A szám alsó hat bitje, elöl a 10 jelzéssel."""
    return 0b10000000 | (szam & 0b111111)


def karakter_bajtjai(karakter):
    """Egy karakter UTF-8 bájtjai."""
    kod = ord(karakter)
    if kod <= 0x7F:
        return [kod]
    if kod <= 0x7FF:
        return [0b11000000 | (kod >> 6), folytatas(kod)]
    if kod <= 0xFFFF:
        return [0b11100000 | (kod >> 12), folytatas(kod >> 6), folytatas(kod)]
    return [
        0b11110000 | (kod >> 18),
        folytatas(kod >> 12),
        folytatas(kod >> 6),
        folytatas(kod),
    ]


def bajtok(szoveg):
    """A teljes szöveg UTF-8 bájtjai egy listában."""
    lista = []
    for karakter in szoveg:
        lista.extend(karakter_bajtjai(karakter))
    return lista


def karakterek_szama(lista):
    """Minden karakternek pontosan egy olyan bájtja van, amely nem folytatás."""
    darab = 0
    for bajt in lista:
        if bajt >> 6 != 0b10:
            darab += 1
    return darab


for szoveg in ("A", "ő", "€", "😀"):
    print(szoveg, [f"{b:02X}" for b in karakter_bajtjai(szoveg)])
print(karakterek_szama(bajtok("Győr")))
```

:::hint for=gy-utf8 level=1
A folytató bájtok mindig hat bitet visznek. Három bájtnál tehát a kódpontot 6 + 6 bitre és egy maradékra kell vágni: melyik rész mennyivel van eltolva? A harmadik függvényhez a [6. példa](example:ex4) segít: melyik bájtfajtából van karakterenként pontosan egy?
:::

:::hint for=gy-utf8 level=2
Három bájt: `0b11100000 | (kod >> 12)`, majd `0b10000000 | ((kod >> 6) & 0b111111)`, végül `0b10000000 | (kod & 0b111111)`. Az utóbbi kettő ugyanaz a művelet más eltolással: érdemes külön függvénybe tenni. Négynél ugyanez 18-tól indul. Egy listát a másik végéhez az `extend` fűz. Folytató bájt az, amelyre `bajt >> 6 == 0b10`; a többit számold.
:::

:::solution for=gy-utf8
A négy ág ugyanazt csinálja, csak egyre több hatbites darabbal: a legfelső darab megkapja a hosszt jelző kezdetet, a többi a `10`-et. A folytató bájt összerakása hatszor fordul elő, ezért kapott saját függvényt: a négy ág így olvasható, és a maszkot csak egy helyen lehet elrontani.

Tipikus hibák:

- kimarad a maszk a középső bájtoknál, és a felső bitek belelógnak a jelzésbe;
- a határ `< 0x7FF`, ezért éppen a határon lévő karakter rossz ágra kerül;
- `append` az `extend` helyett, és listák listája lesz belőle;
- a karakterek számlálása a `bajt < 128` feltétellel, ami az ékezetes betűket kihagyja.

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

```python solves=gy-levag alt="Karakterenként"
def belefer(szoveg, hely):
    """Igaz, ha a szöveg UTF-8-ban elfér ennyi bájton."""
    return len(szoveg.encode("utf-8")) <= hely


def levag(szoveg, hely):
    """A szöveg leghosszabb eleje, amely elfér ennyi bájton."""
    eleje = ""
    for karakter in szoveg:
        if not belefer(eleje + karakter, hely):
            break
        eleje += karakter
    return eleje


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
**Miért dobja vissza a rendszer a nevet?** A `len(szoveg)` karaktert mér, a korlát viszont bájtban van. Az `Őry Örs` 7 karakter, de 9 bájt, ezért egy 8 bájtos mezőnél a program azt hiszi, hogy elfér. A kódolt alakot kell mérni: `len(szoveg.encode("utf-8"))`.

**Miért áll `�` a végén?** A vágás kettészelt egy karaktert, és a `replace` a csonka darab helyére ezt a jelet tette. A jel ráadásul **három** bájt, így az eredmény a megengedettnél hosszabb is lehet. Itt az `errors="ignore"` a jó választás, és biztonságos is: a bemenet érvényes szöveg volt, tehát hibás bájt csak a vágás helyén lehet.

**A második megoldás** karakterenként építi az eredményt, és megáll, mielőtt túllépné a helyet. Hosszabb és lassabb, mert minden lépésben újra kódol, viszont nem kell hozzá tudni, mit csinál az `ignore`, és nem is kerülhet bele csonka karakter. Rövid neveknél a sebesség nem számít: válaszd azt, amelyiket fél év múlva is elsőre megérted.

Vigyázz a látszatmegoldással: a `szoveg[:hely]` karaktert vág, és ékezetes neveknél túl hosszú marad. A `szoveg[: hely // 2]` pedig mindig elfér, de fölöslegesen rövidít.
:::

:::exercise id=gy-vegyes objective=o3 kind=program ladder=independent recalls="P6.o1 P6.o3" check=gy_vegyes
**Kétféle sor egy fájlban.** Egy vendégkönyvet húsz éve ugyanabba a fájlba ír egy program. A régi verziója cp1250 szerint írt, az új UTF-8 szerint. A fájlt egészben egyik szabállyal sem lehet helyesen elolvasni, soronként viszont igen.

Írj egy `olvas(sorok)` függvényt. A bemenet a fájl sorainak listája, bájtsorozatként. Az eredmény egy pár:

- a sorok listája, szövegként, helyes ékezetekkel;
- azoknak a soroknak a száma (1-től számozva), amelyeket cp1250 szerint kellett olvasni.

A csak ASCII-karakterekből álló sor nem számít réginek. A program soha ne álljon le, és egyetlen betű se tűnjön el nyomtalanul: ha egy bájt a cp1250 táblázatában sincs benne, a helyén `�` legyen.

Mielőtt írni kezdesz, döntsd el: melyik szabállyal próbálkozol először, és miért nem fordítva?
:::

```python starter=gy-vegyes
def olvas(sorok):
    """(szövegek, a régi sorok sorszáma)"""
    return [], []


sorok = [b"Sz\xe9p hely!", b"K\xc3\xb6sz\xc3\xb6nj\xc3\xbck", b"OK"]
print(olvas(sorok))
```

```python solves=gy-vegyes
def olvas(sorok):
    """(szövegek, a régi sorok sorszáma)"""
    szovegek = []
    regiek = []
    for sorszam, sor in enumerate(sorok, start=1):
        szoveg = sor.decode("utf-8", errors="replace")
        if szoveg.encode("utf-8") != sor:
            szoveg = sor.decode("cp1250", errors="replace")
            regiek.append(sorszam)
        szovegek.append(szoveg)
    return szovegek, regiek


sorok = [b"Sz\xe9p hely!", b"K\xc3\xb6sz\xc3\xb6nj\xc3\xbck", b"OK"]
print(olvas(sorok))
```

:::hint for=gy-vegyes level=1
Az egyik szabály szigorú, és észreveszi, ha nem hozzá való a bájtsor. A másik szinte mindent elfogad, és csendben rossz betűket ad. Melyiket érdemes elsőnek kérdezni? A sorszámozott bejárás és a két érték visszaadása a [6. fejezetből](chapter:P6) való.
:::

:::hint for=gy-vegyes level=2
Azt, hogy egy sor érvényes UTF-8-e, a [12. példa](example:ex9) módszere eldönti: dekódolás, visszakódolás, összehasonlítás. Ha nem érvényes, jöhet a `sor.decode("cp1250", errors="replace")`, és a sorszám a második listába.
:::

:::solution for=gy-vegyes
A sorrend a lényeg. A cp1250 szinte minden bájthoz ad valamilyen betűt, ezért ha azzal kezdenéd, a UTF-8 sorokból is „sikeres” olvasat lenne, csak krikszkraksz. A szigorú szabály ad megbízható nemet, tehát az az első.

Tipikus hibák:

- az egész fájlra egyetlen döntés születik, és a sorok egy része elromlik;
- a sorszám nullától indul, így a hibát mindenki eggyel feljebb keresi;
- az ASCII-sor is réginek számít, pedig az mindkét táblázatban ugyanaz;
- `errors="ignore"` a hibás sornál: a program lefut, a betűk pedig eltűnnek.

Biztos-e az eredmény? Majdnem. Egy nagyon rövid régi sor véletlenül érvényes UTF-8 is lehet, ezért a listát érdemes átfutni. Azt viszont, hogy melyik sorokat kell megnézni, a program már megmondta.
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

Tipikus hibák:

- kézzel írt cseretábla, amelyből kimarad az `ű` vagy a nagybetűk;
- az eredménybe a kulcs kerül az eredeti cím helyett;
- üres mintára minden cím megjelenik;
- csak a címet vagy csak a mintát alakítja át.
:::

:::exercise id=gy-ekezetes objective=o4 kind=modify follows=gy-kereso ladder=transfer check=gy_ekezetes
**Ha már kiírta, számítson.** A könyvtár elégedett a keresővel, de új kérés érkezett. Aki ékezet nélkül ír, annak továbbra is mindent hozzon: a `kor` találja meg a *Kor* és a *Kór* címet is. Aki viszont **ékezetet is írt** a mintába, az tudja, mit keres: a `kór` csak a *Kór* címet adja. A keresés az ékezet helyét pontosan vegye; a kis- és nagybetű, a szóközök és a bontott ékezet továbbra se számítson.

A meglévő, jól működő programból indulj ki. A `keres(cimek, minta)` neve és eredménye ugyanaz marad.
:::

```python starter=gy-ekezetes
import unicodedata


def kulcs(szoveg):
    """Keresésre alkalmas alak: kisbetűs, ékezet nélkül."""
    bontott = unicodedata.normalize("NFD", szoveg)
    betuk = [k for k in bontott if not unicodedata.combining(k)]
    return " ".join("".join(betuk).lower().split())


def keres(cimek, minta):
    """A mintát tartalmazó címek, eredeti alakban."""
    keresett = kulcs(minta)
    if not keresett:
        return []
    return [cim for cim in cimek if keresett in kulcs(cim)]


cimek = ["A kor szelleme", "A kór", "Kórház a hegyen"]
print(keres(cimek, "kor"))
print(keres(cimek, "kór"))
```

```python solves=gy-ekezetes
import unicodedata


def egyseges(szoveg):
    """Összehasonlítható alak, az ékezetek megmaradnak."""
    osszevont = unicodedata.normalize("NFC", szoveg)
    return " ".join(osszevont.lower().split())


def kulcs(szoveg):
    """Keresésre alkalmas alak: kisbetűs, ékezet nélkül."""
    bontott = unicodedata.normalize("NFD", egyseges(szoveg))
    return "".join([k for k in bontott if not unicodedata.combining(k)])


def keres(cimek, minta):
    """A mintát tartalmazó címek, eredeti alakban."""
    pontos = egyseges(minta)
    if not pontos:
        return []
    if pontos == kulcs(minta):
        return [cim for cim in cimek if pontos in kulcs(cim)]
    return [cim for cim in cimek if pontos in egyseges(cim)]


cimek = ["A kor szelleme", "A kór", "Kórház a hegyen"]
print(keres(cimek, "kor"))
print(keres(cimek, "kór"))
```

:::hint for=gy-ekezetes level=1
Két kérdésre kell választ találnod. Honnan tudja a program, hogy a mintában volt ékezet? És mivel kell összehasonlítani a címet, ha volt? Írd le mindkettőt egy mondatban, mielőtt a kódhoz nyúlsz.
:::

:::hint for=gy-ekezetes level=2
Kell egy második alak, amelyben az ékezet megmarad: NFC, kisbetű, rendezett szóközök. Ha ennek és a `kulcs`-nak az eredménye azonos, a mintában nem volt ékezet. Ekkor a régi összehasonlítás kell, különben az új alakokat hasonlítsd össze, a mintáét a címével.
:::

:::solution for=gy-ekezetes
A régi függvény nem lett rossz, csak nem elég: a `kulcs` mellé kell egy enyhébb alak, amely az ékezetet megtartja. A kettő összevetése azt is elárulja, volt-e a mintában ékezet.

Tipikus hibák:

- az ékezetet az `ord(k) >= 128` feltétellel keresi, és a bontott ékezetnél vagy az `ß` betűnél téved;
- csak a mintát hozza az új alakra, a címet nem, ezért a nagybetűs `KÓR` cím kimarad;
- a bontott ékezettel írt mintát nem ismeri fel azonosnak.

Figyeld meg, mennyit segített, hogy a szabály egyetlen, névvel ellátott függvényben állt. A `keres` szerkezete alig változott.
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

:::check id=k-ignore objective=o3 kind=choose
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

:::check id=k-utf16 objective=o3 kind=choose
Egy parancs kimenetét a Windows PowerShell `>` jelével mentetted el. A programod UTF-8-ként olvasná, és rögtön megáll: `can't decode byte 0xff in position 0`. Mi a legjobb tipp?

- [ ] A fájl megsérült mentés közben.
  Nincs rá jel, és egy sérülés ritkán esik éppen az első bájtra.
- [ ] cp1250 kódolású, mert az egybájtos.
  Akkor az első ékezetes betűnél állna meg, nem a legelső bájtnál.
- [x] UTF-16, és az első két bájt a BOM.
  Az `FF FE` a fájl elején ennek a jele, és a PowerShell `>` ilyet ír.
:::

:::solution for=k-utf16
UTF-16.

A hiba helye itt is nyom: a 0. bájt a fájl legeleje, ott pedig BOM szokott állni. A teendő a `decode("utf-16")`.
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

:::check id=k-valaszt-kodolas objective="o2 o3" kind=choose
Új exportot írsz. A fájlt a kollégák Excelben nyitják meg dupla kattintással, és egy saját programod is beolvassa. A nevek ékezetesek. Melyik kódolást választod?

- [ ] ASCII, `errors="replace"` beállítással, mert azt minden program ismeri.
  Minden ékezetes betű helyén kérdőjel lenne, és ez már nem hozható vissza.
- [ ] cp1250, mert a régi magyar Windows-programok ezt használták.
  Itthon talán megnyílik, de egy külföldi partner nevében már hiányzó betű lehet, és a fájlra nincs ráírva, melyik táblázat kell hozzá.
- [x] `utf-8-sig`, és a saját program is ezzel olvassa.
  Minden írásjelet tud, az Excel a BOM-ból felismeri, a program pedig olvasáskor leveszi.
- [ ] Mindegy, a Python úgyis kitalálja.
  Nem találja ki: a megadott vagy az alapértelmezett szabályt használja.
:::

:::solution for=k-valaszt-kodolas
`utf-8-sig`.

Két olvasó van, és mindkettőnek jónak kell lennie. Ha az Excel nem szerepelne a feltételek között, a sima UTF-8 volna az egyszerűbb választás. Döntés előtt mindig kérdezd meg, **ki fogja olvasni** a fájlt.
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

def magyar_betuk(adat, nev):
    """Hány magyar ékezetes betű van ebben az olvasatban?"""
    szoveg = adat.decode(nev, errors="replace")
    return sum([karakter in MAGYAR for karakter in szoveg])

def kodolas(adat):
    """A legvalószínűbb kódolás neve."""
    if adat[:3] == b"\xef\xbb\xbf":
        return "utf-8-sig"
    if adat[:2] in (b"\xff\xfe", b"\xfe\xff"):
        return "utf-16"
    if max(adat, default=0) < 128:
        return "ascii"
    szoveg = adat.decode("utf-8", errors="ignore")
    if szoveg.encode("utf-8") == adat:
        return "utf-8"
    if magyar_betuk(adat, "cp1250") >= magyar_betuk(adat, "cp852"):
        return "cp1250"
    return "cp852"

print("    ascii ->", kodolas(b"Leltar 1994"))
for nev in ("utf-8", "utf-8-sig", "utf-16", "cp1250", "cp852"):
    adat = "Győri fűtőmű, 1994. április".encode(nev)
    print(f"{nev:>9} -> {kodolas(adat)}")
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
- L5: A `replace` itt csak a méréshez kell, mert a kódlapok néhány helye üres. Az eredeti adat nem változik.
- L6: Az igaz 1-nek számít az összegben, ezért a `sum` a találatokat számolja meg.
- L10-13: A BOM egyértelmű jel, ezért az első. A UTF-16 BOM-ja két bájt; a sorrendjük a bájtsorrendet is elárulja.
- L14: Ha a legnagyobb bájt is 128 alatt van, minden szóba jövő olvasat azonos. A `default=0` az üres adat miatt kell.
- L16-18: Oda-vissza alakítva változatlan? Akkor érvényes UTF-8.
- L19: A maradéknál a több magyar betűt adó táblázat nyer. Ez már becslés.
- L23: Az ASCII-példában nincs ékezet, ezért külön áll.
- L26: Minden sorban ugyanannak a névnek kell állnia kétszer.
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
A szöveg kivágása: `nyers[len("szöveg ") :]`, mert a két írásmód ugyanolyan hosszú. A kulcsszó: `nyers.split(" ")[0].lower()`. Egy bájt akkor jó, ha pontosan két jegyű, és mindkét jegy szerepel a `0123456789abcdef` jegyek között; utána `bytes([...])`. A UTF-8 próba a [12. példa](example:ex9) függvénye. A `cp1250` néhány helye üres, ezért ott `errors="replace"` kell.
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
- Hibakeresésnél a lánc közepén állj meg, és a nyers alakot nézd: fájlban a bájtokat, programban a kódpontokat.
- A bájtban megadott korlátot a kódolt alakon mérd.
- Következik a [11. fejezet](chapter:M1): az eddig tanultakból felépíted az első, egészen kicsi nyelvi modellt.
:::
