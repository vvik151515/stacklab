---
id: P5
title: "Függvények"
title_en: "Functions"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Saját függvényt írsz paraméterekkel és visszatérési értékkel, és megkülönbözteted a return és a print szerepét.", competency: python}
  - {id: o2, text: "Megmondod, melyik változó helyi és melyik globális, és a függvénynek paraméterben adod át, amire szüksége van.", competency: python}
  - {id: o3, text: "Alapértelmezett és kulcsszavas argumentumokat használsz, és a hiányzó értéket None-nal jelzed, amelyet is None vizsgálattal kezelsz.", competency: python}
  - {id: o4, text: "Egy hosszabb, ismétlődő programot kis, önállóan kipróbálható függvényekre bontasz, és leírod, melyik mit ad vissza.", competency: python}
  - {id: o5, text: "A standard könyvtár moduljait importálod és használod (math, random), és tudod, mikor ismételhető meg egy véletlenszám-sorozat.", competency: python}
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

A [[függvény]] definíciója a `def` szóval kezdődik. A zárójelben a [[paraméter]]ek állnak: ezeken a neveken éri el a függvény a kapott értékeket. A `return` adja vissza az eredményt. Az alábbi függvény azt számolja ki, hány százaléka egy rész az egésznek.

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
- L1: A `def` egy `szazalek` nevű függvényt hoz létre két paraméterrel. Ekkor még semmi nem számolódik ki, a Python csak megjegyzi, mit kell majd tenni.
- L2: A függvény törzse, behúzva. A `return` kiszámolja a kifejezést, és az értékével visszatér a hívás helyére.
- L4: A hívás: a `resz` most 365, az `egesz` 500. A visszakapott 73.0 a `lemez` változóba kerül.
- L5: Ugyanaz a függvény más számokkal: a memória MiB-ban.
- L6: A kiírás már a főprogram dolga, a függvény csak számolt.
- L7: A második eredmény, egy tizedesjeggyel.
:::

A két szó, amelyet könnyű összekeverni: a **paraméter** a név a függvény definíciójában (`resz`), az [[argumentum]] pedig a konkrét érték a hívásban (`365`).

:::figure id=f-hivas src=hivas.svg alt="Balra a főprogram: lemez = szazalek(365, 500), majd print(lemez). Jobbra a függvény kerete: resz = 365, egesz = 500, return resz / egesz * 100. Az 1-es, kék nyíl a hívástól a függvényhez visz: az argumentumok a paraméterekbe kerülnek. A 2-es, zöld nyíl a returntől vissza a híváshoz: a hívás helyére a visszaadott 73.0 kerül, a keret megszűnik. A hívás alatt a főprogram vár."
Egy hívás útja. A főprogram a hívásnál megáll, a függvény lefut a saját nevekkel, és a hívás helyére a visszaadott érték kerül. A StackLab **Lépésenként** gombja ugyanezt mutatja: a függvénybe lépve megjelenik a saját kerete.
:::

:::concept id=fo-def covers="def" title="Saját függvény: def és return"
**Milyen problémát old meg?** Ugyanaz a számítás vagy lépéssor több helyen is kell. Ha lemásolod, minden javítást minden másolatban el kell végezni. A függvénnyel egy helyen van a kód, és egy beszédes név mondja meg, mit csinál.

**Hogyan működik?** A `def név(paraméterek):` sor után a behúzott sorok a függvény törzse. A definíció végrehajtásakor a törzs még nem fut le, csak a híváskor. Hívásnál az argumentumok sorban a paraméterekbe kerülnek, a törzs lefut, a `return` pedig azonnal befejezi a függvényt, és visszaadja a mögötte álló értéket. Ez a [[visszatérési érték]]: a hívás helyére kerül, változóba tehető, kiírható, vagy tovább lehet vele számolni.

**Mire használjuk?** Minden önálló lépésre, amelynek neve lehet: átváltás, állapot eldöntése, bemenet bekérése, egy jelentéssor összeállítása. Akkor is megéri, ha csak egyszer hívod meg, mert a név olvashatóbb, mint a számítás, és a függvény külön kipróbálható.

**Mire figyelj?** A függvénynek a hívás előtt már léteznie kell, ezért a definíciók a program elejére kerülnek. A zárójel a hívás része: a `szazalek` önmagában csak a függvényre mutat, a `szazalek(365, 500)` futtatja le. A `return` utáni sorok már nem futnak le.
:::

:::claim id=c-def
A függvény definíciója nem hajtja végre a függvény törzsét; az csak a függvény hívásakor fut le.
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
- L1: Egy függvény, amely GiB-ot vált át MiB-ra,
- L2: és az eredményt csak kiírja.
- L4: A másik változat
- L5: visszaadja az eredményt, és nem ír ki semmit.
- L7: A hívás közben megjelenik a 16384. Mivel nincs `return`, az `a` értéke `None`.
- L8: Itt semmi nem jelenik meg, a 16384 a `b` változóba kerül.
- L9: Az `a` értéke valóban `None`, a szám elveszett.
- L10: A `b` értéke 16384.
- L11: A `b`-vel tovább lehet számolni. Az `a / 2` itt `TypeError` hibát adna.
:::

A szokásos munkamegosztás: a legtöbb függvény **számol és visszaad**, a kiírás pedig egy helyen, a főprogramban vagy egy külön kiíró függvényben történik. Így ugyanazt az értéket egyszer képernyőre írhatod, máskor fájlba vagy riasztásba teheted.

:::claim id=c-return
A `return` a kifejezés értékével azonnal kilép a függvényhívásból; ha nincs mögötte kifejezés, az érték `None`. Ha a függvény `return` nélkül ér véget, a hívás értéke szintén `None`.
:::

## Több kijárat: döntés a függvényben

Egy függvényben több `return` is lehet; az első, amelyikhez a program eljut, befejezi a függvényt. Ezért a döntéseket gyakran `else` nélkül, egymás után írjuk: a szélső esetek előbb kilépnek, és ami utánuk jön, már csak a maradékkal foglalkozik.

```python id=ex3 level=2
def allapot(szazalek):
    if szazalek >= 90:
        return "KRITIKUS"
    if szazalek >= 80:
        return "FIGYELEM"
    return "OK"

for ertek in range(79, 91):
    if ertek == 79 or ertek == 80 or ertek >= 89:
        print(ertek, allapot(ertek))
```

```output for=ex3
79 OK
80 FIGYELEM
89 FIGYELEM
90 KRITIKUS
```

:::explain for=ex3
- L1: A függvény egy foglaltsági százalékból állapotot ad.
- L2: Előbb a súlyosabb eset:
- L3: ha igaz, a függvény itt véget ér.
- L4: Ide csak 90 alatti érték jut, ezért elég a 80-at vizsgálni.
- L5: A második kijárat.
- L6: Ami idáig eljut, az rendben van. Nem kell hozzá `else`.
- L8: A kipróbálás: végig a 79 és 90 közötti számokon,
- L9: de csak a két küszöb két oldalát nézzük meg.
- L10: Négy sor elég, hogy lásd: a 80 már FIGYELEM, a 90 már KRITIKUS. Mivel a függvény visszaadja az állapotot, ciklusból is ki lehet próbálni, bemenet nélkül.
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
- L1: A függvény egy gépnevet kap.
- L2: A törzs első sora egy [[dokumentációs szöveg]]: leírja, mit ad vissza a függvény. A programot nem befolyásolja, a `help(tartomany)` ezt mutatja meg.
- L3: Az első pont indexe, vagy −1.
- L4: Ha nincs pont,
- L5: nincs mit visszaadni: `None`.
- L6: Különben a pont utáni rész.
- L8: Van benne pont: `corp.example`.
- L9: Nincs benne pont: `None`.
- L10: Az első eredmény.
- L11: A `None` kiírva a `None` szó.
- L12: A vizsgálat az `is None` alakkal történik, nem `==`-vel.
- L13: A hívó dönt arról, mi legyen ilyenkor.
:::

:::concept id=fo-none covers="none is" title="A hiányzó érték: None és is None"
**Milyen problémát old meg?** Egy számítás néha nem tud értelmes eredményt adni: nincs pont a névben, a lemez soha nem telik meg, a felhasználó nem adott meg határt. Ha ilyenkor 0-t vagy −1-et adsz vissza, a hívó könnyen valódi értéknek nézi, és tovább számol vele.

**Hogyan működik?** A `None` egyetlen, külön érték, amely a hiányt jelöli. Az `x is None` akkor igaz, ha az `x` éppen ez az érték, az `x is not None` a tagadása. A `None` az `if` feltételében hamis, de a 0 és az üres szöveg is az.

**Mire használjuk?** A „nincs eredmény” jelzésére egy függvény visszatérési értékeként, és olyan paraméter alapértékeként, amelyet nem kötelező megadni (például `maximum=None`: nincs felső határ).

**Mire figyelj?** Ne `if not napok:` alakban vizsgáld, ha a 0 is érvényes eredmény: a „0 nap múlva megtelik” egészen mást jelent, mint a „nem telik meg”. A `None`-nal nem lehet számolni: a `None + 1` `TypeError`. Ha ezt a hibát látod, általában egy `return` hiányzik valahonnan.
:::

:::claim id=c-is-none
A PEP 8 stílusútmutató szerint a `None`-nal való összehasonlítást mindig `is` vagy `is not` operátorral kell írni, nem `==`-vel.
:::

:::claim id=c-docstring
A dokumentációs szöveg (docstring) egy karakterlánc, amely a modul, a függvény, az osztály vagy a metódus definíciójának első utasítása.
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
- L1: Globális változó: a függvényeken kívül jött létre.
- L3: A `szazalek` paraméter helyi változó.
- L4: A `kulonbseg` is helyi. A `kuszob` nem jött létre a függvényben, ezért a Python kívül keresi meg, és a globálisat olvassa.
- L5: Ez csak a helyi `szazalek` nevet állítja át.
- L6: Az eredmény 93 − 90 = 3.
- L8: Egy globális változó a főprogramban.
- L9: A függvény a 93-at kapja meg.
- L10: A `foglaltsag` 93 maradt: a függvényben a helyi név kapott új értéket, nem ez.
- L11: A `kuszob` sem változott. A `print(kulonbseg)` itt `NameError` hibát adna, mert az a név csak a függvényben létezett.
:::

:::figure id=f-hatokor src=hatokor.svg alt="Két keret egymás mellett. Balra a globális keret három névvel: kuszob = 90, foglaltsag = 93, tullepes = függvény. Jobbra a tullepes hívásának helyi kerete: szazalek = 93, amely 0-ra változik, és kulonbseg = 3. Szaggatott nyíl a helyi keretből a globális kuszob névhez, a felirata: olvasás. Alatta: olvasáskor előbb a helyi, aztán a globális keret; az értékadás helyi nevet hoz létre, a foglaltsag értéke 93 marad; a visszatérés után a helyi keret megszűnik."
A függvény hívása alatt két keret létezik. Olvasásnál a Python előbb a helyi, aztán a globális keretben keres. Értékadásnál mindig a helyiben dolgozik.
:::

Olvasni tehát lehet a globális változót. De mi történik, ha a függvény meg is változtatná?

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
- L1: Egy számláló a főprogramban.
- L3: A függvény kiírna egy riasztást,
- L4: és növelné a számlálót. Itt áll le a program. Mivel a függvényben értékadás történik a `riasztasok` névre, a Python az egész függvényben helyi változónak tekinti, a `+= 1` pedig olvasná a még nem létező helyi értéket.
- L5: Idáig nem jut el.
- L7: A hívás, amely a hibát kiváltja.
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
- L1: A számláló.
- L3: Az első megoldás:
- L4: a `global` kijelenti, hogy a `riasztasok` a globális változó,
- L5: ezért most valóban az nő.
- L6: A riasztás.
- L8: A második megoldás: a függvény paraméterben kapja meg, hol tart a számláló.
- L9: Kiírja a riasztást,
- L10: és visszaadja az új értéket.
- L12: Ebből a sorból nem látszik, hogy a `riasztasok` is megváltozik.
- L13: Ebből viszont igen: a változás az értékadásban van, a hívás helyén.
- L14: Mindkét hívás eggyel növelte: 2.
:::

:::concept id=fo-global covers="global" title="Helyi és globális változók"
**Milyen problémát old meg?** Egy nagyobb programban sok a név. Ha minden változó mindenhol ugyanaz volna, egy függvény `i` vagy `szoveg` változója felülírná a máshol használtat. A helyi változók miatt egy függvény belseje nem zavarja a program többi részét.

**Hogyan működik?** Amelyik név a függvényben értéket kap (a paraméterek is), az a függvény egészében helyi. A többi nevet a Python kívül keresi. A `global név` sor ezt felülírja: a név ettől a globális változót jelenti, értékadásnál is.

**Mire használjuk?** A globális neveket főleg állandókra, amelyeket minden függvény olvas, de egyik sem változtat. Ezeket csupa nagybetűvel szokás írni: `KRITIKUS = 90`. Minden mást paraméterben adunk át, és visszatérési értékben kapunk meg. A `global` ritkán kell.

**Mire figyelj?** A globális változót módosító függvény eredménye attól függ, mi futott le előtte, ezért nehéz kipróbálni és hibát keresni benne. Az `UnboundLocalError` szinte mindig azt jelenti, hogy a függvény egy kívül létrehozott változót próbál megváltoztatni.
:::

:::claim id=c-local
Ha egy név egy blokkban kap értéket, akkor annak a blokknak a helyi változója, hacsak nincs `global` vagy `nonlocal` módon megjelölve. Ha a függvény a helyi változót azelőtt használja, hogy értéket kapott volna, `UnboundLocalError` keletkezik.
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
- L2: A dokumentációs szöveg.
- L3: A kritikus küszöb vizsgálata,
- L4: az első kijárat.
- L5: A figyelmeztetési küszöb,
- L6: a második kijárat.
- L7: A maradék.
- L9: Csak a kötelező argumentum: a küszöbök 80 és 90.
- L10: Sorrendben megadva: figyelmeztetés 70-től, kritikus 85-től.
- L11: Kulcsszóval csak a `kritikus` változik, a figyelmeztetés marad 80. A 92 így csak FIGYELEM.
- L12: Kulcsszóval a sorrend is szabad.
:::

:::concept id=fo-alapertek covers="default-args" title="Alapértelmezett paraméterek"
**Milyen problémát old meg?** Egy függvénynek sok beállítása lehet, de a legtöbb híváskor ugyanazok az értékek kellenek. Alapérték nélkül minden hívásban mindet fel kellene sorolni, vagy több, majdnem egyforma függvényt kellene írni.

**Hogyan működik?** A `paraméter=érték` alak a definícióban alapértéket ad. Ha a hívás nem adja meg az argumentumot, a paraméter ezt kapja. Az argumentumok sorrendben vagy névvel (`kritikus=95`) adhatók meg; a névvel megadottak a sorrendben megadottak után jönnek. Az alapértékes paraméterek a definícióban a kötelezők után állnak.

**Mire használjuk?** Küszöbökre, próbálkozások számára, mértékegységre, elválasztójelre: mindenre, aminek van szokásos értéke. A névvel megadott argumentum a hívást is olvashatóbbá teszi: az `allapot(92, kritikus=95)` magáért beszél, az `allapot(92, 80, 95)` nem.

**Mire figyelj?** A Python az alapértéket egyszer számolja ki, a definíció végrehajtásakor, nem minden hívásnál. Számnál, szövegnél és `None`-nál ez nem okoz gondot. A módosítható értékeknél (listák, [6. fejezet](chapter:P6)) viszont igen, ezért ott `None` az alapérték.
:::

:::claim id=c-default
Ha egy paraméternek alapértéke van, a hívásból elhagyható, és ilyenkor az alapérték kerül a helyére. Az alapérték kifejezését a Python egyszer, a függvény definiálásakor értékeli ki.
:::

:::claim id=c-kwarg
A függvényhívásban a kulcsszavas argumentumoknak a pozíció szerint megadott argumentumok után kell állniuk.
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
- L2: A leírás azt is megmondja, mi történik argumentum nélkül.
- L3: Még nincs legnagyobb: `None`.
- L4: Végig a kapott értékeken.
- L5: Az első értéknél az `eddigi is None` igaz, és a rövidzár miatt a `>` ki sem értékelődik. Utána a szokásos összehasonlítás dönt.
- L6: Az új legnagyobb.
- L7: Az eredmény a ciklus után, a `for`-ral egy szinten.
- L9: Három érték: 91.
- L10: Egyetlen érték.
- L11: Egy sincs: `None`. Ha az `eddigi` 0-ról indulna, itt 0 jelenne meg, mintha volna egy üres lemez.
:::

:::concept id=fo-csillag covers="star-args" title="Változó számú argumentum: *args"
**Milyen problémát old meg?** Van, amikor a függvény írásakor nem tudod, hány értéket kap: két lemez, tíz lemez, egy naplósor négy mezője. A csillagos paraméterrel nem kell mindegyik esetre külön függvény.

**Hogyan működik?** A definícióban a `*nev` a többi paraméter után az összes megmaradt, pozíció szerinti argumentumot egyetlen, sorban bejárható csomagban adja át. Ennek a csomagnak a típusa `tuple`, erről a [6. fejezet](chapter:P6) szól. A `**nev` ugyanezt teszi a kulcsszavas argumentumokkal; ahhoz a [7. fejezet](chapter:P7) szótára kell.

**Mire használjuk?** Összesítő és kiíró függvényekre, amelyek bármennyi értéket elfogadnak, mint a `print`. Mások kódjában gyakran `*args` néven látod.

**Mire figyelj?** Gondold végig, mi történjen nulla argumentumnál. Ha a függvénynek pontosan két érték kell, írj két rendes paramétert: a hiányzó argumentumot akkor a Python jelzi, nem a te kódod hibázik el valamit később.
:::

:::claim id=c-star
A `*azonosító` alakú paraméter egy tuple-t kap, amely a fölös pozíció szerinti argumentumokat tartalmazza; ha nincs ilyen, a tuple üres.
:::

## Kész függvények: modulok és import

Nem mindent kell megírnod. A Python [[standard könyvtár]]a több száz kész [[modul]]t tartalmaz, amelyek a Pythonnal együtt települnek. Egy modul függvényeit az `import` után, a modul nevével és egy ponttal éred el.

```python id=ex10 level=2
import math
import random

szabad = 135
naponta = 20
print("Pontosan:", szabad / naponta)
print("Lefelé:", math.floor(szabad / naponta))
print("Felfelé:", math.ceil(szabad / naponta))

random.seed(42)
print("Véletlen:", random.randint(1, 100), random.randint(1, 100))
random.seed(42)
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
- L1: A `math` modul: matematikai függvények.
- L2: A `random` modul: véletlenszámok.
- L4: A szabad hely GB-ban.
- L5: A napi növekedés.
- L6: A hányados: 6,75 nap.
- L7: A `floor` lefelé kerekít: 6 nap múlva még van hely.
- L8: A `ceil` felfelé: a 7. napon megtelik. Ha a kérdés az, hány **egész** nap kell valamihez, felfelé kerekítünk.
- L10: A `seed` (mag) rögzíti, honnan induljon a véletlenszám-sorozat.
- L11: Két szám 1 és 100 között; a `randint` mindkét határt visszaadhatja.
- L12: Ugyanaz a mag,
- L13: ugyanaz a két szám. Mag nélkül minden futás mást adna.
:::

:::concept id=fo-import covers="import mod:math mod:random" title="Modulok: import, math, random"
**Milyen problémát old meg?** A gyakori feladatokat (kerekítés, véletlenszám, dátum, fájl, hálózat) mások már megírták és kipróbálták. A modulok miatt ezeket nem kell újra megírni, és csak az kerül a programodba, amit kérsz.

**Hogyan működik?** Az `import math` betölti a modult, és létrehozza a `math` nevet. A tartalmát ponttal éred el: `math.ceil(6.75)`, `math.pi`. A `from math import ceil` csak a `ceil` nevet hozza létre, így a modul neve nélkül hívható. Az importok a program elején állnak.

**Mire használjuk?** A `math` függvényeiből leggyakrabban a `ceil`, a `floor` és a `sqrt` kell. A `random` próbaadatokhoz, mintavételhez és szétszórt időzítéshez jó: `randint(a, b)`, `choice(szöveg)`, `uniform(a, b)`. A `help(math.ceil)` leírja, mit tud egy függvény.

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
- L1: A véletlenszámokhoz.
- L3: Kötelező a próbálkozás sorszáma; az alapnak és a plafonnak szokásos értéke van.
- L4: A mértékegység a leírásban szerepel, különben a hívó csak találgatna.
- L5: A felső határ duplázódik: 2, 4, 8, 16, 32,
- L6: de a plafonnál
- L7: megáll.
- L8: Egy véletlen tört szám 0 és a felső határ között.
- L10: A rögzített mag csak azért kell, hogy a példa mindig ugyanazt írja ki. Éles programban ezt a sort elhagyod.
- L11: Három kliens
- L12: egy-egy sorban;
- L13: mindegyik öt próbálkozással.
- L14: A függvény hívása közvetlenül az f-stringben.
- L15: A sor lezárása. A három kliens idői eltérnek, a terhelés szétterül.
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
- L2: A leírás megadja, mit és milyen egységben kap a hívó.
- L3: Az időszak percekben, szorozva a kiesés arányával.
- L5: 43 200 perc 1%-a: több mint hét óra.
- L6: Egy kilences után a tizede: háromnegyed óra sincs.
- L7: Még egy kilences: alig négy perc. Ennyi idő alatt kézzel nem lehet hibát elhárítani.
- L8: Éves időszakra kulcsszóval: 525,6 perc, közel kilenc óra.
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

**Ellenőrzés** A próbabemenet minden ágon végigmegy: a `nyolcvan` nem szám, a 70000 túl nagy, a 8080 jó; a második kérdésnél a 25 túl sok, a 3 jó. A határesetek kézzel: a 65535 még jó, mert a feltétel `ertek > maximum`; a 0 portnak nem jó, próbálkozásnak igen. A `maximum is not None` azért kell, mert határ nélkül az `ertek > None` `TypeError` hibát adna; a rövidzár miatt ez az összehasonlítás ilyenkor ki sem értékelődik. A tanulság: (1) ami a két helyen eltér, abból lesz a paraméter; (2) a függvény visszaadja az eredményt, a hívó pedig elteszi; (3) ha `NoneType` szerepel a hibaüzenetben, keresd a hiányzó `return`-t.
:::

:::explain for=ex13
- L1: A kérdés kötelező, a két határnak alapértéke van: alul 0, felül nincs korlát.
- L2: A leírás: mit tesz, és mikor tér vissza.
- L3: A ciklusból csak a `return` vezet ki.
- L4: Egy válasz beolvasása.
- L5: Ha nem csak számjegyekből áll (a mínuszjel sem számjegy),
- L6: üzenet,
- L7: és újra a kérdés.
- L8: Ide csak számjegyekből álló szöveg jut.
- L9: Az alsó határ alatt
- L10: üzenet; a kör véget ér, a ciklus újra kérdez.
- L11: A felső határt csak akkor vizsgáljuk, ha van.
- L12: Üzenet.
- L13: Minden rendben:
- L14: a `return` a ciklust és a függvényt is befejezi.
- L16: Az első használat, sorrendben megadott határokkal.
- L17: A második: az alsó határ marad 0, a felső kulcsszóval 10.
- L18: Üres sor a kérdések után.
- L19: A két érvényes szám.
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
A `foglaltsag` egyetlen dologért felel: százalékot ad, vagy jelzi, hogy nincs. A `lemezsor` erre épít, és három kijárata van. A sorrend számít: a `None` vizsgálata jön előbb, mert a `None >= 90` `TypeError` hibát adna. A három kiírt sor: `/: 73.0%`, `/var: 95.0% RIASZTÁS`, `/mnt/usb: nincs adat`.

Tipikus hibák: (1) `if not szazalek:` az `is None` helyett, ekkor a frissen formázott, 0%-os lemez is „nincs adat” lesz; (2) `print` a `return` helyett, ekkor a külső `print` egy `None` sort is kiír; (3) `>` a `>=` helyett, ekkor a pontosan 90%-os lemez nem riaszt; (4) a küszöb beégetése (`>= 90`), ekkor a `kuszob` paraméter hatástalan.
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
**Tünet:** a `NB-2026-0042` eredménye `False`. **1. hipotézis:** rossz a számjegyek száma. **Ellenőrzés:** a `szamjegyek("NB-2026-0042")` 8 helyett 0-t ad. A `return darab` a `for` belsejében áll, ezért már az első karakter (`N`) után visszatér. **Javítás:** a `return` a `for`-ral egy szintre kerül.

A program ezután is `False`-t ír ki. **2. hipotézis:** a hossz vizsgálata a hibás. **Ellenőrzés:** az `ervenyes` a `len(kod)` értékét nézi, a `kod` pedig a globális `NB-12`, amely 5 karakter. A függvény tehát nem a neki átadott szöveget vizsgálja. **Javítás:** `len(szoveg)`.

A tanulság: a globális nevet olvasó függvény az első próbán jól működhet, ha véletlenül éppen azzal a változóval hívod meg. Ezért érdemes egy függvényt legalább két különböző argumentummal kipróbálni. Az is látszik, miért jó a kis függvény: a két hibát külön-külön lehetett megtalálni.
:::

:::exercise id=gy-ipv4 objective="o1 o4" kind=program ladder=transfer check=gy_ipv4
**IPv4-cím ellenőrzése.** Egy beállítófájlba kerülő IPv4-címet ellenőrizni kell. A cím négy, ponttal elválasztott számból áll, mindegyik 0 és 255 között (`192.168.0.1`). Fölösleges kezdő nulla nem lehet benne (`192.168.01.1`), mert azt egyes programok nyolcas számrendszerbeli számnak olvassák. Számjegynek csak a `0`–`9` jelek számítanak; az `isdecimal` más írások számjegyeit is elfogadja, ezért itt nem elég. Írj egy `ervenyes_ipv4(cim)` függvényt, amely `True` vagy `False` értéket ad vissza. A megoldást bontsd legalább két függvényre: az egyik egyetlen számot ellenőrizzen, a másik járja be a címet, és hívja az elsőt. A fejezet ezt a feladatot így nem mutatta meg; a karakterenkénti bejárás a [4. fejezetből](chapter:P4) ismerős. Az ellenőrzés sok címmel hívja meg a függvényt, a szélső esetekkel együtt.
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

:::hint for=gy-ipv4 level=1
Először csak egyetlen számot ellenőrizz: írj egy függvényt, amely a `"168"`-ra igazat, a `"256"`-ra, az `"01"`-re, az `"a"`-ra és az üres szövegre hamisat ad. Ezt külön ki is próbálhatod. Utána jön a cím: gyűjtsd a karaktereket egy szövegbe, és minden pontnál nézd meg, mi gyűlt össze.
:::

:::hint for=gy-ipv4 level=2
A bejáró függvényben két gyűjtőváltozó kell: `resz = ""` és `pontok = 0`. Pontnál: ha a `resz` nem érvényes, `return False`; különben nő a `pontok`, és a `resz` újra üres. A ciklus után az utolsó szám még ellenőrizetlen, mert utána nincs pont: `return pontok == 3 and ervenyes_szam(resz)`.
:::

:::solution for=gy-ipv4
A gondolatmenet: a feladat két kérdésből áll. Jó-e **egy** szám? És négy ilyen van-e, pontokkal elválasztva? Az elsőre az `ervenyes_szam` felel három vizsgálattal: nem üres, és minden karaktere a `0`–`9` jelek egyike; nincs fölösleges kezdő nulla (az egyetlen `0` viszont jó), és legfeljebb 255. A második a bejárás. A ciklus az első rossz résznél `return False`-szal kilép. A végén két feltétel marad: pontosan három pont volt, és az utolsó, pont nélkül záruló rész is jó.

Ellenőrzés: `0.0.0.0` és `255.255.255.255` érvényes; `1.2.3` (két pont), `1.2.3.4.5` (négy pont), `1..2.3` (üres rész), `1.2.3.` (üres utolsó rész), `1.2.3.256`, `01.2.3.4` és `1.2.3.a` érvénytelen.

Tipikus hibák: (1) kimarad az utolsó rész ellenőrzése, ekkor az `1.2.3.999` érvényes lesz; (2) nem számolja a pontokat, ekkor az `1.2.3` is átmegy; (3) a kezdő nulla tiltása az egyetlen `0`-t is elutasítja, ekkor a `10.0.0.1` rossz lesz. Éles programban ezt nem magad írod meg: a standard könyvtár `ipaddress` modulja ellenőrzi a címeket. A feladat ellenőrzése is ahhoz hasonlítja a függvényedet.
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

:::check id=k-print-vagy-return objective="o1 o4"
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

:::check id=k-modul objective=o5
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
- L1: A `ceil` függvényhez.
- L3: Az első függvény csak számokkal dolgozik.
- L4: A leírás mindhárom lehetséges eredményt megnevezi.
- L5: Ha már tele van,
- L6: 0 nap.
- L7: Ha nem nő (vagy csökken),
- L8: nincs ilyen nap. Ez a vizsgálat az osztást is védi.
- L9: A hátralévő hely osztva a napi növekedéssel, felfelé kerekítve.
- L11: A második függvény a szöveget állítja össze. A növekedés elhagyható.
- L12: A leírás.
- L13: Az első függvény hívása.
- L14: Előbb a hiányzó érték,
- L15: saját szöveggel;
- L16: utána a 0,
- L17: ez a megtelt lemez;
- L18: végül a szokásos eset.
- L20: (500 − 365) / 20 = 6,75, felfelé 7.
- L21: A növekedés alapértéke 0, ezért nem telik meg.
- L22: Tele van.
- L23: Pontosan 5 nap.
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
- Egy hosszú programot úgy bontasz fel, hogy minden önálló lépésnek nevet adsz. Ami változik, abból paraméter lesz; a kis függvényeket külön próbálod ki.
- Következik a [6. fejezet](chapter:P6): listák és tuple-ök. A monitor meg tudja jegyezni az összes szerver adatát, és rendezni is tudja őket.
:::
