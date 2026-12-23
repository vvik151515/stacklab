---
id: F2
title: "Számrendszerek és adatábrázolás"
title_en: "Number systems and data representation"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Átváltasz tízes, kettes és tizenhatos számrendszer között, kézzel és Pythonnal is.", competency: computing-fundamentals}
  - {id: o2, text: "Megmondod, hány érték fér el adott számú biten, és mi történik, ha a szám nem fér el.", competency: computing-fundamentals}
  - {id: o3, text: "Ugyanazt a bájtot előjel nélküli és előjeles számként is értelmezed.", competency: computing-fundamentals}
  - {id: o4, text: "Bitműveletekkel kapcsolókat állítasz be és kérdezel le, és több adatot csomagolsz egy számba.", competency: computing-fundamentals, writes: true}
  - {id: o5, text: "Megmagyarázod, miért pontatlan a 0.1 + 0.2, és pénzhez, összehasonlításhoz megfelelő ábrázolást választasz.", competency: computing-fundamentals}
terms: [bit, számrendszer, helyi érték, kettes számrendszer, tizenhatos számrendszer, túlcsordulás, kettes komplemens, bitművelet, maszk, eltolás, jelzőbit, lebegőpontos szám, bájtsorrend]
exempt: {}
---

# Számrendszerek és adatábrázolás

A [8. fejezetben](chapter:F1) a memória rekeszekből állt, a rekeszben egy szám volt. De mi van valójában a rekeszben? Nyolc kapcsoló, mindegyik be vagy ki. Semmi több: nincs benne tizedesvessző, mínuszjel, betű vagy szín. Mindezt mi olvassuk bele, megállapodás szerint.

Ebből a megállapodásból ered egy sor furcsaság, amellyel üzemeltetőként és programozóként is találkozol. Miért `65535` a legnagyobb port? Miért ad a `0.1 + 0.2` olyan eredményt, hogy `0.30000000000000004`? Miért mutat a hálózati grafikon negatív forgalmat? Mit jelent a `chmod 754`, és honnan jön a `/26` egy hálózati cím végén? Mindegyikre ugyanaz a válasz: meg kell nézni a biteket.

A fejezet végén az adatvizsgálód számokat is boncol: megmutatja őket kettes és tizenhatos alakban, és azt is, mi látszik ugyanabból a néhány bájtból, ha másképp olvassák.

:::prereq chapter=F1
A [8. fejezetből](chapter:F1) és korábbról ezekre lesz szükség:

- Egy bájt nyolc bit; a memória bájtok sora.
- `//` és `%`: az egész osztás és a maradék. A teljes fejezet erre épül.
- `2**8` hatványozás, `for` ciklus szöveg karakterein, szövegszeletek (`szoveg[0:2]`).
- `int("42")` szövegből számot készít. Most kap egy második argumentumot.
- `f"{szam:>5}"` formázás. A szélesség mellé új betűk jönnek: `b` és `x`.
:::

## Kettes, tízes, tizenhatos

A 345 azt jelenti: 3 · 100 + 4 · 10 + 5 · 1. Minden hely tízszer annyit ér, mint a tőle jobbra lévő. Ez a [[helyi érték]]. A tízszeres váltás csak megszokás, a [[számrendszer]] alapja más is lehet. Egy kapcsolónak két állása van, ezért hozzá a kettő illik: két számjegy elég, a 0 és az 1. Egy ilyen jegy a [[bit]].

A [[kettes számrendszer|kettes számrendszerben]] minden hely **kétszer** annyit ér, mint a tőle jobbra lévő: 1, 2, 4, 8, 16, 32, 64, 128. Próbáld ki, mielőtt tovább olvasol: kattints a bitekre.

:::viz id=v-bitek kind=bits
```json
{"title": "Nyolc kapcsoló, egy szám", "width": 8, "value": 11, "show": ["sum"],
 "targets": [{"text": "5", "value": 5}, {"text": "37", "value": 37}, {"text": "100", "value": 100}, {"text": "255", "value": 255}]}
```
Ami be van kapcsolva, annak az értéke beleszámít az összegbe. Állítsd be sorban a négy számot. Mindig a legnagyobb olyan bittel kezdj, amely még belefér, és nézd meg, mennyi hiányzik még.
:::

:::exercise id=pb-kezzel objective=o1 kind=predict ladder=try check=pb_kezzel
**Fejben, bitek nélkül.** Most ne kattints, csak a helyi értékekkel számolj.
:::

```python starter=pb-kezzel
# mennyi a 0110 tízes számrendszerben?
elso = 0

# mennyi az 10000001?
masodik = 0

# hogyan írod négy jeggyel kettesben a 9-et? (például "0110")
kilenc = "?"
```

```python solves=pb-kezzel
elso = 6
masodik = 129
kilenc = "1001"
```

:::hint for=pb-kezzel level=1
Írd a jegyek fölé jobbról balra: 1, 2, 4, 8 és így tovább. Csak azokat add össze, amelyek alatt 1 áll.
:::

:::solution for=pb-kezzel
6, 129 és `1001`.

4 + 2 = 6; 128 + 1 = 129; 9 = 8 + 1, tehát a 8-as és az 1-es hely van bekapcsolva, a kettő között két nullával.
:::

Egy program balról jobbra olvassa a jegyeket, és közben nem tudja, hány jegy jön még, tehát azt sem, mennyit ér az első. Nem is kell tudnia. Ha érkezik egy újabb jegy, minden korábbi **egy hellyel balra csúszik**, vagyis kétszer annyit ér, mint addig. Elég tehát egyetlen számot vezetni.

```python id=ex1 level=1 vary="jegyek:1011|0110|1111|10000001"
jegyek = "1011"
ertek = 0
for jegy in jegyek:
    ertek = ertek * 2 + int(jegy)
    print(f"{jegy} beolvasása után: {ertek}")
```

```output for=ex1
1 beolvasása után: 1
0 beolvasása után: 2
1 beolvasása után: 5
1 beolvasása után: 11
```

:::explain for=ex1
- L1: A bitek itt karakterek egy szövegben, ezért kell majd az `int`.
- L4: **Minden ebben a sorban történik.** Az `ertek * 2` balra csúsztatja az eddigieket, a `+ int(jegy)` pedig a felszabadult helyre teszi az újat. Az `1011` esetén: 1, aztán 1·2 + 0 = 2, majd 2·2 + 1 = 5, végül 5·2 + 1 = 11.
- L5: A közbenső értékek mutatják, hogyan épül fel a szám.
:::

:::trace id=kt-ertek for=ex1 watch="jegy, ertek" line=4
**Légy te a program.** Mi van a két változóban, mielőtt a 4. sor lefut? Az eredeti `1011` értékkel számolj. A következő sor `ertek` oszlopát mindig az előzőből kapod: szorozd kettővel, és add hozzá a jegyet.
:::

Ellenőrzésképpen ugyanez helyi értékekkel: az `1011` = 8 + 2 + 1 = 11. Két különböző út, egy eredmény; így érdemes ellenőrizni a saját átváltásodat is.

:::exercise id=pb-alap objective=o1 kind=modify ladder=try check=pb_alap
**Ugyanez más alappal.** Az `olvas` függvény csak kettes számrendszerből tud olvasni. Add hozzá az `alap` paramétert: az `olvas("1011", 2)` értéke 11, az `olvas("345", 10)` értéke 345, az `olvas("17", 8)` értéke 15 legyen. Kettő és tíz közötti alapokkal próbáljuk ki.
:::

```python starter=pb-alap
def olvas(jegyek):
    ertek = 0
    for jegy in jegyek:
        ertek = ertek * 2 + int(jegy)
    return ertek


print(olvas("1011"))
```

```python solves=pb-alap
def olvas(jegyek, alap):
    ertek = 0
    for jegy in jegyek:
        ertek = ertek * alap + int(jegy)
    return ertek


print(olvas("1011", 2))
```

:::hint for=pb-alap level=1
Hányszorosára nő egy szám tízes számrendszerben, ha a végére írsz egy jegyet? Melyik szám játssza a programban ugyanezt a szerepet?
:::

:::solution for=pb-alap
A `* 2` helyére `* alap` kerül. Más nem változik.

Ez mutatja, hogy a kettes számrendszer nem külön tudomány: ugyanaz a szabály, mint a tízesnél, csak más szorzóval.
:::

### Miért kell a tizenhatos?

A kettes alak hosszú, és könnyű elnézni. Egyforma-e az `1101111010101101` és az `1101111010011101`? Ezért a biteket **négyesével** csoportosítjuk, és minden csoport egyetlen jegyet kap. Négy bit 16-féle lehet, ehhez 16 jegy kell: 0-tól 9-ig a szokásosak, utána betűk. Ez a [[tizenhatos számrendszer|tizenhatos]] (hexadecimális) alak.

| Bitek | Jegy | Értéke | Bitek | Jegy | Értéke |
| --- | --- | --- | --- | --- | --- |
| `0000` | 0 | 0 | `1000` | 8 | 8 |
| `0001` | 1 | 1 | `1001` | 9 | 9 |
| `0010` | 2 | 2 | `1010` | A | 10 |
| `0011` | 3 | 3 | `1011` | B | 11 |
| `0100` | 4 | 4 | `1100` | C | 12 |
| `0101` | 5 | 5 | `1101` | D | 13 |
| `0110` | 6 | 6 | `1110` | E | 14 |
| `0111` | 7 | 7 | `1111` | F | 15 |

Nem kell megtanulnod. A négy hely 8, 4, 2 és 1: a `1101` ezért 8 + 4 + 1 = 13, vagyis D. A fenti két szám tizenhatosban `DEAD` és `DE9D`; a különbség azonnal látszik.

:::figure id=f-bajt src=bajt.svg alt="Egy bájt nyolc bitje dobozokban: 1 1 0 0 1 0 0 0, fölöttük a helyi értékek 128, 64, 32, 16, 8, 4, 2, 1. Alattuk a két négyes csoport: 1100 = C, 1000 = 8, tehát C8. Lent három olvasat: előjel nélkül 200, előjelesen −56, jelzőbitként a 7., 6. és 3. kapcsoló van bekapcsolva."
Ugyanaz a nyolc bit háromféle olvasatban. A bájt nem tudja magáról, melyik az igazi: ezt a program dönti el, amely olvassa.
:::

A Pythonban nem kell kézzel átváltanod. Számból szöveg így lesz:

```python id=ex2 level=1 vary="szam:0:255"
szam = 200
print(bin(szam), hex(szam), oct(szam))
print(type(bin(szam)))
print(f"kettes, nyolc jeggyel:   {szam:08b}")
print(f"tizenhatos, két jeggyel: {szam:02X}")
```

```output for=ex2
0b11001000 0xc8 0o310
<class 'str'>
kettes, nyolc jeggyel:   11001000
tizenhatos, két jeggyel: C8
```

:::explain for=ex2
- L2: A `bin` a kettes, a `hex` a tizenhatos, az `oct` a nyolcas alakot adja. Az elején a `0b`, `0x` és `0o` jelzi, melyikről van szó.
- L3: **Az eredmény szöveg**, nem szám: kiírásra való, számolni nem lehet vele.
- L4: A formázásban a `b` a kettes alak. A `08` azt kéri, hogy legalább nyolc jegy legyen, elöl nullákkal; így látszik mind a nyolc bit.
- L5: Az `X` a tizenhatos alak nagybetűkkel. Két jegy pontosan egy bájt.
:::

Állítsd a számot 5-re, és hasonlítsd össze a `bin` és a `08b` eredményét. Az elsőn nem látszik, hogy egy bájtról van szó.

Visszafelé, szövegből számot az `int` készít, ha megmondod neki az alapot is:

```python id=ex17 level=1
print(0b11001000, 0xC8, 0o310)
print(0xC8 == 200)
print(int("11001000", 2), int("C8", 16))
print(int("10"), int("10", 2), int("10", 16))
```

```output for=ex17
200 200 200
True
200 200
10 2 16
```

:::explain for=ex17
- L1: A programba előtaggal bármelyik alakban beírhatsz számot. Mindhárom ugyanaz, a Python tízes alakban írja ki.
- L2: Az írásmód nem változtat az értéken.
- L3: Az `int` második argumentuma a szöveg alapja.
- L4: Ugyanaz a két karakter háromféle szám. Alap nélkül az `int` tízesnek veszi. **A szöveg nem árulja el az alapját**, ezt neked kell tudni.
:::

:::exercise id=pb-alakok objective=o1 kind=predict ladder=try check=pb_alakok
**Mi jön ki?** Futtatás nélkül írd be a négy eredményt.
:::

```python starter=pb-alakok
# int("11", 2)
a = 0

# int("11", 16)
b = 0

# 0x10 + 1
c = 0

# f"{5:08b}"
d = "?"
```

```python solves=pb-alakok
a = 3
b = 17
c = 17
d = "00000101"
```

:::hint for=pb-alakok level=1
A `11` jobb oldali jegye mindig 1-et ér. Mennyit ér a bal oldali kettesben, és mennyit tizenhatosban?
:::

:::solution for=pb-alakok
3, 17, 17 és `00000101`.

Kettesben 2 + 1, tizenhatosban 16 + 1. A `0x10` szám, értéke 16, ezért lehet hozzá adni.
:::

:::concept id=fo-szamrendszer covers="bi:bin bi:hex bi:oct" title="Számrendszerek, bin, hex, oct"
**Milyen problémát old meg?** A gép biteket tárol, az ember tízes számokat olvas. A kettes alak pontosan mutatja a biteket, de hosszú; a tizenhatos rövid, és mégis bitenként visszafejthető.

**Hogyan működik?** Minden hely az alap következő hatványa. Egy tizenhatos jegy négy bit, egy nyolcas jegy három bit. A `bin`, az `oct` és a `hex` egész számból szöveget készít, előtaggal; az `int(szoveg, alap)` visszaalakít. Előtag nélkül és rögzített hosszal: `f"{n:08b}"`, `f"{n:02X}"`.

**Miről ismered fel?** Betűk és számjegyek keverednek, de F után semmi: `C8`, `3C:52:82:0A:F1:07`, `#0B5A73`. Így írják a MAC-címet, a színkódot, a hibakódot és az ellenőrző összeget, mert itt a bitek csoportjai számítanak, nem a mennyiség.

**Mire figyelj?** Az alak nem változtatja meg a számot: `0xC8 == 200` igaz. A `hex(200)` viszont szöveg, ezért `hex(200) + 1` hibát ad. A `"10"` magában nem egyértelmű: tíz, kettő vagy tizenhat is lehet. Ha leírod valahova, írd mellé az alapot.
:::

:::claim id=c-bin
A `bin` egy egész számot `0b` előtagú kettes számrendszerbeli szöveggé alakít.
:::

:::claim id=c-hex
A `hex` egy egész számot `0x` előtagú, kisbetűs tizenhatos szöveggé alakít.
:::

:::misconception id=m-mas-szam
**Tévhit:** A `0xC8` más szám, mint a 200. **Valójában:** ugyanaz a szám, másik írásmóddal. **Miért fontos:** a memóriában nincs „tizenhatos szám”; átváltani csak szöveget kell, amikor beolvasol vagy kiírsz.
:::

### Tízesből kettesbe, lépésenként

A kapcsolóknál a legnagyobb beleférő értékkel kezdtél. Van egy gépiesebb út is, amely bármekkora számra és bármelyik alapra jó. Gondolj a 345-re: a `345 % 10` az utolsó jegy, az 5; a `345 // 10` pedig a többi, a 34. Kettővel ugyanez történik: a `szam % 2` az **utolsó bit**, a `szam // 2` a többi. Ezt kell ismételni, amíg el nem fogy a szám.

```python id=ex18 level=1 vary="szam:1:255"
szam = 13
while szam > 0:
    maradek = szam % 2
    fele = szam // 2
    print(f"{szam} : 2 = {fele}, maradék {maradek}")
    szam = fele
```

```output for=ex18
13 : 2 = 6, maradék 1
6 : 2 = 3, maradék 0
3 : 2 = 1, maradék 1
1 : 2 = 0, maradék 1
```

:::explain for=ex18
- L3: Az utolsó bit: 0, ha a szám páros, 1, ha páratlan.
- L4-6: Minden más bit a felében van benne. Ezzel folytatjuk.
:::

:::trace id=kt-osztas for=ex18 watch="szam, maradek, fele" line=5
Ugyanez üres táblázattal, a 13-ra. A `fele` oszlop mindig a következő sor `szam` értéke lesz. Ha kész, a `maradek` oszlopot olvasd össze alulról felfelé.
:::

Az utolsó bit jött ki elsőnek. A maradékokat ezért **alulról felfelé** kell összeolvasni: a 13 kettes alakja `1101`.

:::exercise id=pb-oszt objective=o1 kind=predict ladder=try check=pb_oszt
**Papíron.** Váltsd át a 19-et kettesbe osztogatással. Írj minden osztást új sorba, mellé a maradékot.
:::

```python starter=pb-oszt
# a maradékok abban a sorrendben, ahogy kijönnek (például "0110")
maradekok = "?"

# a 19 kettes alakja
kettes = "?"
```

```python solves=pb-oszt
maradekok = "11001"
kettes = "10011"
```

:::hint for=pb-oszt level=1
19 : 2 = 9, maradék 1. Folytasd a 9-cel, és ne állj meg az 1-nél: 1 : 2 = 0, maradék 1.
:::

:::solution for=pb-oszt
A maradékok: 1, 1, 0, 0, 1. Visszafelé olvasva `10011`.

Ellenőrzés helyi értékekkel: 16 + 2 + 1 = 19.
:::

Ebből már írhatunk függvényt, amely bármelyik alapra jó. Két dolog hiányzik még: a maradékból **jegyet** kell készíteni (a 12-ből `C` lesz), és a jegyeket jó sorrendben kell összefűzni.

```python id=ex3 level=2 vary="ertek:0:255, uj_alap:2:16"
JEGYEK = "0123456789ABCDEF"

def atvalt(szam, alap):
    """A szám szövege a megadott alapú számrendszerben."""
    if szam == 0:
        return "0"
    eredmeny = ""
    while szam > 0:
        maradek = szam % alap
        jegy = JEGYEK[maradek]
        eredmeny = jegy + eredmeny
        szam = szam // alap
    return eredmeny

ertek = 200
uj_alap = 16
print(f"{ertek} alapja {uj_alap}: {atvalt(ertek, uj_alap)}")
```

```output for=ex3
200 alapja 16: C8
```

:::explain for=ex3
- L1: A jegyek érték szerinti sorrendben. Így az index maga az érték: a `JEGYEK[12]` a `C`.
- L5-6: A nullánál a ciklus egyszer sem futna le, és üres szöveg jönne ki. Ezért kap külön ágat.
- L9-10: Az utolsó jegy értéke, aztán ugyanez karakterként.
- L11: Az új jegy a többi **elé** kerül, mert a legkisebb helyi értékű jön ki először. Ezzel nem kell a végén megfordítani.
- L12: A maradék jegyekkel folytatjuk.
:::

Állítsd az alapot 10-re: magát a számot kell visszakapnod. Jó önellenőrzés, mert erre fejből tudod a választ.

A ciklus magját más programjában sokszor így látod:

```python runnable=false
eredmeny = JEGYEK[szam % alap] + eredmeny
szam //= alap
```

Ugyanaz a négy lépés, csak a `maradek` és a `jegy` nem kapott nevet. Belülről kifelé olvasd: előbb a `szam % alap`, aztán az ezzel az indexszel kivett jegy, végül az összefűzés. Amíg nem érzed biztosnak, írd külön sorokba; a program nem lesz tőle rosszabb.

:::exercise id=pb-forditott objective=o1 kind=debug ladder=try check=pb_forditott
**Néha jó, néha nem.** Ez a program kettes alakot készít. Az 5-re és a 9-re helyes az eredmény, a 6-ra viszont `011` jön ki. Keresd meg a hibát, és javítsd ki. Gondold végig azt is, miért éppen az 5 és a 9 nem árulta el.
:::

```python starter=pb-forditott
def kettes(szam):
    eredmeny = ""
    while szam > 0:
        eredmeny = eredmeny + str(szam % 2)
        szam = szam // 2
    return eredmeny


print(kettes(5), kettes(9), kettes(6))
```

```python solves=pb-forditott
def kettes(szam):
    eredmeny = ""
    while szam > 0:
        eredmeny = str(szam % 2) + eredmeny
        szam = szam // 2
    return eredmeny


print(kettes(5), kettes(9), kettes(6))
```

:::hint for=pb-forditott level=1
Írd le papírra a 6 maradékait abban a sorrendben, ahogy kijönnek. Melyik végére kellene tenni az újat?
:::

:::solution for=pb-forditott
Az új jegyet elé kell írni: `str(szam % 2) + eredmeny`.

Az `101` és az `1001` visszafelé olvasva is ugyanaz, ezért ezeken a hiba nem látszik. Próbaadatnak olyat válassz, amelynél a rossz sorrend más eredményt ad.
:::

### Hosszú tizenhatos szöveg bájtokra bontva

Egy hálózati kártya címe hat bájt, egy webes színkód három. Mindkettőt tizenhatos szövegként kapod meg, és bájtonként van értelme. A feladat tehát: vágd kettesével, és minden darabból csinálj számot.

```python id=ex19 level=2
mac = "3C:52:82:0A:F1:07"
jegyek = mac.replace(":", "")
bajtok = []
for i in range(0, len(jegyek), 2):
    ketto = jegyek[i : i + 2]
    bajtok.append(int(ketto, 16))
print(jegyek)
print(bajtok)
```

```output for=ex19
3C52820AF107
[60, 82, 130, 10, 241, 7]
```

:::explain for=ex19
- L2: A kettőspontok csak az olvasást segítik, az átváltásban zavarnának.
- L4: A `range` harmadik száma a lépés: az `i` értéke 0, 2, 4 és így tovább, mindig egy bájt eleje.
- L5: Két szomszédos jegy.
- L6: A két jegy 16-os alappal olvasva egy 0 és 255 közötti szám.
:::

Ha egy ciklus csak annyit csinál, hogy minden elemből egy új elemet készít, a [6. fejezetben](chapter:P6) tanult listakifejezés rövidebb:

```python id=ex4 level=2 vary="szin:0B5A73|FF8800|000000|FFFFFF"
def bajtok(hexa):
    """Két tizenhatos jegy egy bájt."""
    return [int(hexa[i : i + 2], 16) for i in range(0, len(hexa), 2)]

szin = "0B5A73"
piros, zold, kek = bajtok(szin)
print(f"piros {piros}, zöld {zold}, kék {kek}")
```

```output for=ex4
piros 11, zöld 90, kék 115
```

:::explain for=ex4
- L3: Az előző ciklus egyetlen kifejezésben. A végén kezdd: az `i` kettesével lép; a szelet kivágja a két jegyet; az `int(…, 16)` számot készít belőle; a szögletes zárójel listába gyűjti.
- L6: Három bájt, három név. A számok a színek erősségét adják 0 és 255 között.
:::

:::exercise id=pb-kod objective=o1 kind=program ladder=try check=pb_kod
**Vissza színkódra.** Írj `kod(piros, zold, kek)` függvényt, amely a három 0 és 255 közötti számból webes színkódot készít: a `kod(11, 90, 115)` eredménye `"#0B5A73"`. A kód mindig `#` és hat nagybetűs jegy, kis számoknál is.
:::

```python starter=pb-kod
def kod(piros, zold, kek):
    return "#"


print(kod(11, 90, 115))
print(kod(0, 0, 255))
```

```python solves=pb-kod
def kod(piros, zold, kek):
    return f"#{piros:02X}{zold:02X}{kek:02X}"


print(kod(11, 90, 115))
print(kod(0, 0, 255))
```

:::hint for=pb-kod level=1
A [2. példa](example:ex2) utolsó sorában van a formázás, amely két jegyet ad. Mi történne a 11-gyel, ha elhagynád a `02`-t?
:::

:::solution for=pb-kod
Három formázott darab egymás mellett: `f"#{piros:02X}{zold:02X}{kek:02X}"`.

A `02` nélkül a 11-ből egyetlen `B` lenne, és a kód `#B5A73`: csak öt jegy. A `hex` függvénnyel is megoldható, de akkor az előtagot, a kisbetűt és a hiányzó nullát is neked kell kezelni.
:::

## Mennyi fér bele, és mi van, ha nem fér?

Egy biten két érték van: 0 és 1. Két biten négy: 00, 01, 10, 11. A harmadik bit mind a négy elé kerülhet 0-val és 1-gyel is, ez már nyolc. **Minden új bit megduplázza a lehetőségeket**, ezért n biten 2ⁿ különböző érték fér el. Mivel nullától számozunk, a legnagyobb 2ⁿ − 1.

```python id=ex20 level=2 vary="bitek:1:64"
bitek = 8
darab = 2**bitek
legnagyobb = darab - 1
print(f"{bitek} biten {darab} érték fér el")
print(f"a legnagyobb: {legnagyobb}")
```

```output for=ex20
8 biten 256 érték fér el
a legnagyobb: 255
```

:::explain for=ex20
- L2: Annyiszor kettő összeszorozva, ahány bit van.
- L3: Eggyel kevesebb a darabszámnál, mert a nulla is egy érték.
:::

Néhány méret, amellyel üzemeltetőként is találkozol. Itt derül ki, miért éppen `65535` a legnagyobb port:

```python id=ex5 level=2
meretek = [
    (1, "igen vagy nem"),
    (8, "egy bájt"),
    (16, "TCP-port"),
    (32, "IPv4-cím"),
    (64, "mai fájlméret, időbélyeg"),
]
for bitek, hol in meretek:
    legnagyobb = 2**bitek - 1
    print(f"{bitek:>2} bit: {legnagyobb:>20}  {hol}")
```

```output for=ex5
 1 bit:                    1  igen vagy nem
 8 bit:                  255  egy bájt
16 bit:                65535  TCP-port
32 bit:           4294967295  IPv4-cím
64 bit: 18446744073709551615  mai fájlméret, időbélyeg
```

:::explain for=ex5
- L4: A portszámnak két bájt jut a hálózati csomagban, innen jön a 65535.
- L5: Nagyjából 4,3 milliárd cím. Kevesebb, mint ahány ember él a Földön.
- L9: A legnagyobb szám, amely ennyi biten elfér.
:::

:::claim id=c-port
A TCP-fejlécben a forrás- és a célport 16 bites.
:::

:::claim id=c-ipv4
Az IPv4-cím rögzítetten négy oktett, azaz 32 bit hosszú.
:::

A gyakoribb kérdés fordított: van ennyi dolgom, hány bit kell a sorszámozásukhoz? Addig növeljük a bitek számát, amíg elég nem lesz.

```python id=ex21 level=2 vary="dolgok:2:5000"
dolgok = 1000
bitek = 1
while 2**bitek < dolgok:
    bitek += 1
print(f"{dolgok} dologhoz {bitek} bit kell")
print(f"ezen {2**bitek} érték fér el")
```

```output for=ex21
1000 dologhoz 10 bit kell
ezen 1024 érték fér el
```

:::explain for=ex21
- L3-4: Amíg kevesebb érték van, mint dolog, kell még egy bit.
- L6: Ennyi hely van valójában. A különbség a tartalék a növekedésre.
:::

:::exercise id=pb-bitek objective=o2 kind=predict ladder=try check=pb_bitek
**Mennyi kell?** Kettő hatványaival számolj: 2, 4, 8, 16, 32, 64, 128, 256, 512, 1024.
:::

```python starter=pb-bitek
# hány különböző érték van 3 biten?
harom = 0

# mi a legnagyobb szám 10 biten?
tiz = 0

# legalább hány bit kell 100 raktári polc sorszámához?
polcok = 0
```

```python solves=pb-bitek
harom = 8
tiz = 1023
polcok = 7
```

:::hint for=pb-bitek level=1
Az első kettőnél döntsd el, a darabszámot kérdezik vagy a legnagyobb értéket. A harmadiknál keresd az első hatványt, amely eléri a 100-at.
:::

:::solution for=pb-bitek
8, 1023 és 7.

2³ = 8. 2¹⁰ = 1024 érték van, a legnagyobb ezért 1023. A 64 kevés, a 128 elég, tehát hét bit.
:::

### Ha nem fér bele

Egy bájtban a legnagyobb szám a 255. Mi történik, ha hozzáadsz egyet? Nyomd meg kétszer a „+ 1” gombot:

:::viz id=v-korbe kind=bits
```json
{"title": "Egy bájt mint számláló", "width": 8, "value": 254, "show": ["sum", "count"]}
```
Mint a régi kilométeróránál: a csupa kilences után csupa nulla jön. Lefelé is működik, nullából visszalépve a legnagyobb szám következik.
:::

A 256-hoz kilenc bit kellene. Az első nem fér el, ezért elvész, a többi nyolc pedig nulla. A szám „körbefordul”: ez a [[túlcsordulás]].

A Python egész számai akkorára nőnek, amekkorára kell, ezért ilyet a Pythonban magától nem látsz. Ez kivétel, nem szabály. A fájlformátumok, a hálózati protokollok, az adatbázisok és a legtöbb programozási nyelv **rögzített** számú bittel dolgozik. Ha velük számolsz, a körbefordulást neked kell utánoznod. Ahogy a `% 10` az utolsó tízes jegyet hagyja meg, úgy a `% 256` az utolsó nyolc bitet, mert 256 = 2⁸:

```python id=ex6 level=2 vary="osszeg:240:600"
osszeg = 260
marad = osszeg % 256
print(f"{osszeg} bitekben: {osszeg:b}")
print(f"egy bájtban marad: {marad:08b}, azaz {marad}")
```

```output for=ex6
260 bitekben: 100000100
egy bájtban marad: 00000100, azaz 4
```

:::explain for=ex6
- L2: A 256-tal vett maradék pontosan az alsó nyolc bit.
- L4: Hasonlítsd össze az előző sorral: a kilencedik bit hiányzik az elejéről, a többi ugyanaz.
:::

:::claim id=c-pyint
A Python egész számainak pontossága korlátlan.
:::

:::exercise id=pb-korbe objective=o2 kind=predict ladder=try check=pb_korbe
**Egy bájt, három számláló.** Mindhárom számláló egyetlen bájt, előjel nélkül.
:::

```python starter=pb-korbe
# egy játék a 255. pálya után továbblép
palya = 0

# egy számláló 250-en áll, és hozzáadnak 20-at
fordulat = 0

# egy számláló 3-on áll, és levonnak belőle 5-öt
visszafele = 0
```

```python solves=pb-korbe
palya = 0
fordulat = 14
visszafele = 254
```

:::hint for=pb-korbe level=1
A 255 után 0 jön. Számolj onnan tovább: hány lépés kell a 250-ből a nulláig, és mennyi marad a húszból? Lefelé ugyanígy.
:::

:::solution for=pb-korbe
0, 14 és 254.

270 − 256 = 14. Lefelé: 3, 2, 1, 0, 255, 254. A Python `%` művelete mindkét irányban ezt adja: `(3 - 5) % 256` értéke 254.
:::

Ugyanez nagyban is megtörténik. Sok régi rendszer 1970. január 1. óta számolja a másodperceket, 32 biten, egy bitet az előjelnek hagyva. Meddig elég?

```python id=ex22 level=2
legtobb = 2**31 - 1
ev_hossza = 365.2425 * 24 * 3600
evek = legtobb / ev_hossza
print(f"{legtobb} másodperc = {evek:.2f} év")
print(f"betelik: {1970 + evek:.2f} körül")
```

```output for=ex22
2147483647 másodperc = 68.05 év
betelik: 2038.05 körül
```

:::explain for=ex22
- L1: A legnagyobb szám 31 biten.
- L2: Egy átlagos év hossza másodpercben, a szökőévekkel együtt.
- L5: 2038 januárja. Aki beágyazott eszközt vagy régi adatbázist üzemeltet, annak ez nem távoli kérdés.
:::

:::claim id=c-2038
A 32 bites `time_t` típusban a 2038. január 19. 03:14:08 (UTC) és az azutáni idő már nem ábrázolható.
:::

## Negatív számok

Mínuszjel nincs a memóriában, csak bitek. Hogyan lesz akkor −1?

**Az első ötlet:** legyen a felső bit az előjel, a többi hét a szám. Két baj van vele. A nullának két alakja lenne, `00000000` és `10000000`. Az összeadás pedig elromlana: a gépnek minden számolás előtt meg kellene néznie az előjeleket.

**A jobb ötlet** a körbeforduló számlálóból jön. Ha egy kilométerórát nulláról eggyel visszatekersz, csupa kilences lesz. Nevezzük ezt a „nulla előtti egynek”, és kész a −1. Egy bájtnál a nulla előtt a 255 áll, tehát a 255 jelentse a −1-et, a 254 a −2-t, és így tovább egészen a 128-ig, amely −128. Ez a [[kettes komplemens]].

A helyi értékek nyelvén egyetlen dolog változik: a felső bit nem +128-at ér, hanem **−128-at**.

:::viz id=v-elojel kind=bits
```json
{"title": "Ugyanaz a bájt, két olvasat", "width": 8, "value": 0, "show": ["sum", "signed", "count"],
 "targets": [{"text": "−1", "value": 255}, {"text": "−128", "value": 128}, {"text": "−56", "value": 200}, {"text": "127", "value": 127}]}
```
Nulláról indulsz. Nyomd meg a „− 1” gombot, és figyeld mindkét olvasatot. Aztán állítsd be a négy számot az **előjeles** olvasat szerint. A 127-hez adj hozzá egyet: mi történik?
:::

```python id=ex7 level=2
def elojeles(bajt):
    """Ugyanaz a nyolc bit előjeles számként olvasva."""
    if bajt >= 128:
        return bajt - 256
    return bajt

for bajt in (0, 1, 127, 128, 200, 255):
    masik = elojeles(bajt)
    print(f"{bajt:08b}  simán {bajt:>3}  előjelesen {masik:>4}")
```

:::prediction id=pred-elojel objective=o3 for=ex7 lines=6
Mielőtt futtatod: mit ír ki a program a 255-ös bájthoz az előjeles oszlopba? Add össze a helyi értékeket: −128 + 64 + 32 + 16 + 8 + 4 + 2 + 1.
:::

```output for=ex7
00000000  simán   0  előjelesen    0
00000001  simán   1  előjelesen    1
01111111  simán 127  előjelesen  127
10000000  simán 128  előjelesen -128
11001000  simán 200  előjelesen  -56
11111111  simán 255  előjelesen   -1
```

:::explain for=ex7
- L3-4: Ha a felső bit be van kapcsolva, +128 helyett −128-at ér. A két olvasat különbsége ezért 256.
- L5: Különben a két olvasat megegyezik.
- L7: A határok két oldala és egy köztes érték.
- L9: Ugyanazok a bitek, két szám. A 127 után −128 következik: itt a túlcsordulás előjelváltást okoz.
:::

Fordítva, negatív számból bájtot a maradék készít:

```python id=ex23 level=2 vary="szam:-128:-1"
szam = -5
bajt = szam % 256
print(f"{szam} egy bájtban: {bajt:08b} = {bajt}")
ellentett = -szam
osszeg = (bajt + ellentett) % 256
print(f"{bajt} + {ellentett} egy bájtban: {osszeg}")
```

```output for=ex23
-5 egy bájtban: 11111011 = 251
251 + 5 egy bájtban: 0
```

:::explain for=ex23
- L2: A Python `%` művelete negatív számból is 0 és 255 közötti értéket ad: hozzáad 256-ot. A −5-ből így 251 lesz.
- L5-6: Egy szám és az ellentettje együtt nulla, bármelyikkel próbálod. **Az összeadónak nem is kell tudnia az előjelről**: ugyanazt a műveletet végzi mindkét olvasatnál. Ezért terjedt el ez a megállapodás.
:::

:::exercise id=pb-elojel objective=o3 kind=predict ladder=try check=pb_elojel
**Oda és vissza.** Egy bájtról van szó, kettes komplemensben.
:::

```python starter=pb-elojel
# a 254 előjelesen olvasva
a = 0

# a -3 mint bájt, előjel nélkül kiírva
b = 0

# az 10000001 előjelesen olvasva
c = 0
```

```python solves=pb-elojel
a = -2
b = 253
c = -127
```

:::hint for=pb-elojel level=1
A két olvasat között 256 a különbség. Melyik irányba kell most lépni? A harmadiknál a felső bit −128-at ér.
:::

:::solution for=pb-elojel
−2, 253 és −127.

254 − 256 = −2. −3 + 256 = 253. −128 + 1 = −127.
:::

:::exercise id=pb-ketbajt objective=o3 kind=modify ladder=try check=pb_ketbajt
**Két bájtra is.** Az `elojeles` függvény csak egy bájthoz jó, egy hőmérő viszont két bájtot küld. Adj hozzá egy `bitek` paramétert: az `elojeles(200, 8)` értéke −56, az `elojeles(65526, 16)` értéke −10, az `elojeles(200, 16)` értéke pedig 200 legyen.
:::

```python starter=pb-ketbajt
def elojeles(ertek):
    if ertek >= 128:
        return ertek - 256
    return ertek


print(elojeles(200))
```

```python solves=pb-ketbajt
def elojeles(ertek, bitek):
    if ertek >= 2 ** (bitek - 1):
        return ertek - 2**bitek
    return ertek


print(elojeles(200, 8))
```

:::hint for=pb-ketbajt level=1
Honnan jön 8 bitnél a 128 és a 256? Írd fel mindkettőt kettő hatványaként, és nézd meg, mi közük a 8-hoz.
:::

:::solution for=pb-ketbajt
A 256 = 2⁸, a 128 = 2⁷: a határ `2 ** (bitek - 1)`, a levonandó `2**bitek`.

A `200` 16 biten 200 marad, mert ott a felső bit nulla. Ugyanaz a szám tehát attól függően negatív vagy pozitív, hány biten tárolták.
:::

:::concept id=fo-elojel title="Előjel nélküli és előjeles olvasat"
**Milyen problémát old meg?** A bitek között nincs mínuszjel, a negatív számokra mégis szükség van, lehetőleg úgy, hogy az összeadás ne legyen bonyolultabb.

**Hogyan működik?** n biten a legfelső hely értéke −2ⁿ⁻¹. Előjel nélkül egy bájt 0…255, előjelesen −128…127. Átszámítás: ha a felső bit 1, vonj le 2ⁿ-t. Ellentett: fordíts meg minden bitet, és adj hozzá egyet.

**Miről ismered fel?** Olyan adat, amely nulla alá is mehet: hőmérséklet, eltolás, hibakód. Ha egy eszköz `65531` fokot jelent, az szinte biztosan −5, csak rossz olvasattal.

**Mire figyelj?** A bájtokból nem derül ki, melyik olvasat a jó; ezt a formátum leírása mondja meg. Gyanús jel, ha egy érték 128, 32 768 vagy 2 147 483 648 környékén ugrik: ott van a bájt, a két bájt és a négy bájt előjelváltása.
:::

:::claim id=c-komplemens
A kettes komplemensű számban is a legfelső bit jelzi, hogy az érték negatív-e.
:::

## Bitek egyenként: kapcsolók és maszkok

Eddig a nyolc bitet együtt, egy számként olvastuk. Sokszor viszont nyolc különálló kapcsolóként hasznosak: ég-e a lámpa, nyitva van-e az ajtó, írható-e a fájl. Ehhez olyan művelet kell, amely **egyetlen** bitet kérdez le vagy állít át, és a többit békén hagyja.

Erre valók a [[bitművelet|bitműveletek]]. Két szám bitjeit egymás alá írják, és oszloponként döntenek. A felső szám az adat, az alsóval jelölöd ki, melyik bitek érdekelnek; ez utóbbi a [[maszk]].

:::viz id=v-maszk kind=bits
```json
{"title": "Érték és maszk", "width": 8, "value": 202, "mask": 15, "op": "&", "show": []}
```
Nézd végig mind a három műveletet ugyanazzal a két sorral. Figyeld külön azokat az oszlopokat, ahol a maszkban 0 áll, és azokat, ahol 1. Melyikkel lehet egy bitet biztosan bekapcsolni? Melyikkel lehet lekérdezni?
:::

Amit láthattál, az négy recept:

| Mit szeretnél? | Így írod | Miért működik? |
| --- | --- | --- |
| lekérdezni egy bitet | `ertek & maszk` | ahol a maszk 0, ott az eredmény is 0; csak a kérdezett bit maradhat meg |
| bekapcsolni | `ertek \| maszk` | ahol a maszk 1, ott az eredmény biztosan 1; máshol nem változik semmi |
| kikapcsolni | `ertek & ~maszk` | a `~` megfordítja a maszkot: most csak a kérdezett helyen áll 0 |
| átváltani | `ertek ^ maszk` | ahol a maszk 1, ott az ellenkezőjére vált |

Pythonban, két négybites számmal:

```python id=ex8 level=2 vary="a:0:15, b:0:15"
a = 12
b = 10
print(f"a      {a:04b}")
print(f"b      {b:04b}")
print(f"a & b  {a & b:04b}")
print(f"a | b  {a | b:04b}")
print(f"a ^ b  {a ^ b:04b}")
megforditva = ~a & 0b1111
print(f"~a     {megforditva:04b}")
```

```output for=ex8
a      1100
b      1010
a & b  1000
a | b  1110
a ^ b  0110
~a     0011
```

:::explain for=ex8
- L3-4: Egymás alatt a két szám. Az eredményeket ehhez hasonlítsd, oszloponként.
- L5: Az `&` (és) ott ad 1-et, ahol mindkettőben 1 áll.
- L6: A `|` (vagy) ott, ahol legalább az egyikben.
- L7: A `^` (kizáró vagy) ott, ahol a kettő eltér.
- L8: A `~` minden bitet megfordít. A Python számai viszont nem rögzített hosszúak, a megfordított szám negatív lenne. Az `& 0b1111` négy bitre vágja.
:::

:::exercise id=pb-maszk objective=o4 kind=predict ladder=try check=pb_maszk
**Oszloponként.** Az érték `1101`, a maszk `0110`. Írd le mind a három eredményt négy jeggyel.
:::

```python starter=pb-maszk
# érték & maszk
es = "?"

# érték | maszk
vagy = "?"

# érték ^ maszk
kizaro = "?"
```

```python solves=pb-maszk
es = "0100"
vagy = "1111"
kizaro = "1011"
```

:::hint for=pb-maszk level=1
Írd a két számot egymás alá. Oszloponként kérdezd meg: mindkettő 1? Legalább az egyik 1? Különböznek?
:::

:::solution for=pb-maszk
`0100`, `1111` és `1011`.

Az utolsót így is ellenőrizheted: ahol a maszk 1, ott az érték bitje megfordult, máshol változatlan.
:::

### Honnan lesz egyetlen bitből maszk?

A biteket jobbról, nullától számozzuk: a 0. bit 1-et ér, a 3. bit 8-at. Az [[eltolás]] ezt a sorszámot használja: a `<<` balra, a `>>` jobbra tolja a biteket.

```python id=ex24 level=2 vary="szam:0:255, hely:0:7"
szam = 200
hely = 3
eltolva = szam >> hely
bit = eltolva & 1
maszk = 1 << hely
print(f"szam       {szam:08b}")
print(f"szam >> {hely}  {eltolva:08b}")
print(f"{hely}. bit     {bit}")
print(f"1 << {hely}     {maszk:08b} = {maszk}")
```

```output for=ex24
szam       11001000
szam >> 3  00011001
3. bit     1
1 << 3     00001000 = 8
```

:::explain for=ex24
- L3: Jobbra tolva a jobb szélen kieső bitek elvesznek, balról nullák jönnek. Minden hely egy felezés, a maradék elhagyásával.
- L4: A keresett bit most a jobb szélen áll. Az `& 1` csak ezt hagyja meg: 0 vagy 1.
- L5: Balra tolva jobbról jönnek a nullák, minden hely duplázás. Az `1 << hely` olyan szám, amelyben **egyetlen** bit van bekapcsolva: kész maszk.
:::

A zárójelet érdemes kiírni. A `+` és a `-` előbb számolódik, mint a `<<`, ezért az `1 << 2 + 1` értéke nem 5, hanem 8.

### Egy eszköz állapota egyetlen számban

Egy szünetmentes tápegység (UPS) négy jelzést küld egyetlen számban. Mindegyik jelzés egy [[jelzőbit]] (flag). A program nevet ad a biteknek, és onnantól a nevekkel dolgozik:

```python id=ex9 level=2 vary="allapot:0:15"
HALOZAT = 1
AKKU = 2
TOLT = 4
GYENGE = 8
NEVEK = {
    HALOZAT: "hálózatról megy",
    AKKU: "akkumulátorról megy",
    TOLT: "tölt",
    GYENGE: "gyenge az akku",
}

allapot = 10
print(f"{allapot} = {allapot:04b}")
for bit, nev in NEVEK.items():
    if allapot & bit:
        print("-", nev)
if allapot & AKKU and allapot & GYENGE:
    print("Szabályos leállítás indul.")
```

```output for=ex9
10 = 1010
- akkumulátorról megy
- gyenge az akku
Szabályos leállítás indul.
```

:::explain for=ex9
- L1-4: Kettő hatványai: mindegyikben egyetlen bit van bekapcsolva, és mindegyikben másik. Ezért nem keverednek össze.
- L12: Ezt a számot küldi az eszköz.
- L15: Az `allapot & bit` nem nulla, ha a jelzés be van kapcsolva. Az `if` a nem nulla számot igaznak veszi.
- L17: **Két külön kérdés** két `&` művelettel. A köztük lévő kapcsolat már a szokásos `and`.
:::

Az állapot összerakása és módosítása a táblázat négy receptje:

```python id=ex25 level=2
HALOZAT, AKKU, TOLT, GYENGE = 1, 2, 4, 8

allapot = HALOZAT | TOLT
print(f"összerakva   {allapot:04b}")
allapot = allapot | GYENGE
print(f"bekapcsolva  {allapot:04b}")
allapot = allapot & ~TOLT
print(f"kikapcsolva  {allapot:04b}")
allapot = allapot ^ HALOZAT
print(f"átváltva     {allapot:04b}")
```

```output for=ex25
összerakva   0101
bekapcsolva  1101
kikapcsolva  1001
átváltva     1000
```

:::explain for=ex25
- L3: Két jelzés egy számban. A `+` is ugyanezt adná, de ha egy bit már be van kapcsolva, a `+` elrontja, a `|` nem.
- L5: Bekapcsoljuk a negyediket. Rövidebben: `allapot |= GYENGE`.
- L7: A `~TOLT` mindenhol 1, csak a saját helyén 0. Az `&` ezért egyedül ezt a bitet oltja ki.
- L9: Átváltás: ami be volt kapcsolva, most nincs.
:::

:::exercise id=pb-jelzes objective=o4 kind=debug ladder=try check=pb_jelzes
**Miért hallgat?** A riasztásnak akkor kell megszólalnia, ha az eszköz gyenge akkut jelez (8-as bit). Az asztalon, a 8-as állapottal jól működött. Áramszünetkor néma maradt, pedig az eszköz 10-et küldött. Javítsd ki a függvényt; az eredménye `True` vagy `False` legyen.
:::

```python starter=pb-jelzes
GYENGE = 8


def riasszon(allapot):
    return allapot == GYENGE


print(riasszon(8), riasszon(10), riasszon(5))
```

```python solves=pb-jelzes
GYENGE = 8


def riasszon(allapot):
    return (allapot & GYENGE) != 0


print(riasszon(8), riasszon(10), riasszon(5))
```

:::hint for=pb-jelzes level=1
Írd fel a 8-at és a 10-et négy biten. Mi közös bennük, és mit kérdez valójában az `==`?
:::

:::solution for=pb-jelzes
Az `==` azt kérdezi, hogy a gyenge akku-e az **egyetlen** jelzés. A 10 azonban 8 + 2: áramszünetkor az „akkumulátorról megy” bit is be van kapcsolva.

A jó kérdés csak a 8-as bitre vonatkozik: `(allapot & GYENGE) != 0`. A próba azért nem fogta meg, mert olyan állapottal készült, amely élesben sosem fordul elő egyedül.
:::

:::exercise id=pb-lampak objective=o4 kind=program ladder=try check=pb_lampak
**Okoslámpák.** Egy lakás nyolc lámpájának állapota egyetlen szám: a 0. bit az első lámpa, a 7. az utolsó. Írj két függvényt:

- a `kapcsol(allapot, hely)` átváltja a megadott helyű lámpát (ami égett, elalszik, és fordítva), és az új állapotot adja vissza;
- a `hany_eg(allapot)` megszámolja, hány lámpa ég.
:::

```python starter=pb-lampak
def kapcsol(allapot, hely):
    return allapot


def hany_eg(allapot):
    return 0


print(kapcsol(0, 3), kapcsol(8, 3))
print(hany_eg(200))
```

```python solves=pb-lampak
def kapcsol(allapot, hely):
    return allapot ^ (1 << hely)


def hany_eg(allapot):
    darab = 0
    for hely in range(8):
        darab += (allapot >> hely) & 1
    return darab


print(kapcsol(0, 3), kapcsol(8, 3))
print(hany_eg(200))
```

:::hint for=pb-lampak level=1
Az elsőhöz készíts maszkot a helyből, és válaszd ki a táblázatból az átváltást. A másodikhoz menj végig a nyolc helyen, és mindegyiken kérdezd le a bitet, ahogy a [16. példa](example:ex24) teszi.
:::

:::solution for=pb-lampak
Átváltás: `allapot ^ (1 << hely)`. Számolás: a `(allapot >> hely) & 1` értéke 0 vagy 1, tehát egyszerűen összeadható.

Másik út a számoláshoz: `bin(allapot).count("1")`. Rövidebb, és itt ugyanolyan jó. Az első akkor hasznosabb, ha azt is tudni akarod, **melyik** lámpák égnek.
:::

:::concept id=fo-bitmuvelet covers="bitwise" title="Bitműveletek és maszkok"
**Milyen problémát old meg?** Nyolc igen–nem adathoz nem kell nyolc változó vagy nyolc bájt, elég egy szám. A hálózati csomagok, a fájljogok, az eszközök állapotkódjai így tömörítenek.

**Hogyan működik?** A [[maszk]] olyan szám, amelyben azok a bitek 1-esek, amelyekre kíváncsi vagy. Lekérdezés: `ertek & maszk`. Bekapcsolás: `ertek | maszk`. Kikapcsolás: `ertek & ~maszk`. Átváltás: `ertek ^ maszk`. Az eltolás a megfelelő helyre viszi a biteket: `ertek >> 8` a felső bájtot hozza le, `ertek & 0xFF` az alsót adja.

**Miről ismered fel?** Egy leírásban „bit 3”, „flags” vagy „mask” szerepel, vagy egy táblázat 1, 2, 4, 8 értékű kódokat sorol fel. Így működnek a jogosultságok, a hálózati maszkok és az eszközök állapotkódjai.

**Mire figyelj?** Az `&` nem az `and`. A `6 and 1` értéke 1, a `6 & 1` értéke 0; az első azt kérdezi, igaz-e mindkettő, a második azt, van-e közös bitjük. Saját programban, ha nem szorít a hely, a nevesített mezők (szótár) olvashatóbbak, mint a bitek. A bitszámozás nullától és jobbról indul: a „3. bit” értéke 8.
:::

:::claim id=c-bitwise
A bitműveletek csak egész számokra értelmesek, és úgy számolódnak, mintha a szám kettes komplemensben, végtelen sok előjelbittel volna felírva.
:::

:::misconception id=m-and
**Tévhit:** Az `and` és az `&` ugyanaz. **Valójában:** az `and` két állítást kapcsol össze, az `&` két szám bitjeit. **Miért fontos:** az `ertek and 4` minden nem nulla értékre igaz, ezért a program mindenkinek megadja a jogot. Hibaüzenet nincs.
:::

### Több adat egy számban

Nemcsak igen–nem adatok férnek el egymás mellett. Ha tudod, legfeljebb mekkora lehet egy adat, kap annyi bitet, amennyi kell neki, és mellé jöhet a következő. Az óra 0 és 23 közötti: ehhez 5 bit elég. A perc 0 és 59 közötti, ahhoz 6 bit kell. Együtt 11 bit, tehát egy időpont két bájtban elfér:

```text
  óra    perc
 01110  011110
```

```python id=ex26 level=2 vary="ora:0:23, perc:0:59"
ora = 14
perc = 30
eltolva = ora << 6
csomag = eltolva | perc
print(f"óra eltolva  {eltolva:011b}")
print(f"perc         {perc:011b}")
print(f"csomag       {csomag:011b} = {csomag}")

vissza_ora = csomag >> 6
vissza_perc = csomag & 0b111111
print(f"kibontva     {vissza_ora}:{vissza_perc:02}")
```

```output for=ex26
óra eltolva  01110000000
perc         00000011110
csomag       01110011110 = 926
kibontva     14:30
```

:::explain for=ex26
- L3: A percnek hat bit kell. Ennyivel toljuk balra az órát, hogy alatta hat üres hely legyen.
- L4: Ahol az egyikben adat van, a másikban csupa nulla. A `|` így veszteség nélkül egymás mellé teszi őket.
- L9: Vissza az óra: hat hellyel jobbra, a perc kiesik.
- L10: Vissza a perc: a hat egyesből álló maszk csak az alsó hat bitet hagyja meg.
:::

:::exercise id=pb-datum objective=o4 kind=program ladder=try check=pb_datum
**Hónap és nap.** A hónapnak (1–12) négy, a napnak (1–31) öt bit elég. Írj két függvényt: a `csomagol(honap, nap)` egyetlen számba teszi őket úgy, hogy a nap legyen az alsó öt biten; a `kibont(csomag)` a `(honap, nap)` párt adja vissza. A `csomagol(3, 15)` értéke 111.
:::

```python starter=pb-datum
def csomagol(honap, nap):
    return 0


def kibont(csomag):
    return (0, 0)


print(csomagol(3, 15), kibont(csomagol(3, 15)))
```

```python solves=pb-datum
def csomagol(honap, nap):
    return honap << 5 | nap


def kibont(csomag):
    honap = csomag >> 5
    nap = csomag & 0b11111
    return (honap, nap)


print(csomagol(3, 15), kibont(csomagol(3, 15)))
```

:::hint for=pb-datum level=1
Rajzold le a kilenc bitet: melyik részen van a nap? Ennyivel kell a hónapot balra tolni. A kibontásnál hány egyesből áll a maszk?
:::

:::solution for=pb-datum
Csomagolás: `honap << 5 | nap`. Kibontás: `csomag >> 5` és `csomag & 0b11111`.

Hasznos mellékhatás: mivel a hónap van felül, a csomagok ugyanúgy rendeződnek, ahogy a dátumok az évben.
:::

## Törtek: miért nem 0.3?

A tizedes törtben a helyek tized, század, ezred. A kettes törtben **fél, negyed, nyolcad, tizenhatod**, és így tovább. A 0,75 ezekből pontosan összerakható: fél meg negyed. És a 0,1? Próbáljuk meg ugyanúgy, ahogy a kapcsolóknál: mindig azt a darabot tesszük hozzá, amelyik még belefér.

```python id=ex27 level=2 vary="tized:1:9"
tized = 1
cel = tized / 10
osszeg = 0
for k in range(1, 17):
    darab = 1 / 2**k
    if osszeg + darab <= cel:
        osszeg = osszeg + darab
        print(f"+ 1/{2**k:<6} eddig {osszeg}")
print("Hiányzik még:", cel - osszeg)
```

```output for=ex27
+ 1/16     eddig 0.0625
+ 1/32     eddig 0.09375
+ 1/256    eddig 0.09765625
+ 1/512    eddig 0.099609375
+ 1/4096   eddig 0.099853515625
+ 1/8192   eddig 0.0999755859375
+ 1/65536  eddig 0.0999908447265625
Hiányzik még: 9.155273437505551e-06
```

:::explain for=ex27
- L2: Ezt a törtet keressük.
- L4-5: Sorban a fél, a negyed, a nyolcad, egészen a tizenhatodik darabig.
- L6-7: Csak az marad benne, amelyikkel nem lépjük túl a célt.
- L9: Ha itt 0.0 áll, a tört pontosan felírható. Különben folytatni kellene.
:::

Húzd végig a `tized` értékét. Egyetlen helyen lesz a hiány nulla: az 5-nél, mert 0,5 éppen egy fél. A többihez **végtelen sok** darab kellene, ahogy tízes számrendszerben az 1/3 sem írható le véges sok jeggyel: 0,333…

A memóriában viszont véges sok bit jut egy számra. A [[lebegőpontos szám]] ezért nem a 0,1-et tárolja, hanem a legközelebbi elérhető értéket:

```python id=ex10 level=2
print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(f"{0.1:.25f}")
print(f"{0.75:.25f}")
```

```output for=ex10
0.30000000000000004
False
0.1000000000000000055511151
0.7500000000000000000000000
```

:::explain for=ex10
- L1: Két kerekített szám összege. A kerekítési hibák itt éppen látszanak.
- L2: Az összeg nem pontosan az a szám, amelyet a `0.3` helyett tárol a gép.
- L3: Huszonöt tizedesjeggyel kiderül, mi van valójában a memóriában.
- L4: A 0,75 fél meg negyed, ezért pontos.
:::

Ez nem Python-hiba. Minden nyelvben így van, amely ugyanezt a szabványos, 64 bites ábrázolást használja. A gond nem a kis eltérés, hanem hogy **nem látod előre, mikor jön elő**:

```python id=ex28 level=2 vary="darab:1:30"
import math

darab = 10
osszeg = 0
for _ in range(darab):
    osszeg += 0.1
vart = darab / 10
print(osszeg, vart)
print("Egyenlő:", osszeg == vart)
print("Elég közel:", math.isclose(osszeg, vart))
```

```output for=ex28
0.9999999999999999 1.0
Egyenlő: False
Elég közel: True
```

:::explain for=ex28
- L5-6: Annyiszor adunk hozzá egy tizedet, amennyi a `darab`. Az apró hibák közben összeadódnak.
- L9: Hol igaz, hol hamis. Egy `while osszeg != 1` ciklus tíz tized után tovább futna.
- L10: Törteknél ez a jó kérdés: **elég közel** vannak-e egymáshoz?
:::

Húzd végig a `darab` értékét. Néhány számnál igaz az egyenlőség, másoknál nem, és a kettő között nincs egyszerű szabály. Egy ilyen hiba átcsúszik a próbán, és hónapokkal később jelentkezik.

A pontosság nagyjából 15–16 értékes jegy, függetlenül attól, hol van a tizedespont. Nagy számnál ezért már az egyesek is elveszhetnek:

```python id=ex11 level=2
nagy = 2.0**53
print(nagy, nagy + 1)
print(nagy + 1 == nagy)
print(2**53 + 1)
print(0.1 + 0.2 - 0.3)
```

```output for=ex11
9007199254740992.0 9007199254740992.0
True
9007199254740993
5.551115123125783e-17
```

:::explain for=ex11
- L1: Kilencbilliárd körüli szám, törtként tárolva.
- L2-3: A `+ 1` hatástalan. Ekkora számnál a szomszédos tárolható értékek kettesével követik egymást.
- L4: Egész számként nincs gond. Az azonosítókat (rendelésszám, számlaszám) ezért soha ne tárold törtként.
- L5: Kis számoknál a hiba is kicsi: tizenhat nulla után jön az első jegy (`e-17`). Baj akkor lesz, ha pontos nullát vársz.
:::

:::exercise id=pb-tort objective=o5 kind=predict ladder=try check=pb_tort
**Igaz vagy hamis?** Írd be: `True` vagy `False`.
:::

```python starter=pb-tort
# 0.5 + 0.25 == 0.75
a = None

# 0.1 + 0.2 == 0.3
b = None

# 10 * 0.25 == 2.5
c = None
```

```python solves=pb-tort
a = True
b = False
c = True
```

:::hint for=pb-tort level=1
Melyik törtek rakhatók össze félből, negyedből, nyolcadból? Ahol minden szám ilyen, ott nincs kerekítés.
:::

:::solution for=pb-tort
Igaz, hamis, igaz.

A 0,5, a 0,25, a 0,75 és a 2,5 pontosan tárolható, ezért velük a számolás is pontos. A 0,1 nem ilyen.
:::

:::exercise id=pb-torleszt objective=o5 kind=debug endless=true ladder=try check=pb_torleszt
**Soha nem fogy el.** Valaki 1 euróval tartozik, és naponta 10 centet fizet vissza. A program azt számolná ki, hány nap alatt fogy el a tartozás, de nem áll meg. Az összegek euróban jönnek, legfeljebb két tizedessel. Javítsd ki úgy, hogy más összegekre is **pontos** legyen: 1 euróra és 10 centre 10 nap a helyes válasz. Ha az utolsó részlet kisebb a többinél, az is egy nap.
:::

```python starter=pb-torleszt
def napok(tartozas, reszlet):
    nap = 0
    while tartozas != 0:
        tartozas = tartozas - reszlet
        nap += 1
    return nap


print(napok(1.0, 0.1))
```

```python solves=pb-torleszt
def napok(tartozas, reszlet):
    hatralek = round(tartozas * 100)
    lepes = round(reszlet * 100)
    nap = 0
    while hatralek > 0:
        hatralek = hatralek - lepes
        nap += 1
    return nap


print(napok(1.0, 0.1))
```

:::hint for=pb-torleszt level=1
Írasd ki a `tartozas` értékét minden körben, és nézd meg a tizedik nap után. Ha csak a feltételt írod át `> 0`-ra, 10 vagy 11 jön ki? Mivel lehetne pontosan számolni?
:::

:::solution for=pb-torleszt
Tíz levonás után nem nulla marad, hanem egy hajszálnyi törtszám. A `!= 0` ezért örökre igaz.

A `> 0` már megállítja a ciklust, de eggyel tovább számol: 11 nap jön ki, mert a hajszálnyi maradék is „tartozás”. A valódi javítás az, hogy centben, egész számokkal számolsz.
:::

:::concept id=fo-lebegopontos title="Lebegőpontos szám"
**Milyen problémát old meg?** Ugyanazon a 64 biten egy atom mérete és egy galaxisé is elférjen. Rögzített tizedesponttal ez nem menne.

**Hogyan működik?** Úgy, mint a tudományos jelölés: néhány értékes jegy és egy kitevő, csak kettes alappal. 53 bit jut az értékes jegyekre. Ami ezen túl van, azt a legközelebbi ábrázolható értékre kerekíti.

**Miről ismered fel, hogy ez kell?** A bemenet maga is közelítő: mérés, átlag, arány, százalék. A mérés hibája sokkal nagyobb, mint a kerekítésé.

**Mire figyelj?** Törtet ne hasonlíts `==`-vel; `math.isclose` vagy két egész összevetése kell. A pénzt egész számként számold, a legkisebb egységben (cent, fillér). Kerekíteni csak kiíráskor kerekíts. Azonosítót soha ne tárolj törtként.
:::

:::claim id=c-tort
A legtöbb tizedes tört nem ábrázolható pontosan kettes törtként, ezért a beírt szám helyett egy hozzá közeli érték tárolódik.
:::

:::claim id=c-53bit
Az IEEE 754 binary64 értékek 53 bit pontosságúak, és szinte minden platformon a Python `float` típusa ilyen.
:::

:::misconception id=m-float-hiba
**Tévhit:** A `0.30000000000000004` a Python hibája, és kerekítéssel el kell tüntetni. **Valójában:** az ábrázolás tulajdonsága, minden nyelvben. **Miért fontos:** ha számolás közben kerekítesz, a hibát növeled. Kiíráskor kerekíts, összehasonlításhoz `math.isclose`, pénzhez egész szám.
:::

## Több bájt sorrendje

Az 1000 nem fér el egy bájtban, kettő kell hozzá: `03 E8`. De melyik kerül előre? Kétféle szokás van. A hálózat a **nagyobb** helyi értékű bájtot küldi előbb, ahogy mi is írjuk a számokat. A mai PC-k processzora a **kisebbet** teszi előre a memóriában. Ez a [[bájtsorrend]].

Aki rossz sorrendben olvas, nem kap hibaüzenetet, csak egy másik számot:

```python id=ex12 level=2 vary="elso:0:255, masodik:0:255"
elso = 232
masodik = 3
print(f"a fájlban ez áll: {elso:02X} {masodik:02X}")
nagy_elol = elso << 8 | masodik
kicsi_elol = masodik << 8 | elso
print("nagyobb elöl: ", nagy_elol)
print("kisebb elöl:  ", kicsi_elol)
```

```output for=ex12
a fájlban ez áll: E8 03
nagyobb elöl:  59395
kisebb elöl:   1000
```

:::explain for=ex12
- L4: Az első bájtot nyolc hellyel balra toljuk, és mellétesszük a másodikat. Ez a „nagyobb elöl” (big-endian) olvasat.
- L5: Ugyanez fordított szereposztással: „kisebb elöl” (little-endian). Itt ez a jó, mert a fájlt egy PC írta, és 1000-et akart tárolni.
:::

:::claim id=c-endian
Az x86-os processzorok az egész számokat little-endian formában, a legkisebb helyi értékű bájttal kezdve tárolják.
:::

Kettőnél több bájtra ugyanaz a ciklus jó, amellyel a fejezet kezdődött, csak nem kettővel, hanem 256-tal szorzunk, vagyis nyolc bittel tolunk:

```python id=ex29 level=2
def nagy_elol(bajtok):
    """Bájtok listájából egy szám, a legnagyobb helyi értékűvel kezdve."""
    ertek = 0
    for bajt in bajtok:
        ertek = ertek << 8
        ertek = ertek | bajt
    return ertek

print(nagy_elol([0x03, 0xE8]))
print(nagy_elol([192, 168, 1, 1]))
```

```output for=ex29
1000
3232235777
```

:::explain for=ex29
- L5: Az eddigiek egy bájttal balra csúsznak, jobbról nyolc nulla jön.
- L6: Az új bájt a nullák helyére kerül. A két sort össze is lehet vonni: `ertek << 8 | bajt`.
- L10: Egy IPv4-cím négy bájtja egyetlen 32 bites számként. A következő rész erre épül.
:::

:::exercise id=pb-sorrend objective=o2 kind=predict ladder=try check=pb_sorrend
**Két bájt a fájl elején.** Egy fájlban ez áll: `01 00`.
:::

```python starter=pb-sorrend
# ha a nagyobb helyi értékű bájt van elöl
nagy = 0

# ha a kisebb helyi értékű bájt van elöl
kicsi = 0

# melyik szokást követi a hálózat? "nagy" vagy "kicsi"
halozat = "?"
```

```python solves=pb-sorrend
nagy = 256
kicsi = 1
halozat = "nagy"
```

:::hint for=pb-sorrend level=1
Az a bájt, amelyik a nagyobb helyi értékű, 256-szor annyit ér, mint a másik.
:::

:::solution for=pb-sorrend
256, 1 és „nagy”.

1 · 256 + 0 = 256, a másik sorrendben 0 · 256 + 1 = 1.
:::

## A gyakorlatban

:::practice id=pr-alhalo kind=sysadmin
**Egy hálózatban vannak?** Két gép nem látja egymást. Az egyik címe `10.20.30.200/26`, a másiké `10.20.30.180/26`. Ránézésre szomszédok. A `/26` azt jelenti, hogy a 32 bitből az első 26 a hálózat azonosítója, a maradék 6 a gépé. Két gép akkor van egy hálózatban, ha az első 26 bitjük megegyezik; ezt egy maszk és egy `&` eldönti.
:::

Kezdjük kicsiben. Az első három bájt a két címben ugyanaz (`10.20.30`), ez 24 bit. A 26-ból tehát még **kettő** jut a hálózatnak az utolsó bájtból, a maradék hat a gépé. Elég az utolsó bájtokat vizsgálni:

```python id=ex30 level=3 vary="egyik:0:255, masik:0:255, hossz:25:30"
egyik = 200
masik = 180
hossz = 26
gep_bitek = 32 - hossz
maszk = 255 >> gep_bitek << gep_bitek
print(f"maszk  {maszk:08b} = {maszk}")
for cim in (egyik, masik):
    halozat = cim & maszk
    print(f"{cim:>5}  {cim:08b} -> {halozat:08b} = {halozat}")
if (egyik & maszk) == (masik & maszk):
    print("Egy hálózatban vannak.")
else:
    print("Két külön hálózat.")
```

```output for=ex30
maszk  11000000 = 192
  200  11001000 -> 11000000 = 192
  180  10110100 -> 10000000 = 128
Két külön hálózat.
```

:::explain for=ex30
- L4: Ennyi bit marad a gépeknek.
- L5: Nyolc egyesből indulunk. Jobbra tolva kiesik annyi, amennyi a gépé, balra visszatolva nullák jönnek a helyükre. Így elöl egyesek, hátul nullák állnak.
- L8: Az `&` megtartja a hálózat bitjeit, a gépét nullázza.
- L10: Nem a két címet hasonlítjuk össze, hanem azt, ami a maszk után megmaradt belőlük.
:::

Állítsd a második címet 193-ra, aztán 191-re. A határ nem kerek tízes szám, hanem a 192, mert kettes számrendszerben az a kerek.

Az egész cím ugyanígy működik, csak 32 biten. Ehhez a pontozott alakból egyetlen számot készítünk, a végén pedig vissza:

```python id=ex13 level=3 vary="hossz:8:30"
def szamma(cim):
    """IPv4-cím 32 bites számként."""
    ertek = 0
    for resz in cim.split("."):
        ertek = ertek << 8 | int(resz)
    return ertek

def cimme(szam):
    """32 bites szám pontozott alakban."""
    reszek = []
    for eltolas in (24, 16, 8, 0):
        bajt = (szam >> eltolas) & 255
        reszek.append(str(bajt))
    return ".".join(reszek)

hossz = 26
cimek_szama = 2 ** (32 - hossz)
maszk = 2**32 - cimek_szama
print("Maszk:", cimme(maszk))
for cim in ("10.20.30.200", "10.20.30.180"):
    elso = szamma(cim) & maszk
    utolso = elso + cimek_szama - 1
    print(f"{cim}: {cimme(elso)} – {cimme(utolso)}")
print("Kiosztható gépcímek:", cimek_szama - 2)
```

```output for=ex13
Maszk: 255.255.255.192
10.20.30.200: 10.20.30.192 – 10.20.30.255
10.20.30.180: 10.20.30.128 – 10.20.30.191
Kiosztható gépcímek: 62
```

:::explain for=ex13
- L5: A [25. példa](example:ex29) két lépése egy sorban: tolás nyolc bittel, aztán az új bájt.
- L12: Az `eltolas` lehozza a keresett bájtot a jobb szélre, az `& 255` levágja, ami fölötte maradt.
- L17: Hat biten 64 cím fér el.
- L18: A csupa egyesből álló 32 bites szám 2³² − 1. Ha 2³²-ből 64-et vonsz le, a felső 26 bit egyes lesz, az alsó hat nulla.
- L21: A hálózat első címe: a gép minden bitje nulla.
- L22: Az utolsó címben a gép minden bitje egyes; ez a szórási cím.
- L23: Két **különböző** tartomány: a két gép útválasztó nélkül nem látja egymást.
- L24: Az első cím a hálózaté, az utolsó a szórásé, ezeket gép nem kaphatja.
:::

:::claim id=c-cidr
A `/16` azt jelzi, hogy a cím hálózati részét kivágó maszk olyan 32 bites érték, amelynek felső 16 bitje egyes, alsó 16 bitje nulla.
:::

:::exercise id=pb-halozat objective=o4 kind=predict ladder=try check=pb_halozat
**Egy hálózat vagy kettő?** Számolj az utolsó bájttal, papíron. A `/26` maszkjának utolsó bájtja 192.
:::

```python starter=pb-halozat
# 10.0.0.70/26 és 10.0.0.100/26: "igen", ha egy hálózatban vannak, különben "nem"
elso = "?"

# 10.0.0.60/26 és 10.0.0.70/26
masodik = "?"

# hány gépnek osztható ki cím egy /28-as hálózatban?
gepek = 0
```

```python solves=pb-halozat
elso = "igen"
masodik = "nem"
gepek = 14
```

:::hint for=pb-halozat level=1
A 192 a 128-as és a 64-es bitet hagyja meg. Melyik számban vannak ezek bekapcsolva? A harmadiknál 32 − 28 bit marad a gépeknek.
:::

:::solution for=pb-halozat
Igen, nem, 14.

70 és 100 is 64 és 127 közé esik, a maszk után mindkettőből 64 marad. A 60-ból 0. A `/28` négy bitet hagy: 16 cím, kettő foglalt.
:::

:::exercise id=pb-cimek objective=o2 kind=program ladder=try recalls="P7.o3 P7.o5" check=pb_cimek
**Melyik cím szabad?** Egy kis hálózatban kézzel osztják ki a címeket, és két dolgot kérdeznek tőled: melyik cím szabad még, és van-e olyan, amelyet két gép is megkapott. Az utóbbi címütközés, ettől akad el mindkét gép hálózata.

Írj egy `cimek(halozat, hossz, kiosztva)` függvényt. Az első szám a hálózat címének utolsó bájtja, a második a hossz (25 és 30 között), a harmadik a kiosztott címek utolsó bájtjainak listája. Az eredmény egy pár: a szabad címek és az ütközők rendezett listája.

A `cimek(16, 29, [17, 20, 18, 20])` értéke `([19, 21, 22], [20])`. A hálózat saját címe (16) és a szórási cím (23) nem osztható ki.
:::

```python starter=pb-cimek
print(cimek(16, 29, [17, 20, 18, 20]))
```

```python solves=pb-cimek
def cimek(halozat, hossz, kiosztva):
    """(szabad címek, ütköző címek), az utolsó bájtokkal."""
    darab = 2 ** (32 - hossz)
    kioszthato = set(range(halozat + 1, halozat + darab - 1))
    szabad = sorted(kioszthato.difference(kiosztva))
    hanyszor = {}
    for cim in kiosztva:
        hanyszor[cim] = hanyszor.get(cim, 0) + 1
    utkozo = sorted([cim for cim, db in hanyszor.items() if db > 1])
    return szabad, utkozo


print(cimek(16, 29, [17, 20, 18, 20]))
```

:::hint for=pb-cimek level=1
Két külön kérdés, két külön eszköz a [7. fejezetből](chapter:P7). A „mi hiányzik” két gyűjtemény összevetése. A „mi szerepel többször” viszont darabszámot kér, és azt az első eszköz éppen eldobja. Előbb számold ki, hány cím van összesen a megadott hosszon.
:::

:::solution for=pb-cimek
A kiosztható címek a hálózat címe utániaktól a szórási cím előttiekig tartanak. A `range` vége nem számít bele, ezért a `halozat + darab - 1` éppen a szórási címet hagyja ki.

A szabad címekhez halmazkülönbség kell. Az ütközéshez a halmaz nem jó, mert abban a 20 csak egyszer szerepel, és ezzel éppen a baj tűnne el. Oda számláló kell.
:::

:::practice id=pr-szamla kind=enterprise
**Egy centes eltérés.** A könyvelés és a webáruház összege eltér: a program szerint a befizetés nem egyezik a számlával, pedig mindkettő 3,30 euró. A hiba nem a pénzben van, hanem a tárolásában. A második gond a szétosztás: 100 eurót három részlegre kell terhelni, és a részek összegének **pontosan** 100-nak kell lennie.
:::

```python id=ex14 level=3
tetelek = [1.10, 2.20]
befizetve = 3.30
osszeg = sum(tetelek)
print("Törtként:", osszeg, osszeg == befizetve)

tetelek_cent = [110, 220]
osszeg_cent = sum(tetelek_cent)
print("Centben:", osszeg_cent, osszeg_cent == 330)
```

```output for=ex14
Törtként: 3.3000000000000003 False
Centben: 330 True
```

:::explain for=ex14
- L3-4: Az összeg egy hajszállal több, és az egyenlőség elbukik.
- L6-8: Ugyanezek centben: pontos összeg, pontos összehasonlítás.
:::

A szétosztás is egészekkel működik jól. Mindenki kap egy alapot, a kimaradt centeket pedig egyesével osztjuk ki, amíg el nem fogynak:

```python id=ex31 level=3 vary="osszeg:1:10000, fo:1:9"
osszeg = 10000
fo = 3
alap = osszeg // fo
maradek = osszeg % fo
reszek = []
for k in range(fo):
    if k < maradek:
        reszek.append(alap + 1)
    else:
        reszek.append(alap)
print(reszek, "összesen", sum(reszek))

kerekitve = round(osszeg / fo)
print("Mindenki kerekítve fizet:", kerekitve * fo)
```

```output for=ex31
[3334, 3333, 3333] összesen 10000
Mindenki kerekítve fizet: 9999
```

:::explain for=ex31
- L3-4: Ennyi jut mindenkinek, és ennyi cent marad ki.
- L6-8: Az első néhány ember eggyel több centet kap: pontosan annyian, amennyi a maradék.
- L13-14: Ha mindenki a kerekített harmadot fizeti, eltűnik egy cent. Sok ezer tételnél ez már látszik a mérlegben.
:::

Ugyanez ciklus nélkül: `[alap + 1] * maradek + [alap] * (fo - maradek)`. Egy lista szorzása megismétli az elemeit, az összeadás pedig egymás után fűzi a két listát. Rövidebb, de csak akkor válaszd, ha fél év múlva is elsőre érted.

:::alternatives id=alt-abrazolas
| Mit tárolsz? | Jó választás | Miért? | Rossz választás |
| --- | --- | --- | --- |
| Darabszám, sorszám | egész szám | pontos, nem csordul túl a Pythonban | tört |
| Pénz | egész szám a legkisebb egységben | pontos összeg és egyenlőség | tört |
| Mérés, arány, százalék | lebegőpontos szám | nagy tartomány, a mérés úgyis közelítő | egészre kerekítés túl korán |
| Telefonszám, irányítószám, azonosító | szöveg | nem számolsz vele, és a kezdő nulla számít | bármilyen szám |
| Néhány igen–nem adat a saját programodban | szótár vagy halmaz, nevekkel | olvasható | bitek, ha nem muszáj |
| Igen–nem adatok kötött formátumban | jelzőbitek | a formátum így írja elő | – |
:::

:::misconception id=m-kezdo-nulla
**Tévhit:** A `08` és a `8` ugyanaz, tehát mindegy, hogyan tárolom. **Valójában:** számként igen, szövegként nem, és a kezdő nulla sokszor hordoz információt. **Miért fontos:** a számként beolvasott `06301234567` telefonszámból elvész a nulla. A Pythonban a `08` ráadásul szintaktikai hiba.
:::


## Nyomozás: mit árul el egy furcsa szám?

Átváltást ritkán kérnek tőled. Gyakoribb, hogy egy naplóban vagy grafikonon képtelen érték áll, és ki kell találnod, mi történt. Ha nincs ötleted, menj végig ezen a négy kérdésen:

1. **Mekkora?** Vesd össze kettő hatványaival: 256, 32 768, 65 536, 2 147 483 648, 4 294 967 296. Ha az egyik közelében van, vagy éppen ott ugrott egyet, az ábrázolás a gyanúsított.
2. **Mi lett volna, ha…?** Válassz egy magyarázatot, és **számold ki vele** a valódi értéket.
3. **Hihető-e, ami kijött?** Egy hűtőkamra lehet −20 fokos, 45 000 fokos nem.
4. **Mi bizonyítaná?** Egy másik mérés, egy ismert érték, vagy a formátum leírása. Addig csak feltevésed van.

| Amit látsz | Mire gyanakodj? | Próbaszámítás |
| --- | --- | --- |
| 65531 fok | előjeles érték, előjel nélkül olvasva | 65531 − 65536 = −5 |
| a forgalom hirtelen −4 293 700 000 | átfordult egy 32 bites számláló | −4 293 700 000 + 2³² = 1 267 296 |
| 1000 helyett 59395 | felcserélt bájtok | `E8 03` helyett `03 E8` |
| 3.3000000000000003 euró | pénz törtként számolva | centben 330 |
| az azonosító vége csupa nulla | azonosító törtként tárolva | 16 jegy után elveszik a többi |

A sorrend számít. Aki a számítás elé teszi a javítást, eldobja vagy „kikerekíti” a furcsa értéket, és vele együtt a nyomot is.

:::exercise id=pb-gyanus objective="o2 o3 o5" kind=design ladder=try check=pb_gyanus
**Négy furcsa szám.** Mindegyikhez írd be a gyanúsítottat: `"előjel"`, `"átfordulás"`, `"bájtsorrend"` vagy `"tört"`. Az első esetben számold ki a valódi értéket is.
:::

```python starter=pb-gyanus
# egy hűtőkamra 65516 fokot jelent
huto = "?"
valodi_fok = 0

# egy számláló tegnap 4294967290 volt, ma 12
szamlalo = "?"

# egy kép 800 pont széles, a program szerint 8195 (800 = 03 20, 8195 = 20 03)
kep = "?"

# egy kosár végösszege 0.30000000000000004
kosar = "?"
```

```python solves=pb-gyanus
huto = "előjel"
valodi_fok = -20
szamlalo = "átfordulás"
kep = "bájtsorrend"
kosar = "tört"
```

:::hint for=pb-gyanus level=1
Az elsőnél nézd meg, mennyi hiányzik a 65 536-hoz. A harmadiknál a zárójelben ott a két bájt: hasonlítsd össze őket.
:::

:::solution for=pb-gyanus
Előjel (−20 fok), átfordulás, bájtsorrend, tört.

Mind a négynél ugyanaz történt: a bitek épek, csak az olvasat vagy a számolás módja nem illik hozzájuk. Ezért nem az adatot kell javítani.
:::

## Feladatok

:::worked id=mo-szamlalo
**A feladat** Egy hálózati grafikonon időnként hatalmas negatív forgalom látszik. A kapcsoló minden porthoz egy számlálót ad: hány bájt ment át rajta a bekapcsolás óta. A figyelő percenként kiolvassa, és az egymás utáni értékek különbségét rajzolja ki. Mi a baj, és mi a jó számítás?

**Terv** Nézzük meg a nyers értékeket a hiba körül: `4294000000`, `4294900000`, `1200000`, `3500000`. A harmadik kisebb a másodiknál, pedig a számláló csak nőhet. A `4294967296` ismerős: ez 2³². A számláló tehát 32 bites, és körbefordult.

**Megvalósítás** Az első ötlet: a negatív különbséget eldobjuk. A grafikon szép lesz, de az a perc hiányzik, és éppen nagy forgalomnál fordul át a számláló a leggyakrabban. A körbefordulást a maradék kezeli, ahogy a [11. példában](example:ex6):

```python id=ex15 level=3
meresek = [4294000000, 4294900000, 1200000, 3500000]
KOR = 2**32

for elozo, mostani in zip(meresek, meresek[1:]):
    nyers = mostani - elozo
    jo = nyers % KOR
    print(f"nyers {nyers:>12}   helyes {jo:>8} bájt")

for mbit in (10, 100, 1000):
    bit_masodpercenkent = mbit * 1000**2
    masodperc = KOR * 8 / bit_masodpercenkent
    print(f"{mbit:>4} Mbit/s: egy kör {masodperc:.0f} s")
```

```output for=ex15
nyers       900000   helyes   900000 bájt
nyers  -4293700000   helyes  1267296 bájt
nyers      2300000   helyes  2300000 bájt
  10 Mbit/s: egy kör 3436 s
 100 Mbit/s: egy kör 344 s
1000 Mbit/s: egy kör 34 s
```

**Ellenőrzés** Kézzel: a körig 4294967296 − 4294900000 = 67 296 bájt hiányzott, utána még 1 200 000 jött, összesen 1 267 296. Egyezik. A második ciklus megmutatja a megoldás határát is: 1 Gbit/s-on a számláló **34 másodpercenként** körbeér, a percenkénti kiolvasás tehát egy teljes kört is elveszíthet, és ezt semmilyen számítás nem hozza vissza. Ilyenkor a 64 bites számlálót kell olvasni.

A tanulság:

- a gyanús számot vesd össze kettő hatványaival;
- az adat eldobása elrejti a hibát, nem javítja;
- egy jó képletnek is van érvényességi határa, ezt írd mellé.
:::

:::explain for=ex15
- L4: Szomszédos párok: minden mérés mellé a rákövetkező.
- L5: Ezt mutatja a hibás grafikon.
- L6: A maradék mindig 0 és 2³² közé esik. A negatív különbségből éppen a körbefordulás utáni értéket adja, a pozitívat nem változtatja meg.
- L11: Mennyi idő alatt telik meg a számláló, ha a vonal végig tele van? Az eredmény bájtban számol, a vonal bitben, ezért kell a 8.
:::

:::claim id=c-counter32
A `Counter32` 2³² − 1-ig nő, utána körbefordul, és nulláról folytatja.
:::

:::claim id=c-34s
Teljes terhelésnél egy 32 bites bájtszámláló 10 Mbit/s-on kb. 57 perc, 1 Gbit/s-on 34 másodperc alatt fordul körbe.
:::

:::exercise id=gy-atvalto objective="o1" kind=program ladder=guided check=gy_atvalto
**Saját átváltó.** Írd meg mindkét irányt, a beépített `bin`, `hex` és `int(szoveg, alap)` nélkül. Ezekkel utána ellenőrizheted magad. Az alap 2 és 16 között lehet. A lépések:

1. A `szamba(szoveg, alap)` a szöveg értékét adja egész számként. A kis- és nagybetű egyaránt jó (`"c8"`, `"C8"`).
2. Ha a szöveg üres, vagy olyan jegy van benne, amely ebben a számrendszerben nem létezik (a `2` kettesben, a `G` tizenhatosban), az eredmény `None`.
3. A `szovegbe(szam, alap, hossz)` a nem negatív számot írja fel nagybetűs jegyekkel. Ha rövidebb, mint `hossz` jegy, elöl nullákkal egészítsd ki; ha hosszabb, maradjon teljes. A nulla is legalább egy jegy: `szovegbe(0, 2, 0)` értéke `"0"`.
:::

```python starter=gy-atvalto
JEGYEK = "0123456789ABCDEF"


# 1-2. Szövegből szám, vagy None.
def szamba(szoveg, alap):
    return 0


# 3. Számból szöveg, legalább hossz jeggyel.
def szovegbe(szam, alap, hossz):
    return ""


print(szamba("c8", 16), szamba("11001000", 2), szamba("12", 2))
print(szovegbe(200, 2, 8), szovegbe(5, 16, 2))
```

```python solves=gy-atvalto
JEGYEK = "0123456789ABCDEF"


def szamba(szoveg, alap):
    """A szöveg értéke a megadott alapú számrendszerben, vagy None."""
    if not szoveg:
        return None
    ertek = 0
    for jegy in szoveg.upper():
        if jegy not in JEGYEK[:alap]:
            return None
        ertek = ertek * alap + JEGYEK.index(jegy)
    return ertek


def szovegbe(szam, alap, hossz):
    """A szám felírva, legalább hossz jeggyel."""
    eredmeny = ""
    while szam > 0:
        eredmeny = JEGYEK[szam % alap] + eredmeny
        szam //= alap
    if eredmeny == "":
        eredmeny = "0"
    potlas = "0" * (hossz - len(eredmeny))
    return potlas + eredmeny


print(szamba("c8", 16), szamba("11001000", 2), szamba("12", 2))
print(szovegbe(200, 2, 8), szovegbe(5, 16, 2))
```

:::hint for=gy-atvalto level=1
Az első függvény az [1. példa](example:ex1), a harmadik az [5. példa](example:ex3) általánosítása. Az új rész a hibás jegy felismerése: a `JEGYEK` melyik része érvényes kettes, és melyik tizenhatos alapnál? A nullánál gondold végig, mit ad a ciklus.
:::

:::hint for=gy-atvalto level=2
Érvényes jegyek: `JEGYEK[:alap]`. A jegy értéke a helye: `JEGYEK.index(jegy)`, előtte `szoveg.upper()`. A nullánál a ciklus nem fut le: ilyenkor legyen az eredmény `"0"`. Kiegészítés a végén: `"0" * (hossz - len(eredmeny))` kerül elé; ha a szorzó negatív, ez üres szöveg, tehát a hosszabb számot nem bántja.
:::

:::solution for=gy-atvalto
A két irány tükörkép: az egyik szoroz és hozzáad, a másik oszt és maradékot vesz. A `JEGYEK` szöveg mindkettőben a fordítótábla, ezért nincs külön ág a betűknek.

Tipikus hibák:

- a jegy ellenőrzése a teljes `JEGYEK` alapján, így a `"12"` kettesben 4 lesz;
- a maradékok fordított sorrendben;
- kisbetűk elutasítása;
- a nulla üres szöveg;
- a túl hosszú szám levágása, amitől csendben másik szám lesz.
:::

:::exercise id=gy-kupon objective="o1 o2" kind=modify follows=gy-atvalto ladder=guided check=gy_kupon
**Kuponkód.** Egy webáruház sorszámozza a kuponjait, de a vevő nem a sorszámot kapja, hanem egy rövid kódot. A program most hat tizenhatos jegyet ad, a te átváltód mintájára. A vevők viszont papírról gépelik be, és összekeverik a hasonló jeleket. Az új követelmények:

1. Az új jegyek: `23456789ABCDEFGHJKLMNPQRSTUVWXYZ`. Ez 32 jegy, hiányzik belőle a 0, az O, az 1 és az I. A `2` értéke tehát 0, a `3` értéke 1.
2. A `kod(szam)` hat jegyet ad, középen kötőjellel: a `kod(0)` értéke `"222-222"`.
3. A `sorszam(szoveg)` visszaadja a sorszámot. Kötőjellel és anélkül, kis- és nagybetűvel is jó.
4. Ha a kötőjel elhagyása után nem pontosan hat jegy marad, vagy tiltott jel van köztük, a `sorszam` eredménye `None`.
:::

```python starter=gy-kupon
JEGYEK = "0123456789ABCDEF"


def kod(szam):
    """Hat jegyű kód a sorszámból."""
    jegyek = ""
    for _ in range(6):
        jegyek = JEGYEK[szam % 16] + jegyek
        szam //= 16
    return jegyek


def sorszam(szoveg):
    """A kódból a sorszám."""
    ertek = 0
    for jegy in szoveg:
        ertek = ertek * 16 + JEGYEK.index(jegy)
    return ertek


print(kod(1000), sorszam(kod(1000)))
```

```python solves=gy-kupon
JEGYEK = "23456789ABCDEFGHJKLMNPQRSTUVWXYZ"
ALAP = len(JEGYEK)


def kod(szam):
    """Hat jegyű kód a sorszámból, középen kötőjellel."""
    jegyek = ""
    for _ in range(6):
        jegyek = JEGYEK[szam % ALAP] + jegyek
        szam //= ALAP
    return jegyek[:3] + "-" + jegyek[3:]


def sorszam(szoveg):
    """A kódból a sorszám, vagy None, ha a kód hibás."""
    szoveg = szoveg.replace("-", "").upper()
    if len(szoveg) != 6:
        return None
    ertek = 0
    for jegy in szoveg:
        if jegy not in JEGYEK:
            return None
        ertek = ertek * ALAP + JEGYEK.index(jegy)
    return ertek


print(kod(1000), sorszam(kod(1000)))
```

:::hint for=gy-kupon level=1
Haladj követelményenként, és mindegyik után próbáld ki. Az elsőnél keresd meg, hány helyen szerepel a programban a régi alap. Mi történik, ha csak a `JEGYEK` szöveget cseréled ki?
:::

:::hint for=gy-kupon level=2
Az alap legyen `len(JEGYEK)`, így egyetlen helyen kell átírni. A `sorszam` előbb takarítson: `szoveg.replace("-", "").upper()`, aztán ellenőrizze a hosszt, és a ciklusban minden jegyre azt, hogy `jegy not in JEGYEK`. Az ellenőrzésnek az `index` előtt kell állnia.
:::

:::solution for=gy-kupon
A számrendszer nem köti meg, milyen jeleket használsz: a jegy értéke a helye a `JEGYEK` szövegben. Ezért volt elég egyetlen szöveget és az alapot átírni.

Ha a `16` benne marad valahol, a program lefut, a kis sorszámokra jónak is látszik, csak a jegyek fele nem fordul elő soha. Az ilyen, számként több helyre beírt értéket érdemes egyetlen névhez kötni.

Mennyit nyertünk? Hat tizenhatos jeggyel 16⁶, közel 17 millió kupon különböztethető meg, 32 jeggyel 32⁶, több mint egymilliárd. Egy ilyen jegy ugyanis nem négy, hanem öt bitet hordoz.
:::

:::exercise id=gy-jogok objective="o4" kind=debug ladder=independent check=gy_jogok
**Mindenki mindent írhat?** Linuxon egy fájl jogosultsága három nyolcas számjegy: a tulajdonosé, a csoporté és mindenki másé. Minden jegy három bit: olvasás 4, írás 2, végrehajtás 1. A `754` tehát `rwxr-xr--`. Egy ellenőrző program minden fájlra azt jelenti, hogy mindenkinek mindenhez joga van, a „bárki írhatja” figyelmeztetés pedig össze-vissza jelenik meg. Két hiba van, függvényenként egy. A függvények neve és paramétere maradjon.
:::

```python starter=gy-jogok
def jogok(mod):
    """'754' -> 'rwxr-xr--'"""
    eredmeny = ""
    for jegy in mod:
        ertek = int(jegy)
        eredmeny += "r" if ertek and 4 else "-"
        eredmeny += "w" if ertek and 2 else "-"
        eredmeny += "x" if ertek and 1 else "-"
    return eredmeny


def barki_irhatja(mod):
    """Igaz, ha a tulajdonoson és a csoporton kívül mások is írhatják."""
    return (int(mod) & 2) != 0


for mod in ("754", "640", "666", "777"):
    print(mod, jogok(mod), "bárki írhatja" if barki_irhatja(mod) else "")
```

```python solves=gy-jogok
def jogok(mod):
    """'754' -> 'rwxr-xr--'"""
    eredmeny = ""
    for jegy in mod:
        ertek = int(jegy)
        eredmeny += "r" if ertek & 4 else "-"
        eredmeny += "w" if ertek & 2 else "-"
        eredmeny += "x" if ertek & 1 else "-"
    return eredmeny


def barki_irhatja(mod):
    """Igaz, ha a tulajdonoson és a csoporton kívül mások is írhatják."""
    return (int(mod, 8) & 2) != 0


for mod in ("754", "640", "666", "777"):
    print(mod, jogok(mod), "bárki írhatja" if barki_irhatja(mod) else "")
```

:::hint for=gy-jogok level=1
Írd le a `754` bitjeit papírra, jegyenként hármat, és nézd meg, mit kellene kapni. Aztán számold ki külön: mennyi az `5 and 2`, és mennyi az `5 & 2`? A második függvénynél írasd ki a `bin(int("754"))` értékét, és vesd össze a papírral.
:::

:::hint for=gy-jogok level=2
A lekérdezéshez az `&` kell, nem az `and`. A második hiba: a `"754"` nyolcas szám, az `int(mod)` viszont tízesként olvassa, ezért egészen más bitek jönnek ki. Az `int` második argumentuma megmondja az alapot.
:::

:::solution for=gy-jogok
**Miért kap mindenki minden jogot?** Az `ertek and 4` minden nem nulla jegynél 4, tehát igaz. Egyetlen jegyen kipróbálva látszik a különbség: az `5 and 2` értéke 2, az `5 & 2` értéke 0. Mindhárom helyre `&` kell.

**Miért összevissza a figyelmeztetés?** Az `int("754")` a hétszázötvennégy, nem a `0o754`. A `bin(754)` vége `10`, ezért a 2-es bit bekapcsoltnak látszik, a helyes `bin(0o754)` vége viszont `100`. A javítás `int(mod, 8)`. Ugyanilyen jó az utolsó jegy vizsgálata: `int(mod[-1]) & 2`.

A második hiba veszélyesebb, mert néha helyes választ ad: a `640` és a `666` esetén a program véletlenül jót mond, a `777` fájlra viszont hallgat, pedig éppen arra kellene szólnia. Egy ellenőrző programot mindig olyan esettel is próbálj ki, ahol a válasz „nem”, és olyannal is, ahol „igen”.
:::

:::claim id=c-chmod
A `chmod` számjegyei nyolcas számjegyek (0–7), amelyek a 4, 2 és 1 értékű bitek összegei: olvasás 4, írás 2, végrehajtás 1.
:::

:::exercise id=gy-paritas objective=o4 kind=program ladder=independent recalls="P5.o5" check=gy_paritas
**Megsérült útközben?** Egy zajos vonalon néha megfordul egy bit. A küldő ezért minden bájt mellé tesz egy kilencedik, ellenőrző bitet: úgy választja meg, hogy a kilenc bitben **páros** számú egyes legyen. Ez a paritásbit. A fogadó megszámolja az egyeseket, és ha páratlan, tudja, hogy hiba történt.

Írj három függvényt, és a végén végezz velük kísérletet:

1. `paritassal(bajt)`: a kilencbites csomag. A bájt nyolc bitje van felül, a paritásbit a legalsó helyen. A `paritassal(0b00000111)` kettes alakja `000001111`.
2. `hibatlan(csomag)`: `True`, ha az egyesek száma páros, különben `False`.
3. `elront(csomag)`: a zajos vonal. A kilenc bit közül **egyet, véletlenszerűen** megfordít, és az új csomagot adja vissza.
4. A kísérlet: ezer elrontott csomagból hányat vesz észre a `hibatlan`? És hány csúszik át hibátlanként, ha mindegyiket kétszer egymás után rontod el? A program két utolsó sora ez legyen, a kapott számokkal: `Egy hiba, észrevette: …` és `Két hiba, átcsúszott: …`.

A futtatás előtt írd le, mit vársz a kísérlettől.
:::

```python starter=gy-paritas
def paritassal(bajt):
    """A bájt, mögötte a paritásbit: kilenc bit."""
    return bajt


def hibatlan(csomag):
    """Páros számú egyes van-e a csomagban?"""
    return True


def elront(csomag):
    """Egy véletlenül kiválasztott bitet megfordít."""
    return csomag


csomag = paritassal(0b00000111)
print(f"{csomag:09b}", hibatlan(csomag))
```

```python solves=gy-paritas
import random


def egyesek(szam):
    """Hány bekapcsolt bit van a számban?"""
    darab = 0
    while szam > 0:
        darab += szam & 1
        szam >>= 1
    return darab


def paritassal(bajt):
    """A bájt, mögötte a paritásbit: kilenc bit."""
    return bajt << 1 | egyesek(bajt) % 2


def hibatlan(csomag):
    """Páros számú egyes van-e a csomagban?"""
    return egyesek(csomag) % 2 == 0


def elront(csomag):
    """Egy véletlenül kiválasztott bitet megfordít."""
    return csomag ^ (1 << random.randint(0, 8))


csomag = paritassal(0b00000111)
eszrevett = 0
atcsuszott = 0
for _ in range(1000):
    if not hibatlan(elront(csomag)):
        eszrevett += 1
    if hibatlan(elront(elront(csomag))):
        atcsuszott += 1
print("Egy hiba, észrevette:", eszrevett)
print("Két hiba, átcsúszott:", atcsuszott)
```

:::hint for=gy-paritas level=1
Mindhárom függvényhez van a fejezetben recept: bitek megszámolása, két adat egymás mellé tétele, egyetlen bit átváltása. A véletlen helyhez az [5. fejezet](chapter:P5) egyik modulja kell. Hány különböző hely van, és mi a legkisebb sorszám?
:::

:::hint for=gy-paritas level=2
Az egyesek számolását tedd külön függvénybe, mert két helyen is kell. A paritásbit az egyesek számának kettővel vett maradéka. A megfordítás: `csomag ^ (1 << hely)`, ahol a `hely` 0 és 8 közötti véletlen szám.
:::

:::solution for=gy-paritas
Az egyesek számát a külön `egyesek` függvény adja. A `bin(csomag).count("1")` ugyanolyan jó.

A kísérlet eredménye: egy hibánál mind az ezret észreveszi, kettőnél mind az ezer **átcsúszik**. Egy fordulás a párosból páratlant csinál, a második visszacsinálja. A paritás tehát jelzi, hogy baj van, de csak akkor, ha páratlan számú bit sérült, és azt sosem mondja meg, melyik. Ezért ott, ahol a vonal rosszabb, vagy a tévedés drágább, több ellenőrző bitet használnak.

Véletlennel dolgozó függvényt egyetlen futással nem lehet kipróbálni. Két jó kérdés van helyette: mi az, ami **mindig** igaz (itt: pontosan egy bit tér el), és sok futásból előkerül-e minden lehetőség (itt: mind a kilenc hely)?
:::

:::exercise id=gy-kassza objective=o5 kind=program ladder=independent check=gy_kassza
**Pontos kassza.** Egy táblázatból szövegként érkeznek az összegek, euróban: `"12.30"`, `"5"`, `"0.7"`. A program egész centekkel számoljon.

1. A `centben(szoveg)` az összeget egész centben adja: a `centben("12.30")` értéke 1230. Jó alak: számjegyek, utána legfeljebb egy pont és egy vagy két számjegy. Minden másra `None` az eredmény, például ezekre: `"12,30"`, `"1.234"`, `"12."`, `".5"`, `"-3"`, `""`.
2. A `vegosszeg(tetelek)` a szövegek listájából az összeget adja, szövegként, két tizedessel: a `vegosszeg(["1.10", "2.20"])` értéke `"3.30"`. Üres listára `"0.00"`. Ha akár egy tétel is hibás, az eredmény `None`: pénznél nem hagyunk ki csendben egy sort.

Mielőtt írni kezded, gondold végig: mennyi cent a `"0.7"`, és mennyi a `"0.07"`?
:::

```python starter=gy-kassza
def centben(szoveg):
    """Egész cent, vagy None, ha a szöveg nem jó összeg."""
    return 0


def vegosszeg(tetelek):
    """A tételek összege, például "3.30", vagy None."""
    return "0.00"


print(centben("12.30"), centben("0.7"), centben("12,30"))
print(vegosszeg(["1.10", "2.20"]))
```

```python solves=gy-kassza
def centben(szoveg):
    """Egész cent, vagy None, ha a szöveg nem jó összeg."""
    reszek = szoveg.split(".")
    if len(reszek) == 1:
        reszek.append("00")
    if len(reszek) != 2:
        return None
    euro, cent = reszek
    if not euro.isdecimal() or not cent.isdecimal():
        return None
    if len(cent) > 2:
        return None
    if len(cent) == 1:
        cent = cent + "0"
    return int(euro) * 100 + int(cent)


def vegosszeg(tetelek):
    """A tételek összege, például "3.30", vagy None."""
    osszeg = 0
    for tetel in tetelek:
        cent = centben(tetel)
        if cent is None:
            return None
        osszeg += cent
    return f"{osszeg // 100}.{osszeg % 100:02}"


print(centben("12.30"), centben("0.7"), centben("12,30"))
print(vegosszeg(["1.10", "2.20"]))
```

```python solves=gy-kassza alt="Törttel, kerekítve"
def centben(szoveg):
    euro, *tobbi = szoveg.split(".")
    if not euro.isdecimal() or len(tobbi) > 1:
        return None
    if tobbi and not (tobbi[0].isdecimal() and len(tobbi[0]) <= 2):
        return None
    return round(float(szoveg) * 100)


def vegosszeg(tetelek):
    centek = [centben(tetel) for tetel in tetelek]
    if None in centek:
        return None
    osszeg = sum(centek)
    return f"{osszeg // 100}.{osszeg % 100:02}"


print(centben("12.30"), centben("0.7"), centben("12,30"))
print(vegosszeg(["1.10", "2.20"]))
```

:::hint for=gy-kassza level=1
Bontsd fel a szöveget a pontnál. Hány darabot kaphatsz jó összegnél, és mit jelent, ha csak egy van? Írd le külön, milyennek kell lennie az első és a második darabnak.
:::

:::hint for=gy-kassza level=2
`reszek = szoveg.split(".")`; ha egy darab van, a cent `"00"`. Mindkét darabra `isdecimal()`, a másodikra a hossz is. Az egyjegyű cent után nulla kell: a `"7"` hetven cent. Kiíráskor `osszeg // 100` és `osszeg % 100`, az utóbbi `:02` formázással.
:::

:::solution for=gy-kassza
Három lépés van: ellenőrzés, átalakítás egészre, és csak a legvégén vissza szövegre. A kettő között minden szám egész, ezért nincs mit kerekíteni.

Tipikus hibák:

- a `"0.7"` hét cent lesz hetven helyett;
- a `"3.05"` kiírva `3.5`, mert hiányzik a `:02`;
- `int(float("19.99") * 100)`, amely 1998-at ad, mert a szorzat egy hajszállal 1999 alatt van, és az `int` levágja;
- a hibás tétel nullának számít, és senki nem veszi észre.

**A második megoldás** törtté alakít, majd `round`-dal kerekít centre. Itt ez is helyes, mert egyetlen átváltás hibája sokkal kisebb fél centnél, és összeadni már egészeket ad össze. Az első mégis könnyebben védhető: benne sehol nem szerepel közelítés, tehát nem kell végiggondolni, elég kicsi-e a hiba.
:::

:::exercise id=gy-csomag objective="o2 o3 o4" kind=program ladder=transfer check=gy_csomag
**Két bájtos érzékelő.** Egy elemes hőmérő rádión küld adatot, és az elem kímélése miatt minden mérés két bájtba kell, hogy férjen. A gyártó leírása:

- a felső 8 bit a hőmérséklet, egész Celsius-fokban, **előjelesen**, kettes komplemensben (−128 és 127 között);
- a következő 7 bit a páratartalom százalékban (0–100);
- a legalsó bit a riasztás: 1, ha gond van.

Írj két függvényt. A `csomagol(homerseklet, para, riasztas)` a 16 bites számot adja (0 és 65535 között); a `riasztas` logikai érték. A `kibont(csomag)` egy háromelemű tuple-t ad vissza: hőmérséklet, páratartalom, riasztás (`True` vagy `False`). A fejezetben két adat volt egymás mellett, és egyik sem lehetett negatív. Rajzold le előbb a 16 bitet, és írd rá, melyik bit mihez tartozik.
:::

```python starter=gy-csomag
def csomagol(homerseklet, para, riasztas):
    """16 bites szám a három adatból."""
    return 0


def kibont(csomag):
    """(hőmérséklet, páratartalom, riasztás)"""
    return (0, 0, False)


csomag = csomagol(-5, 40, True)
print(f"{csomag:016b} = {csomag}")
print(kibont(csomag))
```

```python solves=gy-csomag
def csomagol(homerseklet, para, riasztas):
    """16 bites szám a három adatból."""
    felso = (homerseklet & 0xFF) << 8
    kozepso = para << 1
    return felso | kozepso | int(riasztas)


def kibont(csomag):
    """(hőmérséklet, páratartalom, riasztás)"""
    homerseklet = csomag >> 8
    if homerseklet >= 128:
        homerseklet -= 256
    para = (csomag >> 1) & 0x7F
    riasztas = (csomag & 1) == 1
    return homerseklet, para, riasztas


csomag = csomagol(-5, 40, True)
print(f"{csomag:016b} = {csomag}")
print(kibont(csomag))
```

:::hint for=gy-csomag level=1
A rajzon jelöld be, hányadik bitnél kezdődik az egyes mezők alja: 0, 1 és 8. Csomagoláskor ennyivel kell balra tolni, kibontáskor ennyivel jobbra. A negatív hőmérséklethez kell egy lépés előtte: hogyan lesz a −5-ből 0 és 255 közötti szám?
:::

:::hint for=gy-csomag level=2
`homerseklet & 0xFF` a −5-ből 251-et ad (`% 256` is jó). Összerakás: `(…) << 8 | para << 1 | int(riasztas)`. Kibontás: `csomag >> 8`, és ha legalább 128, vonj le 256-ot; a pára `(csomag >> 1) & 0x7F`, mert hét egyes a maszk; a riasztás `(csomag & 1) == 1`.
:::

:::solution for=gy-csomag
A `-5, 40, True` csomagja `1111101101010001`, azaz 64337. Olvasd vissza a rajzról: `11111011` = 251 = −5, `0101000` = 40, `1` = riasztás.

Tipikus hibák:

- a negatív hőmérséklet vágás nélkül: a −5 felső bitjei végtelen sok egyes, és az eredmény negatív;
- kibontáskor kimarad az előjel, és 251 fok jön ki;
- a pára maszk nélkül, ezért a hőmérséklet is benne marad;
- a riasztás `1` és nem `True`.

Mindkét függvényt együtt érdemes ellenőrizni: ami becsomagolva, majd kibontva visszaadja az eredetit, az jó eséllyel helyes. De ez egyedül kevés, mert ha mindkettő ugyanúgy hibás, a próba akkor is sikerül. Ezért kell legalább egy kézzel kiszámolt csomag is.
:::

## Ellenőrző kérdések

:::check id=k-ketto-tizbe objective=o1
Mennyi a `0b10110` tízes számrendszerben?

- [ ] 26
  Ez a `0b11010`; nézd meg, melyik helyen állnak az egyesek.
- [x] 22
  16 + 4 + 2.
- [ ] 10110
  A `0b` jelzi, hogy ez kettes alak.
:::

:::solution for=k-ketto-tizbe
22.

Jobbról balra a helyek: 1, 2, 4, 8, 16. Az egyesek a 2, a 4 és a 16 helyén állnak.
:::

:::check id=k-hex-bit objective=o1
Melyik a `0x3F` kettes alakja nyolc biten?

- [x] `0011 1111`
  3 = 0011, F = 1111.
- [ ] `1111 0011`
  A két négyes csoport felcserélődött.
- [ ] `0011 1110`
  Az utolsó csoport itt E.
:::

:::solution for=k-hex-bit
`0011 1111`, tízesben 63.

Jegyenként négy bit, ezért nem kell átszámolni tízesbe. Ez a tizenhatos alak lényege.
:::

:::check id=k-hex-szoveg objective=o1
Mi történik a `hex(200) + 1` hatására?

- [ ] `0xc9` lesz az eredmény.
  Ehhez előbb számként kellene hozzáadni: `hex(200 + 1)`.
- [x] `TypeError`, mert a `hex` szöveget ad vissza.
  Szöveghez nem lehet számot adni.
- [ ] 201
  A `hex` eredménye nem szám.
:::

:::solution for=k-hex-szoveg
`TypeError`.

Számolj számokkal, és a végén alakítsd szöveggé.
:::

:::check id=k-hany-bit objective=o2
Legalább hány bit kell 300 különböző eszköz sorszámozásához?

- [ ] 8
  Ezen csak 256 érték fér el.
- [x] 9
  2⁹ = 512, ez az első, amely eléri a 300-at.
- [ ] 300
  Annyi bit annyi kapcsoló; a sorszámhoz a kombinációik száma számít.
:::

:::solution for=k-hany-bit
9 bit.

A gyakorlatban két bájtot foglalnál neki, mert a tárolás bájtokban megy, és így marad hely a növekedésre.
:::

:::check id=k-tulcsordul objective=o2
Egy 8 bites számláló értéke 254. Hármat adsz hozzá. Mi lesz az értéke?

- [ ] 257
  Ehhez kilenc bit kellene.
- [ ] 255, mert ott megáll
  Vannak ilyen számlálók, de a szokásos viselkedés a körbefordulás.
- [x] 1
  257 % 256 = 1.
:::

:::solution for=k-tulcsordul
1.

A lépések: 255, 0, 1. Ha egy mért érték váratlanul nagyon kicsi lett, gondolj a körbefordulásra.
:::

:::check id=k-homero objective=o3
Egy hőmérő két bájtban küldi az adatot, és a programod 65526 fokot mutat. Mennyi lehet a valódi érték?

- [ ] 65,526 fok
  A tizedespont helye is lehet kérdés, de ez a szám túl közel van a 65536-hoz.
- [x] −10 fok
  65526 − 65536 = −10: előjeles számot olvastál előjel nélkül.
- [ ] 10 fok
  Az előjel is számít.
:::

:::solution for=k-homero
−10 fok.

16 biten az előjeles olvasathoz 65536-ot kell levonni, ha az érték legalább 32768. A nyári tesztelésnél ez a hiba nem jön elő.
:::

:::check id=k-elojeles-hatar objective=o3
Egy előjeles bájt értéke 127, és egyet adsz hozzá. Milyen szám lesz a bitekből?

- [ ] 128
  A bitek `10000000`, de előjelesen olvasva ez más.
- [x] −128
  A felső bit helyi értéke −128.
- [ ] 0
  Ez az előjel nélküli 255 után jön.
:::

:::solution for=k-elojeles-hatar
−128.

A legnagyobb pozitív után a legkisebb negatív következik. Sok régi hiba oka, hogy egy egyre növő szám hirtelen negatív lett.
:::

:::check id=k-maszk objective=o4
Az `allapot` 3. bitje (értéke 8) jelzi a hibát. Melyik feltétel helyes?

- [ ] `if allapot == 8:`
  Ez csak akkor igaz, ha a hiba az egyetlen bekapcsolt jelzés.
- [ ] `if allapot and 8:`
  Ez minden nem nulla állapotra igaz.
- [x] `if allapot & 8:`
  Csak a 8-as bitet vizsgálja, a többitől függetlenül.
:::

:::solution for=k-maszk
`if allapot & 8:`.

Az első változat addig működik, amíg másik jelzés be nem kapcsol; az ilyen hiba hónapokig rejtve maradhat.
:::

:::check id=k-chmod objective=o4
Mit jelent a `640` egy fájlnál?

- [ ] A tulajdonos mindent, a csoport semmit, mások olvashatnak.
  A 6 nem tartalmazza a végrehajtást, és az utolsó jegy a többieké.
- [x] A tulajdonos olvas és ír, a csoport olvas, mások semmit.
  6 = 4 + 2, 4 = olvasás, 0 = semmi.
- [ ] Mindenki olvashatja, de csak a tulajdonos írhatja.
  Ez a `644`.
:::

:::solution for=k-chmod
Tulajdonos: `rw-`, csoport: `r--`, mások: `---`.

Jelszót vagy kulcsot tartalmazó konfigurációnál ez vagy a még szigorúbb `600` a szokásos.
:::

:::check id=k-valaszt-muvelet objective=o4 kind=choose
Egy szerver beállításai egy számban vannak, a 4-es bit a karbantartási mód. A programodnak be kell kapcsolnia, akkor is, ha esetleg már be van kapcsolva. Melyiket választod?

- [ ] `beallitas + 4`
  Ha a bit már be van kapcsolva, az összeadás átvitelt okoz, és más biteket állít át.
- [ ] `beallitas ^ 4`
  Ez átvált: ha már be volt kapcsolva, éppen kikapcsolja.
- [x] `beallitas | 4`
  Ahol a maszk 1, ott az eredmény mindenképpen 1; a többi bit nem változik.
- [ ] `beallitas & 4`
  Ez lekérdez: minden más beállítást nulláz.
:::

:::solution for=k-valaszt-muvelet
`beallitas | 4`.

Próbáld ki mindegyiket fejben két értékkel: 1 (még nincs bekapcsolva) és 5 (már be van). A jó művelet mindkettőből 5-öt ad. Egyetlen próbaérték nem elég: az 1-re a `+` és a `^` is jónak látszik.
:::

:::check id=k-float-egyenlo objective=o5
Miért hamis a `0.1 + 0.2 == 0.3`?

- [ ] Mert a Python rosszul ad össze.
  Az összeadás a tárolt értékekkel helyes.
- [x] Mert a 0,1 és a 0,2 kettes törtként csak közelítve tárolható.
  A kerekítési hibák összege eltér a 0,3 közelítésétől.
- [ ] Mert előbb egésszé kellene alakítani.
  Az `int(0.1)` nulla volna.
:::

:::solution for=k-float-egyenlo
A tárolás közelítő.

Összehasonlításhoz `math.isclose(a, b)`. Ha pontosság kell, számolj egészekkel.
:::

:::check id=k-penz objective=o5 kind=choose
Egy webáruház kosarában az árakat összegzed, és a végösszeget a bank által jelentett összeggel veted össze. Hogyan tárolod az árakat?

- [ ] `float` típussal, és az összehasonlítás előtt két tizedesre kerekítek.
  Sokszor működik, de a hibák a tételszámmal nőnek, és egyszer átlépik a határt.
- [x] Egész számként, centben vagy fillérben.
  Az összeadás és az egyenlőség is pontos.
- [ ] Szövegként
  A szövegekkel nem lehet összeadni.
:::

:::solution for=k-penz
Egész számként, a legkisebb egységben.

Csak a kiírásnál osztasz százzal. Nagyobb rendszerekben erre külön tizedes típus is van; ugyanazt a célt szolgálja.
:::

:::check id=k-azonosito objective="o2 o5"
Egy táblázatkezelőből jött listában az `1234567890123456789` azonosító `1234567890123456800` lett. Mi történt?

- [ ] A táblázat kerekíti a nagy számokat, hogy szebb legyen.
  A valódi ok az ábrázolás, nem a megjelenítés.
- [x] Törtként tárolta, és ennyi értékes jegy nem fér el benne.
  A 64 bites tört 15–16 jegyig pontos.
- [ ] Túlcsordult a 64 bites egész.
  Akkor egészen más szám jönne ki, nem a vége lenne nulla.
:::

:::solution for=k-azonosito
Lebegőpontos számmá alakult.

Az azonosítóval nem számolsz, tehát szövegként kell kezelni. Bankszámlaszámnál és hosszú rendelésszámnál ez gyakori adatvesztés.
:::

## Vizsgafeladat

:::exam id=v-negativ-ip objective="o1 o2 o3 o4" check=v_negativ_ip
**Negatív IP-cím.** Egy régi rendszer naplójában a kliensek címe számként szerepel, például `-1062731519`. A fejlesztő szerint „az adatbázis elrontotta”. A cím valójában ép: 32 bites, csak előjelesen olvasták ki.

1. Kézzel: hogyan kapsz ebből előjel nélküli számot, és mi az első bájtja?
2. Írj `ip_cim(szam)` függvényt, amely az előjeles és az előjel nélküli alakból is a pontozott címet adja.
3. Írj `naplo_szam(cim)` függvényt a fordított irányra, hogy a pontozott címre rá lehessen keresni a naplóban.
4. Mely címeknél **nem** negatív a szám a naplóban? Miért nem vették észre a hibát egy `10.x.x.x` című irodai hálózaton?
:::

:::solution for=v-negativ-ip
Kézzel: −1062731519 + 4294967296 = 3232235777. Az első bájt 3232235777 // 2²⁴ = 192. A naplóban akkor negatív a szám, ha a felső bit 1, vagyis az első bájt legalább 128. A `10.` kezdetű címeknél ez a bit 0, ezért ott a két olvasat megegyezik, és a hiba láthatatlan maradt.

```python id=ex16 level=3
KOR = 2**32

def ip_cim(szam):
    """Pontozott cím; az előjeles és az előjel nélküli alak is jó."""
    szam = szam % KOR
    reszek = []
    for eltolas in (24, 16, 8, 0):
        bajt = (szam >> eltolas) & 255
        reszek.append(str(bajt))
    return ".".join(reszek)

def naplo_szam(cim):
    """Ahogy a régi rendszer kiírja: előjeles 32 bites szám."""
    szam = 0
    for resz in cim.split("."):
        szam = szam << 8 | int(resz)
    if szam >= 2**31:
        szam = szam - KOR
    return szam

for szam in (-1062731519, 3232235777, 167772161):
    print(f"{szam:>12} -> {ip_cim(szam)}")
for cim in ("192.168.1.1", "10.0.0.1", "127.255.255.255", "128.0.0.0"):
    print(f"{cim:>15} -> {naplo_szam(cim)}")
```

```output for=ex16
 -1062731519 -> 192.168.1.1
  3232235777 -> 192.168.1.1
   167772161 -> 10.0.0.1
    192.168.1.1 -> -1062731519
       10.0.0.1 -> 167772161
127.255.255.255 -> 2147483647
      128.0.0.0 -> -2147483648
```

A megoldás kulcsa, hogy a bitek nem sérültek, csak az olvasat volt rossz. Ezért az adatokat nem kell javítani, elég a megjelenítést. Aki `abs(szam)`-mal „javítja”, egy létező, de másik címet kap, és ezzel lesz a hibából valódi adatvesztés.
:::

:::explain for=ex16
- L5: **A javítás egyetlen sor.** A maradék a negatív számot az előjel nélküli párjára viszi, a pozitívat nem változtatja meg. Ezért jó mindkét alakra.
- L7-9: A négy bájt kivágása, fentről lefelé.
- L15-16: A fordított irány: a négy rész egymás mögé kerül.
- L17-18: Ha a felső bit 1, az előjeles olvasat 2³²-vel kisebb.
- L21: Ugyanaz a cím kétféle alakban, és egy irodai cím.
- L23: A határ két oldala is köztük van: a `127.255.255.255` a legnagyobb pozitív, a `128.0.0.0` a legkisebb negatív.
:::

## A saját programod

:::project id=pj-vizsgalo builds_on="F1" thread=inspector check=pj_vizsgalo
**Az adatvizsgáló, 2. változat.** A [8. fejezet](chapter:F1) programja méreteket elemzett. Mostantól **számokat** is boncol: megmutatja a biteket, és azt, mit látna ugyanabból egy másik olvasat.

**Mit tudjon a program?** A méretek kezelése változatlan. Új a `szám` kezdetű sor:

- `szám 200`, `szám 0b11001000`, `szám 0xC8`: tízes, kettes és tizenhatos alak is jó. A `szam` írásmód is, és a kis- vagy nagybetű nem számít. Csak nem negatív egész fogadható el.
- Minden számhoz öt sor, ezekkel a kezdetekkel:

| Sor eleje | Tartalma | `szám 1000` esetén |
| --- | --- | --- |
| `Tízes:` | a szám | `Tízes: 1000` |
| `Kettes:` | egész bájtokra kiegészítve, négyes csoportokban | `Kettes: 0000 0011 1110 1000` |
| `Tizenhatos:` | bájtonként két nagybetűs jegy | `Tizenhatos: 03 E8` |
| `Kicsi elöl:` | ugyanazok a bájtok fordított sorrendben | `Kicsi elöl: E8 03` |
| `Előjelesen:` | ugyanennyi biten, kettes komplemensként olvasva | `Előjelesen: 1000` |

- A `szám 200` egy bájt: `Kettes: 1100 1000`, `Előjelesen: -56`. A nulla is egy bájt.
- Hibás számra (`szám`, `szám alma`, `szám 0b12`, `szám -5`, `szám 1.5`) a megszokott `Nem értem` jön, és a program tovább kérdez.
- A végén az eddigi `Összesen:` sor után egy új: `Vizsgált számok: 2`.

**Amit te döntesz el:** hova kerül az új rész. Jó próbakő: a méretekkel foglalkozó függvényeidhez hozzá kellett-e nyúlni? Ha igen, a főciklus és a számolás összefonódott; érdemes előbb szétválasztani, és csak utána bővíteni.
:::

:::hint for=pj-vizsgalo level=1
Bontsd két lépésre: a számból előbb **bájtok listája** lesz, és abból már minden sor előállítható. A bájtok kinyerése a [5. példa](example:ex3) átváltása 256-os alappal. A főciklusban előbb döntsd el, milyen fajta a sor, és csak utána értelmezd. A beolvasásnál a három írásmód előtagja mondja meg, milyen jegyek jöhetnek.
:::

:::hint for=pj-vizsgalo level=2
Bájtok: `while szam > 0: bajtok.insert(0, szam % 256); szam //= 256`, és ha a lista üres, legyen `[0]`. Kettes sor: bájtonként `f"{b >> 4:04b} {b & 15:04b}"`. Előjel: ha `bajtok[0] >= 128`, vonj le `256 ** len(bajtok)`-ot. Beolvasás: az `alma` jegyeit az átalakítás előtt kell ellenőrizni; `all(jegy in JEGYEK[:alap] for jegy in szoveg)`, és az üres szöveg külön hiba.
:::

:::solution for=pj-vizsgalo
A bővítés három új függvény: `szambol` (szövegből szám vagy `None`), `bajtokra` (számból bájtok), és `szam_sorok` (a kiírandó sorok). A méretekkel foglalkozó rész egyetlen betűje sem változott, csak a főciklus kapott egy új ágat.

A bájtlista a jó közbenső alak, mert az öt sorból négy ebből következik, és a [10. fejezetben](chapter:F3) a szövegek vizsgálata is bájtlistából indul majd. Ha most jól választod meg, ott már csak a bemenet lesz új.

Kipróbálásra érdemes: `0`, `127`, `128`, `255`, `256`, `65535`. Nézd meg, hol vált át a hossz, és hol az előjel.
:::

:::summary
- A számrendszer csak írásmód. Egy tizenhatos jegy négy bit, egy bájt két jegy. `bin`, `hex`: számból szöveg; `int(szoveg, alap)`: vissza.
- n biten 2ⁿ érték van. Rögzített hossznál a túl nagy szám körbefordul: a Pythonban ezt a `% 2**n` mutatja meg.
- Előjelesen a felső bit negatív helyi értékű. Ugyanaz a bájt 200 vagy −56; a formátum leírása dönti el.
- `&` lekérdez és kivág, `|` bekapcsol, `& ~maszk` kikapcsol, `^` átvált. Az `1 << hely` egyetlen bitből készít maszkot. Az `&` nem az `and`.
- Ha tudod, hány bit kell egy adatnak, több is elfér egy számban: `<<` és `|` csomagol, `>>` és `&` kibont.
- A tört közelítés. Egyenlőséghez `math.isclose`, pénzhez egész szám, azonosítóhoz szöveg.
- Több bájtnál a sorrend is megállapodás: a hálózat a nagyobbat, a PC a kisebbet teszi előre.
- Furcsa számnál vesd össze az értéket kettő hatványaival, számold ki a feltevéseddel a valódit, és csak utána javíts.
- Következik a [10. fejezet](chapter:F3): hogyan lesz a számokból betű, és miért látsz néha `Ã¡` jeleket az á helyén.
:::
