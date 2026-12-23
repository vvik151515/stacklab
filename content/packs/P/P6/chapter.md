---
id: P6
title: "Listák és tuple-ök"
title_en: "Lists and tuples"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Listát hozol létre, indexelsz, bővítesz, törölsz belőle, és sorszámmal vagy egy másik listával párban járod be.", competency: python}
  - {id: o2, text: "Megmondod, mikor mutat két név ugyanarra a listára, és mikor kell másolat, bejárás közbeni törlésnél és alapértéknél is.", competency: python}
  - {id: o3, text: "Összetartozó adatokat tuple-be teszel, kicsomagolod őket, és függvényből több értéket adsz vissza.", competency: python}
  - {id: o4, text: "Listát rendezel a kívánt szempont szerint (key, lambda, reverse), és tudod, mikor kell sort és mikor sorted.", competency: python}
  - {id: o5, text: "Listából szűrt vagy átalakított listát készítesz, és összesíted (sum, min, max, any, all, átlag, medián).", competency: python}
  - {id: o6, text: "Szövegsorokat mezőkre bontasz és újra összeraksz (split, join), és a mezőket a megfelelő típusra alakítod.", competency: python}
terms: [lista, elem, tuple, kicsomagolás, referencia, másolat, rendezési kulcs, stabil rendezés, listaértelmezés, generátorkifejezés, medián, percentilis]
exempt: {}
---

# Listák és tuple-ök

Az [5. fejezet](chapter:P5) szervermonitora szépen tagolt, de feledékeny: amint kiír egy szervert, elveszíti az adatait. Tudja, melyik volt a legtelibb, de nem tudja megmondani, melyik a három legtelibb, és nem tudja a kritikus szervereket a jelentés elejére tenni. Ehhez az összes adatnak egyszerre kellene meglennie, és változóból nem lehet annyit felvenni, ahány szerver majd jön.

Erre való a **lista**: egyetlen név alatt akárhány érték, sorrendben. A párja a **tuple**, amely néhány összetartozó értéket fog össze, például egy szerver nevét és két százalékát.

A fejezet végén a monitor megjegyzi az összes szervert, súlyosság szerint rendezi őket, és táblázatot ír. Közben megtanulsz egy parancs kimenetéből adatot kinyerni, és kiderül az is, miért csal az átlag a válaszidőknél.

:::prereq chapter=P5
Az [5. fejezetből](chapter:P5) ezekre lesz szükség:

- A függvény paramétereket kap, és `return`-nel ad vissza értéket; `return` nélkül a hívás értéke `None`.
- Az alapértelmezett értéket a Python egyszer, a definíciónál számolja ki. Ennek most lesz következménye.
- Az `is None` a hiányzó értéket vizsgálja.

A korábbiakból: a szövegek indexelése és szeletelése (`s[0]`, `s[-1]`, `s[1:3]`) a listáknál ugyanígy működik, és a `for` a listán is végigmegy.
:::

## Sok érték egy név alatt

A [[lista]] szögletes zárójelben, vesszővel elválasztva sorolja fel az értékeit. Egy értéke az [[elem]]. Amit a szövegek indexeléséről tudsz, az itt is érvényes: az első elem indexe 0, az utolsóé −1.

```python id=ex1 level=1
szabad_gb = [120, 35, 410, 8]
print(szabad_gb)
print("Lemezek száma:", len(szabad_gb))
print("Első:", szabad_gb[0], "utolsó:", szabad_gb[-1])
print("Középső kettő:", szabad_gb[1:3])
print("Van 8 GB-os?", 8 in szabad_gb)
for gb in szabad_gb:
    if gb < 50:
        print("Kevés a hely:", gb, "GB")
```

```output for=ex1
[120, 35, 410, 8]
Lemezek száma: 4
Első: 120 utolsó: 8
Középső kettő: [35, 410]
Van 8 GB-os? True
Kevés a hely: 35 GB
Kevés a hely: 8 GB
```

:::explain for=ex1
- L1: Négy szám egy név alatt, sorrendben.
- L2: A lista kiírva úgy néz ki, ahogy a programban leírnád.
- L3: A `len` az elemek számát adja.
- L4: Az első elem a 0. indexen van, az utolsó a −1-en.
- L5: A szelet is lista: az 1. és a 2. indexű elem, a 3. már nem.
- L6: Az `in` azt vizsgálja, van-e ilyen értékű elem.
- L7: A `for` sorban minden elemet megad, index nélkül.
- L8: A feltétel az aktuális elemre vonatkozik.
- L9: Két lemezre teljesül.
:::

Ha olyan indexet kérsz, amely nincs, a program leáll. A három elem indexe 0, 1 és 2, ezért a 3-as már kívül esik:

```python id=ex2 level=1 expect=error
szerverek = ["web01", "db01", "mail01"]
print(szerverek[3])
```

```output for=ex2
IndexError: list index out of range
```

:::explain for=ex2
- L1: Három elem, az utolsó indexe 2.
- L2: Nincs 3-as index. Az utolsó elemhez a `szerverek[-1]` a biztos út, mert a lista hosszától függetlenül jó.
:::

A lista elemei cserélhetők, bővíthetők, törölhetők. Egy frissítési várólistán ez így néz ki:

```python id=ex3 level=1
varolista = ["web01", "db01"]
varolista.append("mail01")
varolista.insert(0, "fw01")
varolista.extend(["log01", "web02"])
print(varolista)

kesz = varolista.pop(0)
print("Frissítve:", kesz)
varolista.remove("mail01")
del varolista[-1]
varolista[0] = "web01-uj"
print(varolista)
print("A db01 indexe:", varolista.index("db01"))
```

```output for=ex3
['fw01', 'web01', 'db01', 'mail01', 'log01', 'web02']
Frissítve: fw01
['web01-uj', 'db01', 'log01']
A db01 indexe: 1
```

:::explain for=ex3
- L1: Két szerver vár.
- L2: Az `append` egy elemet tesz a lista végére.
- L3: Az `insert` a megadott index elé szúr be: a tűzfal előre kerül.
- L4: Az `extend` egy másik lista minden elemét hozzáfűzi.
- L5: Hat szerver.
- L7: A `pop(0)` kiveszi az első elemet, és vissza is adja. Zárójelben szám nélkül az utolsót veszi ki.
- L8: A kivett érték a `kesz` változóban van.
- L9: A `remove` érték szerint töröl: az első egyezőt.
- L10: A `del` index szerint töröl, itt az utolsót.
- L11: Az indexelt értékadás lecseréli az elemet.
- L12: Három szerver maradt.
- L13: Az `index` megkeresi az értéket, és a helyét adja.
:::

:::concept id=fo-lista covers="list bi:list del meth:append meth:extend meth:insert meth:pop meth:remove meth:index" title="A lista"
**Milyen problémát old meg?** Előre nem tudod, hány szerver, naplósor vagy mérés lesz. Külön változókkal (`szerver1`, `szerver2`, …) ezt nem lehet kezelni, és ciklusban sem lehet végigmenni rajtuk. A listában akárhány érték elfér, és a sorrendjük is megmarad.

**Hogyan működik?** Az elemek sorszámozott helyeken állnak, 0-tól. A lista **módosítható**: az `append`, `insert`, `extend`, `pop`, `remove`, `del` és az indexelt értékadás ugyanazt a listát változtatja meg, nem újat készít. Üres listát a `[]` ad, a `list(...)` pedig bármiből listát készít, amin a `for` végig tud menni: `list(range(3))` értéke `[0, 1, 2]`.

**Mire használjuk?** Egyforma jellegű dolgok sorozatára: szerverek, mérések, naplósorok, fájlnevek, feladatok várólistája. A gyűjtés szokásos menete: üres lista a ciklus előtt, `append` a ciklusban.

**Mire figyelj?** A nem létező index `IndexError`, a hiányzó érték a `remove` és az `index` esetén `ValueError`; ha nem biztos, hogy benne van, előbb kérdezd meg az `in`-nel. Az `append(["a", "b"])` egyetlen elemként teszi be a listát, két elemhez `extend` kell. Az `append` és a társai `None`-t adnak vissza, ezért a `lista = lista.append(x)` elveszíti a listát.
:::

:::claim id=c-append
Azok a listametódusok, amelyek csak módosítják a listát (például `insert`, `remove`, `sort`), helyben dolgoznak, és `None`-t adnak vissza. Ezért a `rendezett = lista.sort()` után a `rendezett` értéke `None`, a rendezett adat pedig a `lista`-ban van.
:::

:::claim id=c-remove
A `remove(x)` az első olyan elemet törli, amelynek értéke `x`; ha nincs ilyen, `ValueError` keletkezik.
:::

## Két név, egy lista

Számoknál és szövegeknél eddig nem számított, mi történik pontosan a `b = a` sorban. Listánál számít, mert a lista megváltoztatható.

```python id=ex4 level=2
eredeti = ["web01", "db01"]
masik = eredeti
masolat = eredeti[:]
masik.append("mail01")
print("eredeti:", eredeti)
print("masik:", masik)
print("masolat:", masolat)
print(masik is eredeti, masolat is eredeti)
```

:::prediction id=pred-ketnev objective=o2 for=ex4 lines=3
Mielőtt futtatod: a `mail01` csak a `masik` nevű listához kerül. Mi lesz a három kiírt sor?
:::

```output for=ex4
eredeti: ['web01', 'db01', 'mail01']
masik: ['web01', 'db01', 'mail01']
masolat: ['web01', 'db01']
True False
```

:::explain for=ex4
- L1: Létrejön egy lista, az `eredeti` név mutat rá.
- L2: Nem készül új lista: a `masik` név ugyanarra mutat.
- L3: A teljes szelet új lista, ugyanazokkal az elemekkel.
- L4-6: Az egyetlen közös lista bővül, ezért az `eredeti` néven is három elem látszik, és a `masik` néven is.
- L7: A másolat a két elemmel maradt.
- L8: Az `is` azt mondja meg, hogy két név **ugyanarra** az objektumra mutat-e.
:::

:::figure id=f-ketnev src=ketnev.svg alt="Balra három név: eredeti, masik, masolat. Az eredeti és a masik nyila ugyanahhoz a listához vezet, amelynek elemei web01, db01 és mail01. A masolat nyila egy másik listához vezet, amelynek elemei web01 és db01. Az első listánál felirat: a masik.append("mail01") ezt bővítette, ezért két néven is látszik."
Az értékadás nevet köt a listához, nem másol. A StackLab **Lépésenként** gombja ezt ki is írja: a közös listánál megjelenik, hogy „ugyanaz a lista: eredeti”.
:::

:::concept id=fo-referencia covers="list" title="Név és lista: referencia vagy másolat"
**Milyen problémát old meg?** Egy lista nagy is lehet. Ha minden értékadás és függvényhívás lemásolná, az lassú volna, és egy függvény nem tudna a hívó listájába gyűjteni. A Python ezért a nevet köti hozzá a már létező listához.

**Hogyan működik?** A változó egy [[referencia]]: az objektumra mutat, nem tartalmazza. A `b = a` után két név mutat egyetlen listára, és a függvény paramétere is a hívó listájára mutat. [[másolat|Másolatot]] külön kell kérni: `a[:]` vagy `list(a)`. Az `==` a tartalmat hasonlítja össze, az `is` azt, hogy ugyanaz az objektum-e.

**Mire használjuk?** Ha egy függvénynek el kell rendeznie vagy rövidítenie a kapott listát, de a hívóé nem változhat, másolattal dolgozunk. A közös lista akkor jó, ha a cél éppen az, hogy több rész ugyanabba gyűjtsön.

**Mire figyelj?** A másolat egyszintű: ha a listában listák vannak, a belső listák közösek maradnak. Számnál, szövegnél és tuple-nél a közös referencia nem okoz meglepetést, mert azokat nem lehet megváltoztatni.
:::

:::claim id=c-binding
A Pythonban az értékadás nem másol objektumot, hanem kapcsolatot hoz létre a név és az objektum között. A módosítható gyűjteményeknél ezért néha másolat kell, hogy az egyik módosítása ne érintse a másikat.
:::

### Bejárás közben ne törölj

A közös lista másik következménye: ha a `for` éppen egy listán megy végig, és közben törölsz belőle, a hátralévő elemek eggyel előrébb csúsznak, és a ciklus átlép egyet.

```python id=ex5 level=2
szerverek = ["web01", "teszt1", "teszt2", "db01"]
for nev in szerverek:
    if nev.startswith("teszt"):
        szerverek.remove(nev)
print("Bejárás közben törölve:", szerverek)

szerverek = ["web01", "teszt1", "teszt2", "db01"]
eles = []
for nev in szerverek:
    if not nev.startswith("teszt"):
        eles.append(nev)
print("Új listába gyűjtve:", eles)
```

```output for=ex5
Bejárás közben törölve: ['web01', 'teszt2', 'db01']
Új listába gyűjtve: ['web01', 'db01']
```

:::explain for=ex5
- L1: Két tesztgép van a listában, egymás mellett.
- L2: A ciklus belül sorszámmal lépked: 0., 1., 2. elem.
- L3-4: Az 1. helyen a `teszt1` áll, ezt törli. A `teszt2` ekkor az 1. helyre csúszik, a ciklus viszont a 2.-kal folytatja.
- L5: A `teszt2` bent maradt, hibaüzenet nélkül.
- L7: Ugyanaz a kiindulás.
- L8-9: A megoldás: egy új, üres lista, a régin pedig csak végigmegyünk.
- L10-11: Ami marad, az az újba kerül.
- L12: Csak az éles szerverek.
:::

:::claim id=c-iterate
Az a kód, amely bejárás közben módosítja ugyanazt a gyűjteményt, könnyen hibás lesz. Egyszerűbb a gyűjtemény másolatán végigmenni, vagy új gyűjteményt készíteni.
:::

### A lista mint alapérték

Az előző fejezet megígérte: az alapértéket a Python egyszer, a definíciónál hozza létre. Listánál ez azt jelenti, hogy minden hívás **ugyanazt** a listát kapja.

```python id=ex6 level=2
def naploz_hibas(uzenet, naplo=[]):
    naplo.append(uzenet)
    return naplo

def naploz(uzenet, naplo=None):
    if naplo is None:
        naplo = []
    naplo.append(uzenet)
    return naplo

naploz_hibas("web01 indul")
print(naploz_hibas("db01 indul"))
naploz("web01 indul")
print(naploz("db01 indul"))
```

```output for=ex6
['web01 indul', 'db01 indul']
['db01 indul']
```

:::explain for=ex6
- L1: Az üres lista a definíció végrehajtásakor jön létre, egyszer.
- L2-3: Az `append` ezt az egy listát bővíti, és a függvény ezt adja vissza.
- L5: A jó változat alapértéke `None`: ez csak jelzés.
- L6-7: Ha a hívó nem adott listát, minden híváskor új, üres lista készül.
- L8: Ez már csak az adott hívásé.
- L9: Visszaadjuk.
- L11-12: Az első hívás üzenete a közös alapértékben marad, ezért a második hívás eredményében is ott van.
- L13-14: Ugyanez a két hívás a jó változattal: csak a saját üzenete szerepel benne.
:::

:::claim id=c-mutable-default
Az alapérték kiértékelése egyszer történik meg. Ez akkor számít, ha az alapérték módosítható objektum, például lista: a függvény a hívások során átadott értékeket halmozza benne.
:::

## Összetartozó adatok: tuple

Egy szervernek neve, foglalt és teljes tárhelye van. Ez a három érték együtt jelent valamit, a helyük pedig meghatározza, melyik micsoda. Az ilyen kis csomag a [[tuple]].

```python id=ex7 level=2
szerver = ("db01", 365, 500)
print(szerver[0], len(szerver))

nev, foglalt, meret = szerver
print(f"{nev}: {foglalt / meret * 100:.0f}%")

def ora_perc(percek):
    """Percek óra és perc alakban."""
    return percek // 60, percek % 60

ora, perc = ora_perc(135)
print(ora, "óra", perc, "perc")

elso, *tobbi = ["fw01", "web01", "db01"]
print("Először:", elso, "- utána:", tobbi)

elsodleges, tartalek = "db01", "db02"
elsodleges, tartalek = tartalek, elsodleges
print("Átállás után:", elsodleges)
```

```output for=ex7
db01 3
db01: 73%
2 óra 15 perc
Először: fw01 - utána: ['web01', 'db01']
Átállás után: db02
```

:::explain for=ex7
- L1: Három összetartozó érték, kerek zárójelben.
- L2: Indexelni ugyanúgy lehet, mint a listát, és a `len` is működik.
- L4: [[kicsomagolás|Kicsomagolás]]: balra három név, jobbra három érték, sorrendben.
- L5: A nevek olvashatóbbak, mint a `szerver[1] / szerver[2]`.
- L7: Egy függvény, amelynek két eredménye van.
- L8: A leírás.
- L9: A vesszővel elválasztott két érték egyetlen tuple. A tuple-t a vessző hozza létre, a zárójel itt elhagyható.
- L11: A hívó rögtön kicsomagolja.
- L12: 135 perc: 2 óra 15 perc.
- L14: A csillagos név a maradékot kapja, mindig listában.
- L15: Egy elem elöl, kettő a maradékban.
- L17: Két név egy sorban.
- L18: Csere: a jobb oldal előbb tuple-lé áll össze, és csak utána kap értéket a két név. Segédváltozó nem kell.
- L19: A szerepek felcserélődtek.
:::

A tuple nem módosítható. Ez védelem: ha egyszer összeállt, egy távoli függvény sem írhatja át.

```python id=ex8 level=2 expect=error
szerver = ("db01", 365, 500)
szerver[1] = 400
```

```output for=ex8
TypeError: 'tuple' object does not support item assignment
```

:::explain for=ex8
- L1: Egy szerver adatai.
- L2: Az értékadás hibát ad. Ha új érték kell, új tuple készül: `szerver = ("db01", 400, 500)`.
:::

:::concept id=fo-tuple covers="tuple bi:tuple unpack star-expr" title="Tuple és kicsomagolás"
**Milyen problémát old meg?** Néhány érték mindig együtt jár: név és méret, kezdet és vég, óra és perc. Külön listákban tartva könnyen elcsúsznak egymáshoz képest. Egy függvénynek is lehet két eredménye, `return` viszont egyszerre csak egy fut le.

**Hogyan működik?** A tuple vesszővel elválasztott értékek sorozata, többnyire zárójelben. Létrehozás után nem változtatható. A kicsomagolás a helyük szerint nevekhez rendeli az értékeket: `nev, meret = adat`. Egy csillagos név (`*tobbi`) a maradékot gyűjti listába. A `tuple(lista)` listából készít tuple-t.

**Mire használjuk?** Egy rekordra, amelynek minden helye mást jelent; több eredmény visszaadására; két változó cseréjére. A szervermonitor adata **tuple-ök listája** lesz: a lista a szerverek sora, minden eleme egy szerver.

**Mire figyelj?** Az egyelemű tuple-höz is kell a vessző: `("db01",)`; a `("db01")` csak egy szöveg zárójelben. Ha a nevek és az értékek száma eltér, `ValueError` jön. Háromnál-négynél több mezőnél már nehéz fejben tartani, melyik hely mi: erre a [7. fejezet](chapter:P7) szótára, majd a [42. fejezet](chapter:P14a) osztályai adnak jobb megoldást.
:::

:::claim id=c-tuple
A tuple-t a vessző hozza létre, nem a zárójel. A zárójel elhagyható, kivéve az üres tuple-nél, vagy ha az egyértelműség miatt szükséges.
:::

:::claim id=c-star-list
A csillagos célnál a megmaradt elemek listája kerül a csillagos névhez; ez a lista üres is lehet.
:::

## Bejárás sorszámmal és párban

A `for` elemeket ad, indexet nem. Ha a sorszám is kell, vagy két lista járna együtt, nem kell `range`-dzsel indexelni: erre kész függvények vannak, amelyek minden körben egy tuple-t adnak.

```python id=ex9 level=2
nevek = ["web01", "db01", "mail01"]
szazalekok = [73, 91, 40]

for sorszam, nev in enumerate(nevek, start=1):
    print(f"{sorszam}. {nev}")

for nev, szazalek in zip(nevek, szazalekok):
    print(f"{nev:<7}{szazalek:>4}%")

print("Leállítási sorrend:", list(reversed(nevek)))
print(list(zip(nevek, szazalekok)))
```

```output for=ex9
1. web01
2. db01
3. mail01
web01    73%
db01     91%
mail01   40%
Leállítási sorrend: ['mail01', 'db01', 'web01']
[('web01', 73), ('db01', 91), ('mail01', 40)]
```

:::explain for=ex9
- L1: Két lista, amelyek ugyanazokról a szerverekről szólnak.
- L2: Az azonos indexű elemek tartoznak össze.
- L4: Az `enumerate` a sorszámot és az elemet adja. A `start=1` miatt 1-től számol.
- L5: Számozott lista.
- L7: A `zip` párba állítja a két lista elemeit.
- L8: Egy sor: név balra, szám jobbra igazítva.
- L10: A `reversed` hátulról előre ad elemeket. Amit utoljára indítottál, azt állítod le először.
- L11: A `list` megmutatja, mit ad a `zip`: tuple-öket.
:::

:::concept id=fo-bejaras covers="bi:enumerate bi:zip bi:reversed" title="enumerate, zip, reversed"
**Milyen problémát old meg?** Az indexszel írt ciklus (`for i in range(len(nevek)):`) hosszú, és minden `nevek[i]` egy újabb hely, ahol el lehet téveszteni az indexet. A három függvény a szokásos bejárásokat indexelés nélkül adja.

**Hogyan működik?** Egyik sem készít új listát, hanem körönként adja a következő értéket. Az `enumerate(lista, start=0)` (sorszám, elem) párokat, a `zip(a, b)` az azonos helyen álló elemek párjait, a `reversed(lista)` az elemeket hátulról. Az eredeti lista nem változik.

**Mire használjuk?** Számozott kiíratásra, sorszámmal ellátott hibaüzenetre („a 3. sor hibás”), két összetartozó lista együttes bejárására, fordított sorrendű leállításra.

**Mire figyelj?** A `zip` a rövidebb lista végén megáll, a fölösleg hibaüzenet nélkül kimarad. Ha a két listának egyforma hosszúnak kell lennie, írd ezt: `zip(a, b, strict=True)`; eltérésnél így `ValueError` jön. A `print(zip(a, b))` nem az elemeket mutatja, ahhoz `list(...)` kell köré.
:::

:::claim id=c-zip
A `zip` alapesetben megáll, amikor a legrövidebb bemenet elfogy, a hosszabbak maradékát figyelmen kívül hagyja. A `strict=True` argumentummal eltérő hosszúságnál `ValueError` keletkezik.
:::

## Új lista egy másikból

A leggyakoribb listás ciklus így néz ki: üres lista, végigmenni, feltétel, `append`. Erre van egy tömör forma, a [[listaértelmezés]].

```python id=ex10 level=2
foglaltsag = [73, 91, 40, 88, 95]

magas = []
for ertek in foglaltsag:
    if ertek >= 85:
        magas.append(ertek)
print(magas)

print([ertek for ertek in foglaltsag if ertek >= 85])
print([100 - ertek for ertek in foglaltsag])
print(["RIASZT" if ertek >= 90 else "ok" for ertek in foglaltsag])
```

```output for=ex10
[91, 88, 95]
[91, 88, 95]
[27, 9, 60, 12, 5]
['ok', 'RIASZT', 'ok', 'ok', 'RIASZT']
```

:::explain for=ex10
- L1: Öt lemez foglaltsága százalékban.
- L3-6: A hosszú forma: üres lista, bejárás, feltétel, gyűjtés.
- L7: Három elem maradt.
- L9: Ugyanaz egy sorban: **mit** gyűjtünk, **min** megyünk végig, **melyikek** kellenek.
- L10: Feltétel nélkül minden elemből lesz egy új: itt a szabad hely.
- L11: A feltételes kifejezés elöl áll, mert az a gyűjtött értéket dönti el. A lista hossza nem változik.
:::

:::concept id=fo-comprehension covers="comprehension genexp" title="Listaértelmezés és generátorkifejezés"
**Milyen problémát old meg?** Szűrni és átalakítani minden adatfeldolgozó programban kell. A négysoros ciklus helyett egy sor elég, és az olvasó azonnal látja, hogy új lista készül, más nem történik.

**Hogyan működik?** A `[kifejezés for elem in lista if feltétel]` végigmegy a listán, kihagyja azokat az elemeket, amelyekre a feltétel hamis, a többihez kiszámolja a kifejezést, és új listába teszi. Az eredeti nem változik. Szögletes zárójel nélkül, egy függvény argumentumaként ez [[generátorkifejezés]]: `sum(gb for gb in meretek if gb > 100)`. Ez nem épít listát, hanem egyesével adja az értékeket.

**Mire használjuk?** Listaértelmezést, ha a kész lista kell; generátorkifejezést, ha csak összesítjük: `sum`, `any`, `all`, `max`.

**Mire figyelj?** Ha egy sorban már két feltétel és egy bonyolult számítás van, a rendes ciklus olvashatóbb. Csak azért ne írj listaértelmezést, hogy minden elemre meghívj egy `print`-et: arra a `for` való.
:::

:::claim id=c-listcomp
A listaértelmezés szögletes zárójelben egy kifejezésből, utána egy `for` részből, majd további `for` vagy `if` részekből áll. Az eredménye új lista.
:::

## Összesítés

Az összegzést és a maximumkeresést a [4. fejezetben](chapter:P4) gyűjtőváltozóval írtad meg. Listánál ezekre is van kész függvény.

```python id=ex11 level=2
import statistics

valaszidok = [42, 38, 45, 40, 39, 1870, 41]
print("Darab:", len(valaszidok), "összeg:", sum(valaszidok))
print("Leggyorsabb:", min(valaszidok), "leglassabb:", max(valaszidok))
print(f"Átlag: {statistics.mean(valaszidok):.1f} ms")
print("Medián:", statistics.median(valaszidok), "ms")
print("Van 1 másodpercnél lassabb?", any(ms > 1000 for ms in valaszidok))
print("Mind 2 másodpercen belüli?", all(ms <= 2000 for ms in valaszidok))
print("50 ms alatti kérések:", sum(1 for ms in valaszidok if ms < 50))
```

```output for=ex11
Darab: 7 összeg: 2115
Leggyorsabb: 38 leglassabb: 1870
Átlag: 302.1 ms
Medián: 41 ms
Van 1 másodpercnél lassabb? True
Mind 2 másodpercen belüli? True
50 ms alatti kérések: 6
```

:::explain for=ex11
- L1: A `statistics` modul az átlaghoz és a mediánhoz.
- L3: Hét kérés válaszideje ezredmásodpercben. Egy közülük nagyon lassú volt.
- L4: A `sum` összead.
- L5: A `min` és a `max` a két szélső érték.
- L6: Az átlag 302 ms, pedig ilyen kérés nem is volt: az egyetlen lassú felhúzta.
- L7: A [[medián]] a sorba rendezett értékek közül a középső: 41 ms. Ez mutatja a tipikus kérést.
- L8: Az `any` igaz, ha legalább egy elemre teljesül.
- L9: Az `all` igaz, ha mindegyikre.
- L10: Számlálás: minden megfelelő elem 1-et ad az összeghez.
:::

:::concept id=fo-osszesites covers="bi:sum bi:min bi:max bi:any bi:all mod:statistics" title="Lista összesítése"
**Milyen problémát old meg?** Egy mérési sorból egyetlen szám vagy igen–nem válasz kell: mennyi az összes hely, melyik a legtelibb, van-e hibás. A kész függvény rövidebb a gyűjtőváltozós ciklusnál, és nem lehet elrontani a kezdőértékét.

**Hogyan működik?** Mind végigmegy az elemeken. A `sum` összead, a `min` és a `max` a szélső értéket adja, az `any` és az `all` logikai értékeket összesít, és megáll, amint az eredmény eldőlt. A `statistics.mean` az átlag, a `statistics.median` a középső érték; páros számú elemnél a két középső átlaga.

**Mire használjuk?** Összes foglalt hely, leglassabb kérés, „minden mentés sikeres volt?”, tipikus válaszidő.

**Mire figyelj?** Üres listánál a `sum` 0, az `any` hamis, az `all` igaz, a `min` és a `max` viszont `ValueError`, az átlag és a medián pedig `StatisticsError`. Ha a lista üres is lehet, vizsgáld meg előbb: `if lista:`, vagy adj alapértéket: `max(lista, default=0)`. Az `all([])` igaz értéke is becsaphat: a „minden mentés sikeres” akkor is igaz, ha egyetlen mentés sem futott.
:::

:::claim id=c-median
A `statistics.median` a középső értéket adja; páros számú adatnál a két középső érték átlagát. A mediánt kevésbé befolyásolják a kiugró értékek, mint az átlagot.
:::

:::claim id=c-all-empty
Az `all` akkor is igazat ad, ha a bejárt sorozat üres.
:::

## Rendezés

A rendezés két formában létezik. A `sorted(lista)` új, rendezett listát ad vissza. A `lista.sort()` magát a listát rendezi át, és `None`-t ad vissza. Mindkettőnek megmondhatod, **mi szerint** rendezzen.

```python id=ex12 level=2
szerverek = [("web01", 73), ("log01", 91), ("mail01", 40), ("db01", 91)]

def foglaltsag(szerver):
    return szerver[1]

print(sorted(szerverek))
print(sorted(szerverek, key=foglaltsag))
print(sorted(szerverek, key=lambda sz: sz[1], reverse=True))
print(sorted(szerverek, key=lambda sz: (-sz[1], sz[0])))
print("Első még mindig:", szerverek[0])
szerverek.sort(key=foglaltsag, reverse=True)
print("Rendezés után:", szerverek[0])
```

```output for=ex12
[('db01', 91), ('log01', 91), ('mail01', 40), ('web01', 73)]
[('mail01', 40), ('web01', 73), ('log01', 91), ('db01', 91)]
[('log01', 91), ('db01', 91), ('web01', 73), ('mail01', 40)]
[('db01', 91), ('log01', 91), ('web01', 73), ('mail01', 40)]
Első még mindig: ('web01', 73)
Rendezés után: ('log01', 91)
```

:::explain for=ex12
- L1: Négy szerver, név és foglaltság. Kettő egyformán 91%.
- L3: Egy függvény, amely a szerverből kiveszi a rendezés szempontját.
- L4: A második elem a százalék.
- L6: Kulcs nélkül a tuple-ök az első elemük szerint rendeződnek: név szerint.
- L7: A `key` egy függvényt kap, zárójel nélkül. A `sorted` minden elemre meghívja, és az eredmények szerint rendez.
- L8: A `lambda` ugyanaz névtelenül, helyben: kap egy `sz` elemet, és az `sz[1]` értéket adja. A `reverse=True` csökkenő sorrend.
- L9: Két szempont egy tuple-ben: előbb a százalék csökkenően (ezért a mínusz), egyezésnél a név szerint.
- L10: A `sorted` az eredeti listát nem változtatta meg.
- L11: A `sort` helyben rendez.
- L12: Most már maga a lista rendezett.
:::

A két 91%-os szerver a `reverse=True` sorban az eredeti sorrendben maradt (`log01`, `db01`). Ez nem véletlen: a Python rendezése [[stabil rendezés|stabil]], az egyformának számító elemek sorrendjét megtartja.

:::concept id=fo-rendezes covers="bi:sorted meth:sort lambda" title="Rendezés: sorted, sort, key, lambda"
**Milyen problémát old meg?** A jelentés elejére a legsúlyosabb eset kell, a legrégebbi mentés, a leglassabb kérés. A „három legnagyobb” is rendezéssel a legegyszerűbb: rendezés, majd `[:3]`.

**Hogyan működik?** A [[rendezési kulcs]] egy függvény, amely az elemből kiszámolja, mi alapján hasonlítsa össze a rendezés. A `lambda paraméter: kifejezés` egy ilyen kis függvény, név és `return` nélkül: a kifejezés értéke az eredménye. Ha a kulcs tuple, előbb az első elem dönt, egyezésnél a második. A `sorted` új listát ad, a `sort` a meglévőt rendezi át.

**Mire használjuk?** `sorted`-ot, ha az eredeti sorrendre még szükség van, vagy ha a listát paraméterben kaptad: a hívó listáját nem illik átrendezni. `sort`-ot a saját listádon, ha a régi sorrend már nem kell.

**Mire figyelj?** A `lista = lista.sort()` után a `lista` értéke `None`. A szövegként tárolt számok betűrendben rendeződnek: a `"100"` a `"91"` elé kerül, mert az `1` kisebb, mint a `9`. A nagybetűk a kisbetűk elé rendeződnek; ha ez zavar: `key=lambda nev: nev.lower()`. Vegyes típusokat (szám és szöveg) nem lehet együtt rendezni, ez `TypeError`.
:::

:::claim id=c-sort
A `list.sort` helyben módosítja a listát, és `None`-t ad vissza, hogy ne lehessen összetéveszteni az új listát adó `sorted` függvénnyel.
:::

:::claim id=c-stable
A Python rendezése garantáltan stabil: ha több rekordnak azonos a kulcsa, az eredeti sorrendjük megmarad.
:::

## Szövegből mezők: split és join

A naplók, a parancsok kimenete és az egyszerű beállítások szövegsorok. A `split` feldarabolja őket, a `join` összerakja a darabokat.

```python id=ex13 level=2
sor = "2026-12-22 08:15:02 web01 GET /index.html 200 42"
mezok = sor.split()
print(mezok)
datum, ido, gep, *keres = mezok
ora, perc, mp = ido.split(":")
print(gep, "- óra:", int(ora), "- válaszidő:", int(keres[-1]), "ms")
print(" | ".join([gep, ido, keres[1]]))

print("web01,,db01".split(","))
print("web01   db01".split())
print("web01   db01".split(" "))
```

```output for=ex13
['2026-12-22', '08:15:02', 'web01', 'GET', '/index.html', '200', '42']
web01 - óra: 8 - válaszidő: 42 ms
web01 | 08:15:02 | /index.html
['web01', '', 'db01']
['web01', 'db01']
['web01', '', '', 'db01']
```

:::explain for=ex13
- L1: Egy webszerver naplósora.
- L2: Argumentum nélkül a `split` a szóközöknél vág.
- L3: Hét mező, **mind szöveg**, a számok is.
- L4: Az első három mező nevet kap, a többi a `keres` listába kerül.
- L5: A `split(":")` a kettőspontnál vág: óra, perc, másodperc.
- L6: Számoláshoz át kell alakítani: az `int("08")` értéke 8.
- L7: A `join` az elválasztó szöveg metódusa: ezt teszi az elemek közé.
- L9: Megadott elválasztónál a két vessző között üres mező van, és az is számít.
- L10: Argumentum nélkül viszont bármennyi szóköz egyetlen elválasztó.
- L11: A `split(" ")` minden egyes szóköznél vág, ezért üres szövegek is keletkeznek.
:::

:::concept id=fo-split covers="meth:split meth:join" title="split és join"
**Milyen problémát old meg?** A `find` és a szeletelés egy-két mező kivételére jó, hét mezőnél már áttekinthetetlen. A `split` egy lépésben listát ad, ahonnan index vagy kicsomagolás szerint vehetők ki a mezők.

**Hogyan működik?** A `szoveg.split()` a szóközök, tabulátorok és sorvégek mentén vág, és az üres darabokat elhagyja. A `szoveg.split(",")` pontosan a megadott jelnél vág, az üres mezőket is megtartja. A `split(":", 1)` legfeljebb egyszer vág; a `split(maxsplit=2)` szóközöknél legfeljebb kétszer, a maradék egyben marad. Az `elvalaszto.join(lista)` szövegek listájából egyetlen szöveget készít.

**Mire használjuk?** Szóközzel igazított kimenethez (`df`, `ps`) argumentum nélkül, vesszős vagy kettőspontos adatnál elválasztóval. A `join` jelentéssorhoz, üzenethez, felsoroláshoz kell. Többsoros szöveget a `split("\n")` vág sorokra; a `\n` a sorvég jele.

**Mire figyelj?** Minden mező szöveg, a számokat `int`-tel vagy `float`-tal alakítod át. A `join` csak szövegeket fogad el: számoknál előbb `[str(x) for x in szamok]` kell. Az üres szöveg `split(",")` eredménye nem üres lista, hanem `[""]`, vagyis egy üres mező. Idézőjelek közé tett vesszőt a `split` nem ismer fel: az igazi CSV-fájlokhoz a [23. fejezet](chapter:P10) `csv` modulja való.
:::

:::claim id=c-split
Ha a `split` nem kap elválasztót, az egymás utáni térközöket egyetlen elválasztónak tekinti, és az eredmény elején és végén nincs üres szöveg. Megadott elválasztónál az egymás utániak között üres szövegek keletkeznek.
:::

## A gyakorlatban

:::practice id=pr-df kind=sysadmin
**Lemezek a df kimenetéből.** A Linux `df -BG` parancsa táblázatot ír ki a csatolt lemezekről. Egy ellenőrző szkriptnek ebből az kell, melyik csatolási pont mennyire telt meg, a legtelibbel az elején. A minta most egy többsoros szövegben áll a programban; valódi parancsot a [37. fejezetben](chapter:P13b) indítasz. A feldolgozás akkor is ugyanez marad.
:::

```python id=ex14 level=3
kimenet = """Filesystem 1G-blocks  Used Available Use% Mounted on
/dev/sda1       100G   73G       27G  73% /
/dev/sdb1       500G  455G       45G  91% /var
/dev/sdc1      1000G  120G      880G  12% /home
/dev/sdd1       200G  192G        8G  96% /srv/mentes"""

def lemezek(szoveg):
    """(csatolási pont, foglaltság) párok a df kimenetéből."""
    eredmeny = []
    for sor in szoveg.split("\n")[1:]:
        mezok = sor.split()
        szazalek = int(mezok[4].replace("%", ""))
        eredmeny.append((mezok[5], szazalek))
    return eredmeny

lista = lemezek(kimenet)
for hely, szazalek in sorted(lista, key=lambda lemez: lemez[1], reverse=True):
    jel = "RIASZTÁS" if szazalek >= 90 else ""
    print(f"{hely:<12}{szazalek:>4}%  {jel}")
print("Riasztás:", ", ".join([hely for hely, szazalek in lista if szazalek >= 90]))
```

```output for=ex14
/srv/mentes   96%  RIASZTÁS
/var          91%  RIASZTÁS
/             73%  
/home         12%  
Riasztás: /var, /srv/mentes
```

:::explain for=ex14
- L1: Háromszoros idézőjel: a szöveg több soros lehet. Az első sor a fejléc.
- L2: A gyökér, 73%.
- L3: A `/var`, 91%.
- L4: A `/home`, 12%.
- L5: A mentések helye, 96%.
- L7: A feldolgozás külön függvény, így más szöveggel is kipróbálható.
- L8: A leírás megadja, mit tartalmaz a visszaadott lista.
- L9: Ide gyűlnek a párok.
- L10: Sorokra vágás; a `[1:]` a fejlécet hagyja ki.
- L11: Az oszlopokat változó számú szóköz igazítja, ezért kell az argumentum nélküli `split`.
- L12: Az ötödik mező `73%` alakú: a jel nélkül már számmá alakítható.
- L13: Egy pár kerül a listába.
- L14: A kész lista.
- L16-17: A főprogram egyszer dolgozza fel a szöveget, és csökkenő foglaltság szerint megy végig rajta.
- L18: A jelzés csak 90%-tól jelenik meg.
- L19: Egy sor.
- L20: A riasztás szövege a szűrt nevekből, vesszővel összefűzve.
:::

:::practice id=pr-percentilis kind=enterprise
**Mit tapasztal, akinek a leglassabb válasz jut?** Egy szolgáltatás átlagos válaszideje jónak látszik, mégis panaszok jönnek. Az átlag elrejti a ritka, nagyon lassú kéréseket. A szolgáltatási célokat ezért percentilisben szokás megadni: a p95 az az érték, amelynél a kérések legalább 95%-a nem lassabb. A [[percentilis]] kiszámításához csak rendezni kell, és a megfelelő helyről kivenni egy elemet.
:::

```python id=ex15 level=3
import math
import statistics

def percentilis(ertekek, szazalek):
    """A legkisebb érték, amelynél az adatok ennyi százaléka nem nagyobb."""
    rendezett = sorted(ertekek)
    hely = math.ceil(szazalek * len(rendezett) / 100)
    return rendezett[hely - 1]

ms = [38, 41, 40, 39, 44, 42, 40, 43, 39, 41, 45, 40, 38, 42, 41, 43, 40, 39, 1250, 1870]
print(f"Átlag:  {statistics.mean(ms):7.1f} ms")
print(f"Medián: {statistics.median(ms):7.1f} ms")
for szazalek in [50, 90, 95, 99]:
    print(f"p{szazalek}:    {percentilis(ms, szazalek):7.1f} ms")
```

```output for=ex15
Átlag:    192.8 ms
Medián:    41.0 ms
p50:       41.0 ms
p90:       45.0 ms
p95:     1250.0 ms
p99:     1870.0 ms
```

:::explain for=ex15
- L1: A felfelé kerekítéshez.
- L2: Az átlaghoz és a mediánhoz.
- L4: A függvény a listát és a kért százalékot kapja.
- L5: A percentilisnek több elterjedt számítási módja van; ez a legegyszerűbb, a legközelebbi rang módszere.
- L6: A `sorted` új listát ad, a hívó adatai nem rendeződnek át.
- L7: 20 mérés 95%-a: a 19. helyen álló érték.
- L8: A 19. elem indexe 18.
- L10: Húsz mérés, közte két nagyon lassú.
- L11: Az átlag 193 ms körül van. Ilyen kérés nem volt.
- L12: A tipikus kérés 41 ms.
- L13: Négy percentilis.
- L14: A p90 még 45 ms, a p95 már 1250: minden tizedik kérés több mint egy másodpercig tart. Ezt a panaszt az átlagból nem lehetett kiolvasni.
:::

:::claim id=c-percentile
A Google SRE könyve szerint a mutatókat többnyire érdemesebb eloszlásként, nem átlagként kezelni, mert az átlag elrejtheti a kérések lassú végét; a magas percentilis (például a 99.) egy valószínű legrosszabb értéket mutat, az 50. (medián) a tipikus esetet.
:::

:::alternatives id=alt-gyujtemeny
| Megoldás | Példa | Előny | Hátrány | Mikor válaszd |
| --- | --- | --- | --- | --- |
| Külön változók | `szerver1`, `szerver2` | egyszerű | nem járható be, a számuk rögzített | két-három, különböző szerepű érték |
| Gyűjtőváltozó | `osszeg += gb` | nem kell memória az adatoknak | az egyes értékek elvesznek | ha csak az összesítés kell |
| Lista | `[73, 91, 40]` | akárhány elem, rendezhető, bővíthető | keresni csak végignézéssel lehet benne | egyforma jellegű dolgok sora |
| Tuple | `("db01", 91)` | nem változhat meg, könnyen kicsomagolható | a helyek jelentését tudni kell | egy rekord néhány mezővel, több visszaadott érték |
| Párhuzamos listák | `nevek`, `szazalekok` | készen jöhet így az adat | rendezésnél elcsúsznak egymástól | csak bemenetként; `zip`-pel fűzd össze |
| Szótár | `{"db01": 91}` | név szerint azonnal megtalálható | külön fogalom | a [7. fejezettől](chapter:P7), ha kulcs alapján keresel |
:::

:::misconception id=m-masolat
**Tévhit:** A `b = a` lemásolja a listát. **Valójában:** ugyanannak a listának lesz két neve. **Miért fontos:** ha az egyiken törölsz, a másikon is eltűnik, és a hibát a program egészen más részén veszed észre. Másolat: `a[:]` vagy `list(a)`.
:::

:::misconception id=m-sort-none
**Tévhit:** A `rendezett = lista.sort()` egy rendezett listát ad. **Valójában:** a `sort` helyben rendez, és `None`-t ad vissza. **Miért fontos:** a hiba csak a következő sorban jelentkezik, például így: `TypeError: 'NoneType' object is not iterable`. Új listához `sorted(lista)` kell.
:::

:::misconception id=m-torles
**Tévhit:** A `for` közben nyugodtan lehet törölni a bejárt listából. **Valójában:** az elemek előrébb csúsznak, és a törölt utáni elem kimarad. **Miért fontos:** a program sokszor jól működik, és csak akkor hibázik, amikor két törlendő elem kerül egymás mellé.
:::

:::misconception id=m-szamnak-latszik
**Tévhit:** Ha a `split` után a mező `"91"`, akkor az szám. **Valójában:** szöveg, amely számnak látszik. **Miért fontos:** a rendezés és a `max` nem ad hibát, csak rossz eredményt: szövegként a `"91"` nagyobb, mint a `"100"`.
:::

## Feladatok

:::worked id=mo-lassu
**A feladat** Egy webszerver naplójából a három leglassabb kérés kell, a lassúság sorrendjében, időponttal és útvonallal. Bemenet: többsoros szöveg, soronként időpont, útvonal, állapotkód, válaszidő ezredmásodpercben. Eredmény: legfeljebb három sor.

**Terv** Két lépés van, két függvénnyel. Az első a szövegből adatot készít: soronként egy tuple-t, amelyben a válaszidő már szám. A második rendez és levágja az első hármat. Azért jó külön, mert az elsőt a formátum határozza meg, a másodikat a kérdés. Ha holnap az 5xx kódú kérések kellenek, csak a második változik.

**Megvalósítás** Az első változat tömör, és hibaüzenet nélkül lefut:

```python runnable=false
sorok = naplo.split("\n")
print(sorted(sorok, key=lambda sor: sor.split()[3], reverse=True)[:3])
```

Az eredmény élén mégis a 95 ms-os kérés áll, a 30 000 ms-os pedig be sem kerül az első háromba. A válaszidő szöveg maradt, és szövegként a `"95"` és a `"42"` is nagyobb, mint a `"30000"`, mert az első karakter dönt. A kész változat a beolvasáskor alakít számmá:

```python id=ex16 level=3
naplo = """08:15:02 /index.html 200 42
08:15:03 /api/riport 200 1870
08:15:07 /login 401 95
08:15:09 /api/riport 504 30000
08:15:11 /kep.png 200 310"""

def keresek(szoveg):
    """(idő, útvonal, állapotkód, ms) tuple-ök listája."""
    eredmeny = []
    for sor in szoveg.split("\n"):
        ido, utvonal, kod, ms = sor.split()
        eredmeny.append((ido, utvonal, int(kod), int(ms)))
    return eredmeny

def leglassabbak(lista, darab=3):
    """A leglassabb kérések, csökkenő válaszidővel."""
    return sorted(lista, key=lambda keres: keres[3], reverse=True)[:darab]

for ido, utvonal, kod, ms in leglassabbak(keresek(naplo)):
    print(f"{ido}  {ms:>6} ms  {kod}  {utvonal}")
```

```output for=ex16
08:15:09   30000 ms  504  /api/riport
08:15:03    1870 ms  200  /api/riport
08:15:11     310 ms  200  /kep.png
```

**Ellenőrzés** Kézzel: az öt válaszidő közül a három legnagyobb 30000, 1870 és 310, ebben a sorrendben. A `leglassabbak(lista, 10)` mind az öt kérést adja, mert a szelet a lista végén túl nem okoz hibát. Üres listára üres lista jön. A tanulság: (1) a szöveget rögtön a beolvasáskor alakítsd a megfelelő típusra, utána már mindenki számmal dolgozik; (2) a szövegként rendezett szám nem ad hibát, csak rossz sorrendet, ezért olyan próbaadat kell, amelyben a számok hossza eltér.
:::

:::explain for=ex16
- L1-5: A napló öt sora. A 42 ms-os, az 1870-es, a 95-ös, az időtúllépéses 30 000-es, és a 310-es kérés.
- L7: Az első függvény: szövegből adat.
- L8: A leírás a mezők sorrendjét rögzíti; a hívó erre épít.
- L9: A gyűjtőlista.
- L10-11: Soronként négy mező, négy névvel. Ha egy sor nem négymezős, itt `ValueError` jelzi, nem később egy rossz eredmény.
- L12: A két szám számként kerül be.
- L13: A kész lista.
- L15: A második függvény: a kérdés megválaszolása.
- L16: A leírás.
- L17: Rendezés a negyedik mező szerint, csökkenően, majd az első `darab` elem.
- L19: A tuple kicsomagolása már a `for` sorában.
- L20: Jobbra igazított válaszidő, hogy a nagyságrend is látszódjon.
:::

:::exercise id=gy-legtelibbek objective="o3 o4 o6" kind=program ladder=guided check=gy_legtelibbek
**A legtelibb szerverek.** Egy ellenőrző program egy sorban adja át az eredményt: `web01:73;db01:91;mail01:40`. Írj három függvényt, amelyek ebből rövid jelentést készítenek. A lépések:

1. A `beolvas(szoveg)` adjon vissza `(név, százalék)` tuple-ökből álló listát. A szerverek között `;`, a név és a szám között `:` áll. A százalék egész szám legyen.
2. Üres szövegre a `beolvas` üres listát adjon.
3. A `legtelibbek(szerverek, darab=2)` a legnagyobb százalékú szervereket adja vissza, csökkenő sorrendben, legfeljebb `darab` elemet. Egyforma százaléknál a név szerinti sorrend döntsön.
4. A kapott lista ne változzon meg.
5. A `jelentes(szerverek)` egyetlen szöveget adjon vissza ebben a formában: `db01 91%, web01 73%`.

Az ellenőrzés más adatokkal is meghívja a függvényeidet, 100%-os szerverrel is.
:::

```python starter=gy-legtelibbek
# 1-2. Szövegből (név, százalék) tuple-ök listája.
def beolvas(szoveg):
    return []


# 3-4. A legtelibb szerverek, csökkenő sorrendben.
def legtelibbek(szerverek, darab=2):
    return szerverek


# 5. Egy sor a jelentéshez.
def jelentes(szerverek):
    return ""


adat = "web01:73;db01:91;mail01:40"
print(jelentes(legtelibbek(beolvas(adat))))
```

```python solves=gy-legtelibbek
def beolvas(szoveg):
    """(név, százalék) tuple-ök listája a kapott sorból."""
    if not szoveg:
        return []
    eredmeny = []
    for resz in szoveg.split(";"):
        nev, szazalek = resz.split(":")
        eredmeny.append((nev, int(szazalek)))
    return eredmeny


def legtelibbek(szerverek, darab=2):
    """A legtelibb szerverek; egyezésnél név szerint."""
    return sorted(szerverek, key=lambda sz: (-sz[1], sz[0]))[:darab]


def jelentes(szerverek):
    """Egy sor a jelentéshez."""
    return ", ".join([f"{nev} {szazalek}%" for nev, szazalek in szerverek])


adat = "web01:73;db01:91;mail01:40"
print(jelentes(legtelibbek(beolvas(adat))))
```

:::hint for=gy-legtelibbek level=1
Kezdd a `beolvas` függvénnyel, és nézd meg az eredményét egy külön `print`-tel. Kétszer kell vágni: előbb a `;`, majd minden darabnál a `:` mentén. Gondold végig, mit ad a `"".split(";")`. A rendezésnél a kulcs két szempontból álló tuple lehet, ahogy a [12. példában](example:ex12).
:::

:::hint for=gy-legtelibbek level=2
A `beolvas` eleje: `if not szoveg: return []`, a ciklusban `nev, szazalek = resz.split(":")` és `eredmeny.append((nev, int(szazalek)))`. A rendezés: `sorted(szerverek, key=lambda sz: (-sz[1], sz[0]))[:darab]`. A jelentés: `", ".join([...])`, amelyben minden elem egy f-string.
:::

:::solution for=gy-legtelibbek
A három függvény három kérdésre felel: mi az adat, melyik kell belőle, hogyan írjuk le. A `beolvas` rögtön számmá alakít, így a rendezés számokat hasonlít össze. A két szempontú kulcsnál a mínusz fordítja meg a százalék sorrendjét, a név pedig növekvő marad. A kiírt sor: `db01 91%, web01 73%`.

Tipikus hibák: (1) a százalék szöveg marad, ekkor a 100%-os szerver a 91%-os mögé kerül; (2) az üres szöveg nincs külön kezelve: a `"".split(";")` értéke `[""]`, és a kicsomagolás `ValueError`-t ad; (3) `szerverek.sort(...)` a `sorted` helyett, ekkor a hívó listája is átrendeződik; (4) `reverse=True` két szempontnál, ekkor a nevek is fordított sorrendbe kerülnek; (5) a `[:2]` beégetése a `darab` helyett.
:::

:::exercise id=gy-aktivak objective="o1 o2" kind=debug ladder=independent check=gy_aktivak
**Aki karbantartás alatt áll, ne riasszon.** A riasztórendszer az összes szerver listájából kihagyja azokat, amelyeken éppen dolgoznak. Az alábbi program kimenete hibás: a `web02` karbantartás alatt áll, mégis az aktívak között van, és a végén az összes szerver száma is kevesebb, mint négy. Hibaüzenet nincs. Két hiba van, mindkettő az `aktivak` függvényben. Keresd meg és javítsd őket; a függvény neve és paraméterei maradjanak, és a sorrend ne változzon.
:::

```python starter=gy-aktivak
def aktivak(szerverek, karbantartas):
    """A karbantartás alatt nem álló szerverek, eredeti sorrendben."""
    eredmeny = szerverek
    for nev in eredmeny:
        if nev in karbantartas:
            eredmeny.remove(nev)
    return eredmeny


osszes = ["web01", "web02", "db01", "mail01"]
print("Aktív:", aktivak(osszes, ["web01", "web02"]))
print("Összes szerver:", len(osszes))
```

```python solves=gy-aktivak
def aktivak(szerverek, karbantartas):
    """A karbantartás alatt nem álló szerverek, eredeti sorrendben."""
    return [nev for nev in szerverek if nev not in karbantartas]


osszes = ["web01", "web02", "db01", "mail01"]
print("Aktív:", aktivak(osszes, ["web01", "web02"]))
print("Összes szerver:", len(osszes))
```

:::hint for=gy-aktivak level=1
Futtasd **Lépésenként**, és figyeld a változókat a függvényben: melyik nevek mutatnak ugyanarra a listára? Aztán nézd meg, melyik elemet kapja a `nev` közvetlenül a `web01` törlése után.
:::

:::hint for=gy-aktivak level=2
Az `eredmeny = szerverek` nem másolat, ezért a törlés a hívó `osszes` listáját is rövidíti. A `for` közbeni `remove` miatt a `web02` a törölt elem helyére csúszik, és a ciklus átlépi. Mindkettőt megoldja, ha nem törölsz, hanem új listába gyűjtöd azokat, amelyek maradnak.
:::

:::solution for=gy-aktivak
**Tünet:** a `web02` bent marad, és az `osszes` három elemű lett. **1. hipotézis:** a feltétel rossz. **Ellenőrzés:** a `"web02" in ["web01", "web02"]` igaz, a feltétel tehát jó volna, ha a ciklus eljutna a `web02`-ig. Lépésenként látszik, hogy nem jut el: a `web01` törlése után a `nev` következő értéke `db01`. A bejárás közbeni törlés miatt a `web02` a 0. helyre csúszott, a ciklus viszont az 1.-vel folytatta.

**2. hipotézis:** a függvény a hívó listáját módosítja. **Ellenőrzés:** az `eredmeny is szerverek` igaz, mert az értékadás nem másol.

**Javítás:** új lista készül azokból, amelyek nincsenek karbantartás alatt. Ez egyszerre szünteti meg mindkét hibát. Az `eredmeny = szerverek[:]` önmagában csak a másodikat javítaná: a másolaton is ugyanúgy átlépne a ciklus. A két hiba azért maradhatott sokáig észrevétlen, mert ha a karbantartott szerverek nem szomszédosak, a kiírt lista jó.
:::

:::exercise id=gy-kieses objective="o3 o4 o5" kind=program ladder=transfer check=gy_kieses
**Mennyi volt a valódi kiesés?** Egy szolgáltatás kieséseit több figyelőrendszer jelzi. Mindegyik `(kezdet, vég)` párokat ad, a nap percében számolva: a `(600, 630)` a 10:00-tól 10:30-ig tartó kiesés. Ugyanazt a leállást többen is jelenthetik, eltérő határokkal, ezért az idők átfedhetik egymást. Az [5. fejezet](chapter:P5) SLA-számításához az kell, hány perc volt **összesen**, az átfedő perceket csak egyszer számolva. Írj egy `teljes_kieses(kiesesek)` függvényt, amely ezt a számot adja vissza. A párok sorrendje tetszőleges, a lista lehet üres, és nem változhat meg. Példa: a `(600, 630)`, `(620, 650)` és `(700, 710)` együtt 60 perc. A fejezet ezt a feladatot így nem mutatta meg.
:::

```python starter=gy-kieses
def teljes_kieses(kiesesek):
    """Az összes kiesés percben, az átfedéseket egyszer számolva."""
    return 0


print(teljes_kieses([(600, 630), (620, 650), (700, 710)]))
```

```python solves=gy-kieses
def teljes_kieses(kiesesek):
    """Az összes kiesés percben, az átfedéseket egyszer számolva."""
    osszes = 0
    eddig = None
    for kezdet, veg in sorted(kiesesek):
        if eddig is None or kezdet > eddig:
            osszes += veg - kezdet
            eddig = veg
        elif veg > eddig:
            osszes += veg - eddig
            eddig = veg
    return osszes


print(teljes_kieses([(600, 630), (620, 650), (700, 710)]))
```

:::hint for=gy-kieses level=1
Rajzold fel a három kiesést egy vonalra. Ha a párokat a kezdetük szerint sorba rendezed, minden új kiesésnél elég egyetlen dolgot tudni: meddig tartott az eddig megszámolt idő. Három eset van: az új később kezdődik, belelóg és túlnyúlik rajta, vagy teljesen benne van.
:::

:::hint for=gy-kieses level=2
Két gyűjtőváltozó kell: `osszes = 0` és `eddig = None`. A `sorted(kiesesek)` magától a kezdet szerint rendez. Ha `eddig is None or kezdet > eddig`, a teljes hossz számít (`veg - kezdet`). Különben, ha `veg > eddig`, csak a túlnyúló rész (`veg - eddig`). Mindkét esetben `eddig = veg`. A harmadik esetben nincs teendő.
:::

:::solution for=gy-kieses
A kulcs a rendezés: ha a kiesések kezdet szerint jönnek, egy új kiesés csak az eddig megszámolt idő végével fedhet át. Ezért egyetlen szám, az `eddig` elég a múltról. A három eset: a teljesen új rész egész hossza számít; a túlnyúló kiesésnek csak az új része; a teljesen benne lévő semmit nem ad hozzá.

Ellenőrzés a példán: 600–630 az első, 30 perc; a 620–650 túlnyúlik, 20 perc; a 700–710 új, 10 perc. Összesen 60.

Tipikus hibák: (1) `sum(veg - kezdet for kezdet, veg in kiesesek)`: az átfedést kétszer számolja, 70-et ad; (2) kimarad a rendezés, és a fordított sorrendű adat rossz eredményt ad; (3) az `eddig = veg` feltétel nélkül is lefut, ekkor egy hosszú kiesésbe eső rövid visszahúzza a határt, és a következő kiesés egy részét újra megszámolja; (4) `kiesesek.sort()`, amely a hívó listáját rendezi át. Ugyanez a gondolatmenet jó naptári foglalások, karbantartási ablakok és műszakok összevonására.
:::

## Ellenőrző kérdések

:::check id=k-append objective=o1
Mi lesz a `lista` értéke?

```python runnable=false
lista = ["web01"]
lista.append(["db01", "mail01"])
```

- [ ] `["web01", "db01", "mail01"]`
  Ezt az `extend` adná.
- [x] `["web01", ["db01", "mail01"]]`
  Az `append` egyetlen elemet tesz hozzá, itt egy listát.
- [ ] `["db01", "mail01"]`
  Az `append` nem cseréli le a listát.
:::

:::solution for=k-append
`["web01", ["db01", "mail01"]]`, két elem.

Az `append` azt teszi a végére, amit kap, akkor is, ha az egy lista. Ha a másik lista elemeit külön-külön akarod hozzáadni, `extend` kell.
:::

:::check id=k-ketnev objective=o2
Mit ír ki a program?

```python runnable=false
a = [1, 2]
b = a
b.append(3)
print(len(a))
```

- [ ] `2`
  Ehhez a `b`-nek másolatnak kellene lennie.
- [x] `3`
  Az `a` és a `b` ugyanaz a lista.
- [ ] Hibát ad, mert az `a` már foglalt.
  Egy listának több neve is lehet.
:::

:::solution for=k-ketnev
`3`.

A `b = a` nem másol, hanem második nevet ad ugyanannak a listának. A `b = a[:]` után az eredmény 2 volna.
:::

:::check id=k-fuggveny-lista objective=o2
Egy függvény így kezdődik: `def rendez(adatok): adatok.sort()`. Mi történik a hívó listájával?

- [ ] Semmi, a függvény másolatot kap.
  A paraméter a hívó listájára mutat.
- [x] Átrendeződik, mert a paraméter ugyanarra a listára mutat, és a `sort` helyben rendez.
  Ha ez nem cél, `sorted(adatok)` kell.
- [ ] Kiürül, mert a `sort` `None`-t ad vissza.
  A `None` a hívás értéke, a lista megmarad.
:::

:::solution for=k-fuggveny-lista
A hívó listája átrendeződik.

Az [5. fejezetben](chapter:P5) azt láttad, hogy a paraméternek adott új érték nem hat vissza. Itt viszont nem új értéket kap a név, hanem maga a közös lista változik meg. Ez a két eset könnyen összekeverhető.
:::

:::check id=k-kicsomagolas objective=o3
A `szelsok(ertekek)` függvény utolsó sora: `return min(ertekek), max(ertekek)`. Mi a hívás értéke a `[73, 91, 40]` listára?

- [ ] `40`, mert az első érték után a függvény kilép.
  A `return` mögött egyetlen kifejezés áll: egy tuple.
- [x] `(40, 91)`
  A vessző tuple-t hoz létre, amelyet a hívó kicsomagolhat.
- [ ] `[40, 91]`
  Listához szögletes zárójel kellene.
:::

:::solution for=k-kicsomagolas
`(40, 91)`.

A függvény egyetlen értéket ad vissza, egy kételemű tuple-t. A hívó így írja: `legkisebb, legnagyobb = szelsok([73, 91, 40])`.
:::

:::check id=k-egyelemu objective=o3
Melyik hoz létre egyelemű tuple-t?

- [ ] `("db01")`
  Ez csak egy szöveg zárójelben.
- [x] `("db01",)`
  A vessző hozza létre a tuple-t.
- [ ] `["db01"]`
  Ez egyelemű lista.
:::

:::solution for=k-egyelemu
`("db01",)`.

A hiányzó vessző azért alattomos, mert a szöveg is bejárható: a `for x in ("db01"):` négy karakteren megy végig.
:::

:::check id=k-sort-none objective=o4
Mit ír ki a program?

```python runnable=false
idok = [310, 42, 95]
rendezett = idok.sort()
print(rendezett)
```

- [ ] `[42, 95, 310]`
  Ez az `idok` tartalma lett, nem a `rendezett`-é.
- [ ] `[310, 42, 95]`
  Az `idok` átrendeződött, de a kérdés a `rendezett`.
- [x] `None`
  A `sort` helyben rendez, visszaadott értéke nincs.
:::

:::solution for=k-sort-none
`None`.

Két jó megoldás van: `rendezett = sorted(idok)`, ha az eredeti sorrend is kell, vagy `idok.sort()` külön sorban, és utána az `idok` használata.
:::

:::check id=k-kulcs objective=o4
A `mentesek` elemei `(név, méret_gb)` tuple-ök. Melyik adja a legnagyobb mentést az első helyen?

- [ ] `sorted(mentesek, reverse=True)`
  Kulcs nélkül a név dönt.
- [ ] `sorted(mentesek, key=mentesek[1], reverse=True)`
  A `key` függvényt vár, ez viszont a lista második eleme.
- [x] `sorted(mentesek, key=lambda m: m[1], reverse=True)`
  A lambda minden mentésből a méretet adja.
:::

:::solution for=k-kulcs
A harmadik.

A `key` értéke egy függvény, amelyet a rendezés minden elemre meghív. Ha csak a legnagyobb kell, a `max(mentesek, key=lambda m: m[1])` rendezés nélkül is megadja.
:::

:::check id=k-szures objective=o5
Mi a különbség a két sor eredménye között?

```python runnable=false
[x for x in meresek if x > 90]
["magas" if x > 90 else "ok" for x in meresek]
```

- [x] Az első csak a 90 feletti értékeket tartja meg, a második minden elemhez ad egy szöveget.
  A hátul álló `if` szűr, az elöl álló feltételes kifejezés átalakít.
- [ ] Semmi, mindkettő szűr.
  A második lista ugyanolyan hosszú, mint a `meresek`.
- [ ] A második hibás, mert az `if` csak a végén állhat.
  A feltételes kifejezés a gyűjtött érték része, bárhol használható, ahol érték állhat.
:::

:::solution for=k-szures
Az első szűr, a második átalakít.

A szűrő `if` a `for` után áll, és nincs hozzá `else`. Az elöl álló `… if … else …` egy érték, minden elemhez kiszámolja.
:::

:::check id=k-all objective=o5
A `mentesek` a mai mentések sikerességét tartalmazza (`True` vagy `False`). A jelentés: „minden mentés sikeres”, ha `all(mentesek)`. Mikor félrevezető ez?

- [ ] Ha egy mentés sikertelen.
  Ekkor az `all` hamis, a jelentés helyes.
- [x] Ha ma egyetlen mentés sem futott.
  Az `all([])` igaz.
- [ ] Ha minden mentés sikeres.
  Ekkor igaz, és ez a helyes válasz.
:::

:::solution for=k-all
Ha a lista üres.

Az üres listában nincs olyan elem, amely megcáfolná az állítást, ezért az `all` igaz. Az ellenőrzésben a darabszámot is nézni kell: `len(mentesek) > 0 and all(mentesek)`.
:::

:::check id=k-median objective=o5
Egy szolgáltatás válaszidejének átlaga 300 ms, a mediánja 41 ms. Melyik a valószínű magyarázat?

- [ ] A legtöbb kérés 300 ms körül van.
  Akkor a medián is 300 körül lenne.
- [x] A kérések többsége gyors, de van néhány nagyon lassú.
  A kiugró értékek az átlagot húzzák fel, a mediánt alig.
- [ ] A mérés hibás, a kettőnek egyeznie kellene.
  Ferde eloszlásnál a kettő rendszerint eltér.
:::

:::solution for=k-median
Néhány nagyon lassú kérés.

Az átlag és a medián nagy eltérése jelzés: érdemes megnézni a magas percentiliseket (p95, p99) és a leglassabb kéréseket.
:::

:::check id=k-split objective=o6
Mit ad a `"a,,b".split(",")`, és mit az `"a  b".split()` (két szóközzel)?

- [ ] Mindkettő `["a", "b"]`.
  A megadott elválasztónál az üres mező is megmarad.
- [x] `["a", "", "b"]` és `["a", "b"]`
  Elválasztóval pontosan annyi vágás van, ahány vessző; anélkül a szóközök egynek számítanak.
- [ ] `["a", "", "b"]` és `["a", "", "b"]`
  Argumentum nélkül nincsenek üres mezők.
:::

:::solution for=k-split
`["a", "", "b"]` és `["a", "b"]`.

Vesszős adatnál az üres mező is információ (hiányzó érték), és a többi mező a helyén marad. Szóközzel igazított kimenetnél viszont a szóközök száma nem jelent semmit.
:::

:::check id=k-szoveg-rendezes objective="o4 o6"
A `"100;91;73".split(";")` listát csökkenően rendezed. Mi lesz az első elem?

- [ ] `"100"`
  Ehhez számmá kellene alakítani.
- [x] `"91"`
  Szövegként a `9` nagyobb, mint az `1`.
- [ ] Hiba jön, mert szöveget nem lehet rendezni.
  Lehet, csak betűrendben.
:::

:::solution for=k-szoveg-rendezes
`"91"`.

A szövegek karakterenként hasonlítódnak össze, és már az első karakter dönt. Megoldás: `[int(x) for x in szoveg.split(";")]` a rendezés előtt, vagy `key=int`.
:::

## Vizsgafeladat

:::exam id=v-megorzes objective="o1 o3 o4 o5 o6" check=v_megorzes
**Melyik mentés törölhető?** Egy mentőszerveren csak a legfrissebb néhány teljes mentés maradhat. A lista soronként egy mentést tartalmaz: dátum, név, méret GB-ban, a sorrend tetszőleges. Írj három függvényt:

1. `mentesek(szoveg)`: `(dátum, név, gb)` tuple-ök listája, a méret egész szám.
2. `megorzes(lista, darab)`: két listát ad vissza, a megtartandó és a törölhető mentéseket. A `darab` legfrissebb marad, mindkét lista a legfrissebbel kezdődik. A kapott lista nem változik.
3. `osszes_gb(lista)`: a mentések összmérete.

A főprogram írja ki a megmaradó neveket egy sorban, a törölhetőket külön sorokban dátummal, és hogy mennyi hely szabadul fel. Az ellenőrzés a három függvényt próbálja ki; a főprogram kiírását a mintamegoldáshoz hasonlítva te nézd át. Gondold végig, mi történik, ha a `darab` nagyobb a mentések számánál, és ha 0.
:::

:::solution for=v-megorzes
Az `ÉÉÉÉ-HH-NN` alakú dátum szövegként is időrendbe rendeződik, mert elöl áll a legnagyobb egység, és minden rész azonos hosszúságú. Ezért jó szokás a fájlnevekben is ezt a formát használni. A rendezés után a szétválasztás két szelet.

```python id=ex17 level=3
szoveg = """2026-12-14 teljes-51 410
2026-12-21 teljes-52 430
2026-11-30 teljes-49 395
2026-12-07 teljes-50 402"""

def mentesek(szoveg):
    """(dátum, név, gb) tuple-ök listája."""
    eredmeny = []
    for sor in szoveg.split("\n"):
        datum, nev, gb = sor.split()
        eredmeny.append((datum, nev, int(gb)))
    return eredmeny

def megorzes(lista, darab):
    """A megtartandó és a törölhető mentések, a legfrissebbel kezdve."""
    frissek = sorted(lista, reverse=True)
    return frissek[:darab], frissek[darab:]

def osszes_gb(lista):
    """A mentések összmérete GB-ban."""
    return sum(gb for datum, nev, gb in lista)

marad, torolheto = megorzes(mentesek(szoveg), 2)
print("Marad:", ", ".join([nev for datum, nev, gb in marad]))
for datum, nev, gb in torolheto:
    print(f"Törölhető: {datum} {nev} ({gb} GB)")
print("Felszabadul:", osszes_gb(torolheto), "GB")
```

```output for=ex17
Marad: teljes-52, teljes-51
Törölhető: 2026-12-07 teljes-50 (402 GB)
Törölhető: 2026-11-30 teljes-49 (395 GB)
Felszabadul: 797 GB
```

A határesetek: ha a `darab` nagyobb a mentések számánál, a második szelet üres, és 0 GB szabadul fel. Ha a `darab` 0, minden mentés törölhető. A program ilyenkor pontosan azt teszi, amit kértek tőle, éles rendszerben mégis hiba volna: ott a megőrzés kisebb értékét (például 1 alatt) érdemes elutasítani, és a törlés előtt a listát megmutatni.

Értékelési szempontok: (1) a méret számként kerül a listába; (2) a rendezés nem módosítja a kapott listát (`sorted`); (3) a két lista együtt pontosan az összes mentés, egy sem vész el és egy sem ismétlődik; (4) az összesítés üres listára is működik; (5) a függvények nem írnak a képernyőre; (6) legalább a 2, a 0 és a 10 értékkel is kipróbáltad.
:::

:::explain for=ex17
- L1-4: Négy mentés, összekevert sorrendben: a második legfrissebb, a legfrissebb, a legrégebbi és a harmadik.
- L6: Az első függvény a szövegből adatot készít.
- L7: A mezők sorrendje a leírásban.
- L8: A gyűjtőlista.
- L9-11: Soronként három mező, a méret számként.
- L12: A kész lista.
- L14: A második függvény dönt.
- L15: A leírás a sorrendet is rögzíti.
- L16: A tuple első eleme a dátum, ezért kulcs sem kell; csökkenő sorrendben a legfrissebb van elöl.
- L17: Két szelet, egy tuple-ben. A határ mindkettőben ugyanaz, ezért semmi nem marad ki.
- L19: A harmadik függvény összesít.
- L20: A leírás.
- L21: Generátorkifejezés: csak a méretek adódnak össze. Üres listára 0.
- L23: A két visszaadott lista kicsomagolva.
- L24: A megmaradó nevek egy sorban.
- L25-26: A törölhetők egyenként, dátummal.
- L27: 402 + 395 = 797 GB.
:::

## A saját programod

:::project id=pj-monitor builds_on="P5" thread=monitor check=pj_monitor
**A szervermonitor, 6. változat.** Az [5. fejezet](chapter:P5) programja szerverenként ír egy sort, aztán elfelejti az adatokat. Ha húsz szervert viszel be, a kritikusakat neked kell kikeresned a képernyőről. A monitor mostantól megjegyzi az összeset, és a jelentést a legsúlyosabbal kezdi.

**Mit tudjon a program?** A kérdések, a sorrendjük és a hibás válaszok kezelése nem változik.

- Bevitel közben ne írjon állapotot. A teljes jelentés a végén jelenjen meg, egyben.
- Táblázat: szerverenként egy sor a névvel, a két százalékkal és az állapottal. Elöl az a szerver, amelyiknek a rosszabbik értéke a legnagyobb; egyezésnél a név szerinti sorrend dönt.
- Alatta az összesítés a megszokott `OK: 2, FIGYELEM: 1, KRITIKUS: 0` alakban, és egy sor az `átlagos lemezfoglaltság` értékével, egy tizedesre.
- Egy `Teendő` kezdetű sor sorolja fel a nem OK szerverek nevét, vesszővel elválasztva. Ha minden rendben van, ez a sor maradjon el.
- Üres bevitelnél se álljon le hibával.

**Amit te döntesz el:** hogyan tárolsz egy szervert, és hogyan az összeset; melyik függvényed marad változatlan, melyik változik, és melyik új. A tervbe rajzold fel, hogyan néz ki az adat három szerver után. Ha ez megvan, a többi lépés kérdéssé alakítható: mi szerint kell rendezni, mit kell megszámolni, mit kell kiszűrni belőle?
:::

:::hint for=pj-monitor level=1
Két lépésben haladj. Először csak a gyűjtést írd át: a ciklus tegye el a szervert, és a végén egy `print` mutassa meg a teljes listát. Ha az adat jó, a jelentés már billentyűzet nélkül is fejleszthető: írj be kézzel három szervert egy listába, és azon próbáld ki a rendezést. A három számláló és az `if`–`elif` lánc feleslegessé válik.
:::

:::hint for=pj-monitor level=2
Egy szerver lehet `(név, lemez, memória)` tuple, az összes ilyenek listája. Hasznos részek: a rosszabbik érték egy szerverből (`max`), a rangsor (`sorted` tuple-kulccsal: `(-rosszabbik, név)`), az adott állapotú szerverek száma (`sum(1 for … if …)`), és a táblázat sorai szövegek listájaként, amelyet a főprogram `"\n".join(...)` segítségével ír ki. Az átlaghoz `statistics.mean`, de üres listára nem hívható.
:::

:::solution for=pj-monitor
A döntő lépés az adat alakja: ha egy szerver egyetlen tuple, az összes pedig egy lista, akkor a rendezés, a számlálás és a szűrés mind ugyanannak a listának egy-egy kérdése. A bevitel és a jelentés teljesen különválik, ezért a jelentést a [20. fejezettől](chapter:P8) fájlból jövő adatokkal is használni tudod majd.

A rosszabbik érték egyszerre dönti el az állapotot és a sorrendet, ezért érdemes külön függvénybe tenni. Kérdések a saját megoldásodhoz: hol írtad le kétszer ugyanazt a számítást? Mi történne, ha egy szerverhez egy negyedik adat is tartozna, hány helyen kellene javítani? Ez utóbbi kényelmetlen, mert a tuple mezőit a helyük azonosítja; a [7. fejezet](chapter:P7) szótárai ezen segítenek.
:::

:::summary
- A lista akárhány értéket tárol sorrendben, 0-tól indexelve. Az `append`, `insert`, `extend`, `pop`, `remove` és `del` magát a listát változtatja meg.
- A `b = a` nem másol: két név mutat egy listára. Másolat: `a[:]` vagy `list(a)`. Bejárás közben ne törölj, gyűjts új listába. Alapértéknek `None` való, nem `[]`.
- A tuple néhány összetartozó, nem módosítható érték. Kicsomagolással nevet kapnak a mezői, és egy függvény több eredményt is visszaadhat benne.
- Sorszámhoz `enumerate`, két lista együttes bejárásához `zip` kell; ez utóbbi a rövidebbnél megáll.
- A listaértelmezés szűr és átalakít: `[kifejezés for elem in lista if feltétel]`. Összesítéshez `sum`, `min`, `max`, `any`, `all`; üres listánál a `min` és a `max` hibát ad.
- A `sorted` új listát ad, a `sort` helyben rendez és `None`-t ad vissza. A `key` mondja meg, mi szerint; a tuple-kulcs több szempontot kezel.
- A `split` mezőkre vág, a `join` összefűz. A mezők szövegek: a számokat rögtön alakítsd át, különben a rendezés csendben rossz lesz.
- A kiugró értékek az átlagot elhúzzák. A tipikus esetet a medián, a lassú végét a p95 és a p99 mutatja.
- Következik a [7. fejezet](chapter:P7): szótárak és halmazok. A mezőket a helyük helyett a nevükkel éred el, és egy szervert azonnal megtalálsz a neve alapján.
:::
