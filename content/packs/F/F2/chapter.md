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
  - {id: o4, text: "Bitműveletekkel kapcsolókat állítasz be és kérdezel le, és több adatot csomagolsz egy számba.", competency: computing-fundamentals}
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

A 345 azt jelenti: 3 · 100 + 4 · 10 + 5 · 1. Minden hely tízszer annyit ér, mint a tőle jobbra lévő. Ez a [[helyi érték]], és semmi nem kötelez arra, hogy éppen tízszer annyit érjen. A [[számrendszer]] alapja lehet kettő is; ekkor két számjegy elég, és pont ennyit tud egy [[bit]]. A [[kettes számrendszer|kettes számrendszerben]] a helyek 1, 2, 4, 8, 16, 32, 64, 128 értékűek.

```python id=ex1 level=1
jegyek = "1011"
ertek = 0
for jegy in jegyek:
    ertek = ertek * 2 + int(jegy)
    print(f"{jegy} beolvasása után: {ertek}")
print("Helyi értékkel:", 1 * 8 + 0 * 4 + 1 * 2 + 1 * 1)
```

```output for=ex1
1 beolvasása után: 1
0 beolvasása után: 2
1 beolvasása után: 5
1 beolvasása után: 11
Helyi értékkel: 11
```

:::explain for=ex1
- L1: Négy bit, szövegként. A szövegben a számjegyek csak karakterek.
- L2: Még nem olvastunk semmit.
- L3: Balról jobbra haladunk, ahogy a számot írjuk.
- L4: Az eddigi érték eggyel balra csúszik, tehát kétszeresére nő, és hozzáadjuk az új jegyet. Tízes számnál itt `* 10` állna.
- L5: Így látszik, hogyan épül fel a szám.
- L6: Ugyanez a helyi értékek összegeként: 8 + 2 + 1.
:::

A kettes alak hosszú, és könnyű elnézni. Ezért használjuk a [[tizenhatos számrendszer|tizenhatosat]] (hexadecimális): egy tizenhatos jegy pontosan **négy bit**, egy bájt pontosan **két jegy**. A számjegyek 0–9, utána A = 10, B = 11, egészen F = 15-ig.

:::figure id=f-bajt src=bajt.svg alt="Egy bájt nyolc bitje dobozokban: 1 1 0 0 1 0 0 0, fölöttük a helyi értékek 128, 64, 32, 16, 8, 4, 2, 1. Alattuk a két négyes csoport: 1100 = C, 1000 = 8, tehát C8. Lent három olvasat: előjel nélkül 200, előjelesen −56, jelzőbitként a 7., 6. és 3. kapcsoló van bekapcsolva."
Ugyanaz a nyolc bit háromféle olvasatban. A bájt nem tudja magáról, melyik az igazi: ezt a program dönti el, amely olvassa.
:::

```python id=ex2 level=1
szam = 200
print(bin(szam), oct(szam), hex(szam))
print(0b11001000, 0o310, 0xC8)
print(int("11001000", 2), int("C8", 16))
print(f"{szam:08b} és {szam:02X}")
print(f"{5:b}, {5:08b}, {5:02X}")
```

```output for=ex2
0b11001000 0o310 0xc8
200 200 200
200 200
11001000 és C8
101, 00000101, 05
```

:::explain for=ex2
- L1: Egy szokásos egész szám.
- L2: A `bin` a kettes, az `oct` a nyolcas, a `hex` a tizenhatos alakot adja, **szövegként**. Az elején lévő `0b`, `0o`, `0x` jelzi a számrendszert.
- L3: Ugyanezek a jelölések a programban is használhatók. Mindhárom ugyanaz a szám, a Python tízes alakban írja ki.
- L4: Visszafelé: az `int` második argumentuma megmondja, milyen alapú a szöveg.
- L5: A formázásban a `b` kettes, az `X` tizenhatos. A `08` azt kéri, hogy legyen nyolc jegy, elöl nullákkal.
- L6: A vezető nullák nélkül nem látszik, hogy egy bájtról van szó.
:::

:::concept id=fo-szamrendszer covers="bi:bin bi:hex bi:oct" title="Számrendszerek, bin, hex, oct"
**Milyen problémát old meg?** A gép biteket tárol, az ember tízes számokat olvas. A kettes alak pontosan mutatja a biteket, de hosszú; a tizenhatos rövid, és mégis bitenként visszafejthető.

**Hogyan működik?** Minden hely az alap következő hatványa. Egy tizenhatos jegy négy bit, egy nyolcas jegy három bit. A `bin`, az `oct` és a `hex` egész számból szöveget készít, előtaggal; az `int(szoveg, alap)` visszaalakít. Előtag nélkül és rögzített hosszal: `f"{n:08b}"`, `f"{n:02X}"`.

**Mire használjuk?** MAC-cím, színkód, hibakód, ellenőrző összeg, memóriacím, jogosultság: ezeket szokás tizenhatosban vagy nyolcasban írni, mert a bitek csoportjai számítanak, nem a mennyiség.

**Mire figyelj?** Az alak nem változtatja meg a számot: `0xC8 == 200` igaz. A `hex(200)` viszont szöveg, ezért `hex(200) + 1` hibát ad. A `"10"` magában nem egyértelmű: tíz, kettő vagy tizenhat is lehet. Ha leírod valahova, írd mellé az alapot.
:::

:::claim id=c-bin
A `bin` egy egész számot `0b` előtagú kettes számrendszerbeli szöveggé alakít.
:::

:::claim id=c-hex
A `hex` egy egész számot `0x` előtagú, kisbetűs tizenhatos szöveggé alakít.
:::

### Visszafelé, kézzel

Tízesből kettesbe osztogatással jutsz: oszd kettővel, jegyezd fel a maradékot, és folytasd a hányadossal. A maradékok **hátulról előre** adják a számot. Egyetlen függvény bármelyik alapra jó:

```python id=ex3 level=2
JEGYEK = "0123456789ABCDEF"

def atvalt(szam, alap):
    """A szám szövege a megadott alapú számrendszerben."""
    if szam == 0:
        return "0"
    eredmeny = ""
    while szam > 0:
        eredmeny = JEGYEK[szam % alap] + eredmeny
        szam //= alap
    return eredmeny

for alap in (2, 8, 10, 16):
    print(f"200 alapja {alap:>2}: {atvalt(200, alap)}")
```

```output for=ex3
200 alapja  2: 11001000
200 alapja  8: 310
200 alapja 10: 200
200 alapja 16: C8
```

:::explain for=ex3
- L1: A jegyek egy szövegben: a 11. helyen a `B` áll, tehát az index maga az érték.
- L3: Az alap paraméter, ezért nem kell külön függvény a ketteshez és a tizenhatoshoz.
- L4: Leírás.
- L5-6: A nullánál a ciklus egyszer sem futna le, ezért külön kezeljük.
- L7: Ide gyűlnek a jegyek.
- L8-9: Amíg van mit osztani, az utolsó jegy a maradék. **Elé** írjuk, mert ez a legkisebb helyi értékű.
- L10: A többi jeggyel folytatjuk.
- L11: A kész szöveg.
- L13: Négy alap.
- L14: A tízes sor önellenőrzés: magát a számot kell visszakapni.
:::

Fejben a tizenhatos a legkényelmesebb: `C8` = 12 · 16 + 8 = 200. A kettes alakhoz pedig jegyenként írd le a négy bitet: `C` = 1100, `8` = 1000.

```python id=ex4 level=2
def bajtok(hexa):
    """Tizenhatos szövegből bájtok listája: két jegy egy bájt."""
    return [int(hexa[i : i + 2], 16) for i in range(0, len(hexa), 2)]

mac = "3C:52:82:0A:F1:07".replace(":", "")
print("MAC-cím bájtjai:", bajtok(mac))
piros, zold, kek = bajtok("0B5A73")
print(f"#0B5A73 szín: piros {piros}, zöld {zold}, kék {kek}")
print(" ".join([f"{b:08b}" for b in bajtok("0B5A73")]))
```

```output for=ex4
MAC-cím bájtjai: [60, 82, 130, 10, 241, 7]
#0B5A73 szín: piros 11, zöld 90, kék 115
00001011 01011010 01110011
```

:::explain for=ex4
- L1: Egy visszatérő feladat: hosszú tizenhatos szöveg feldarabolása.
- L2: Leírás.
- L3: Kettesével lépünk, és minden kétjegyű szeletet 16-os alappal olvasunk.
- L5: Egy hálózati kártya címe hat bájt. A kettőspontok csak az olvasást segítik.
- L6: Ugyanaz a hat bájt tízes alakban; így senki nem írja, mert nehezebb összevetni.
- L7: Egy webes színkód három bájt: a három alapszín erőssége 0 és 255 között.
- L8: Ezért van pontosan hat jegy egy színkódban.
- L9: A bitek. Huszonnégy darab, tehát 2 a 24-en, közel 16,8 millió szín.
:::

## Mennyi fér bele, és mi van, ha nem fér?

Egy bit két állapot. Minden további bit megduplázza a lehetőségeket, ezért n biten 2ⁿ különböző érték van, nullától számozva 2ⁿ − 1-ig.

```python id=ex5 level=2
for bitek, hol in [
    (1, "igen vagy nem"),
    (8, "egy bájt"),
    (16, "TCP-port"),
    (32, "IPv4-cím"),
    (64, "mai fájlméret, időbélyeg"),
]:
    darab = 2**bitek
    print(f"{bitek:>2} bit: {darab:>20} érték, a legnagyobb {darab - 1:>20}  {hol}")
print("Bitek 1000 dologhoz:", len(bin(1000 - 1)) - 2)
```

```output for=ex5
 1 bit:                    2 érték, a legnagyobb                    1  igen vagy nem
 8 bit:                  256 érték, a legnagyobb                  255  egy bájt
16 bit:                65536 érték, a legnagyobb                65535  TCP-port
32 bit:           4294967296 érték, a legnagyobb           4294967295  IPv4-cím
64 bit: 18446744073709551616 érték, a legnagyobb 18446744073709551615  mai fájlméret, időbélyeg
Bitek 1000 dologhoz: 10
```

:::explain for=ex5
- L1: Bitszám és egy hely, ahol találkozol vele.
- L2: A legkisebb adat.
- L3: 256 érték, 0-tól 255-ig.
- L4: Innen jön a 65535.
- L5: Nagyjából 4,3 milliárd cím, kevesebb, mint ahány ember él a Földön.
- L6: Ennyi már sokáig elég.
- L7: Itt ér véget a felsorolás.
- L8: Minden bit duplázás.
- L9: A legnagyobb érték eggyel kisebb a darabszámnál, mert a nulla is egy érték.
- L10: Fordított kérdés: ezer dolog sorszámozásához tíz bit kell. A `bin` szövegéből levonjuk az előtag két karakterét.
:::

:::claim id=c-port
A TCP-fejlécben a forrás- és a célport 16 bites.
:::

:::claim id=c-ipv4
Az IPv4-cím rögzítetten négy oktett, azaz 32 bit hosszú.
:::

A Python egész számai akkorára nőnek, amekkorára kell. Ez kivétel, nem szabály. A fájlformátumok, a hálózati protokollok, az adatbázisok és a legtöbb programozási nyelv **rögzített** számú bittel dolgozik. Ha az eredmény nem fér el, a felső bitek elvesznek, és a szám „körbefordul”, mint a régi kilométeróra. Ez a [[túlcsordulás]].

```python id=ex6 level=2
def nyolc_biten(szam):
    """Ami egy bájtban megmarad a számból."""
    return szam % 256

for osszeg in (250 + 5, 250 + 6, 250 + 10):
    print(f"{osszeg} -> {nyolc_biten(osszeg)}   bitekben {osszeg:b} -> {nyolc_biten(osszeg):08b}")

legnagyobb = 2**31 - 1
evek = legnagyobb / (365.2425 * 24 * 3600)
print(f"A 32 bites időszámláló {1970 + evek:.2f} körül fordul át.")
```

```output for=ex6
255 -> 255   bitekben 11111111 -> 11111111
256 -> 0   bitekben 100000000 -> 00000000
260 -> 4   bitekben 100000100 -> 00000100
A 32 bites időszámláló 2038.05 körül fordul át.
```

:::explain for=ex6
- L1: Egy bájtot utánzunk, mert a Python magától nem csordul túl.
- L2: Leírás.
- L3: A 256-tal vett maradék pontosan az alsó nyolc bit.
- L5: Három összeg a határon.
- L6: A 255 még elfér. A 256 kilenc bitet kérne: az első 1-es elvész, és nulla marad.
- L8: A legnagyobb szám 32 biten, ha egy bit az előjelé.
- L9: Sok régi rendszer 1970. január 1. óta számolja a másodperceket. Ennyi évre elég.
- L10: 2038 januárjában. Aki ma beágyazott eszközt üzemeltet, annak ez nem távoli kérdés.
:::

:::claim id=c-pyint
A Python egész számainak pontossága korlátlan.
:::

:::claim id=c-2038
A 32 bites `time_t` típusban a 2038. január 19. 03:14:08 (UTC) és az azutáni idő már nem ábrázolható.
:::

## Negatív számok

Mínuszjel nincs a memóriában. A megállapodás ez: rögzített számú bitnél a felső bit **negatív** helyi értéket kap. Egy bájtnál tehát a helyek: −128, 64, 32, 16, 8, 4, 2, 1. A neve [[kettes komplemens]].

```python id=ex7 level=2
def elojeles(bajt):
    """Ugyanaz a nyolc bit előjeles számként olvasva."""
    if bajt >= 128:
        return bajt - 256
    return bajt

for bajt in (0, 1, 127, 128, 200, 255):
    print(f"{bajt:08b}  előjel nélkül {bajt:>3}  előjelesen {elojeles(bajt):>4}")

print("Összeadás:", (255 + 1) % 256, "=", elojeles(255) + 1)
```

:::prediction id=pred-elojel objective=o3 for=ex7 lines=6
Mielőtt futtatod: mit ír ki a program a 255-ös bájthoz az előjeles oszlopba? Add össze a helyi értékeket: −128 + 64 + 32 + 16 + 8 + 4 + 2 + 1.
:::

```output for=ex7
00000000  előjel nélkül   0  előjelesen    0
00000001  előjel nélkül   1  előjelesen    1
01111111  előjel nélkül 127  előjelesen  127
10000000  előjel nélkül 128  előjelesen -128
11001000  előjel nélkül 200  előjelesen  -56
11111111  előjel nélkül 255  előjelesen   -1
Összeadás: 0 = 0
```

:::explain for=ex7
- L1: A bájt 0 és 255 közötti szám; a kérdés az, hogyan olvassuk.
- L2: Leírás.
- L3-4: Ha a felső bit be van kapcsolva, a helye +128 helyett −128-at ér. A különbség 256.
- L5: Különben a két olvasat megegyezik.
- L7: A határok és egy köztes érték.
- L8: Ugyanazok a bitek kétféle számot adnak. 127 után −128 következik: itt a túlcsordulás előjelváltást okoz.
- L10: Ezért jó ez a megállapodás: 255 + 1 egy bájtban 0, és −1 + 1 is 0. Ugyanaz az összeadó áramkör mindkét olvasathoz jó.
:::

:::concept id=fo-elojel title="Előjel nélküli és előjeles olvasat"
**Milyen problémát old meg?** A bitek között nincs mínuszjel, a negatív számokra mégis szükség van, lehetőleg úgy, hogy az összeadás ne legyen bonyolultabb.

**Hogyan működik?** n biten a legfelső hely értéke −2ⁿ⁻¹. Előjel nélkül egy bájt 0…255, előjelesen −128…127. Átszámítás: ha a felső bit 1, vonj le 2ⁿ-t. Ellentett: fordíts meg minden bitet, és adj hozzá egyet.

**Mire használjuk?** Hőmérséklet, hibakód, eltolás: ezeket előjelesen szokás tárolni. Ha egy eszköz `65531` fokot jelent, az szinte biztosan −5, csak rossz olvasattal.

**Mire figyelj?** A bájtokból nem derül ki, melyik olvasat a jó; ezt a formátum leírása mondja meg. Gyanús jel, ha egy érték 128, 32 768 vagy 2 147 483 648 környékén ugrik: ott van a bájt, a két bájt és a négy bájt előjelváltása.
:::

:::claim id=c-komplemens
A kettes komplemensű számban is a legfelső bit jelzi, hogy az érték negatív-e.
:::

## Bitek egyenként: kapcsolók és maszkok

Eddig a biteket számként olvastuk. Sokszor viszont nyolc külön kapcsolóként hasznosak. A [[bitművelet|bitműveletek]] két számot bitenként hasonlítanak össze.

```python id=ex8 level=2
a, b = 0b1100, 0b1010
print(f"a      {a:04b}")
print(f"b      {b:04b}")
print(f"a & b  {a & b:04b}  és: mindkettőben 1")
print(f"a | b  {a | b:04b}  vagy: legalább az egyikben 1")
print(f"a ^ b  {a ^ b:04b}  kizáró vagy: ahol eltérnek")
print(f"~a     {~a & 0b1111:04b}  nem: megfordítva, négy bitre vágva")
print(f"a << 1 {a << 1:04b}  balra: szorzás kettővel, {a} -> {a << 1}")
print(f"a >> 2 {a >> 2:04b}  jobbra: egész osztás néggyel, {a} -> {a >> 2}")
```

```output for=ex8
a      1100
b      1010
a & b  1000  és: mindkettőben 1
a | b  1110  vagy: legalább az egyikben 1
a ^ b  0110  kizáró vagy: ahol eltérnek
~a     0011  nem: megfordítva, négy bitre vágva
a << 1 11000  balra: szorzás kettővel, 12 -> 24
a >> 2 0011  jobbra: egész osztás néggyel, 12 -> 3
```

:::explain for=ex8
- L1: Két négybites szám. Úgy választottuk őket, hogy mind a négy párosítás előforduljon.
- L2-3: Az első, és alatta a második: oszloponként olvasd.
- L4: Az `&` ott ad 1-et, ahol mindkettő 1. Erre való a kérdezés: „be van-e kapcsolva?”
- L5: A `|` ott, ahol legalább az egyik 1. Ezzel lehet bekapcsolni.
- L6: A `^` ott, ahol különböznek. Ezzel lehet átváltani, és két állapot eltérését megmutatni.
- L7: A `~` minden bitet megfordít. A Python számai nem rögzített hosszúak, ezért a `~a` negatív lenne; az `& 0b1111` négy bitre vágja.
- L8: Az [[eltolás]] balra új nullát hoz be jobbról: duplázás.
- L9: Jobbra eltolásnál a kieső bitek elvesznek: egész osztás.
:::

A gyakorlatban egy állapotszám több független jelzést hordoz. Mindegyik egy [[jelzőbit]] (flag), és a neve egy szám, amelyben egyetlen bit van bekapcsolva:

```python id=ex9 level=2
HALOZAT = 1
AKKU = 2
TOLT = 4
GYENGE = 8
NEVEK = {HALOZAT: "hálózaton", AKKU: "akkumulátoron", TOLT: "tölt", GYENGE: "akku gyenge"}

def leiras(allapot):
    """A bekapcsolt jelzések nevei."""
    return [nev for bit, nev in NEVEK.items() if allapot & bit]

allapot = HALOZAT | TOLT
print(allapot, leiras(allapot))
allapot = 10
print(allapot, leiras(allapot))
if allapot & AKKU and allapot & GYENGE:
    print("Szabályos leállítás indul.")
allapot = allapot & ~GYENGE
print(allapot, leiras(allapot))
```

```output for=ex9
5 ['hálózaton', 'tölt']
10 ['akkumulátoron', 'akku gyenge']
Szabályos leállítás indul.
2 ['akkumulátoron']
```

:::explain for=ex9
- L1-3: Egy szünetmentes tápegység (UPS) jelzései. Az első bit, a második, a harmadik: kettő hatványai, ezért nem keverednek össze.
- L4: A negyedik.
- L5: A bitekhez nevek, hogy kiírhatók legyenek.
- L7: Egy számból olvasható felsorolás lesz.
- L8: Leírás.
- L9: Az `allapot & bit` nem nulla, ha a jelzés be van kapcsolva; a feltételben ez igaznak számít.
- L11: Két jelzés összerakása egy számba.
- L12: 1 + 4 = 5.
- L13: Az eszköz ezt a számot küldi.
- L14: 10 = 8 + 2, tehát akkumulátoron megy, és az is gyenge.
- L15: Két bit külön-külön lekérdezve, a köztük lévő kapcsolat a szokásos `and`.
- L16: Ez az a pillanat, amikor a szervert le kell állítani.
- L17: Kikapcsolás: a `~GYENGE` mindenhol 1, csak ott 0.
- L18: A többi jelzés érintetlen maradt.
:::

:::concept id=fo-bitmuvelet covers="bitwise" title="Bitműveletek és maszkok"
**Milyen problémát old meg?** Nyolc igen–nem adathoz nem kell nyolc változó vagy nyolc bájt, elég egy szám. A hálózati csomagok, a fájljogok, az eszközök állapotkódjai így tömörítenek.

**Hogyan működik?** A [[maszk]] olyan szám, amelyben azok a bitek 1-esek, amelyekre kíváncsi vagy. Lekérdezés: `ertek & maszk`. Bekapcsolás: `ertek | maszk`. Kikapcsolás: `ertek & ~maszk`. Átváltás: `ertek ^ maszk`. Az eltolás a megfelelő helyre viszi a biteket: `ertek >> 8` a felső bájtot hozza le, `ertek & 0xFF` az alsót adja.

**Mire használjuk?** Jogosultságok, hálózati maszkok, állapotkódok, tömör adatformátumok olvasása. Ha egy leírásban „bit 3”, „flags” vagy „mask” szerepel, ez a kulcs hozzá.

**Mire figyelj?** Az `&` nem az `and`. A `6 and 1` értéke 1, a `6 & 1` értéke 0; az első azt kérdezi, igaz-e mindkettő, a második azt, van-e közös bitjük. Saját programban, ha nem szorít a hely, a nevesített mezők (szótár) olvashatóbbak, mint a bitek. A bitszámozás nullától és jobbról indul: a „3. bit” értéke 8.
:::

:::claim id=c-bitwise
A bitműveletek csak egész számokra értelmesek, és úgy számolódnak, mintha a szám kettes komplemensben, végtelen sok előjelbittel volna felírva.
:::

## Törtek: miért nem 0.3?

A tizedes törtben a helyek tized, század, ezred. A kettes törtben fél, negyed, nyolcad. A 0,5 és a 0,75 pontosan felírható így, a 0,1 viszont soha: végtelen lenne, mint tízesben az 1/3. A [[lebegőpontos szám]] ezért a legközelebbi elérhető értéket tárolja.

```python id=ex10 level=2
import math

print(0.1 + 0.2)
print(0.1 + 0.2 == 0.3)
print(f"{0.1:.25f}")
print(f"{0.75:.25f}")

osszeg = 0
for _ in range(10):
    osszeg += 0.1
print(osszeg, osszeg == 1)
print("Majdnem egyenlő:", math.isclose(osszeg, 1))
```

```output for=ex10
0.30000000000000004
False
0.1000000000000000055511151
0.7500000000000000000000000
0.9999999999999999 False
Majdnem egyenlő: True
```

:::explain for=ex10
- L1: A `math.isclose` miatt.
- L3: Két kerekített szám összege, és a kerekítési hibák itt éppen látszanak.
- L4: Ezért hamis az egyenlőség.
- L5: Huszonöt tizedesjegyre kiírva kiderül, mi van valójában a memóriában.
- L6: A 0,75 = 1/2 + 1/4, ezért pontos.
- L8: Üres összeg.
- L9-10: Tízszer egy tized.
- L11: Az apró hibák összeadódtak. Egy `while osszeg != 1` ciklus itt soha nem állna meg.
- L12: Az összehasonlítás helyes módja: „elég közel vannak-e?”
:::

Ez nem Python-hiba. Minden nyelvben így van, amely ugyanezt a szabványos, 64 bites ábrázolást használja. A pontosság nagyjából 15–16 értékes jegy, függetlenül attól, hol van a tizedespont:

```python id=ex11 level=2
nagy = 2.0**53
print(nagy, nagy + 1, nagy + 2)
print(nagy + 1 == nagy)
print(2**53 + 1)
print(0.1 + 0.2 - 0.3)
```

```output for=ex11
9007199254740992.0 9007199254740992.0 9007199254740994.0
True
9007199254740993
5.551115123125783e-17
```

:::explain for=ex11
- L1: Kilencbilliárd körüli szám, lebegőpontosan.
- L2: A `+ 1` hatástalan: ekkora számnál a szomszédos ábrázolható értékek kettesével követik egymást.
- L3: A Python szerint a kettő ugyanaz.
- L4: Egész számként nincs gond. Az azonosítókat (rendszám, számlaszám, hosszú sorszám) ezért soha ne tárold törtként.
- L5: Kis számoknál a hiba is kicsi, tizenhat nullával a tizedespont után. A baj akkor jön, ha egyenlőséget vársz.
:::

:::concept id=fo-lebegopontos title="Lebegőpontos szám"
**Milyen problémát old meg?** Ugyanazon a 64 biten egy atom mérete és egy galaxisé is elférjen. Rögzített tizedesponttal ez nem menne.

**Hogyan működik?** Úgy, mint a tudományos jelölés: néhány értékes jegy és egy kitevő, csak kettes alappal. 53 bit jut az értékes jegyekre. Ami ezen túl van, azt a legközelebbi ábrázolható értékre kerekíti.

**Mire használjuk?** Mérésekre, átlagokra, arányokra, százalékra: mindenre, ahol a bemenet maga is közelítő. A mérés hibája sokkal nagyobb, mint a kerekítésé.

**Mire figyelj?** Törtet ne hasonlíts `==`-vel; `math.isclose` vagy két egész összevetése kell. A pénzt egész számként számold, a legkisebb egységben (cent, fillér). Kerekíteni csak kiíráskor kerekíts. Azonosítót soha ne tárolj törtként.
:::

:::claim id=c-tort
A legtöbb tizedes tört nem ábrázolható pontosan kettes törtként, ezért a beírt szám helyett egy hozzá közeli érték tárolódik.
:::

:::claim id=c-53bit
Az IEEE 754 binary64 értékek 53 bit pontosságúak, és szinte minden platformon a Python `float` típusa ilyen.
:::

## Több bájt sorrendje

Az 1000 nem fér el egy bájtban, kettőre van szükség: `03 E8`. De melyik kerül előre a memóriában? Kétféle szokás van. A hálózat a **nagyobb** helyi értékűt küldi előbb, ahogy írjuk; a mai PC-k processzora a **kisebbet** teszi előre. Ez a [[bájtsorrend]].

```python id=ex12 level=2
def nagy_elol(bajtok):
    """A legnagyobb helyi értékű bájt van elöl (big-endian)."""
    ertek = 0
    for bajt in bajtok:
        ertek = ertek << 8 | bajt
    return ertek

def kicsi_elol(bajtok):
    """A legkisebb helyi értékű bájt van elöl (little-endian)."""
    return nagy_elol(list(reversed(bajtok)))

fajlbol = [0xE8, 0x03]
print("Kicsi elöl:", kicsi_elol(fajlbol))
print("Nagy elöl:", nagy_elol(fajlbol))
```

```output for=ex12
Kicsi elöl: 1000
Nagy elöl: 59395
```

:::explain for=ex12
- L1: Bájtok listájából egy szám.
- L2: Leírás.
- L3: Nulláról indulunk.
- L4: Balról jobbra haladunk.
- L5: Ugyanaz, mint az [1. példa](example:ex1) `ertek * 2 + jegy` sora, csak 256-os alappal: nyolc bittel balra, és a helyére az új bájt.
- L6: A teljes szám.
- L8-9: A másik sorrend leírása.
- L10: Megfordítjuk, és ugyanazt a függvényt használjuk.
- L12: Két bájt egy fájlból, ebben a sorrendben.
- L13: Ezt akarta tárolni, aki írta.
- L14: Ezt kapja, aki rossz sorrenddel olvas. Nincs hibaüzenet, csak egy hihetetlen szám.
:::

:::claim id=c-endian
Az x86-os processzorok az egész számokat little-endian formában, a legkisebb helyi értékű bájttal kezdve tárolják.
:::

## A gyakorlatban

:::practice id=pr-alhalo kind=sysadmin
**Egy hálózatban vannak?** Két gép nem látja egymást. Az egyik címe `10.20.30.200/26`, a másiké `10.20.30.180/26`. Ránézésre szomszédok. A `/26` azt jelenti, hogy a 32 bitből az első 26 a hálózat azonosítója, a maradék 6 a gépé. Két gép akkor van egy hálózatban, ha az első 26 bitjük megegyezik; ezt egy maszk és egy `&` eldönti.
:::

```python id=ex13 level=3
def szamma(cim):
    """IPv4-cím 32 bites számként."""
    ertek = 0
    for resz in cim.split("."):
        ertek = ertek << 8 | int(resz)
    return ertek

def cimme(szam):
    """32 bites szám pontozott alakban."""
    return ".".join([str((szam >> eltolas) & 255) for eltolas in (24, 16, 8, 0)])

hossz = 26
maszk = (2**hossz - 1) << (32 - hossz)
print("Maszk:   ", cimme(maszk), f"{maszk:032b}")
for cim in ("10.20.30.200", "10.20.30.180"):
    halozat = szamma(cim) & maszk
    utolso = halozat | (2 ** (32 - hossz) - 1)
    print(f"{cim}: hálózat {cimme(halozat)}, szórási cím {cimme(utolso)}")
print("Kiosztható gépcímek:", 2 ** (32 - hossz) - 2)
```

```output for=ex13
Maszk:    255.255.255.192 11111111111111111111111111000000
10.20.30.200: hálózat 10.20.30.192, szórási cím 10.20.30.255
10.20.30.180: hálózat 10.20.30.128, szórási cím 10.20.30.191
Kiosztható gépcímek: 62
```

:::explain for=ex13
- L1: A pontozott alak embernek készült, a gép egyetlen számmal dolgozik.
- L2: Leírás.
- L3-5: Nulláról indulva a négy részt sorban egymás mögé toljuk, nyolc bitenként. A hálózat a nagyobb bájtot írja előre.
- L6: Egy 32 bites szám.
- L8: A fordított irány.
- L9: Leírás.
- L10: Minden bájtot letolunk az aljára, és a 255-ös maszkkal kivágjuk.
- L12: A hálózati rész hossza.
- L13: 26 egyes, utána 6 nulla: ennyi egyest balra tolunk hattal.
- L14: Kettes alakban látszik, honnan jön a `255.255.255.192`.
- L15: A két gép címe.
- L16: Az `&` megtartja a hálózat bitjeit, a többit nullázza.
- L17: A `|` a gép bitjeit mind egyesre állítja: ez a hálózat utolsó címe, a szórási cím.
- L18: Két **különböző** hálózat: a .192 és a .128. Ezért nem látják egymást útválasztó nélkül.
- L19: Hat biten 64 cím van; az első a hálózaté, az utolsó a szórásé.
:::

:::claim id=c-cidr
A `/16` azt jelzi, hogy a cím hálózati részét kivágó maszk olyan 32 bites érték, amelynek felső 16 bitje egyes, alsó 16 bitje nulla.
:::

:::practice id=pr-szamla kind=enterprise
**Egy centes eltérés.** A könyvelés és a webáruház összege eltér: a program szerint a befizetés nem egyezik a számlával, pedig mindkettő 3,30 euró. A hiba nem a pénzben van, hanem a tárolásában. A második gond a szétosztás: 100 eurót három részlegre kell terhelni, és a részek összegének **pontosan** 100-nak kell lennie.
:::

```python id=ex14 level=3
tetelek = [1.10, 2.20]
befizetve = 3.30
print("Törtként:", sum(tetelek), sum(tetelek) == befizetve)

tetelek_cent = [110, 220]
print("Centben:", sum(tetelek_cent), sum(tetelek_cent) == 330)

def szetoszt(osszeg, reszek):
    """Egész összeg egész részekre, maradék nélkül; a részek legfeljebb eggyel térnek el."""
    alap = osszeg // reszek
    maradek = osszeg % reszek
    return [alap + 1] * maradek + [alap] * (reszek - maradek)

reszek = szetoszt(10000, 3)
print([f"{r / 100:.2f}" for r in reszek], "összesen", sum(reszek) / 100)
print("Kerekítve osztva:", round(100 / 3, 2) * 3)
```

```output for=ex14
Törtként: 3.3000000000000003 False
Centben: 330 True
['33.34', '33.33', '33.33'] összesen 100.0
Kerekítve osztva: 99.99
```

:::explain for=ex14
- L1: Két tétel euróban, törtként.
- L2: Ennyi érkezett.
- L3: Az összeg egy hajszállal több, és az egyenlőség elbukik.
- L5: Ugyanezek centben, egész számként.
- L6: Pontos összeg, pontos összehasonlítás.
- L8: A szétosztás is egészekkel dolgozik.
- L9: Leírás.
- L10-11: Ennyi jut mindenkinek, és ennyi cent marad ki.
- L12: A kimaradt centeket egyesével kiosztjuk az elsőknek.
- L14: 100 euró tízezer cent.
- L15: Csak a kiíráskor osztunk százzal.
- L16: Ha mindenki kerekített harmadot kapna, eltűnne egy cent. Ezres tételszámnál ez már látszik a mérlegben.
:::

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

:::misconception id=m-mas-szam
**Tévhit:** A `0xC8` más szám, mint a 200. **Valójában:** ugyanaz a szám, másik írásmóddal. **Miért fontos:** a memóriában nincs „tizenhatos szám”; átváltani csak szöveget kell, amikor beolvasol vagy kiírsz.
:::

:::misconception id=m-float-hiba
**Tévhit:** A `0.30000000000000004` a Python hibája, és kerekítéssel el kell tüntetni. **Valójában:** az ábrázolás tulajdonsága, minden nyelvben. **Miért fontos:** ha számolás közben kerekítesz, a hibát növeled. Kiíráskor kerekíts, összehasonlításhoz `math.isclose`, pénzhez egész szám.
:::

:::misconception id=m-and
**Tévhit:** Az `and` és az `&` ugyanaz. **Valójában:** az `and` két állítást kapcsol össze, az `&` két szám bitjeit. **Miért fontos:** az `ertek and 4` minden nem nulla értékre igaz, ezért a program mindenkinek megadja a jogot. Hibaüzenet nincs.
:::

:::misconception id=m-kezdo-nulla
**Tévhit:** A `08` és a `8` ugyanaz, tehát mindegy, hogyan tárolom. **Valójában:** számként igen, szövegként nem, és a kezdő nulla sokszor hordoz információt. **Miért fontos:** a számként beolvasott `06301234567` telefonszámból elvész a nulla. A Pythonban a `08` ráadásul szintaktikai hiba.
:::

## Feladatok

:::worked id=mo-szamlalo
**A feladat** Egy hálózati grafikonon időnként hatalmas negatív forgalom látszik. A kapcsoló minden porthoz egy számlálót ad: hány bájt ment át rajta a bekapcsolás óta. A figyelő percenként kiolvassa, és az egymás utáni értékek különbségét rajzolja ki. Mi a baj, és mi a jó számítás?

**Terv** Nézzük meg a nyers értékeket a hiba körül: `4294000000`, `4294900000`, `1200000`, `3500000`. A harmadik kisebb a másodiknál, pedig a számláló csak nőhet. A `4294967296` ismerős: ez 2³². A számláló tehát 32 bites, és körbefordult.

**Megvalósítás** Az első ötlet: a negatív különbséget eldobjuk. A grafikon szép lesz, de az a perc hiányzik, és éppen nagy forgalomnál fordul át a számláló a leggyakrabban. A körbefordulást a maradék kezeli, ahogy a [6. példában](example:ex6):

```python id=ex15 level=3
meresek = [4294000000, 4294900000, 1200000, 3500000]
KOR = 2**32

for elozo, mostani in zip(meresek, meresek[1:]):
    nyers = mostani - elozo
    jo = (mostani - elozo) % KOR
    print(f"nyers {nyers:>12}   helyes {jo:>8} bájt")

for mbit in (10, 100, 1000):
    masodperc = KOR * 8 / (mbit * 1000**2)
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

**Ellenőrzés** Kézzel: a körig 4294967296 − 4294900000 = 67 296 bájt hiányzott, utána még 1 200 000 jött, összesen 1 267 296. Egyezik. A második ciklus megmutatja a megoldás határát is: 1 Gbit/s-on a számláló **34 másodpercenként** körbeér, a percenkénti kiolvasás tehát egy teljes kört is elveszíthet, és ezt semmilyen számítás nem hozza vissza. Ilyenkor a 64 bites számlálót kell olvasni. A tanulság: (1) a gyanús számot vesd össze kettő hatványaival; (2) az adat eldobása elrejti a hibát, nem javítja; (3) egy jó képletnek is van érvényességi határa, ezt írd mellé.
:::

:::explain for=ex15
- L1: Négy egymás utáni kiolvasás.
- L2: Ennyi különböző értéke van egy 32 bites számlálónak.
- L4: Szomszédos párok, ahogy az előző fejezetben.
- L5: Amit a hibás grafikon mutat.
- L6: A maradék mindig 0 és 2³² közé esik. Negatív számnál a Python `%` művelete éppen a körbefordulás utáni értéket adja.
- L7: Ahol nem volt átfordulás, a két oszlop megegyezik.
- L9: Három szokásos vonali sebesség.
- L10: Mennyi idő alatt telik meg a számláló, ha a vonal végig tele van?
- L11: Minél gyorsabb a vonal, annál sűrűbben kell mérni.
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
    return "0" * (hossz - len(eredmeny)) + eredmeny or "0"


print(szamba("c8", 16), szamba("11001000", 2), szamba("12", 2))
print(szovegbe(200, 2, 8), szovegbe(5, 16, 2))
```

:::hint for=gy-atvalto level=1
Az első függvény az [1. példa](example:ex1), a harmadik a [3. példa](example:ex3) általánosítása. Az új rész a hibás jegy felismerése: a `JEGYEK` melyik része érvényes kettes, és melyik tizenhatos alapnál? A nullánál gondold végig, mit ad a ciklus.
:::

:::hint for=gy-atvalto level=2
Érvényes jegyek: `JEGYEK[:alap]`. A jegy értéke a helye: `JEGYEK.index(jegy)`, előtte `szoveg.upper()`. Kiegészítés: `"0" * (hossz - len(eredmeny)) + eredmeny`; negatív szorzónál ez üres szöveg, tehát a hosszabb számot nem bántja. Ha a szám nulla és a `hossz` is nulla, legalább egy `"0"` kell.
:::

:::solution for=gy-atvalto
A két irány tükörkép: az egyik szoroz és hozzáad, a másik oszt és maradékot vesz. A `JEGYEK` szöveg mindkettőben a fordítótábla, ezért nincs külön ág a betűknek.

Tipikus hibák: (1) a jegy ellenőrzése a teljes `JEGYEK` alapján, így a `"12"` kettesben 4 lesz; (2) a maradékok fordított sorrendben; (3) kisbetűk elutasítása; (4) a nulla üres szöveg; (5) a túl hosszú szám levágása, amitől csendben másik szám lesz.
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
    return int(mod) & 2 != 0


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
    return int(mod, 8) & 2 != 0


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
**Az első hiba:** az `ertek and 4` minden nem nulla jegynél 4, tehát igaz. **Ellenőrzés:** `5 and 2` értéke 2, `5 & 2` értéke 0. **Javítás:** `&` mindhárom helyen.

**A második hiba:** az `int("754")` a hétszázötvennégy, nem a `0o754`. **Ellenőrzés:** `bin(754)` vége `10`, ezért a 2-es bit bekapcsoltnak látszik; a helyes `bin(0o754)` vége `100`. **Javítás:** `int(mod, 8)`. Ugyanilyen jó megoldás az utolsó jegy vizsgálata: `int(mod[-1]) & 2`.

A második hiba veszélyesebb, mert néha helyes választ ad: a `640` és a `666` esetén a program véletlenül jót mond, a `777` fájlra viszont hallgat, pedig éppen arra kellene szólnia. Egy ellenőrző programot mindig olyan esettel is próbálj ki, ahol a válasz „nem”, és olyannal is, ahol „igen”.
:::

:::claim id=c-chmod
A `chmod` számjegyei nyolcas számjegyek (0–7), amelyek a 4, 2 és 1 értékű bitek összegei: olvasás 4, írás 2, végrehajtás 1.
:::

:::exercise id=gy-csomag objective="o2 o3 o4" kind=program ladder=transfer check=gy_csomag
**Két bájtos érzékelő.** Egy elemes hőmérő rádión küld adatot, és az elem kímélése miatt minden mérés két bájtba kell, hogy férjen. A gyártó leírása:

- a felső 8 bit a hőmérséklet, egész Celsius-fokban, **előjelesen**, kettes komplemensben (−128 és 127 között);
- a következő 7 bit a páratartalom százalékban (0–100);
- a legalsó bit a riasztás: 1, ha gond van.

Írj két függvényt. A `csomagol(homerseklet, para, riasztas)` a 16 bites számot adja (0 és 65535 között); a `riasztas` logikai érték. A `kibont(csomag)` egy háromelemű tuple-t ad vissza: hőmérséklet, páratartalom, riasztás (`True` vagy `False`). A fejezet ilyet nem mutatott; rajzold le előbb a 16 bitet.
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
    return (homerseklet & 0xFF) << 8 | para << 1 | int(riasztas)


def kibont(csomag):
    """(hőmérséklet, páratartalom, riasztás)"""
    homerseklet = csomag >> 8
    if homerseklet >= 128:
        homerseklet -= 256
    return homerseklet, (csomag >> 1) & 0x7F, csomag & 1 == 1


csomag = csomagol(-5, 40, True)
print(f"{csomag:016b} = {csomag}")
print(kibont(csomag))
```

:::hint for=gy-csomag level=1
A rajzon jelöld be, hányadik bitnél kezdődik az egyes mezők alja: 0, 1 és 8. Csomagoláskor ennyivel kell balra tolni, kibontáskor ennyivel jobbra. A negatív hőmérséklethez kell egy lépés előtte: hogyan lesz a −5-ből 0 és 255 közötti szám?
:::

:::hint for=gy-csomag level=2
`homerseklet & 0xFF` a −5-ből 251-et ad (`% 256` is jó). Összerakás: `(…) << 8 | para << 1 | int(riasztas)`. Kibontás: `csomag >> 8`, és ha legalább 128, vonj le 256-ot; a pára `(csomag >> 1) & 0x7F`, mert hét egyes a maszk; a riasztás `csomag & 1 == 1`.
:::

:::solution for=gy-csomag
A `-5, 40, True` csomagja `1111101101010001`, azaz 64337. Olvasd vissza a rajzról: `11111011` = 251 = −5, `0101000` = 40, `1` = riasztás.

Tipikus hibák: (1) a negatív hőmérséklet vágás nélkül: a −5 felső bitjei végtelen sok egyes, és az eredmény negatív; (2) kibontáskor kimarad az előjel, és 251 fok jön ki; (3) a pára maszk nélkül, ezért a hőmérséklet is benne marad; (4) a riasztás `1` és nem `True`.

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

:::check id=k-penz objective=o5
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
    return ".".join([str((szam >> eltolas) & 255) for eltolas in (24, 16, 8, 0)])

def naplo_szam(cim):
    """Ahogy a régi rendszer kiírja: előjeles 32 bites szám."""
    szam = 0
    for resz in cim.split("."):
        szam = szam << 8 | int(resz)
    return szam - KOR if szam >= 2**31 else szam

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
- L1: 2³²: ennyivel tér el a két olvasat.
- L3: Egy függvény mindkét alakra.
- L4: Leírás.
- L5: A maradék a negatív számot az előjel nélküli párjára viszi, a pozitívat nem változtatja.
- L6: A négy bájt kivágása, fentről lefelé.
- L8: A fordított irány.
- L9: Leírás.
- L10-12: Üresen indul, és a négy rész egymás mögé kerül.
- L13: Ha a felső bit 1, az előjeles olvasat 2³²-vel kisebb.
- L15: Ugyanaz a cím előjelesen és előjel nélkül, és egy irodai cím.
- L16: Az első két sor ugyanazt a címet adja.
- L17: A határ két oldala is köztük van.
- L18: A `127.255.255.255` a legnagyobb pozitív, a `128.0.0.0` már a legkisebb negatív.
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
Bontsd két lépésre: a számból előbb **bájtok listája** lesz, és abból már minden sor előállítható. A bájtok kinyerése a [3. példa](example:ex3) átváltása 256-os alappal. A főciklusban előbb döntsd el, milyen fajta a sor, és csak utána értelmezd. A beolvasásnál a három írásmód előtagja mondja meg, milyen jegyek jöhetnek.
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
- `&` lekérdez és kivág, `|` bekapcsol, `^` átvált, `<<` és `>>` a helyére tol. Az `&` nem az `and`.
- A tört közelítés. Egyenlőséghez `math.isclose`, pénzhez egész szám, azonosítóhoz szöveg.
- Több bájtnál a sorrend is megállapodás: a hálózat a nagyobbat, a PC a kisebbet teszi előre.
- Következik a [10. fejezet](chapter:F3): hogyan lesz a számokból betű, és miért látsz néha `Ã¡` jeleket az á helyén.
:::
