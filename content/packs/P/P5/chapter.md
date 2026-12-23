---
id: P5
title: "Függvények"
title_en: "Functions"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Saját függvényt írsz paraméterekkel és visszatérési értékkel, és megkülönbözteted a return és a print szerepét.", competency: python}
  - {id: o2, text: "Megmondod, melyik változó helyi és melyik globális, és a függvénynek paraméterben adod át, amire szüksége van.", competency: python, writes: true}
  - {id: o3, text: "Alapértelmezett és kulcsszavas argumentumokat használsz, és a hiányzó értéket None-nal jelzed, amelyet is None vizsgálattal kezelsz.", competency: python}
  - {id: o4, text: "Egy hosszabb, ismétlődő programot kis, önállóan kipróbálható függvényekre bontasz, és leírod, melyik mit ad vissza.", competency: python}
  - {id: o5, text: "A standard könyvtár moduljait importálod és használod (math, random), és tudod, mikor ismételhető meg egy véletlenszám-sorozat.", competency: python, writes: true}
terms: [függvény, paraméter, argumentum, visszatérési érték, helyi változó, globális változó, hatókör, alapértelmezett érték, dokumentációs szöveg, modul, standard könyvtár]
exempt: {}
---

# Függvények

A [4. fejezet](chapter:P4) szervermonitora jól működik, de a kódja kényelmetlen: ugyanaz a néhány sor („kérdezz, amíg érvényes számot nem kapsz”) négyszer szerepel benne. Ha kiderül, hogy egy felső határt is ellenőrizni kell, négy helyen kell javítani, és ha az egyik kimarad, a program csak ott lesz hibás. Az állapot eldöntése (OK, FIGYELEM, KRITIKUS) pedig össze van nőve a kiírással, ezért külön ki sem lehet próbálni.

A megoldás a **függvény**: egy programrész, amelynek nevet adsz, egyszer írsz meg, és annyiszor használsz, ahányszor kell. Függvényeket az első fejezet óta hívsz (`print`, `round`, `len`, `input`); most sajátot írsz.

A fejezet végén a szervermonitor négy bekérő ciklusából egyetlen függvény lesz, az állapot eldöntése külön kipróbálható, és a főprogram úgy olvasható, mint egy tartalomjegyzék.

:::prereq chapter=P4
A [4. fejezetből](chapter:P4) ezekre lesz szükség:

- A `while True:` és a `break` addig ismétel, amíg a kilépés oka be nem következik; a `continue` a kör hátralévő részét ugorja át.
- A `for` egy szöveg karakterein vagy egy `range` számain halad végig.
- A gyűjtőváltozó a ciklus előtt kap kezdőértéket.
- A behúzás dönti el, hogy egy sor a ciklusmaghoz tartozik-e. Ugyanez a szabály érvényes a függvény törzsére is.

A korábbiakból: egy függvényt a nevével és zárójellel hívsz meg (`len("web01")`), és egy argumentumot névvel is megadhatsz (`print("a", end=" ")`).
:::

## Egy név egy programrésznek: def és return

Ez a két sor szinte egyforma:

`lemez = 365 / 500 * 100`

`memoria = 12288 / 16384 * 100`

Mi ugyanaz bennük, és mi más? Ugyanaz a **művelet**: rész osztva az egésszel, szorozva százzal. Más a **két szám**. A függvénybe az kerül, ami ugyanaz; ami más, annak nevet adsz, és a használatkor töltöd ki.

A [[függvény]] definíciója a `def` szóval kezdődik. A zárójelben a [[paraméter]]ek állnak: ezek a kitöltendő helyek nevei. A `return` adja vissza az eredményt:

```python id=ex1 level=1
def szazalek(resz, egesz):
    return resz / egesz * 100

lemez = szazalek(365, 500)
memoria = szazalek(12288, 16384)
print(f"Lemez: {lemez:.1f}%")
print(f"Memória: {memoria:.1f}%")
```

```output for=ex1
Lemez: 73.0%
Memória: 75.0%
```

:::explain for=ex1
- L1: Létrejön egy `szazalek` nevű függvény két paraméterrel. Ekkor még semmi nem számolódik ki, a Python csak megjegyzi, mit kell majd tenni.
- L2: A `return` kiszámolja a kifejezést, és az értékével visszatér oda, ahol a függvényt hívták.
- L4: A hívás: a `resz` most 365, az `egesz` 500. A visszakapott 73.0 a `lemez` változóba kerül.
- L5: Ugyanaz a függvény más számokkal. A sorrend számít: az első szám az első paraméterbe megy.
:::

A két szó, amelyet könnyű összekeverni: a **paraméter** a név a függvény definíciójában (`resz`), az [[argumentum]] pedig a konkrét érték a hívásban (`365`).

**A hívás helyére az érték kerül.** Ha egy sorban függvényhívást látsz, gondolatban cseréld ki arra, amit visszaad, belülről kifelé. Így bármilyen zsúfolt sor kibontható:

| Lépés | Ami a sorból maradt |
| --- | --- |
| eredeti | `print(round(szazalek(1, 3), 1))` |
| a legbelső hívás kész | `print(round(33.33333333333333, 1))` |
| a kerekítés kész | `print(33.3)` |
| a kiírás | a képernyőn: `33.3` |

:::figure id=f-hivas src=hivas.svg alt="Balra a főprogram: lemez = szazalek(365, 500), majd print(lemez). Jobbra a függvény kerete: resz = 365, egesz = 500, return resz / egesz * 100. Az 1-es, kék nyíl a hívástól a függvényhez visz: az argumentumok a paraméterekbe kerülnek. A 2-es, zöld nyíl a returntől vissza a híváshoz: a hívás helyére a visszaadott 73.0 kerül, a keret megszűnik. A hívás alatt a főprogram vár."
Egy hívás útja. A főprogram a hívásnál megáll, a függvény lefut a saját nevekkel, és a hívás helyére a visszaadott érték kerül. A StackLab **Lépésenként** gombja ugyanezt mutatja: a függvénybe lépve megjelenik a saját kerete.
:::

:::concept id=fo-def covers="def" title="Saját függvény: def és return"
**Milyen problémát old meg?** Ugyanaz a számítás vagy lépéssor több helyen is kell. Ha lemásolod, minden javítást minden másolatban el kell végezni. A függvénnyel egy helyen van a kód, és egy beszédes név mondja meg, mit csinál.

**Hogyan működik?** A `def név(paraméterek):` sor után a behúzott sorok a függvény törzse. A definíció végrehajtásakor a törzs még nem fut le, csak a híváskor. Hívásnál az argumentumok sorban a paraméterekbe kerülnek, a törzs lefut, a `return` pedig azonnal befejezi a függvényt, és visszaadja a mögötte álló értéket. Ez a [[visszatérési érték]]: a hívás helyére kerül, változóba tehető, kiírható, vagy tovább lehet vele számolni.

**Miről ismered fel?** Lemásolsz néhány sort, és csak egy-két értéket írsz át bennük. Vagy megjegyzést írnál egy programrész fölé, hogy „itt számolja a százalékot”: ha nevet tudsz adni neki, függvény lehet belőle, akkor is, ha csak egyszer hívod.

**Mire figyelj?** A függvénynek a hívás előtt már léteznie kell, ezért a definíciók a program elejére kerülnek. A zárójel a hívás része: a `szazalek` önmagában csak a függvényre mutat, a `szazalek(365, 500)` futtatja le. A `return` utáni sorok már nem futnak le.
:::

:::claim id=c-def
A függvény definíciója nem hajtja végre a függvény törzsét; az csak a függvény hívásakor fut le.
:::

:::exercise id=pb-fogyasztas objective=o1 kind=program ladder=try check=pb_fogyasztas
**Átlagfogyasztás.** Írj egy `fogyasztas(liter, km)` függvényt, amely visszaadja, hány litert fogyaszt egy autó 100 kilométeren. 36 literrel 600 kilométert megtett autónál ez 6.0. A program utolsó sora már kész, a függvény hiányzik.
:::

```python starter=pb-fogyasztas
print(fogyasztas(36, 600))
```

```python solves=pb-fogyasztas
def fogyasztas(liter, km):
    return liter / km * 100


print(fogyasztas(36, 600))
```

:::hint for=pb-fogyasztas level=1
Számold ki előbb kézzel, konkrét számokkal: 36 liter 600 kilométerre. Mennyi jut egy kilométerre? És százra? Utána írd a számok helyére a paraméterek nevét.
:::

:::solution for=pb-fogyasztas
Egy kilométerre `liter / km` jut, százra ennek a százszorosa.

A függvény a hívás **fölé** kerül, mert a program fentről lefelé halad, és a hívásnál már léteznie kell. A paraméterek sorrendje a te döntésed volt a hívásig: onnantól az első érték mindig a liter.
:::

## Kiírni vagy visszaadni?

A `print` a képernyőre ír, a `return` a hívónak ad értéket. A képernyőn sokszor ugyanaz látszik, a program számára mégis nagy a különbség: a kiírt számmal nem lehet tovább számolni. Ha egy függvény nem ad vissza semmit, a hívás értéke `None` lesz.

```python id=ex2 level=1
def mib_kiir(gib):
    print(gib * 1024)

def mib(gib):
    return gib * 1024

a = mib_kiir(16)
b = mib(16)
print("a:", a)
print("b:", b)
print("b fele:", b / 2)
```

:::prediction id=pred-print objective=o1 for=ex2 lines=3
Mielőtt futtatod: mi lesz az első három kiírt sor? Gondold végig, melyik függvény ír a képernyőre, és mi kerül az `a` változóba.
:::

```output for=ex2
16384
a: None
b: 16384
b fele: 8192.0
```

:::explain for=ex2
- L1-2: Az egyik változat csak kiírja az eredményt.
- L4-5: A másik visszaadja, és nem ír ki semmit.
- L7: A hívás közben megjelenik a 16384, de az `a` nem ezt kapja. Mivel nincs `return`, az értéke `None`.
- L8: Itt semmi nem jelenik meg, a szám a `b` változóba kerül.
- L11: Ezzel tovább lehet számolni. Az `a / 2` itt `TypeError` hibát adna.
:::

A szokásos munkamegosztás: a legtöbb függvény **számol és visszaad**, a kiírás pedig egy helyen, a főprogramban vagy egy külön kiíró függvényben történik. Így ugyanazt az értéket egyszer képernyőre írhatod, máskor fájlba vagy riasztásba teheted.

:::claim id=c-return
A `return` a kifejezés értékével azonnal kilép a függvényhívásból; ha nincs mögötte kifejezés, az érték `None`. Ha a függvény `return` nélkül ér véget, a hívás értéke szintén `None`.
:::

:::exercise id=pb-vegosszeg objective=o1 kind=debug ladder=try check=pb_vegosszeg
**Elveszett összeg.** A program két tétel árát adná össze, de hibával leáll. Futtasd, és olvasd el a hibaüzenetet: melyik két értéket próbálja összeadni a Python? Javítsd ki a függvényt; a főprogram maradjon.
:::

```python starter=pb-vegosszeg
def tetel(darab, egysegar):
    print(darab * egysegar)


osszesen = tetel(3, 450) + tetel(2, 1200)
print("Összesen:", osszesen)
```

```python solves=pb-vegosszeg
def tetel(darab, egysegar):
    return darab * egysegar


osszesen = tetel(3, 450) + tetel(2, 1200)
print("Összesen:", osszesen)
```

:::hint for=pb-vegosszeg level=1
A hibaüzenetben kétszer szerepel a `NoneType`. Tedd a hívás helyére, amit a függvény visszaad: mi áll a `+` két oldalán?
:::

:::solution for=pb-vegosszeg
A képernyőn megjelent a 1350 és a 2400, ezért úgy látszik, a függvény jól dolgozik. A `+` két oldalán mégis `None` állt.

A `print` helyére `return` kell. A két részösszeg ezután nem íródik ki, és ez így van rendjén: a főprogram dönti el, mit mutat meg.
:::

## Több kijárat: döntés a függvényben

Egy függvényben több `return` is lehet; az első, amelyikhez a program eljut, befejezi a függvényt. Ezért a döntéseket gyakran `else` nélkül, egymás után írjuk: a szélső esetek előbb kilépnek, és ami utánuk jön, már csak a maradékkal foglalkozik.

Képzelj el egy folyosót, amelynek az oldalán ajtók vannak. Minden ajtónál egy kérdés áll. Aki igennel felel, kimegy rajta, és többé nem látjuk; aki nemmel, továbbmegy. A folyosó végére csak az jut el, akire egyik ajtó sem illett.

```python id=ex3 level=2 flow=open
def allapot(szazalek):
    if szazalek >= 90:
        return "KRITIKUS"
    if szazalek >= 80:
        return "FIGYELEM"
    return "OK"

for ertek in range(78, 92):
    print(ertek, allapot(ertek))
```

```output for=ex3
78 OK
79 OK
80 FIGYELEM
81 FIGYELEM
82 FIGYELEM
83 FIGYELEM
84 FIGYELEM
85 FIGYELEM
86 FIGYELEM
87 FIGYELEM
88 FIGYELEM
89 FIGYELEM
90 KRITIKUS
91 KRITIKUS
```

:::explain for=ex3
- L2-3: Előbb a súlyosabb eset. Ha igaz, a függvény itt véget ér, a többi sor nem fut le.
- L4: Ide csak 90 alatti érték jut, ezért elég a 80-at vizsgálni.
- L6: Ami idáig eljut, az rendben van. Nem kell hozzá `else`.
- L8-9: A kipróbálás. Mivel a függvény visszaadja az állapotot, egy ciklus bemenet nélkül végig tudja nézni a két küszöb környékét: a 79 még `OK`, a 80 már `FIGYELEM`.
:::

Kövess végig két hívást. A 85 a második ajtón megy ki, az 50 a folyosó végén:

| Sor | `allapot(85)` | `allapot(50)` |
| --- | --- | --- |
| `if szazalek >= 90:` | nem, továbbmegy | nem, továbbmegy |
| `if szazalek >= 80:` | igen | nem, továbbmegy |
| `return "FIGYELEM"` | itt véget ér a hívás | kimarad |
| `return "OK"` | ide már nem jut el | itt véget ér a hívás |

### Ha a folyosó végén nincs return

Hagyd el az utolsó sort. A program lefut, és a magas értékekre jól is működik. Mit ad vissza 50-re?

```python id=ex17 level=2 vary="ertek:40:100:5"
def allapot(szazalek):
    if szazalek >= 90:
        return "KRITIKUS"
    if szazalek >= 80:
        return "FIGYELEM"

ertek = 50
print(ertek, allapot(ertek))
```

```output for=ex17
50 None
```

:::explain for=ex17
- L1-5: Két ajtó van, a folyosó vége viszont nincs megírva. 80 alatt egyik `return` sem fut le.
- L7-8: A függvény ilyenkor is véget ér, amikor elfogynak a sorai, és `None` értéket ad vissza. Hibaüzenet nem jön: a baj csak akkor látszik, ha valaki kiírja az eredményt, vagy tovább akar vele dolgozni.
:::

Ebből lesz a próba, amelyet minden többkijáratú függvényen érdemes elvégezni: **van-e olyan bemenet, amely egyik ajtón sem megy ki?** Ha van, írd oda a végére, mi legyen a válasz.

### Kijárat a ciklusból

A `return` nemcsak egy `if` ágában állhat, hanem ciklusban is. Ott egyszerre két dolgot fejez be: a ciklust és a függvényt. Keresésnél pont ez kell:

```python id=ex18 level=2
def van_szamjegy(szoveg):
    for karakter in szoveg:
        if karakter.isdecimal():
            return True
    return False

print(van_szamjegy("db1-ny"))
print(van_szamjegy("proxy"))
```

```output for=ex18
True
False
```

:::explain for=ex18
- L2-4: Az első számjegynél kész a válasz, a többi karaktert nem kell megnézni.
- L5: A `for`-ral egy szinten áll, tehát a ciklus **után**. Azt, hogy nincs benne számjegy, csak akkor mondhatod ki, ha már mindegyiket láttad.
- L7-8: Az egyik hívás a ciklusból lép ki, a másik a legutolsó sornál.
:::

:::trace id=kt-kijarat for=ex18 watch="karakter" line=3 first="d"
**Meddig néz?** Írd fel egymás alá, melyik karaktert vizsgálja az `if`, előbb a `db1-ny`, aztán a `proxy` hívásnál. Hány karaktert néz meg az egyikben, és hányat a másikban?
:::

A [4. fejezetben](chapter:P4) ugyanez a keresés egy jelzőváltozóval, vagy `break`-kel és a ciklus `else` ágával készült. A függvényben egyik sem kell: a `return True` a `break` helyén áll, a `return False` pedig az `else` ág helyén.

Próbáld ki, mi lesz, ha a `return False` egy szinttel beljebb csúszik, a ciklusba. A `proxy` eredménye ugyanaz marad, a `db1-ny` viszont elromlik: a függvény az első karakter (`d`) után nemet mond, pedig a harmadikat még nem is látta.

:::exercise id=pb-belepo objective=o1 kind=program ladder=try check=pb_belepo
**Belépőjegy.** Egy fürdőben 6 év alatt ingyenes a belépés (0 Ft), 6 évestől 17 éves korig 1500 Ft, 65 évestől 1800 Ft, mindenki másnak 3200 Ft. Írj egy `jegyar(kor)` függvényt, amely visszaadja az árat. Próbáld ki ciklussal a határok környékén.
:::

```python solves=pb-belepo
def jegyar(kor):
    if kor < 6:
        return 0
    if kor < 18:
        return 1500
    if kor >= 65:
        return 1800
    return 3200


for kor in range(4, 20):
    print(kor, jegyar(kor))
```

:::hint for=pb-belepo level=1
Négy kijárat kell, és mindegyikhez egy `return`. Ha az első `if` már kizárta a hat év alattiakat, a másodiknál elég azt nézni, hogy 18 alatti-e.
:::

:::solution for=pb-belepo
A határok: 5 évesen 0, 6 évesen 1500, 17 évesen 1500, 18 évesen 3200, 64 évesen 3200, 65 évesen 1800. Ezt a hat értéket érdemes megnézni, a többi közöttük van.

A 65 fölöttiek vizsgálata bárhová kerülhet a 18 alattiak után. A „mindenki más” viszont csak utolsó lehet, mert nincs feltétele: ami mögé kerülne, soha nem futna le.
:::

## Amikor nincs eredmény: None

A `find` a [2. fejezetben](chapter:P2) −1-gyel jelezte, hogy nincs találat. Saját függvénynél a `None` a szokásos jelzés: külön érték, amely azt jelenti, hogy **nincs érték**. A hívó dolga, hogy megvizsgálja.

```python id=ex4 level=2
def tartomany(gepnev):
    """A gépnév tartományrésze, vagy None, ha nincs benne pont."""
    hely = gepnev.find(".")
    if hely == -1:
        return None
    return gepnev[hely + 1:]

elso = tartomany("web01.corp.example")
masodik = tartomany("localhost")
print(elso)
print(masodik)
if masodik is None:
    print("A localhost névben nincs tartomány.")
```

```output for=ex4
corp.example
None
A localhost névben nincs tartomány.
```

:::explain for=ex4
- L2: A törzs első sora egy [[dokumentációs szöveg]]: leírja, mit ad vissza a függvény. A programot nem befolyásolja, a `help(tartomany)` ezt mutatja meg.
- L4-5: Ha nincs pont, nincs mit visszaadni: `None`.
- L6: Ide csak akkor jutunk, ha volt pont, ezért a szelet biztosan jó.
- L11: A `None` kiírva a `None` szó. Nem szöveg, csak így jelenik meg.
- L12-13: A függvény jelez, a hívó dönt. A vizsgálat `is None` alakú, nem `==`.
:::

:::concept id=fo-none covers="none is" title="A hiányzó érték: None és is None"
**Milyen problémát old meg?** Egy számítás néha nem tud értelmes eredményt adni: nincs pont a névben, a lemez soha nem telik meg, a felhasználó nem adott meg határt. Ha ilyenkor 0-t vagy −1-et adsz vissza, a hívó könnyen valódi értéknek nézi, és tovább számol vele.

**Hogyan működik?** A `None` egyetlen, külön érték, amely a hiányt jelöli. Az `x is None` akkor igaz, ha az `x` éppen ez az érték, az `x is not None` a tagadása. A `None` az `if` feltételében hamis, de a 0 és az üres szöveg is az.

**Miről ismered fel?** A függvényednek van olyan bemenete, amelyre nincs értelmes válasz: nem található, nem számolható, nem adták meg. Ha azon gondolkodsz, milyen „különleges számot” adj vissza ilyenkor, a `None` kell.

**Mire figyelj?** Ne `if not napok:` alakban vizsgáld, ha a 0 is érvényes eredmény: a „0 nap múlva megtelik” egészen mást jelent, mint a „nem telik meg”. A `None`-nal nem lehet számolni: a `None + 1` `TypeError`. Ha ezt a hibát látod, általában egy `return` hiányzik valahonnan.
:::

:::claim id=c-is-none
A PEP 8 stílusútmutató szerint a `None`-nal való összehasonlítást mindig `is` vagy `is not` operátorral kell írni, nem `==`-vel.
:::

:::claim id=c-docstring
A dokumentációs szöveg (docstring) egy karakterlánc, amely a modul, a függvény, az osztály vagy a metódus definíciójának első utasítása.
:::

:::exercise id=pb-helye objective=o3 kind=modify ladder=try check=pb_helye
**A nulladik hely.** A függvény megmondja, hányadik karakter egy jel a szövegben, 1-től számolva. Ha a jel nincs benne, most 0-t ad, és a program azt írja ki: `helye: 0`. Írd át úgy, hogy ilyenkor a függvény `None`-t adjon vissza, a program pedig ezt írja ki: `nincs benne`.
:::

```python starter=pb-helye
def helye(szoveg, jel):
    return szoveg.find(jel) + 1


szoveg = "web01"
hely = helye(szoveg, ".")
print("helye:", hely)
```

```python solves=pb-helye
def helye(szoveg, jel):
    hely = szoveg.find(jel)
    if hely == -1:
        return None
    return hely + 1


szoveg = "web01"
hely = helye(szoveg, ".")
if hely is None:
    print("nincs benne")
else:
    print("helye:", hely)
```

:::hint for=pb-helye level=1
Két helyen kell változtatni: a függvény **jelez**, a főprogram **dönt**. Kezdd a függvénnyel: mit ad a `find`, ha nincs találat, és mikor kell ezt megnézni, a `+ 1` előtt vagy után?
:::

:::solution for=pb-helye
A `find` eredményét a hozzáadás előtt kell megvizsgálni, mert a `−1 + 1` nulla, és abból már nem látszik, miért annyi.

A különbség akkor válik fontossá, amikor valaki tovább számol az eredménnyel. A 0-val minden művelet elvégezhető, és csendben rossz eredményt ad; a `None`-nal az első művelet hibát jelez, éppen ott, ahol az ellenőrzés kimaradt.
:::

## Ki lát mit: helyi és globális változók

A függvénynek saját nevei vannak. A paraméterek és a törzsben létrehozott változók [[helyi változó]]k: a híváskor születnek, és a visszatéréskor eltűnnek. A függvényeken kívül létrehozott változók [[globális változó]]k. Azt, hogy egy név a program mely részén érvényes, a név [[hatókör]]ének nevezzük.

```python id=ex5 level=2
kuszob = 90

def tullepes(szazalek):
    kulonbseg = szazalek - kuszob
    szazalek = 0
    return kulonbseg

foglaltsag = 93
print("Túllépés:", tullepes(foglaltsag))
print("Foglaltság:", foglaltsag)
print("Küszöb:", kuszob)
```

```output for=ex5
Túllépés: 3
Foglaltság: 93
Küszöb: 90
```

:::explain for=ex5
- L3: A `szazalek` paraméter helyi változó, a híváskor születik.
- L4: A `kulonbseg` is helyi. A `kuszob` nem jött létre a függvényben, ezért a Python kívül keresi meg.
- L5: Ez csak a helyi `szazalek` nevet állítja át, a hívó változóját nem.
- L10: A `foglaltsag` 93 maradt, pedig a függvény „lenullázta” azt, amit kapott.
- L11: A `print(kulonbseg)` itt `NameError` hibát adna, mert az a név csak a függvényben létezett.
:::

:::figure id=f-hatokor src=hatokor.svg alt="Két keret egymás mellett. Balra a globális keret három névvel: kuszob = 90, foglaltsag = 93, tullepes = függvény. Jobbra a tullepes hívásának helyi kerete: szazalek = 93, amely 0-ra változik, és kulonbseg = 3. Szaggatott nyíl a helyi keretből a globális kuszob névhez, a felirata: olvasás. Alatta: olvasáskor előbb a helyi, aztán a globális keret; az értékadás helyi nevet hoz létre, a foglaltsag értéke 93 marad; a visszatérés után a helyi keret megszűnik."
A függvény hívása alatt két keret létezik. Olvasásnál a Python előbb a helyi, aztán a globális keretben keres. Értékadásnál mindig a helyiben dolgozik.
:::

Olvasni tehát lehet a globális változót. De mi történik, ha a függvény meg is változtatná? Futtasd le, és olvasd el az üzenetet. Melyik nevet nevezi meg? A `riasztasok` az első sorban értéket kapott: akkor miért mondja a Python, hogy nincs hozzá érték?

```python id=ex6 level=2 expect=error
riasztasok = 0

def riaszt(uzenet):
    riasztasok += 1
    print("RIASZTÁS:", uzenet)

riaszt("a lemez megtelt")
```

```output for=ex6
UnboundLocalError: cannot access local variable 'riasztasok' where it is not associated with a value
```

:::explain for=ex6
- L3-4: Itt áll le a program. Az üzenet kulcsszava a *local variable*, vagyis helyi változó. A függvényben értékadás történik a `riasztasok` névre, ezért a Python az egész függvényben helyinek tekinti: nem az első sorban létrehozott névről beszél, hanem egy másikról, amely ugyanígy hívják. A `+= 1` előbb olvasna, de ennek a helyi névnek még nincs értéke.
- L7: A hiba csak a híváskor derül ki, a definíció még hiba nélkül lefut.
:::

Két javítás van. A `global` szó azt mondja a Pythonnak, hogy a név a globális változót jelenti. A másik, általában jobb megoldás: a függvény megkapja a számlálót, és visszaadja az új értékét.

```python id=ex7 level=2
riasztasok = 0

def riaszt_globalis(uzenet):
    global riasztasok
    riasztasok += 1
    print("RIASZTÁS:", uzenet)

def riaszt(uzenet, eddig):
    print("RIASZTÁS:", uzenet)
    return eddig + 1

riaszt_globalis("a lemez megtelt")
riasztasok = riaszt("elfogyott a memória", riasztasok)
print("Riasztások száma:", riasztasok)
```

```output for=ex7
RIASZTÁS: a lemez megtelt
RIASZTÁS: elfogyott a memória
Riasztások száma: 2
```

:::explain for=ex7
- L3-5: Az első megoldás: a `global` kijelenti, hogy a `riasztasok` a globális változó, ezért most valóban az nő.
- L8: A második megoldás: a függvény paraméterben kapja meg, hol tart a számláló.
- L10: Az új értéket visszaadja, nem írja át.
- L12: Ebből a sorból nem látszik, hogy a `riasztasok` is megváltozik.
- L13: Ebből viszont igen: a változás az értékadásban van, a hívás helyén.
:::

:::concept id=fo-global covers="global" title="Helyi és globális változók"
**Milyen problémát old meg?** Egy nagyobb programban sok a név. Ha minden változó mindenhol ugyanaz volna, egy függvény `i` vagy `szoveg` változója felülírná a máshol használtat. A helyi változók miatt egy függvény belseje nem zavarja a program többi részét.

**Hogyan működik?** Amelyik név a függvényben értéket kap (a paraméterek is), az a függvény egészében helyi. A többi nevet a Python kívül keresi. A `global név` sor ezt felülírja: a név ettől a globális változót jelenti, értékadásnál is.

**Miről ismered fel?** `UnboundLocalError` vagy `NameError` jön olyan névre, amelyet „biztosan létrehoztál”. Vagy egy függvény ugyanarra a hívásra egyszer ezt, másszor azt adja. Mindkettőnél azt kérdezd meg: melyik keretben él ez a név? Globális névnek főleg az állandó való, amelyet mindenki olvas, de senki nem változtat; ezt csupa nagybetűvel írjuk: `KRITIKUS = 90`.

**Mire figyelj?** A globális változót módosító függvény eredménye attól függ, mi futott le előtte, ezért nehéz kipróbálni és hibát keresni benne. Az `UnboundLocalError` szinte mindig azt jelenti, hogy a függvény egy kívül létrehozott változót próbál megváltoztatni.
:::

:::claim id=c-local
Ha egy név egy blokkban kap értéket, akkor annak a blokknak a helyi változója, hacsak nincs `global` vagy `nonlocal` módon megjelölve. Ha a függvény a helyi változót azelőtt használja, hogy értéket kapott volna, `UnboundLocalError` keletkezik.
:::

:::exercise id=pb-hatokor objective=o2 kind=predict ladder=try check=pb_hatokor
**Ki változott meg?** Futtatás nélkül írd be, mi a három változó értéke a program végén. Rajzolj két keretet, mint az ábrán, és vezesd végig.

```python runnable=false
ar = 1000

def akcio(ar):
    ar = ar - 200
    return ar

uj = akcio(ar)
akcio(uj)
vegso = akcio(uj)
```
:::

```python starter=pb-hatokor
ar = "?"
uj = "?"
vegso = "?"
```

```python solves=pb-hatokor
ar = 1000
uj = 800
vegso = 600
```

:::hint for=pb-hatokor level=1
A függvény `ar` neve és a főprogram `ar` neve két külön név, akkor is, ha ugyanúgy hívják őket. A nyolcadik sorban mi történik a visszaadott értékkel?
:::

:::solution for=pb-hatokor
`ar` 1000, `uj` 800, `vegso` 600.

A függvény a saját `ar` nevét állítja át, a főprogramét nem. A nyolcadik sor hívása kiszámolja a 600-at, de senki nem teszi el, ezért nyom nélkül eltűnik, és az `uj` 800 marad. A kilencedik sor ugyanabból a 800-ból indul.
:::

## Alapértékek és kulcsszavas argumentumok

A küszöbök szerverenként eltérhetnek, de a legtöbbször 80 és 90 a jó. Az [[alapértelmezett érték]] pont erre való: a hívónak csak azt kell megadnia, ami eltér a szokásostól.

```python id=ex8 level=2
def allapot(szazalek, figyelmeztetes=80, kritikus=90):
    """Egy foglaltsági százalék állapota a két küszöb alapján."""
    if szazalek >= kritikus:
        return "KRITIKUS"
    if szazalek >= figyelmeztetes:
        return "FIGYELEM"
    return "OK"

print(allapot(85))
print(allapot(85, 70, 85))
print(allapot(92, kritikus=95))
print(allapot(75, kritikus=85, figyelmeztetes=60))
```

```output for=ex8
FIGYELEM
KRITIKUS
FIGYELEM
FIGYELEM
```

:::explain for=ex8
- L1: Az első paraméter kötelező, a másik kettőnek alapértéke van.
- L3-7: A döntés ugyanaz, mint előbb, de a küszöbök már nem beírt számok, hanem paraméterek.
- L10: Sorrendben megadva: figyelmeztetés 70-től, kritikus 85-től.
- L11: Kulcsszóval csak a `kritikus` változik, a figyelmeztetés marad 80. A 92 így csak `FIGYELEM`.
- L12: Kulcsszóval a sorrend is szabad.
:::

:::concept id=fo-alapertek covers="default-args" title="Alapértelmezett paraméterek"
**Milyen problémát old meg?** Egy függvénynek sok beállítása lehet, de a legtöbb híváskor ugyanazok az értékek kellenek. Alapérték nélkül minden hívásban mindet fel kellene sorolni, vagy több, majdnem egyforma függvényt kellene írni.

**Hogyan működik?** A `paraméter=érték` alak a definícióban alapértéket ad. Ha a hívás nem adja meg az argumentumot, a paraméter ezt kapja. Az argumentumok sorrendben vagy névvel (`kritikus=95`) adhatók meg; a névvel megadottak a sorrendben megadottak után jönnek. Az alapértékes paraméterek a definícióban a kötelezők után állnak.

**Miről ismered fel?** A hívások nagy részében ugyanazt az értéket írnád be újra. Vagy egy meglévő függvénynek új beállítás kell, de a régi hívásokat nem akarod átírni: az új paraméter alapértéke legyen az, ahogy eddig működött.

**Mire figyelj?** A Python az alapértéket egyszer számolja ki, a definíció végrehajtásakor, nem minden hívásnál. Számnál, szövegnél és `None`-nál ez nem okoz gondot. A módosítható értékeknél (listák, [6. fejezet](chapter:P6)) viszont igen, ezért ott `None` az alapérték.
:::

:::claim id=c-default
Ha egy paraméternek alapértéke van, a hívásból elhagyható, és ilyenkor az alapérték kerül a helyére. Az alapérték kifejezését a Python egyszer, a függvény definiálásakor értékeli ki.
:::

:::claim id=c-kwarg
A függvényhívásban a kulcsszavas argumentumoknak a pozíció szerint megadott argumentumok után kell állniuk.
:::

:::exercise id=pb-vonal objective=o3 kind=program ladder=try check=pb_vonal
**Elválasztó vonal.** Írj egy `vonal` függvényt, amely egy vonalat ad vissza szövegként. A hossza szokásosan 20, a jele szokásosan `-`. A hívó mindkettőt megváltoztathatja, és bármelyiket elhagyhatja.
:::

```python starter=pb-vonal
print(vonal())
print(vonal(5))
print(vonal(jel="="))
print(vonal(8, "*"))
```

```python solves=pb-vonal
def vonal(hossz=20, jel="-"):
    return jel * hossz


print(vonal())
print(vonal(5))
print(vonal(jel="="))
print(vonal(8, "*"))
```

:::hint for=pb-vonal level=1
A négy hívásból kiolvasható a definíció: melyik paraméter jön elsőként, és mi a második neve? Egy szöveget a `*` ismétel, ahogy az [1. fejezetben](chapter:P1).
:::

:::solution for=pb-vonal
Az első sor a lényeg: `def vonal(hossz=20, jel="-"):`.

A sorrendet a `vonal(5)` dönti el, az öt a hossz. A `jel` nevet a harmadik hívás írja elő: kulcsszavas argumentumnál a paraméter neve is a függvény használatához tartozik, ezért ha később átnevezed, a hívások elromlanak.
:::

:::exercise id=pb-egyezik objective="o1 o3" kind=program ladder=try recalls="P3.o1" check=pb_egyezik
**Ugyanazt mérik?** Két hőmérő ugyanabban a teremben lóg, de tizedfoknyi eltérés mindig van köztük. Írj egy `egyezik(a, b, tures=0.5)` függvényt, amely `True` értéket ad, ha a két mérés eltérése kisebb a tűrésnél, különben `False`-t. Mindegy, melyik mutat többet. Pontosabb műszereknél a hívó szigorúbb tűrést is megadhat.
:::

```python starter=pb-egyezik
print(egyezik(21.4, 21.6))
print(egyezik(21.6, 21.4))
print(egyezik(19.0, 24.0))
print(egyezik(21.4, 21.6, tures=0.1))
```

```python solves=pb-egyezik
def egyezik(a, b, tures=0.5):
    return abs(a - b) < tures


print(egyezik(21.4, 21.6))
print(egyezik(21.6, 21.4))
print(egyezik(19.0, 24.0))
print(egyezik(21.4, 21.6, tures=0.1))
```

:::hint for=pb-egyezik level=1
A harmadik hívásban 19 − 24 = −5, és a −5 kisebb 0,5-nél. Mi hiányzik? Ugyanezzel a gonddal a [3. fejezet](chapter:P3) foglaltságot összehasonlító próbája is találkozott.
:::

:::solution for=pb-egyezik
Az eltérés nagysága számít, az előjele nem: `abs(a - b)`. Az `==` itt soha nem jó kérdés, mert két tört szám szinte mindig különbözik egy kicsit.

Nem kell hozzá `if`. Az összehasonlítás maga is `True` vagy `False`, ezért rögtön vissza lehet adni. Az `if … return True`, `else … return False` ugyanazt mondja négy sorban.
:::

## Akárhány argumentum

A `print` akárhány értéket elfogad. Saját függvénynél ezt egy csillag jelzi a paraméter előtt: a `*szazalekok` minden további argumentumot összegyűjt, és egy `for` végig tud menni rajtuk.

```python id=ex9 level=2
def legtelibb(*szazalekok):
    """A legnagyobb foglaltság, vagy None, ha nem kapott értéket."""
    eddigi = None
    for ertek in szazalekok:
        if eddigi is None or ertek > eddigi:
            eddigi = ertek
    return eddigi

print(legtelibb(73, 91, 40))
print(legtelibb(55))
print(legtelibb())
```

```output for=ex9
91
55
None
```

:::explain for=ex9
- L1: A csillag miatt a függvény akárhány argumentummal hívható.
- L3: Még nincs legnagyobb: `None`. Ha 0-ról indulna, argumentum nélkül 0-t adna, mintha volna egy üres lemez.
- L5: Az első értéknél az `eddigi is None` igaz, és a rövidzár miatt a `>` ki sem értékelődik. Utána a szokásos összehasonlítás dönt.
- L7: Az eredmény a ciklus után jön, a `for`-ral egy szinten.
:::

:::trace id=kt-legtelibb for=ex9 watch="ertek, eddigi" line=5
**Mit lát a feltétel?** Az `if` sort nézzük, mindhárom hívásban, egymás után. Mennyi a két változó abban a pillanatban, amikor a program a kérdést felteszi, tehát még mielőtt az `eddigi` megváltozna? Két dologra figyelj: mi történik az `eddigi` értékével, amikor új hívás kezdődik, és hányszor fut le a sor a harmadik, üres hívásnál.
:::

:::concept id=fo-csillag covers="star-args" title="Változó számú argumentum: *args"
**Milyen problémát old meg?** Van, amikor a függvény írásakor nem tudod, hány értéket kap: két lemez, tíz lemez, egy naplósor négy mezője. A csillagos paraméterrel nem kell mindegyik esetre külön függvény.

**Hogyan működik?** A definícióban a `*nev` a többi paraméter után az összes megmaradt, pozíció szerinti argumentumot egyetlen, sorban bejárható csomagban adja át. Ennek a csomagnak a típusa `tuple`, erről a [6. fejezet](chapter:P6) szól. A `**nev` ugyanezt teszi a kulcsszavas argumentumokkal; ahhoz a [7. fejezet](chapter:P7) szótára kell.

**Miről ismered fel?** A hívó dolga, hogy kettő vagy húsz értéket ad: összeg, legnagyobb, kiírás. Mások kódjában gyakran `*args` néven látod. Ha viszont tudod, hogy pontosan két érték kell, két rendes paraméter a jobb.

**Mire figyelj?** Gondold végig, mi történjen nulla argumentumnál. Két rendes paraméternél a hiányzót a Python jelzi; a csillagosnál neked kell.
:::

:::claim id=c-star
A `*azonosító` alakú paraméter egy tuple-t kap, amely a fölös pozíció szerinti argumentumokat tartalmazza; ha nincs ilyen, a tuple üres.
:::

## Kész függvények: modulok és import

Nem mindent kell megírnod. A Python [[standard könyvtár]]a több száz kész [[modul]]t tartalmaz, amelyek a Pythonnal együtt települnek. Egy modul függvényeit az `import` után, a modul nevével és egy ponttal éred el.

```python id=ex10 level=2 vary="szabad:20:200:5, mag:1:60:1"
import math
import random

szabad = 135
naponta = 20
print("Pontosan:", szabad / naponta)
print("Lefelé:", math.floor(szabad / naponta))
print("Felfelé:", math.ceil(szabad / naponta))

mag = 42
random.seed(mag)
print("Véletlen:", random.randint(1, 100), random.randint(1, 100))
random.seed(mag)
print("Ugyanaz:", random.randint(1, 100), random.randint(1, 100))
```

```output for=ex10
Pontosan: 6.75
Lefelé: 6
Felfelé: 7
Véletlen: 82 15
Ugyanaz: 82 15
```

:::explain for=ex10
- L1-2: Két modul betöltése. Ettől a sortól él a `math` és a `random` név.
- L7: A `floor` lefelé kerekít: 6 nap múlva még van hely.
- L8: A `ceil` felfelé: a 7. napon megtelik. Ha a megkezdett nap is számít, ez kell.
- L11: A `seed` (mag) rögzíti, honnan induljon a véletlenszám-sorozat.
- L12: Két szám 1 és 100 között; a `randint` mindkét határt visszaadhatja, nem úgy, mint a `range`.
- L13-14: Ugyanaz a mag, ugyanaz a két szám. Válassz másik magot: a számok változnak, de a két sor akkor is egyforma marad.
:::

:::concept id=fo-import covers="import mod:math mod:random" title="Modulok: import, math, random"
**Milyen problémát old meg?** A gyakori feladatokat (kerekítés, véletlenszám, dátum, fájl, hálózat) mások már megírták és kipróbálták. A modulok miatt ezeket nem kell újra megírni, és csak az kerül a programodba, amit kérsz.

**Hogyan működik?** Az `import math` betölti a modult, és létrehozza a `math` nevet. A tartalmát ponttal éred el: `math.ceil(6.75)`, `math.pi`. A `from math import ceil` csak a `ceil` nevet hozza létre, így a modul neve nélkül hívható. Az importok a program elején állnak.

**Miről ismered fel?** A feladat olyan általános, hogy valaki biztosan megoldotta már: felfelé kerekítés, gyökvonás, dobókocka, dátum. Mielőtt sajátot írsz, nézz utána. A `math`-ból leggyakrabban a `ceil`, a `floor` és a `sqrt` kell, a `random`-ból a `randint(a, b)`, a `choice(szöveg)` és az `uniform(a, b)`. A `help(math.ceil)` leírja, mit tud egy függvény.

**Mire figyelj?** Ne nevezd el a saját fájlodat `random.py`-nak vagy `math.py`-nak: az `import random` ilyenkor a te fájlodat találhatja meg. A `random` nem való jelszóhoz vagy hozzáférési kulcshoz, mert a sorozata kiszámítható; arra a `secrets` modul készült. Saját modult a [34. fejezetben](chapter:P12a) írsz.
:::

:::claim id=c-import
Az `import` megkeresi és szükség esetén betölti a modult, majd egy nevet hoz létre hozzá abban a hatókörben, ahol az utasítás áll.
:::

:::claim id=c-ceil
A `math.ceil(x)` a legkisebb olyan egész számot adja, amely nagyobb vagy egyenlő `x`-szel.
:::

:::claim id=c-seed
A `random` modulnál ugyanazzal a maggal a számsorozat futásról futásra megismételhető, amíg nem fut egyszerre több szál. A modul álvéletlen generátorai biztonsági célra nem használhatók.
:::

:::exercise id=pb-satrak objective="o3 o5" kind=program ladder=try check=pb_satrak
**Hány sátor kell?** Írj egy `satrak(letszam, ferohely=4)` függvényt, amely visszaadja, hány sátrat kell vinni, hogy mindenkinek jusson hely. 9 főnek három négyszemélyes sátor kell, 8 főnek kettő.
:::

```python starter=pb-satrak
print(satrak(9))
print(satrak(8))
print(satrak(9, ferohely=6))
```

```python solves=pb-satrak
import math


def satrak(letszam, ferohely=4):
    return math.ceil(letszam / ferohely)


print(satrak(9))
print(satrak(8))
print(satrak(9, ferohely=6))
```

:::hint for=pb-satrak level=1
Számold ki a 9 / 4 és a 8 / 4 értékét. Melyik irányba kell kerekíteni, hogy senki ne maradjon kint? A `math` modult előbb be kell tölteni.
:::

:::solution for=pb-satrak
A 9 / 4 = 2,25, és mivel fél sátrat nem lehet vinni, felfelé kell kerekíteni: `math.ceil`. A 8 / 4 pontosan 2, azt a `ceil` nem emeli tovább.

A `letszam // ferohely + 1` a 9-re jó, a 8-ra viszont eggyel több sátrat ad. Kerekítésnél mindig próbáld ki azt az esetet is, amikor pont kijön.
:::

## Egy nagy feladat felbontása

Az eddigi feladatok megmondták, milyen függvényt írj. Egy valódi feladat nem mondja meg:

> Egy kirándulásra kisbuszokat bérelnek. Egy buszba 8 utas fér, a bérlése 45 000 Ft, és a költséget egyenlően osztják el. Írjuk ki, hány busz kell, és mennyit fizet egy utas.

**1. Mondd ki, milyen kérdésekre kell választ adni.** Hány busz kell? Mennyi jut egy utasra? Hogyan nézzen ki a kiírt sor? Három kérdés, három függvény. Ha egy kérdésben „és” van, bontsd tovább.

**2. Mindegyikhez írd le, mit kap, és mit ad vissza.** Konkrét számokkal, mert ezek lesznek a próbáid:

| Függvény | Mit kap? | Mit ad vissza? | Példa |
| --- | --- | --- | --- |
| `buszok` | az utasok száma | egész szám | 20 → 3 |
| `fejenkent` | a buszok és az utasok száma | forint | 3, 20 → 6750 |
| `osszegzes` | mindhárom szám | egy kész sor | 20, 3, 6750 → szöveg |

:::figure id=f-felbontas src=felbontas.svg alt="Felül a főprogram kerete: utasok = 20. Alatta három függvény kerete egymás mellett: buszok, fejenkent, osszegzes. Mindegyikhez lefelé mutató kék nyíl viszi az argumentumokat, és felfelé mutató zöld nyíl hozza vissza az eredményt. buszok: be 20, vissza 3. fejenkent: be 3 és 20, vissza 6750. osszegzes: be 20, 3 és 6750, vissza egy kész sor. A három függvény között nincs nyíl. Alul: a függvények nem egymásnak adják az adatot, hanem a főprogramnak, és a főprogram adja tovább."
Az adatok útja. A függvények nem tudnak egymásról: a főprogram kapja meg az egyik eredményét, és ő adja oda a következőnek.
:::

**3. Írd meg előbb a főprogramot, mintha a függvények már kész volnának.** Hogy lefusson, a függvények egyelőre egy beírt értéket adnak vissza:

```python id=ex15 level=3
def buszok(utasok):
    return 3

def fejenkent(busz_db, utasok):
    return 6750

def osszegzes(utasok, busz_db, ar):
    return f"{utasok} utas, {busz_db} busz, fejenként {ar} Ft"

utasok = 20
busz_db = buszok(utasok)
ar = fejenkent(busz_db, utasok)
print(osszegzes(utasok, busz_db, ar))
```

```output for=ex15
20 utas, 3 busz, fejenként 6750 Ft
```

:::explain for=ex15
- L1-5: A két számoló függvény még csal: mindig a példában kiszámolt értéket adja. A nevük, a paramétereik és az eredményük típusa viszont már végleges.
- L10-13: A főprogram elkészült. Úgy olvasható, mint a terv, és rögtön látszik, ha egy függvény nem kap meg valamit, amire szüksége van.
:::

A program fut, és a felépítés már jó. Most egyenként kicserélheted a beírt értékeket valódi számításra, és minden csere után futtathatod.

**4. Töltsd ki a függvényeket, egyesével.** Mindegyik kicsi, és a táblázatból tudod, milyen eredményt vársz:

```python id=ex16 level=3 vary="utasok:1:60:1"
import math

def buszok(utasok, ferohely=8):
    """Hány busz kell, hogy minden utas leüljön."""
    return math.ceil(utasok / ferohely)

def fejenkent(busz_db, utasok, busz_ara=45000):
    """Egy utas költsége, egész forintra kerekítve."""
    return round(busz_db * busz_ara / utasok)

def osszegzes(utasok, busz_db, ar):
    """A szervezőnek szóló sor."""
    return f"{utasok} utas, {busz_db} busz, fejenként {ar} Ft"

utasok = 20
busz_db = buszok(utasok)
ar = fejenkent(busz_db, utasok)
print(osszegzes(utasok, busz_db, ar))
```

```output for=ex16
20 utas, 3 busz, fejenként 6750 Ft
```

:::explain for=ex16
- L3-5: A férőhely alapértéket kapott, így a főprogramhoz nem kellett nyúlni, de egy nagyobb busszal is használható.
- L7-9: Ez a függvény nem számolja ki újra a buszokat, hanem megkapja. Így a két számítás külön is ellenőrizhető.
- L15-18: Ugyanaz a négy sor, mint az előbb. Állítsd az utasok számát 24-ről 25-re, és nézd meg, mi történik az árral.
:::

**Ha ötleted sincs, hogyan kezdd,** írd meg az egészet függvény nélkül, egyetlen konkrét esetre. Utána menj végig rajta, és minden rész fölé írd oda egy mondatban, mire válaszol. A mondatokból lesznek a függvények nevei. Tapasztalt programozók is gyakran így haladnak: előbb működjön, aztán legyen szép.

**Honnan tudod, hogy jó a felbontás?** Három kérdés segít. Ki tudod próbálni a függvényt egyetlen hívással, bemenet nélkül? A nevéből kiderül, mit ad vissza? Ha megváltozik egy szabály, egy helyen kell javítani?

:::exercise id=pb-mozi objective=o4 kind=design ladder=try check=pb_mozi
**Mit adjon vissza?** Egy mozi pénztárprogramjához öt függvényt tervezel. Program még nincs. Írd mindegyikhez, mit ad vissza: `"szám"`, `"szöveg"`, `"igaz-hamis"`, `"szám vagy None"` vagy `"semmi"`.
:::

```python starter=pb-mozi
van_szabad_hely = "?"      # eldönti, eladható-e még jegy
jegy_ara = "?"             # kiszámolja egy jegy árát a kedvezményekkel
jegy_felirata = "?"        # összeállítja, mi kerüljön a jegyre
szomszedos_helyek = "?"    # megkeresi az első sort, ahol két hely egymás mellett szabad
osszesito_kiirasa = "?"    # a nap végén a képernyőre írja a bevételt
```

```python solves=pb-mozi
van_szabad_hely = "igaz-hamis"
jegy_ara = "szám"
jegy_felirata = "szöveg"
szomszedos_helyek = "szám vagy None"
osszesito_kiirasa = "semmi"
```

:::hint for=pb-mozi level=1
Képzeld el, hogy te vagy a főprogram, és megkérdezed a függvényt. Milyen választ vársz? Van olyan kérdés, amelyre néha nincs válasz?
:::

:::solution for=pb-mozi
Az eldöntés `True` vagy `False`, az ár szám, a felirat szöveg. A sor száma szám, de telt háznál nincs ilyen sor, ezért `None` is lehet. Az utolsó függvény csak kiír.

A jegy felirata a tanulságos. Csábító, hogy a függvény rögtön ki is írja, de akkor csak a képernyőre jó. Ha szövegként adja vissza, ugyanaz a függvény a nyomtatónak és az e-mailnek is megfelel.
:::

## A gyakorlatban

:::practice id=pr-szoras kind=sysadmin
**Szétszórt újrapróbálás.** A [4. fejezet](chapter:P4) programja egyre hosszabb várakozással próbálkozott újra. Ha viszont száz kliens egyszerre veszti el a kapcsolatot, mind a száz ugyanazokban a pillanatokban próbálkozik, és a kiszolgáló lökésekben kapja a terhelést. Ezért a várakozáshoz véletlen szórást adnak (jitter): mindenki egy véletlen időpontot választ a felső határig. A számítás most függvénybe kerül, az alapértékei pedig a szokásos beállítások.
:::

```python id=ex11 level=3
import random

def varakozas(kiserlet, alap=2, plafon=60):
    """Véletlen várakozás (mp) az adott sorszámú újrapróbálás előtt."""
    felso = alap ** kiserlet
    if felso > plafon:
        felso = plafon
    return random.uniform(0, felso)

random.seed(7)
for kliens in range(1, 4):
    print(f"{kliens}. kliens:", end="")
    for kiserlet in range(1, 6):
        print(f"{varakozas(kiserlet):6.1f}", end="")
    print()
```

```output for=ex11
1. kliens:   0.6   0.6   5.2   1.2  17.1
2. kliens:   0.7   0.2   4.1   0.6  13.9
3. kliens:   0.1   0.4   3.4  13.2   4.0
```

:::explain for=ex11
- L3-4: Az alapnak és a plafonnak szokásos értéke van. A mértékegység a leírásban szerepel, különben a hívó csak találgatna.
- L5-7: A felső határ duplázódik: 2, 4, 8, 16, 32, és a plafonnál megállna.
- L8: Egy véletlen tört szám 0 és a felső határ között.
- L10: A rögzített mag csak azért kell, hogy a példa mindig ugyanazt írja ki. Éles programban ezt a sort elhagyod.
- L11-15: Három kliens egy-egy sorban, öt-öt próbálkozással. Az idők eltérnek, a terhelés szétterül.
:::

:::practice id=pr-sla kind=enterprise
**Mennyi kiesés fér bele a vállalt rendelkezésre állásba?** Egy szolgáltatási szerződés (SLA) 99,9%-os rendelkezésre állást ír elő. Ez jól hangzik, de az üzemeltetőnek az a kérdés, hány perc leállás fér bele. A számítás egyszerű, viszont minden szerződésnél más százalékkal és más időszakkal kell: ez egy függvény.
:::

```python id=ex12 level=3
def kieses_perc(szazalek, napok=30):
    """A megengedett kiesés percben, adott rendelkezésre állásnál."""
    return napok * 24 * 60 * (100 - szazalek) / 100

print(f"99%    havonta: {kieses_perc(99):7.1f} perc")
print(f"99,9%  havonta: {kieses_perc(99.9):7.1f} perc")
print(f"99,99% havonta: {kieses_perc(99.99):7.1f} perc")
print(f"99,9%  évente:  {kieses_perc(99.9, napok=365):7.1f} perc")
```

```output for=ex12
99%    havonta:   432.0 perc
99,9%  havonta:    43.2 perc
99,99% havonta:     4.3 perc
99,9%  évente:    525.6 perc
```

:::explain for=ex12
- L1: A százalék kötelező, az időszak alapból 30 nap.
- L3: Balról jobbra: napokból órák, órákból percek, és ebből annyi rész, amennyi a 100%-ból hiányzik.
- L6: Háromnegyed óra sincs az egész hónapra.
- L7: Még egy kilences, és alig négy perc marad. Ennyi idő alatt kézzel nem lehet hibát elhárítani.
- L8: Éves időszakra kulcsszóval: közel kilenc óra.
:::

:::alternatives id=alt-fuggveny
| Megoldás | Példa | Előny | Hátrány | Mikor válaszd |
| --- | --- | --- | --- | --- |
| Lemásolt kód | négy bekérő ciklus | nem kell hozzá semmi új | minden javítás minden példányban kell | soha, ha háromnál többször kell |
| Ciklus | `for ... in range(4):` | egy helyen van a kód | csak egymás utáni ismétlésre jó | ha az ismétlések egymást követik |
| Függvény visszatérési értékkel | `allapot(85)` | önállóan kipróbálható, bárhol használható | a hívónak kezdenie kell valamit az eredménnyel | számítás, döntés, bekérés |
| Függvény, amely globálist módosít | `global riasztasok` | rövid hívás | rejtett hatás, nehéz hibakeresés | ritkán, kis szkriptben |
| Kész függvény modulból | `math.ceil(x)` | kipróbált, dokumentált | meg kell keresni és elolvasni | előbb mindig nézd meg, van-e ilyen |
:::

:::misconception id=m-print-return
**Tévhit:** Ha a függvény kiírja az eredményt, akkor vissza is adta. **Valójában:** a `print` csak a képernyőre ír, a hívás értéke `None`. **Miért fontos:** az `osszeg = szamol(...)` sor után az `osszeg` `None`, és a hiba csak később jön elő, egy látszólag független számításnál.
:::

:::misconception id=m-parameter-kulso
**Tévhit:** Ha a függvény új értéket ad a paraméterének, a hívó változója is megváltozik. **Valójában:** a paraméter helyi név, az új értékadás csak ezt a nevet állítja át. **Miért fontos:** ha a hívónak kell az új érték, vissza kell adni, és a hívásnál el kell tenni: `x = novel(x)`.
:::

:::misconception id=m-definicio-fut
**Tévhit:** A `def` után a függvény lefut. **Valójában:** a definíció csak létrehozza a függvényt, a törzs a híváskor fut le. **Miért fontos:** ha a hívás kimarad, a program hibaüzenet nélkül nem csinál semmit. A zárójel nélkül leírt függvénynév sem hívás.
:::

:::misconception id=m-return-ciklus
**Tévhit:** A ciklusba tett `return` minden körben visszaad egy értéket. **Valójában:** az első `return` az egész függvényt befejezi, a ciklussal együtt. **Miért fontos:** az egy szinttel beljebb csúszott `return` miatt a függvény csak az első elemet nézi meg, és hibaüzenet nélkül rossz eredményt ad.
:::

## Feladatok

:::worked id=mo-bekeres
**A feladat** Egy telepítő szkript két számot kér: egy portot (1 és 65535 között) és a próbálkozások számát (legfeljebb 10). A felhasználó elgépelhet, ezért mindkettőt addig kell kérni, amíg jó nem lesz. Írj egy függvényt, amely ezt elvégzi, és mindkét helyen használható. Bemenet: a kérdés és a határok. Eredmény: egy érvényes egész szám.

**Terv** Előbb azt döntjük el, mi közös és mi változik. Közös: a kérdezés, a vizsgálat, az újrakérdezés. Változik: a kérdés szövege, a legkisebb és a legnagyobb megengedett érték. Ami változik, abból paraméter lesz. A legkisebb érték szokásosan 0. Felső határ nem mindig van, ezért annak `None` az alapértéke. A függvény `while True:` ciklusban kérdez, és amint jó számot kap, `return`-nel kilép: ez egyszerre fejezi be a ciklust és a függvényt.

**Megvalósítás** Az első próbálkozás jónak látszik, a szám át is alakul:

```python runnable=false
def egesz_bekeres(kerdes):
    szoveg = input(kerdes).strip()
    if szoveg.isdecimal():
        ertek = int(szoveg)

port = egesz_bekeres("Port: ")
print("A következő port:", port + 1)
```

A 8080 beírása után mégis ez jön: `TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'`. A hiba az utolsó sorban jelentkezik, az oka azonban a függvényben van: az `ertek` helyi változó, a függvény végén eltűnik, és `return` híján a hívás értéke `None`. Ráadásul rossz bemenetnél nem kérdez újra. A kész változat:

```python id=ex13 level=3
def egesz_bekeres(kerdes, minimum=0, maximum=None):
    """Addig kérdez, amíg a határok közé eső egész számot nem kap."""
    while True:
        szoveg = input(kerdes).strip()
        if not szoveg.isdecimal():
            print("  Nem negatív egész számot adj meg.")
            continue
        ertek = int(szoveg)
        if ertek < minimum:
            print(f"  Legalább {minimum} legyen.")
        elif maximum is not None and ertek > maximum:
            print(f"  Legfeljebb {maximum} legyen.")
        else:
            return ertek

port = egesz_bekeres("Port: ", 1, 65535)
probak = egesz_bekeres("Próbálkozások: ", maximum=10)
print()
print(f"Port: {port}, próbálkozások: {probak}")
```

```stdin for=ex13
nyolcvan
70000
8080
25
3
```

```output for=ex13
Port:   Nem negatív egész számot adj meg.
Port:   Legfeljebb 65535 legyen.
Port: Próbálkozások:   Legfeljebb 10 legyen.
Próbálkozások: 
Port: 8080, próbálkozások: 3
```

**Ellenőrzés** A próbabemenet minden ágon végigmegy: a `nyolcvan` nem szám, a 70000 túl nagy, a 8080 jó; a második kérdésnél a 25 túl sok, a 3 jó.

A határokat kézzel nézzük meg. A 65535 még jó, mert a feltétel `ertek > maximum`. A 0 portnak nem jó, próbálkozásnak igen, mert ott a `minimum` alapértéke érvényes.

A `maximum is not None` elsőre fölöslegesnek látszik. Vedd ki, és hívd meg a függvényt felső határ nélkül: az `ertek > None` `TypeError` hibát ad. A vizsgálattal együtt a Python az összehasonlításig el sem jut, mert az `and` bal oldala már hamis.

Három dolog, amely más feladatnál is előjön:

- ami két hasonló helyen eltér, abból lesz a paraméter;
- a függvény visszaadja az eredményt, a hívó pedig elteszi;
- ha `NoneType` szerepel a hibaüzenetben, keresd a hiányzó `return`-t.
:::

:::explain for=ex13
- L1: Alul 0 a szokásos határ, felül alapból nincs korlát.
- L3: A ciklusból csak a `return` vezet ki.
- L5-7: Ha nem csak számjegyekből áll (a mínuszjel sem számjegy), üzenet, és újra a kérdés.
- L11: A felső határt csak akkor vizsgáljuk, ha van.
- L13-14: Minden rendben: a `return` a ciklust és a függvényt is befejezi.
- L16-17: Két használat. Az elsőnél sorrendben adtuk meg a határokat, a másodiknál csak a felsőt, névvel.
:::

:::exercise id=gy-lemezsor objective="o1 o3" kind=program ladder=guided check=gy_lemezsor
**Egy lemez állapotsora.** Írj két függvényt egy napi jelentéshez. Az egyik kiszámolja a foglaltságot, a másik kész sort állít össze belőle. A lépések:

1. A `foglaltsag(foglalt, meret)` adja vissza a foglaltságot százalékban. Ha a `meret` 0, nincs mit számolni: adjon vissza `None`-t.
2. A `lemezsor(nev, foglalt, meret, kuszob=90)` hívja meg a `foglaltsag` függvényt, és az eredményt tegye változóba.
3. Ha az eredmény `None`, a sor ez legyen: `/mnt/usb: nincs adat`.
4. Különben egy tizedesjeggyel: `/var: 73.0%`. Ha a foglaltság eléri a küszöböt, kerüljön a végére ez: `/var: 95.0% RIASZTÁS`.
5. A `lemezsor` **visszaadja** a szöveget, a kiírás a program végén lévő három `print` dolga.

Figyelj az üres lemezre: a 0%-os foglaltság érvényes adat, nem hiányzó. Az ellenőrzés más értékekkel is meghívja a függvényeidet.
:::

```python starter=gy-lemezsor
# 1. A foglaltság százalékban, vagy None.
def foglaltsag(foglalt, meret):
    return None


# 2-5. A kész sor.
def lemezsor(nev, foglalt, meret, kuszob=90):
    return f"{nev}: "


print(lemezsor("/", 365, 500))
print(lemezsor("/var", 95, 100))
print(lemezsor("/mnt/usb", 0, 0))
```

```python solves=gy-lemezsor
def foglaltsag(foglalt, meret):
    """A foglaltság százalékban, vagy None, ha a méret 0."""
    if meret == 0:
        return None
    return foglalt / meret * 100


def lemezsor(nev, foglalt, meret, kuszob=90):
    """Egy lemez állapotsora a jelentéshez."""
    szazalek = foglaltsag(foglalt, meret)
    if szazalek is None:
        return f"{nev}: nincs adat"
    if szazalek >= kuszob:
        return f"{nev}: {szazalek:.1f}% RIASZTÁS"
    return f"{nev}: {szazalek:.1f}%"


print(lemezsor("/", 365, 500))
print(lemezsor("/var", 95, 100))
print(lemezsor("/mnt/usb", 0, 0))
```

:::hint for=gy-lemezsor level=1
Kezdd a `foglaltsag` függvénnyel, és próbáld ki külön: `print(foglaltsag(365, 500))`. A nulla méretet az osztás előtt kell kiszűrni. A `lemezsor` három esete három egymás utáni `return` lehet, ahogy az `allapot` függvényben.
:::

:::hint for=gy-lemezsor level=2
A `lemezsor` első sora: `szazalek = foglaltsag(foglalt, meret)`. Utána `if szazalek is None:` és a „nincs adat” sor, majd `if szazalek >= kuszob:` a RIASZTÁS végű sorral, végül `return f"{nev}: {szazalek:.1f}%"`.
:::

:::solution for=gy-lemezsor
A `foglaltsag` egyetlen dologért felel: százalékot ad, vagy jelzi, hogy nincs. A `lemezsor` erre épít, és három kijárata van. A sorrend számít: a `None` vizsgálata jön előbb, mert a `None >= 90` `TypeError` hibát adna.

Tipikus hibák, és amiről felismered őket:

- `if not szazalek:` áll az `is None` helyett: a frissen formázott, 0%-os lemezre is „nincs adat” jelenik meg;
- `print` van a `return` helyén: minden sor után megjelenik egy `None` is, mert a külső `print` azt írja ki;
- `>` a `>=` helyett: a pontosan 90%-os lemez nem riaszt;
- a függvényben beírt 90 szerepel a `kuszob` helyett: akármit ad meg a hívó, nem változik semmi.
:::

:::exercise id=gy-leltar objective="o1 o2" kind=debug ladder=independent check=gy_leltar
**Leltári szám ellenőrzése.** Egy cégnél a leltári szám akkor érvényes, ha legalább 8 karakteres, és legalább 4 számjegy van benne. Az alábbi program két számot vizsgál. A `NB-12` valóban érvénytelen, a `NB-2026-0042` viszont érvényes volna, a program mégis `False`-t ír ki rá. Két hiba van, mindkettő a függvényekben. Keresd meg és javítsd őket; a függvények neve és paraméterei maradjanak. Az egyik hibát csak akkor veszed észre, ha a függvényeket külön is kipróbálod.
:::

```python starter=gy-leltar
kod = "NB-12"


def szamjegyek(szoveg):
    darab = 0
    for karakter in szoveg:
        if karakter.isdecimal():
            darab += 1
        return darab


def ervenyes(szoveg, min_hossz=8):
    if len(kod) < min_hossz:
        return False
    return szamjegyek(szoveg) >= 4


print(kod, ervenyes(kod))
print("NB-2026-0042", ervenyes("NB-2026-0042"))
```

```python solves=gy-leltar
kod = "NB-12"


def szamjegyek(szoveg):
    darab = 0
    for karakter in szoveg:
        if karakter.isdecimal():
            darab += 1
    return darab


def ervenyes(szoveg, min_hossz=8):
    if len(szoveg) < min_hossz:
        return False
    return szamjegyek(szoveg) >= 4


print(kod, ervenyes(kod))
print("NB-2026-0042", ervenyes("NB-2026-0042"))
```

:::hint for=gy-leltar level=1
Próbáld ki a kisebbik függvényt egyedül: `print(szamjegyek("NB-2026-0042"))`. Mennyit kellene kapnod, és mennyit kapsz? Aztán az `ervenyes` függvénynél nézd meg, melyik nevek jönnek a paraméterből, és melyik nem.
:::

:::hint for=gy-leltar level=2
A `return darab` a ciklusmagban áll, ezért az első karakter után véget ér a függvény: egy szinttel kijjebb kell húzni. Az `ervenyes` a `len(kod)`-ot nézi, vagyis mindig a globális `NB-12` hosszát, akármit kap a `szoveg` paraméterben.
:::

:::solution for=gy-leltar
A `NB-2026-0042` eredménye `False`, pedig igaz volna. Két függvény dolgozik rajta, ezért külön kérdezzük meg őket.

**Jó-e a számjegyek száma?** A `szamjegyek("NB-2026-0042")` 8 helyett 0-t ad. A `return darab` a `for` belsejében áll, ezért már az első karakter (`N`) után visszatér. A javítás: a `return` a `for`-ral egy szintre kerül.

A program ezután is `False`-t ír ki, tehát van még valami.

**Jó-e a hossz vizsgálata?** Az `ervenyes` a `len(kod)` értékét nézi. A `kod` a globális `NB-12`, amely 5 karakter. A függvény nem azt a szöveget vizsgálja, amelyet kapott. A javítás: `len(szoveg)`.

A globális nevet olvasó függvény az első próbán jól működhet, ha véletlenül éppen azzal a változóval hívod meg. Ezért érdemes egy függvényt legalább két különböző argumentummal kipróbálni. Az is látszik, miért jó a kis függvény: a két hibát külön-külön lehetett megtalálni.
:::

:::exercise id=gy-monogram objective="o1 o4" kind=program ladder=independent recalls="P2.o4 P4.o4" check=gy_monogram
**Monogram.** Egy iratkezelő a dokumentumok sarkába az ügyintéző monogramját nyomtatja. Írj egy `monogram(nev)` függvényt, amely a név minden tagjának a kezdőbetűjét adja vissza nagybetűvel, ponttal, szóközzel elválasztva:

- `Kovács Anna` → `K. A.`
- `szabó márton dávid` → `S. M. D.`; a kétjegyű `sz`-ből is csak az első betű kell
- a tagok közt több szóköz is lehet, és a név szélén is: ezek ne zavarják meg;
- üres névre az eredmény üres szöveg.

A nevet begépelték, tehát bármilyen hosszú és bármennyi tagból állhat. Mielőtt kódot írsz, fogalmazd meg egy mondatban: miről ismered fel egy karakterről, hogy egy tag **első** betűje?
:::

```python solves=gy-monogram
def monogram(nev):
    """A név tagjainak kezdőbetűi: 'Kovács Anna' -> 'K. A.'"""
    eredmeny = ""
    elozo = " "
    for karakter in nev:
        if elozo == " " and karakter != " ":
            eredmeny += karakter.upper() + ". "
        elozo = karakter
    return eredmeny.strip()


print(monogram("Kovács Anna"))
print(monogram("  szabó  márton dávid "))
```

```python solves=gy-monogram alt="Tagonként levágva"
def monogram(nev):
    """A név tagjainak kezdőbetűi: 'Kovács Anna' -> 'K. A.'"""
    eredmeny = ""
    nev = nev.strip()
    while nev:
        eredmeny += nev[0].upper() + ". "
        hely = nev.find(" ")
        if hely == -1:
            break
        nev = nev[hely:].strip()
    return eredmeny.strip()


print(monogram("Kovács Anna"))
print(monogram("  szabó  márton dávid "))
```

:::hint for=gy-monogram level=1
Nézd a `Kovács Anna` nevet karakterenként. A `K` és az `A` előtt valami olyan áll, ami a többi betű előtt nem. A név legelső betűje előtt nincs semmi: hogyan érheted el, hogy ez az eset is ugyanúgy viselkedjen? A bejárás és a két kör között megjegyzett érték a [4. fejezetben](chapter:P4), a szövegmetódusok a [2. fejezetben](chapter:P2) vannak.
:::

:::hint for=gy-monogram level=2
Vezess egy `elozo` változót, amely mindig az előző karaktert őrzi, és indítsd szóközről. Egy karakter akkor kezdőbetű, ha az `elozo` szóköz, ő maga pedig nem az. A kör végén az `elozo` megkapja a mostani karaktert.
:::

:::solution for=gy-monogram
A felismerés egy mondat: **kezdőbetű az, ami nem szóköz, de szóköz után áll.** Ehhez két karaktert kell egyszerre látni, a mostanit és az előzőt, a ciklus viszont mindig csak egyet ad. Az előzőt tehát meg kell jegyezni. Ha a szóközről indul, a név első betűje sem külön eset.

A `  szabó  márton` nevénél a második szóköz azért nem okoz bajt, mert a feltétel másik fele (`karakter != " "`) kizárja.

**A két megoldás összevetése.** Az első egyszer megy végig a szövegen, és egyetlen változót jegyez meg. A második a név elejéről tagokat vág le, amíg el nem fogy: közelebb van ahhoz, ahogyan kézzel csinálnád, de három helyen is kell rá figyelni, hogy ne akadjon el (a szélső szóközöknél, az utolsó tagnál és az üres névnél). A [6. fejezet](chapter:P6) `split` metódusával a tagokra bontás egyetlen hívás lesz.

Tipikus hiba, hogy az `elozo = karakter` sor az `if` ágába kerül. Ekkor az előző karakter csak kezdőbetűnél frissül, és a program a név első betűje után nem talál többet.
:::

:::exercise id=gy-riaszto objective="o3 o4" kind=modify ladder=independent follows=gy-lemezsor check=gy_riaszto
**Megváltozott a kérés: két küszöb, a régi hívások maradnak.** A lemezes jelentésedet közben más programok is használni kezdték. Ezekben ilyen hívások vannak, és egyiket sem írhatod át:

- `lemezsor("/", 365, 500)`
- `lemezsor("/", 73, 100, 70)`
- `lemezsor("/var", 92, 100, kuszob=95)`

Ezeknek pontosan ugyanazt kell adniuk, mint eddig. Az új kérés:

1. Lehessen megadni egy alacsonyabb, figyelmeztető szintet `figyelem` néven. Ha megadják, és a foglaltság eléri, de a riasztási küszöböt nem, a sor vége `FIGYELEM`. Ha nem adják meg, nincs ilyen felirat.
2. Legyen egy `riasztasok(*sorok)` függvény, amely akárhány kész sort kap, és visszaadja, hány végződik `RIASZTÁS`-ra.

Írás előtt döntsd el: hová kerül az új paraméter, és mi legyen az alapértéke, hogy a három régi hívás ne vegye észre a változást?
:::

```python solves=gy-riaszto
def foglaltsag(foglalt, meret):
    """A foglaltság százalékban, vagy None, ha a méret 0."""
    if meret == 0:
        return None
    return foglalt / meret * 100


def lemezsor(nev, foglalt, meret, kuszob=90, figyelem=None):
    """Egy lemez állapotsora; a figyelmeztető szint elhagyható."""
    szazalek = foglaltsag(foglalt, meret)
    if szazalek is None:
        return f"{nev}: nincs adat"
    if szazalek >= kuszob:
        return f"{nev}: {szazalek:.1f}% RIASZTÁS"
    if figyelem is not None and szazalek >= figyelem:
        return f"{nev}: {szazalek:.1f}% FIGYELEM"
    return f"{nev}: {szazalek:.1f}%"


def riasztasok(*sorok):
    """Hány sor végződik RIASZTÁS-ra."""
    darab = 0
    for sor in sorok:
        if sor.endswith("RIASZTÁS"):
            darab += 1
    return darab


elso = lemezsor("/", 365, 500)
masodik = lemezsor("/var", 85, 100, figyelem=80)
harmadik = lemezsor("/home", 95, 100)
print(elso)
print(masodik)
print(harmadik)
print("Riasztások:", riasztasok(elso, masodik, harmadik))
```

:::hint for=gy-riaszto level=1
Ha az új paraméter a `kuszob` elé kerül, a `lemezsor("/", 73, 100, 70)` hívásban a 70 rossz helyre jut. Az alapérték pedig jelentse azt, hogy „nem adták meg”. Melyik érték való erre?
:::

:::hint for=gy-riaszto level=2
A paraméterek sorrendje: `nev, foglalt, meret, kuszob=90, figyelem=None`. Az új feltétel a riasztás vizsgálata után jön, és előbb azt nézi, hogy a `figyelem` nem `None`. A `riasztasok` egy számláló egy `for` ciklusban.
:::

:::solution for=gy-riaszto
Az új paraméter a sor végére kerül, `None` alapértékkel. Így a régi hívások betű szerint ugyanazt jelentik, mint eddig.

Ha 80 volna az alapérték, a függvény önmagában jól működne, de a régi programok jelentéseiben egyszer csak megjelenne egy `FIGYELEM` felirat, amelyet senki nem kért. Ha pedig a `figyelem` a `kuszob` elé kerülne, a `lemezsor("/", 73, 100, 70)` hibaüzenet nélkül mást csinálna.

Ez a helyzet a gyakorlatban mindennapos: amit mások is használnak, azt úgy érdemes bővíteni, hogy aki nem kéri az újat, az ne vegye észre.
:::

:::exercise id=gy-ipv4 objective="o1 o4" kind=program ladder=transfer check=gy_ipv4
**IPv4-cím ellenőrzése.** Egy beállítófájlba kerülő IPv4-címet ellenőrizni kell. A cím négy, ponttal elválasztott számból áll, mindegyik 0 és 255 között (`192.168.0.1`). Fölösleges kezdő nulla nem lehet benne (`192.168.01.1`), mert azt egyes programok nyolcas számrendszerbeli számnak olvassák. Számjegynek csak a `0`–`9` jelek számítanak; az `isdecimal` más írások számjegyeit is elfogadja, ezért itt nem elég.

Írj egy `ervenyes_ipv4(cim)` függvényt, amely `True` vagy `False` értéket ad vissza. A megoldást bontsd legalább két függvényre: az egyik egyetlen számot ellenőrizzen, a másik járja be a címet, és hívja az elsőt.

Az ellenőrzés sok címmel hívja meg a függvényt, a szélső esetekkel együtt. Írd fel előre te is, milyen rossz címekre számítasz.
:::

```python starter=gy-ipv4
def ervenyes_ipv4(cim):
    """Igaz, ha a cim szabályos IPv4-cím."""
    return False


print(ervenyes_ipv4("192.168.0.1"))
print(ervenyes_ipv4("192.168.0.256"))
```

```python solves=gy-ipv4
def ervenyes_szam(szoveg):
    """Igaz, ha a szöveg 0 és 255 közötti szám, fölösleges kezdő nulla nélkül."""
    if not szoveg:
        return False
    for karakter in szoveg:
        if karakter not in "0123456789":
            return False
    if len(szoveg) > 1 and szoveg.startswith("0"):
        return False
    return int(szoveg) <= 255


def ervenyes_ipv4(cim):
    """Igaz, ha a cim szabályos IPv4-cím."""
    resz = ""
    pontok = 0
    for karakter in cim:
        if karakter == ".":
            if not ervenyes_szam(resz):
                return False
            pontok += 1
            resz = ""
        else:
            resz += karakter
    return pontok == 3 and ervenyes_szam(resz)


print(ervenyes_ipv4("192.168.0.1"))
print(ervenyes_ipv4("192.168.0.256"))
```

```python solves=gy-ipv4 alt="Pontról pontra, kereséssel"
def ervenyes_szam(szoveg):
    """Igaz, ha a szöveg 0 és 255 közötti szám, fölösleges kezdő nulla nélkül."""
    if szoveg == "":
        return False
    for karakter in szoveg:
        if karakter not in "0123456789":
            return False
    return szoveg == str(int(szoveg)) and int(szoveg) <= 255


def ervenyes_ipv4(cim):
    """Igaz, ha a cim szabályos IPv4-cím."""
    if cim.count(".") != 3:
        return False
    for kor in range(3):
        pont = cim.find(".")
        if not ervenyes_szam(cim[:pont]):
            return False
        cim = cim[pont + 1:]
    return ervenyes_szam(cim)


print(ervenyes_ipv4("192.168.0.1"))
print(ervenyes_ipv4("192.168.0.256"))
```

:::hint for=gy-ipv4 level=1
Először csak egyetlen számot ellenőrizz: írj egy függvényt, amely a `"168"`-ra igazat, a `"256"`-ra, az `"01"`-re, az `"a"`-ra és az üres szövegre hamisat ad. Ezt külön ki is próbálhatod. Utána jön a cím: gyűjtsd a karaktereket egy szövegbe, és minden pontnál nézd meg, mi gyűlt össze.
:::

:::hint for=gy-ipv4 level=2
A bejáró függvényben két gyűjtőváltozó kell: `resz = ""` és `pontok = 0`. Pontnál: ha a `resz` nem érvényes, `return False`; különben nő a `pontok`, és a `resz` újra üres. A ciklus után az utolsó szám még ellenőrizetlen, mert utána nincs pont: `return pontok == 3 and ervenyes_szam(resz)`.
:::

:::solution for=gy-ipv4
A feladat két kérdésből áll. Jó-e **egy** szám? És négy ilyen van-e, pontokkal elválasztva?

Az elsőre az `ervenyes_szam` felel. Nem üres, és minden karaktere a `0`–`9` jelek egyike; nincs fölösleges kezdő nulla (az egyetlen `0` viszont jó); és legfeljebb 255.

A második a bejárás. A ciklus az első rossz résznél `return False` sorral kilép. A végén két feltétel marad: pontosan három pont volt, és az utolsó, pont nélkül záruló rész is jó.

| Próba | Várt válasz | Mit ellenőriz? |
| --- | --- | --- |
| `0.0.0.0`, `255.255.255.255` | igaz | a tartomány két széle |
| `1.2.3`, `1.2.3.4.5` | hamis | kevés és sok rész |
| `1..2.3`, `1.2.3.` | hamis | üres rész középen és a végén |
| `1.2.3.256` | hamis | a határ túloldala, az utolsó részben |
| `01.2.3.4` | hamis | fölösleges kezdő nulla |
| `1.2.3.a` | hamis | nem számjegy |

**A két megoldás összevetése.** Az első karakterenként gyűjt, és közben számolja a pontokat. A második előbb megnézi, hogy három pont van-e, és onnantól tudja, hány részt kell levágni; a szükséges ellenőrzés így nem maradhat a ciklus végére. A kezdő nullát is másképp fogja meg: ha a szöveget számmá és vissza alakítjuk, a `"01"`-ből `"1"` lesz, tehát nem ugyanaz. Az első közelebb van ahhoz, amit már sokszor csináltál, a másodikat könnyebb egyben átlátni.

Tipikus hibák:

- kimarad az utolsó rész ellenőrzése, és az `1.2.3.999` érvényes lesz;
- a pontokat nem számolja, és az `1.2.3` is átmegy;
- a kezdő nulla tiltása az egyetlen `0`-t is elutasítja, és a `10.0.0.1` rossz lesz.

Éles programban ezt nem magad írod meg: a standard könyvtár `ipaddress` modulja ellenőrzi a címeket. A feladat ellenőrzése is ahhoz hasonlítja a függvényedet.
:::

:::claim id=c-ipv4
A Python `ipaddress` moduljának dokumentációja szerint az IPv4-cím szöveges alakja négy, 0 és 255 közötti, ponttal elválasztott decimális egész szám, és kezdő nullák nem megengedettek, hogy ne lehessen a nyolcas számrendszerű alakkal összekeverni.
:::

## Ellenőrző kérdések

:::check id=k-return objective=o1
Mit ír ki ez a program?

```python runnable=false
def novel(x):
    x + 1

print(novel(4))
```

- [ ] `5`
  A függvény kiszámolja az 5-öt, de nem adja vissza.
- [x] `None`
  Nincs `return`, ezért a hívás értéke `None`.
- [ ] `4`
  Az `x` értéke 4 a függvényben, de ezt sem adja vissza.
:::

:::solution for=k-return
`None`.

Az `x + 1` értéke elveszik, mert nincs előtte `return`. Hibaüzenet sincs: a program csendben rossz eredményt ad.
:::

:::check id=k-print-vagy-return objective="o1 o4" kind=choose
Egy függvény kiszámolja a havi mentések összes méretét. Az eredmény kell a képernyőre és egy riasztáshoz is. Melyik a jó megoldás?

- [x] A függvény `return`-nel visszaadja a méretet, a kiírás és a riasztás a hívó dolga.
  Az értékkel a hívó azt tesz, amit kell.
- [ ] A függvény `print`-tel kiírja a méretet.
  A riasztás ekkor nem jut hozzá a számhoz.
- [ ] Két függvény kell, az egyik kiír, a másik riaszt, és mindkettő kiszámolja a méretet.
  A számítás így kétszer szerepel, és mindkét helyen javítani kell.
:::

:::solution for=k-print-vagy-return
A függvény adja vissza az értéket.

A számítás és a felhasználás szétválasztása miatt ugyanaz a függvény mindkét helyen jó, és külön ki is próbálható.
:::

:::check id=k-helyi objective=o2
Mit ír ki ez a program?

```python runnable=false
port = 80

def beallit():
    port = 443

beallit()
print(port)
```

- [x] `80`
  A függvényben a `port` helyi változó, a globálisat nem érinti.
- [ ] `443`
  Ehhez `global port` kellene a függvénybe, vagy inkább `return`.
- [ ] `UnboundLocalError`
  Az akkor jönne, ha a függvény olvasná is a `port` értékét, mielőtt értéket ad neki.
:::

:::solution for=k-helyi
`80`.

Az értékadás a függvényben új, helyi `port` nevet hoz létre, amely a függvény végén eltűnik. A tiszta megoldás: a függvény visszaadja a 443-at, és a hívó írja `port = beallit()` alakban.
:::

:::check id=k-unbound objective=o2
Egy függvényben ez a sor áll: `osszes += meret`. Az `osszes` a függvényen kívül kapott 0 értéket. Mi történik a híváskor?

- [ ] Az `osszes` megnő a `meret` értékével.
  Ehhez a `global osszes` sor hiányzik.
- [x] `UnboundLocalError`
  Az értékadás miatt az `osszes` a függvényben helyi, de még nincs értéke.
- [ ] Semmi, a sor hatástalan.
  A Python itt hibát jelez.
:::

:::solution for=k-unbound
`UnboundLocalError`.

A `+=` olvas és értéket is ad. Az értékadás miatt a név az egész függvényben helyi, az olvasás pedig egy még nem létező helyi értéket keres. A javítás: add át az `osszes` értékét paraméterben, és add vissza az újat.
:::

:::check id=k-alapertek objective=o3
A függvény: `def mentes(cel, tomorit=True, megorzes=7):`. Melyik hívás tartja meg 30 napig a mentést, változatlan tömörítéssel?

- [ ] `mentes("/backup", 30)`
  A 30 a második paraméterbe, a `tomorit`-be kerül.
- [x] `mentes("/backup", megorzes=30)`
  A kulcsszó pontosan megnevezi, melyik érték változik.
- [ ] `mentes(megorzes=30, "/backup")`
  Szintaktikai hiba: a kulcsszavas argumentum után nem állhat pozíció szerinti.
:::

:::solution for=k-alapertek
`mentes("/backup", megorzes=30)`.

Az első változat hibaüzenet nélkül lefut, csak éppen nem azt teszi, amit vártál: a `megorzes` 7 marad. Ezért jó szokás a beállítás jellegű argumentumokat névvel megadni.
:::

:::check id=k-valaszt-parameter objective="o2 o3" kind=choose
Egy függvény napi jelentést készít. A cég neve minden jelentésben ugyanaz, a dátum mindig más, a nyelv szinte mindig magyar, de néha angol. Melyik fejléc illik hozzá?

- [ ] `def jelentes():`, a dátum és a nyelv globális változó
  A hívásból nem látszana, milyen dátummal készül, és könnyű elfelejteni átírni.
- [ ] `def jelentes(datum, nyelv, cegnev):`
  Működik, de minden hívásban ki kellene írni azt is, ami szinte soha nem változik.
- [x] `def jelentes(datum, nyelv="hu"):`, a cégnév nagybetűs állandó
  Ami mindig más, kötelező; ami ritkán, annak alapértéke van; ami soha, az állandó.
- [ ] `def jelentes(datum="2026-01-01", nyelv="hu"):`
  Ha a hívó elfelejti a dátumot, a függvény csendben rossz napról készít jelentést.
:::

:::solution for=k-valaszt-parameter
`def jelentes(datum, nyelv="hu"):`.

A kérdés mindig az, milyen gyakran változik az érték. Ha minden hívásnál, legyen kötelező paraméter: a hiányát a Python azonnal jelzi. Ha ritkán, legyen alapértéke. Ha soha, elég egy állandó a program elején.
:::

:::check id=k-none-vizsgalat objective=o3
A `napok_megtelesig(...)` a hátralévő napok számát adja vissza, vagy `None`-t, ha a lemez nem telik meg. Melyik feltétel jelzi helyesen, hogy nem telik meg?

- [ ] `if not napok:`
  A 0 is hamis: a már megtelt lemezre is azt mondaná, hogy nem telik meg.
- [x] `if napok is None:`
  Csak a hiányzó értékre igaz.
- [ ] `if napok == 0:`
  Ez a már megtelt lemez.
:::

:::solution for=k-none-vizsgalat
`if napok is None:`.

A 0 érvényes eredmény (a lemez ma telik meg), a `None` pedig a hiányzó. Az igazságérték alapján a kettő nem különböztethető meg.
:::

:::check id=k-return-ciklus objective="o1 o4"
Mit ad vissza a `van_szokoz("web 01")` hívás?

```python runnable=false
def van_szokoz(szoveg):
    for karakter in szoveg:
        if karakter == " ":
            return True
        else:
            return False
```

- [ ] `True`
  Van benne szóköz, de a függvény nem jut el odáig.
- [x] `False`
  Az első karakter (`w`) nem szóköz, ezért az `else` ága azonnal visszatér.
- [ ] `None`
  Ez csak üres szövegnél fordul elő, amikor a ciklus egyszer sem fut le.
:::

:::solution for=k-return-ciklus
`False`.

A függvény csak az első karaktert nézi meg. A `return False` a ciklus után, a `for`-ral egy szinten áll jó helyen: akkor igaz, hogy nincs szóköz, ha **egyik** karakter sem volt az.
:::

:::check id=k-modul objective=o5 kind=choose
Egy lemezen 125 GB szabad hely van, és naponta 20 GB telik meg. Hányadik napon fogy el a hely? Melyik kifejezés adja a választ?

- [ ] `125 // 20`
  Ez 6: a 6. nap végén még van 5 GB.
- [ ] `round(125 / 20)`
  A 6,25 a 6-hoz van közelebb, ezért ez is 6. 135 GB-nál (6,75) már 7-et adna: a `round` a legközelebbi egészet keresi, nem a megkezdett napot számolja.
- [x] `math.ceil(125 / 20)`
  Felfelé kerekít: a 7. napon.
:::

:::solution for=k-modul
`math.ceil(125 / 20)`, vagyis 7.

Ha egy megkezdett nap (doboz, oldal, szerver) is egésznek számít, felfelé kell kerekíteni. Előtte kell egy `import math` sor.
:::

:::check id=k-seed objective=o5
Egy terhelésteszt véletlen adatokkal dolgozik, és egyszer hibát talált. Mitől lesz a futás megismételhető?

- [ ] A `random` minden indításkor ugyanazt a sorozatot adja.
  Mag nélkül minden futás más.
- [x] Attól, hogy a program elején rögzített maggal indul (`random.seed(...)`), és a mag értéke bekerül a naplóba.
  Ugyanazzal a maggal ugyanaz a sorozat jön.
- [ ] Attól, hogy elég sokszor lefuttatjuk.
  Így legfeljebb szerencsével jön elő újra.
:::

:::solution for=k-seed
A rögzített és feljegyzett magtól.

A `random` számai egy képletből jönnek, a mag a kiindulópont. Ez a hibakeresésnél előny, a biztonságnál hátrány: jelszóhoz és kulcshoz ezért nem való.
:::

## Vizsgafeladat

:::exam id=v-megtelik objective="o3 o4 o5" check=v_megtelik
**Mikor telnek meg a lemezek?** Készíts előrejelzést három szerver lemezéről. A növekedés most egyenletes: naponta ugyanannyi GB. Írj két függvényt:

1. `napok_megtelesig(foglalt, meret, naponta)`: visszaadja, hányadik napon telik meg a lemez (egész szám). Ha már tele van, 0-t ad vissza; ha a foglaltság nem nő, `None`-t.
2. `jelentes(nev, foglalt, meret, naponta=0)`: egy kész sort ad vissza: `DB01: 7 nap múlva telik meg`, `LOG01: megtelt` vagy `WEB01: nem telik meg`.

Kiírni csak a főprogram írjon. Próbáld ki ezekkel: DB01 (365 GB az 500-ból, napi 20), WEB01 (120 az 500-ból, nem nő), LOG01 (500 az 500-ból, napi 5). Nézd meg azt is, mi történik, ha a hátralévő hely a napi növekedés egész számú többszöröse.
:::

:::solution for=v-megtelik
A két függvény két kérdésre válaszol: az egyik számol, a másik megfogalmaz. A `napok_megtelesig` első vizsgálata a megtelt lemez, így a tele lévő, de már nem növekvő lemez is 0-t kap. A nem növekvő foglaltságot az osztás előtt kell kiszűrni, különben nullával osztanánk. A maradék egyetlen `math.ceil`.

```python id=ex14 level=3
import math

def napok_megtelesig(foglalt, meret, naponta):
    """Hányadik napon telik meg a lemez; 0, ha tele van; None, ha nem nő."""
    if foglalt >= meret:
        return 0
    if naponta <= 0:
        return None
    return math.ceil((meret - foglalt) / naponta)

def jelentes(nev, foglalt, meret, naponta=0):
    """Egy szerver sora az előrejelzésben."""
    napok = napok_megtelesig(foglalt, meret, naponta)
    if napok is None:
        return f"{nev}: nem telik meg"
    if napok == 0:
        return f"{nev}: megtelt"
    return f"{nev}: {napok} nap múlva telik meg"

print(jelentes("DB01", 365, 500, 20))
print(jelentes("WEB01", 120, 500))
print(jelentes("LOG01", 500, 500, naponta=5))
print(jelentes("MAIL01", 400, 500, 20))
```

```output for=ex14
DB01: 7 nap múlva telik meg
WEB01: nem telik meg
LOG01: megtelt
MAIL01: 5 nap múlva telik meg
```

A MAIL01 sora a kérdezett határeset: 100 GB hely napi 20 GB mellett pontosan 5 nap, a `ceil` az egész számot nem emeli tovább.

Értékelési szempontok: (1) a számítás és a megfogalmazás két külön függvény, és egyik sem ír a képernyőre; (2) a `None` vizsgálata `is None`, így a megtelt lemez (0) nem keveredik össze a nem növekvővel; (3) nincs nullával osztás; (4) felfelé kerekítés, `round` és `//` helyett; (5) kipróbálás legalább a négy esettel.
:::

:::explain for=ex14
- L4: A leírás mindhárom lehetséges eredményt megnevezi.
- L5-6: Ha már tele van, 0 nap. Ez az első, hogy a tele, de nem növekvő lemez is ide jusson.
- L7-8: Ha nem nő, nincs ilyen nap. Ez a vizsgálat az osztást is védi.
- L14-18: Előbb a hiányzó érték, utána a 0, végül a szokásos eset.
- L21: A növekedés alapértéke 0, ezért nem telik meg.
- L23: Pontosan 5 nap, a felfelé kerekítés nem ad hozzá egyet.
:::

## A saját programod

:::project id=pj-monitor builds_on="P4" thread=monitor check=pj_monitor
**A szervermonitor, 5. változat.** A [4. fejezet](chapter:P4) programja működik, de nehéz módosítani: a bekérő rész négyszer szerepel benne. Most átrendezed. Az ilyen átalakítást, amely a működést megtartja, és csak a felépítést javítja, refaktorálásnak hívják.

**Mit tudjon a program?** Mindent, amit eddig, ugyanazokkal a kérdésekkel, és még két dolgot:

- a lemez és a memória mérete legalább 1 legyen, a 0-t ne fogadja el, hanem kérdezzen újra;
- a foglalt hely és a foglalt memória ne lehessen több a teljesnél; ha több, kérdezzen újra.

**Milyen legyen belül?**

- Egy lépés kódja egyszer szerepeljen: az `input` legfeljebb kétszer fordulhat elő a programban.
- Legyen legalább három függvényed, amelyik visszaad valamit, és egyik se használjon `global`-t.

**Amit te döntesz el:** milyen függvényekre bontod a programot, mi a nevük, mit kapnak és mit adnak vissza. Ez most a feladat lényege. A tervhez menj végig a régi programodon, és minden részhez írd oda, mi a dolga egy mondatban. Amelyik mondatban „és” van, azt valószínűleg két részre érdemes bontani. Ami két hasonló részben eltér, abból lesz a paraméter.

Haladj kis lépésekben: egyszerre egy függvényt emelj ki, és utána futtasd le a programot ugyanazzal a bemenettel, mint előtte.
:::

:::hint for=pj-monitor level=1
Négy különböző fajta munka van a programban: kérdezni, számolni, dönteni, sort összeállítani. Kezdd a kérdezéssel, mert az ismétlődik a legtöbbször. Mi közös a négy bekérésben, és mi tér el? A fejezet mintafeladatában egy nagyon hasonló függvény készül.
:::

:::hint for=pj-monitor level=2
Egy lehetséges felosztás: `egesz_bekeres(kerdes, minimum=0, maximum=None)` egy érvényes számot ad vissza; `szazalek(resz, egesz)` számol; `allapot(lemez, memoria)` a három szó egyikét adja vissza; `allapotsor(nev, lemez, memoria)` egy kész sort. A főprogram ezeket hívja, és vezeti a számlálókat. A foglalt helynél a maximum a már bekért méret.
:::

:::solution for=pj-monitor
A felosztás alapja: egy függvény egyetlen kérdésre válaszol, és visszaadja a választ. A kérdezés, a számítás és a döntés külön is kipróbálható, a főprogram pedig úgy olvasható, mint egy tartalomjegyzék.

Más felosztás is lehet jó. Ezekkel a kérdésekkel ellenőrizd a sajátodat: ki tudsz-e próbálni minden függvényt bemenet nélkül, egyetlen hívással (a kérdező kivételével)? Ha a küszöb megváltozik, hány helyen kell javítani? A nevéből kiderül-e, mit ad vissza? Ha egy függvény nevében „és” volna, túl sokat csinál.
:::

:::summary
- A `def név(paraméterek):` függvényt hoz létre, a törzse csak a híváskor fut le. Az argumentumok a paraméterekbe kerülnek.
- A `return` értéket ad vissza a hívónak, és azonnal befejezi a függvényt. A `print` csak kiír. `return` nélkül a hívás értéke `None`.
- A `None` a hiányzó értéket jelöli, és `is None` alakban vizsgáljuk, mert a 0 és az üres szöveg is hamis, de érvényes érték.
- A paraméterek és a függvényben értéket kapó változók helyiek. A globális változót olvasni lehet, de amit a függvény használ, azt inkább paraméterben add át, az eredményt pedig `return`-nel vidd ki.
- Az alapértelmezett érték a szokásos beállítás, a kulcsszavas argumentum pedig megnevezi, mi tér el tőle. A `*nev` akárhány argumentumot összegyűjt.
- Az `import` egy modult tesz elérhetővé. A `math.ceil` felfelé kerekít; a `random` sorozata rögzített maggal megismételhető, biztonsági célra nem való.
- Felbontás: mondd ki, milyen kérdésekre kell válasz; mindegyikhez írd le, mit kap, és mit ad vissza; írd meg a főprogramot beírt eredményekkel; aztán töltsd ki a függvényeket egyenként.
- Amit mások is használnak, azt új, a sor végére kerülő, alapértékes paraméterrel bővítsd: a régi hívások így nem változnak.
- Következik a [6. fejezet](chapter:P6): listák és tuple-ök. A monitor meg tudja jegyezni az összes szerver adatát, és rendezni is tudja őket.
:::
