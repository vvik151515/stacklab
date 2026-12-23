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

```python id=ex1 level=1 vary="kuszob:5:450:5"
szabad_gb = [120, 35, 410, 8]
kuszob = 50
print(szabad_gb)
print("Lemezek száma:", len(szabad_gb))
print("Első:", szabad_gb[0], "utolsó:", szabad_gb[-1])
print("Középső kettő:", szabad_gb[1:3])
print("Van 8 GB-os?", 8 in szabad_gb)
for gb in szabad_gb:
    if gb < kuszob:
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
- L4: A `len` az elemek számát adja, ahogy a szövegnél a karakterekét.
- L5-6: Az indexelés és a szelet ugyanaz, mint a szövegeknél. A szelet is lista: az 1. és a 2. indexű elem, a 3. már nem.
- L7: Az `in` azt vizsgálja, van-e ilyen értékű elem.
- L8-10: A `for` sorban adja az elemeket. A `gb` minden körben egy szám, nem index.
:::

Mi történik, ha olyan indexet kérsz, amely nincs? Számold meg az elemeket, tippelj, aztán futtasd le, és olvasd el az üzenetet:

```python id=ex2 level=1 expect=error
szerverek = ["web01", "db01", "mail01"]
print(szerverek[3])
```

```output for=ex2
IndexError: list index out of range
```

:::explain for=ex2
- L1: Három elem van. Az indexelés 0-tól indul, ezért az utolsó indexe 2.
- L2: Nincs 3-as index. Az üzenet (*out of range*) annyit jelent, hogy az index a listán kívülre mutat. Azt nem mondja meg, mennyi volt az index, és hány elem van: ezt a kettőt neked kell kiíratnod, ha nem látszik a kódból. Az utolsó elemhez a `szerverek[-1]` a biztos út, mert az a lista hosszától függetlenül jó.
:::

:::exercise id=pb-szelso objective=o1 kind=program ladder=try check=pb_szelso
**Mennyit melegedett?** A `meresek` lista egy nap hőmérsékleteit tartalmazza, időrendben. Írd ki két sorban, hány mérés volt, és mennyivel volt melegebb az utolsó az elsőnél: `Mérések: 5` és `Változás: 6`. Más hosszúságú listával is működjön.
:::

```python starter=pb-szelso
meresek = [14, 17, 22, 23, 20]
```

```python solves=pb-szelso
meresek = [14, 17, 22, 23, 20]
print("Mérések:", len(meresek))
print("Változás:", meresek[-1] - meresek[0])
```

:::hint for=pb-szelso level=1
Az első elem indexe mindig 0. Az utolsóé attól függ, hány elem van; melyik index jó akkor is, ha ezt nem tudod előre?
:::

:::solution for=pb-szelso
Az utolsó elem a `meresek[-1]`. A `meresek[4]` erre az öt mérésre jó, a holnapi négyre viszont `IndexError`.

Ha lehűlés volt, a különbség negatív. Ez nem hiba: az előjel mondja meg az irányt.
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
- L2: Az `append` a lista végére tesz egy elemet.
- L3: Az `insert` a megadott index elé szúr be: a tűzfal a 0. hely elé, vagyis legelőre kerül.
- L4: Az `extend` egy másik lista minden elemét hozzáfűzi.
- L7-8: A `pop(0)` kiveszi az első elemet, és vissza is adja, ezért el lehet tenni egy változóba.
- L9: A `remove` érték szerint töröl: az első egyezőt.
- L10-11: A `del` a megadott helyen töröl, az indexelt értékadás kicseréli, ami ott van.
- L13: Az `index` megkeresi az értéket, és a helyét adja.
:::

Nem kell fejből tudni őket. Nézd végig egyszer **Lépésenként**, a **Memória** gombbal együtt, és később ide lapozz vissza:

| Amit szeretnél | Így írod | Mit ad vissza a hívás? |
| --- | --- | --- |
| egy elem a végére | `lista.append(x)` | `None` |
| egy elem egy adott hely elé | `lista.insert(0, x)` | `None` |
| egy másik lista elemei a végére | `lista.extend(masik)` | `None` |
| kivenni egy elemet, és megkapni | `lista.pop(0)`, az utolsót `lista.pop()` | a kivett elemet |
| törölni egy adott értéket | `lista.remove(x)` | `None` |
| törölni egy adott helyről | `del lista[0]` | nem hívás, nincs értéke |
| kicserélni egy elemet | `lista[0] = x` | nem hívás, nincs értéke |
| megtudni, hol van | `lista.index(x)` | az első találat indexét |

:::exercise id=pb-varolista objective=o1 kind=predict ladder=try check=pb_varolista
**Ki maradt a sorban?** Futtatás nélkül írd be a három változó értékét. Írd le papíron a listát minden sor után.

```python runnable=false
sor = ["A", "B", "C"]
sor.append("D")
kivett = sor.pop(0)
sor.insert(1, "E")
sor.remove("C")
hossz = len(sor)
masodik = sor[1]
```
:::

```python starter=pb-varolista
kivett = "?"
hossz = "?"
masodik = "?"
```

```python solves=pb-varolista
kivett = "A"
hossz = 3
masodik = "E"
```

:::hint for=pb-varolista level=1
A `pop(0)` után minden elem eggyel előrébb kerül: a `"B"` lesz a 0. Melyik két elem közé kerül így az `"E"`?
:::

:::solution for=pb-varolista
`kivett` `"A"`, `hossz` 3, `masodik` `"E"`.

A lista soronként: `A B C D`, majd `B C D`, `B E C D`, végül `B E D`. Ha a törlésnél elcsúsztál, az index változását nézted el: a `pop(0)` után már nem az `"A"` van a 0. helyen.
:::

### Gyűjtés ciklussal

A [4. fejezetben](chapter:P4) a ciklus minden körben felülírta a változót, ezért az előző válasz elveszett. Listával mindegyik megmarad. A minta mindig ugyanaz: **üres lista a ciklus előtt, `append` a ciklusban, felhasználás a ciklus után**.

```python id=ex18 level=1
nevek = []
while True:
    nev = input("Szerver neve (üres: vége): ")
    if nev == "":
        break
    nevek.append(nev)

print()
print("Darab:", len(nevek))
print("Az utoljára felvett:", nevek[-1])
```

```stdin for=ex18
web01
db01
mail01

```

```output for=ex18
Szerver neve (üres: vége): Szerver neve (üres: vége): Szerver neve (üres: vége): Szerver neve (üres: vége): 
Darab: 3
Az utoljára felvett: mail01
```

:::explain for=ex18
- L1: Üres lista. A ciklus **előtt** áll, különben minden körben újra kiürülne.
- L4-5: Az üres sor a vége jel, ezt már nem gyűjtjük be.
- L6: Minden név a lista végére kerül, az előzőek megmaradnak.
- L9-10: A ciklus után az összes név megvan, bármit megkérdezhetsz tőle.
:::

:::exercise id=pb-jelentkezok objective=o1 kind=program ladder=try check=pb_jelentkezok
**Jelentkezők.** A program neveket kér be, amíg üres sor nem jön. A végén írja ki, hányan jelentkeztek, és ki volt az első: `Jelentkezők: 3` és `Első: Anna`. Ha senki sem jelentkezett, csak ennyit írjon: `Nincs jelentkező`.
:::

```python solves=pb-jelentkezok
nevek = []
while True:
    nev = input("Név: ")
    if nev == "":
        break
    nevek.append(nev)

if len(nevek) == 0:
    print("Nincs jelentkező")
else:
    print("Jelentkezők:", len(nevek))
    print("Első:", nevek[0])
```

:::hint for=pb-jelentkezok level=1
A gyűjtés ugyanaz, mint a példában. Mi történne a `nevek[0]` sorban, ha rögtön üres sor jön? Ezt az esetet a kiírás előtt kell megvizsgálni.
:::

:::solution for=pb-jelentkezok
A gyűjtés után egy elágazás dönt: üres listának nincs 0. eleme, a `nevek[0]` `IndexError` volna.

Az üres lista a leggyakrabban elfelejtett próbaeset. Minden listás programnál tedd fel a kérdést: mi történik, ha egyetlen elem sincs benne? A `len(nevek) == 0` helyett írhatod azt is, hogy `if not nevek:`, mert az üres lista hamisnak számít.
:::

:::concept id=fo-lista covers="list bi:list del meth:append meth:extend meth:insert meth:pop meth:remove meth:index" title="A lista"
**Milyen problémát old meg?** Előre nem tudod, hány szerver, naplósor vagy mérés lesz. Külön változókkal (`szerver1`, `szerver2`, …) ezt nem lehet kezelni, és ciklusban sem lehet végigmenni rajtuk. A listában akárhány érték elfér, és a sorrendjük is megmarad.

**Hogyan működik?** Az elemek sorszámozott helyeken állnak, 0-tól. A lista **módosítható**: az `append`, `insert`, `extend`, `pop`, `remove`, `del` és az indexelt értékadás ugyanazt a listát változtatja meg, nem újat készít. Üres listát a `[]` ad, a `list(...)` pedig bármiből listát készít, amin a `for` végig tud menni: `list(range(3))` értéke `[0, 1, 2]`.

**Miről ismered fel?** Többes számban beszélsz az adatról: *szerverek*, *mérések*, *jelentkezők*. Vagy számozott változókat kezdenél írni: `szerver1`, `szerver2`. Vagy a ciklus végén még egyszer szükséged volna arra, ami az elején jött.

**Mire figyelj?** A nem létező index `IndexError`, a hiányzó érték a `remove` és az `index` esetén `ValueError`; ha nem biztos, hogy benne van, előbb kérdezd meg az `in`-nel. Az `append(["a", "b"])` egyetlen elemként teszi be a listát, két elemhez `extend` kell. Az `append` és a társai `None`-t adnak vissza, ezért a `lista = lista.append(x)` elveszíti a listát.
:::

:::claim id=c-append
Azok a listametódusok, amelyek csak módosítják a listát (például `insert`, `remove`, `sort`), helyben dolgoznak, és `None`-t adnak vissza. Ezért a `rendezett = lista.sort()` után a `rendezett` értéke `None`, a rendezett adat pedig a `lista`-ban van.
:::

:::claim id=c-remove
A `remove(x)` az első olyan elemet törli, amelynek értéke `x`; ha nincs ilyen, `ValueError` keletkezik.
:::

## Két név, egy lista

A `b = a` sorról eddig elég volt annyit tudni, hogy a `b` ugyanazt az értéket kapja. Listánál ez kevés. Az alábbi program két nevet ad egy listának, és készít egy másolatot is.

```python id=ex4 level=2 memory=open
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
- L4: Az egyetlen közös lista bővül. Az `eredeti` nevet a sor nem is említi, mégis három elemet látsz rajta.
- L8: Az `is` azt mondja meg, hogy két név **ugyanarra** az objektumra mutat-e. Az első párnál igen, a másolatnál nem.
:::

:::figure id=f-ketnev src=ketnev.svg alt="Balra három név: eredeti, masik, masolat. Az eredeti és a masik nyila ugyanahhoz a listához vezet, amelynek elemei web01, db01 és mail01. A masolat nyila egy másik listához vezet, amelynek elemei web01 és db01. Az első listánál felirat: a masik.append("mail01") ezt bővítette, ezért két néven is látszik."
A nyíl azt jelenti: ez a név erre a listára mutat. A saját programodnál is megnézheted: **Lépésenként**, majd **Memória**.
:::

Minden ilyen sornál egyetlen kérdést kell eldönteni: **a név mutat máshová, vagy a lista változik meg?** Ha `a` és `b` ugyanarra a listára mutat:

| Sor | Mi történik? | Látszik az `a` néven? |
| --- | --- | --- |
| `b = [9]` | a `b` egy új listára mutat | nem |
| `b.append(9)` | a közös lista bővül | igen |
| `b[0] = 9` | a közös lista egyik eleme cserélődik | igen |
| `b = b + [9]` | új lista készül, a `b` már arra mutat | nem |
| `b += [9]` | a közös lista bővül, mint az `extend`-nél | igen |

Az utolsó kettő hasonlít, mégis mást tesz. Számnál azért nem vettél észre ebből semmit, mert a szám nem tud megváltozni: a `b += 1` mindig új értéket készít.

:::concept id=fo-referencia covers="list" title="Név és lista: referencia vagy másolat"
**Milyen problémát old meg?** Egy lista nagy is lehet. Ha minden értékadás és függvényhívás lemásolná, az lassú volna, és egy függvény nem tudna a hívó listájába gyűjteni. A Python ezért a nevet köti hozzá a már létező listához.

**Hogyan működik?** A változó egy [[referencia]]: az objektumra mutat, nem tartalmazza. A `b = a` után két név mutat egyetlen listára, és a függvény paramétere is a hívó listájára mutat. [[másolat|Másolatot]] külön kell kérni: `a[:]` vagy `list(a)`. Az `==` a tartalmat hasonlítja össze, az `is` azt, hogy ugyanaz az objektum-e.

**Miről ismered fel?** Egy lista megváltozott, pedig ahhoz a névhez hozzá sem nyúltál. Vagy listát adsz át egy függvénynek, és nem mindegy, hogy utána a sajátod milyen marad. Ha a függvénynek rendeznie vagy rövidítenie kell, másolattal dolgozzon.

**Mire figyelj?** A másolat egyszintű: ha a listában listák vannak, a belső listák közösek maradnak. Számnál, szövegnél és tuple-nél a közös referencia nem okoz meglepetést, mert azokat nem lehet megváltoztatni.
:::

:::claim id=c-binding
A Pythonban az értékadás nem másol objektumot, hanem kapcsolatot hoz létre a név és az objektum között. A módosítható gyűjteményeknél ezért néha másolat kell, hogy az egyik módosítása ne érintse a másikat.
:::

:::exercise id=pb-kozos objective=o2 kind=predict ladder=try check=pb_kozos
**Hány lista van?** Futtatás nélkül írd be, mi a három lista a program végén. Rajzold le a neveket és a nyilakat, és minden sornál döntsd el: a név mutat máshová, vagy a lista változik?

```python runnable=false
a = [1, 2]
b = a
c = a[:]
b.append(3)
c.append(4)
b = [0]
a.append(5)
```
:::

```python starter=pb-kozos
a = "?"
b = "?"
c = "?"
```

```python solves=pb-kozos
a = [1, 2, 3, 5]
b = [0]
c = [1, 2, 4]
```

:::hint for=pb-kozos level=1
A negyedik sorban az `a` és a `b` még ugyanaz a lista. A hatodik sor után már nem: ettől kezdve a `b` hová mutat?
:::

:::solution for=pb-kozos
`a` `[1, 2, 3, 5]`, `b` `[0]`, `c` `[1, 2, 4]`.

A `b.append(3)` a közös listát bővíti, ezért a 3 az `a` néven is ott van. A `b = [0]` nem törli ki ezt a listát, csak a `b` nevet viszi át egy újra; az `a` ott marad, ahol volt. A `c` már a harmadik sorban különvált.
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
- L2-4: Az 1. helyen a `teszt1` áll, ezt törli. A `teszt2` ekkor az 1. helyre csúszik, a ciklus viszont a 2. hellyel folytatja.
- L5: A `teszt2` bent maradt, hibaüzenet nélkül.
- L8: A jó megoldás egy új, üres lista. A régin csak végigmegyünk, nem nyúlunk hozzá.
- L10-11: Ami marad, az az újba kerül. A feltétel is megfordult: nem azt írjuk le, mit törlünk, hanem azt, mit tartunk meg.
:::

A hibás ciklus helyről helyre halad, és nem tudja, hogy a lista közben megváltozott. A félkövér elem az, amelyiket éppen nézi:

| Kör | Melyik hely? | A lista a kör elején | Mi történik? |
| --- | --- | --- | --- |
| 1. | 0. | **web01**, teszt1, teszt2, db01 | marad |
| 2. | 1. | web01, **teszt1**, teszt2, db01 | törli, a többi előrébb csúszik |
| 3. | 2. | web01, teszt2, **db01** | marad; a `teszt2` már az 1. helyen van, ott pedig a ciklus már járt |
| – | 3. | web01, teszt2, db01 | nincs 3. hely, vége |

:::trace id=kt-torles for=ex5 watch="nev" line=3
Írd fel a táblázat nélkül: melyik nevet nézi meg a program az egyes körökben? Papíron is végigjátszhatod: írd le a négy nevet, húzd ki a töröltet, told össze a többit, és tedd az ujjad a következő helyre.
:::

:::claim id=c-iterate
Az a kód, amely bejárás közben módosítja ugyanazt a gyűjteményt, könnyen hibás lesz. Egyszerűbb a gyűjtemény másolatán végigmenni, vagy új gyűjteményt készíteni.
:::

:::exercise id=pb-maradek objective=o2 kind=predict ladder=try check=pb_maradek
**Mi marad?** Az alábbi program a páros számokat törölné. Vezesd végig: melyik helyen jár a ciklus, és mi áll ott éppen? Írd be a végső listát.

```python runnable=false
szamok = [2, 4, 5, 6, 8, 9]
for szam in szamok:
    if szam % 2 == 0:
        szamok.remove(szam)
```
:::

```python starter=pb-maradek
szamok = "?"
```

```python solves=pb-maradek
szamok = [4, 5, 8, 9]
```

:::hint for=pb-maradek level=1
Az első kör a 0. helyet nézi: ott a 2 áll, törlődik. A lista most `[4, 5, 6, 8, 9]`. A második kör az 1. helyet nézi. Mi van ott?
:::

:::solution for=pb-maradek
`[4, 5, 8, 9]`: két páros szám bent maradt.

Minden törlés után a hátralévők eggyel előrébb csúsznak, a ciklus viszont továbblép, ezért a törölt utáni elemet meg sem nézi. Így maradt bent a 4 a 2 után és a 8 a 6 után. Ha a listában nem volnának szomszédos páros számok, a program jónak látszana.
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
- L1: Az üres lista a `def` sor végrehajtásakor jön létre, egyetlenegyszer.
- L2-3: Az `append` mindig ezt az egy listát bővíti, és a függvény ezt adja vissza.
- L5: A jó változat alapértéke `None`: csak azt jelzi, hogy a hívó nem adott listát.
- L6-7: Ilyenkor **minden hívásnál** új, üres lista készül.
- L11-12: Az első hívás üzenete a közös listában maradt, ezért a második hívásnál is ott van.
- L13-14: Ugyanez a két hívás a jó változattal: csak a saját üzenete szerepel benne.
:::

A két függvényt hívásonként hasonlítsd össze. A bal oldali oszlopban mindig ugyanaz a lista van, a jobb oldaliban minden hívásnál egy másik:

| | A közös alapérték (`naploz_hibas`) | A saját lista (`naploz`) |
| --- | --- | --- |
| a `def` után | `[]` már létezik | nincs lista, csak a `None` |
| 1. hívás, `"web01 indul"` | `['web01 indul']` | új lista: `['web01 indul']` |
| két hívás között | a lista megmarad | a lista eltűnik, ha a hívó nem tette el |
| 2. hívás, `"db01 indul"` | ugyanaz a lista: `['web01 indul', 'db01 indul']` | új lista: `['db01 indul']` |

Ez azért csalja meg az embert, mert az első hívás még mindig jó. Egy függvényt, amelynek listás paramétere van, ezért legalább **kétszer egymás után** érdemes kipróbálni.

:::claim id=c-mutable-default
Az alapérték kiértékelése egyszer történik meg. Ez akkor számít, ha az alapérték módosítható objektum, például lista: a függvény a hívások során átadott értékeket halmozza benne.
:::

:::exercise id=pb-kosar objective=o2 kind=debug ladder=try check=pb_kosar
**Idegen áru a kosárban.** Béla csak kenyeret vett, a kosarában mégis alma is van. Javítsd ki a függvényt. Ha a hívó ad kosarat, az áru továbbra is abba kerüljön, akkor is, ha az a kosár éppen üres.
:::

```python starter=pb-kosar
def kosarba(aru, kosar=[]):
    kosar.append(aru)
    return kosar


anna = kosarba("alma")
bela = kosarba("kenyér")
print("Béla:", bela)
```

```python solves=pb-kosar
def kosarba(aru, kosar=None):
    if kosar is None:
        kosar = []
    kosar.append(aru)
    return kosar


anna = kosarba("alma")
bela = kosarba("kenyér")
print("Béla:", bela)
```

:::hint for=pb-kosar level=1
Hányszor jön létre az alapértékként megadott lista? Olyan alapérték kell, amelyik nem lista, csak azt jelzi, hogy nem kaptunk kosarat.
:::

:::solution for=pb-kosar
Az alapérték `None`, és az új lista a függvény törzsében készül, minden hívásnál.

A vizsgálat `is None` legyen. Az `if not kosar:` a hívó üres kosarát is újra cserélné: az áru egy másik listába kerülne, a hívóé pedig üres maradna.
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
```

```output for=ex7
db01 3
db01: 73%
2 óra 15 perc
```

:::explain for=ex7
- L1-2: Három összetartozó érték, kerek zárójelben. Indexelni ugyanúgy lehet, mint a listát.
- L4: [[kicsomagolás|Kicsomagolás]]: balra három név, jobbra három érték, sorrendben.
- L5: A nevekkel ez olvasható. A `szerver[1] / szerver[2]` ugyanennyi, de senki nem tudja, mi az 1 és a 2.
- L9: A függvénynek két eredménye van. A vessző egyetlen tuple-t készít belőlük, zárójel itt nem kell.
- L11: A hívó rögtön kicsomagolja: 135 perc az 2 óra és 15 perc.
:::

:::exercise id=pb-nevreszek objective=o3 kind=program ladder=try check=pb_nevreszek
**Vezetéknév, keresztnév.** Írj egy `nevreszek(nev)` függvényt, amely az első szóköznél kettévágja a nevet, és a két részt együtt adja vissza. A `"Nagy Anna Mária"` eredménye `("Nagy", "Anna Mária")`. A szóköz helyét a `find` megmondja.
:::

```python starter=pb-nevreszek
vezetek, kereszt = nevreszek("Kovács Anna")
print(kereszt, vezetek)
```

```python solves=pb-nevreszek
def nevreszek(nev):
    hely = nev.find(" ")
    return nev[:hely], nev[hely + 1:]


vezetek, kereszt = nevreszek("Kovács Anna")
print(kereszt, vezetek)
```

:::hint for=pb-nevreszek level=1
Két szelet kell: ami a szóköz előtt van, és ami utána. Maga a szóköz egyikbe sem tartozik. A `return` mögé a kettő vesszővel elválasztva kerül.
:::

:::solution for=pb-nevreszek
A függvény egy kételemű tuple-t ad vissza, a hívó pedig két névre szedi szét.

Ha a függvény összefűzve adná vissza a nevet, a hívónak újra szét kellene vágnia. Két külön függvény is jó volna, de kétszer keresné meg ugyanazt a szóközt.
:::

A kicsomagolásnak két további alakja sokszor jól jön: a maradék összegyűjtése és a csere.

```python id=ex19 level=2
elso, *tobbi = ["fw01", "web01", "db01"]
print("Először:", elso, "- utána:", tobbi)

elsodleges, tartalek = "db01", "db02"
elsodleges, tartalek = tartalek, elsodleges
print("Átállás után:", elsodleges)
```

```output for=ex19
Először: fw01 - utána: ['web01', 'db01']
Átállás után: db02
```

:::explain for=ex19
- L1: A csillagos név a maradékot kapja, mindig listában.
- L4: Két név egy sorban kap értéket.
- L5: Csere. Előbb a jobb oldal áll össze: `("db02", "db01")`, és csak utána kap értéket a két név. Két külön sorban, `elsodleges = tartalek` és `tartalek = elsodleges` formában, az első név értéke elveszne.
:::

:::exercise id=pb-csere objective=o3 kind=predict ladder=try check=pb_csere
**Előbb a jobb oldal.** Futtatás nélkül írd be a három értéket.

```python runnable=false
a, b = 2, 5
a, b = b, a + b
elso, *kozepe, utolso = [a, b, 1, 9]
```
:::

```python starter=pb-csere
a = "?"
b = "?"
kozepe = "?"
```

```python solves=pb-csere
a = 5
b = 7
kozepe = [7, 1]
```

:::hint for=pb-csere level=1
A második sornál előbb írd le, mi áll a jobb oldalon számokkal: `(5, 2 + 5)`. Csak ezután kapnak új értéket a nevek.
:::

:::solution for=pb-csere
`a` 5, `b` 7, `kozepe` `[7, 1]`.

Az `a + b` még a régi `a`-val számol, mert a jobb oldal teljesen elkészül, mielőtt bármelyik név megváltozna. A harmadik sorban az első és az utolsó elem kap külön nevet, és ami közöttük van, az a csillagosé.
:::

A listának ki tudod cserélni egy elemét. Próbáld meg ugyanezt egy tuple-lel. Melyik műveletet nem engedi a Python, és melyik két szó mondja ezt az üzenetben?

```python id=ex8 level=2 expect=error
szerver = ("db01", 365, 500)
szerver[1] = 400
```

```output for=ex8
TypeError: 'tuple' object does not support item assignment
```

:::explain for=ex8
- L2: Az *item assignment* egy elem kicserélése, a *does not support* pedig azt jelenti, hogy ez a típus ilyet nem tud. A program nem a 400-zal van bajban, hanem azzal, hogy a `szerver` tuple. Ha új érték kell, új tuple készül: `szerver = ("db01", 400, 500)`.
:::

Ez nem hiányosság, hanem védelem. Amit tuple-be tettél, azt egy távoli függvény sem írhatja át, tehát nem kell attól tartanod, hogy a hívás után más van benne.

:::concept id=fo-tuple covers="tuple bi:tuple unpack star-expr" title="Tuple és kicsomagolás"
**Milyen problémát old meg?** Néhány érték mindig együtt jár: név és méret, kezdet és vég, óra és perc. Külön listákban tartva könnyen elcsúsznak egymáshoz képest. Egy függvénynek is lehet két eredménye, `return` viszont egyszerre csak egy fut le.

**Hogyan működik?** A tuple vesszővel elválasztott értékek sorozata, többnyire zárójelben. Létrehozás után nem változtatható. A kicsomagolás a helyük szerint nevekhez rendeli az értékeket: `nev, meret = adat`. Egy csillagos név (`*tobbi`) a maradékot gyűjti listába. A `tuple(lista)` listából készít tuple-t.

**Miről ismered fel?** Az adataid különböző **szerepűek**, és egyikük a többi nélkül nem ér semmit: név és méret, kezdet és vég. Listába egyforma dolgok kerülnek, akárhány; tuple-be néhány különböző, mindig ugyanannyi. A kettő együtt a leggyakoribb: a szervermonitor adata **tuple-ök listája** lesz.

**Mire figyelj?** Az egyelemű tuple-höz is kell a vessző: `("db01",)`; a `("db01")` csak egy szöveg zárójelben. Ha a nevek és az értékek száma eltér, `ValueError` jön. Háromnál-négynél több mezőnél már nehéz fejben tartani, melyik hely mi: erre a [7. fejezet](chapter:P7) szótára, majd a [42. fejezet](chapter:P14a) osztályai adnak jobb megoldást.
:::

:::claim id=c-tuple
A tuple-t a vessző hozza létre, nem a zárójel. A zárójel elhagyható, kivéve az üres tuple-nél, vagy ha az egyértelműség miatt szükséges.
:::

:::claim id=c-star-list
A csillagos célnál a megmaradt elemek listája kerül a csillagos névhez; ez a lista üres is lehet.
:::

## Bejárás sorszámmal és párban

A `for` elemeket ad, indexet nem. Ha a sorszám is kell, indexekkel is megoldható:

`for i in range(len(nevek)):` és benne `print(i + 1, nevek[i])`

Itt háromszor lehet elrontani az indexet. Ugyanez kész függvénnyel egy lépés: `for sorszam, nev in enumerate(nevek, start=1):`. A `for` és az `in` között két név áll, mert minden körben egy kételemű tuple jön, és azt rögtön kicsomagolod.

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
- L1-2: Két lista ugyanazokról a szerverekről; az azonos helyen álló elemek tartoznak össze.
- L4-5: Az `enumerate` minden körben egy (sorszám, elem) párt ad, a `start=1` miatt 1-től.
- L7-8: A `zip` az azonos helyen álló elemeket adja párban.
- L10: A `reversed` hátulról előre halad: amit utoljára indítottál, azt állítod le először.
- L11: A `list` megmutatja, mit ad a `zip`: tuple-öket.
:::

:::concept id=fo-bejaras covers="bi:enumerate bi:zip bi:reversed" title="enumerate, zip, reversed"
**Milyen problémát old meg?** Az indexszel írt ciklus (`for i in range(len(nevek)):`) hosszú, és minden `nevek[i]` egy újabb hely, ahol el lehet téveszteni az indexet. A három függvény a szokásos bejárásokat indexelés nélkül adja.

**Hogyan működik?** Egyik sem készít új listát, hanem körönként adja a következő értéket. Az `enumerate(lista, start=0)` (sorszám, elem) párokat, a `zip(a, b)` az azonos helyen álló elemek párjait, a `reversed(lista)` az elemeket hátulról. Az eredeti lista nem változik.

**Miről ismered fel?** A ciklusban `lista[i]` alakot írnál. Ha a sorszám kell, `enumerate`; ha két lista azonos helyű elemei, `zip`; ha visszafelé kell haladni, `reversed`. Ha egyik sem, akkor index sem kell.

**Mire figyelj?** A `zip` a rövidebb lista végén megáll, a fölösleg hibaüzenet nélkül kimarad. Ha a két listának egyforma hosszúnak kell lennie, írd ezt: `zip(a, b, strict=True)`; eltérésnél így `ValueError` jön. A `print(zip(a, b))` nem az elemeket mutatja, ahhoz `list(...)` kell köré.
:::

:::claim id=c-zip
A `zip` alapesetben megáll, amikor a legrövidebb bemenet elfogy, a hosszabbak maradékát figyelmen kívül hagyja. A `strict=True` argumentummal eltérő hosszúságnál `ValueError` keletkezik.
:::

:::exercise id=pb-szamla objective=o1 kind=program ladder=try check=pb_szamla
**Számla.** Két listában vannak a tételek és az áraik. Írd ki soronként a tétel nevét és az árát (`kenyér: 620 Ft`), a végén pedig az összeget (`Összesen: 1540 Ft`). Más listákkal is működjön.
:::

```python starter=pb-szamla
tetelek = ["kenyér", "tej", "alma"]
arak = [620, 380, 540]
```

```python solves=pb-szamla
tetelek = ["kenyér", "tej", "alma"]
arak = [620, 380, 540]
osszeg = 0
for tetel, ar in zip(tetelek, arak):
    print(f"{tetel}: {ar} Ft")
    osszeg += ar
print(f"Összesen: {osszeg} Ft")
```

:::hint for=pb-szamla level=1
Két lista jár együtt: melyik függvény adja párban az elemeiket? Az összeghez egy gyűjtőváltozó kell, amely a ciklus előtt 0.
:::

:::solution for=pb-szamla
A `zip` párokat ad, a `for` sora rögtön két névre bontja őket.

Ha az egyik listából hiányzik egy ár, a `zip` szó nélkül elhagyja a hozzá tartozó tételt, és a végösszeg kevesebb lesz. Számlánál ez komoly hiba: itt érdemes a `zip(tetelek, arak, strict=True)` alakot írni.
:::

## Új lista egy másikból

A leggyakoribb listás ciklus így néz ki: üres lista, végigmenni, feltétel, `append`. Erre van egy tömör forma, a [[listaértelmezés]].

```python id=ex10 level=2 vary="kuszob:35:100:5"
foglaltsag = [73, 91, 40, 88, 95]
kuszob = 85

magas = []
for ertek in foglaltsag:
    if ertek >= kuszob:
        magas.append(ertek)
print(magas)

print([ertek for ertek in foglaltsag if ertek >= kuszob])
print([100 - ertek for ertek in foglaltsag])
print(["RIASZT" if ertek >= kuszob else "ok" for ertek in foglaltsag])
```

```output for=ex10
[91, 88, 95]
[91, 88, 95]
[27, 9, 60, 12, 5]
['ok', 'RIASZT', 'ok', 'RIASZT', 'RIASZT']
```

:::explain for=ex10
- L4-7: A hosszú alak: üres lista, bejárás, feltétel, gyűjtés.
- L10: Ugyanez egy sorban. Az eredménye pontosan ugyanaz.
- L11: Feltétel nélkül minden elemből lesz egy új, itt a szabad hely. A lista hossza nem változik.
- L12: Itt sem marad ki senki: a feltételes kifejezés minden elemhez kiválaszt egy szöveget.
:::

**Hogyan lesz a négy sorból egy?** Minden része megmarad, csak máshová kerül:

| A ciklusban | Az egysoros alakban |
| --- | --- |
| `magas = []` | a szögletes zárójel: új lista készül |
| `magas.append(ertek)` | `ertek`, **legelöl** |
| `for ertek in foglaltsag:` | `for ertek in foglaltsag`, középen |
| `if ertek >= kuszob:` | `if ertek >= kuszob`, a végén |

A Python nem balról jobbra halad benne: a `for` ad egy elemet, az `if` eldönti, kell-e, és csak utána számolja ki azt, ami legelöl áll. Olvasni is így érdemes, középről kezdve: *végigmegyek a foglaltságokon, megtartom, ami legalább 85, és magát az értéket gyűjtöm*. Írni is kezdheted középen, a `for` résszel.

A két `if` könnyen összekeverhető. A **végén** álló `if` kihagy elemeket, és nincs `else` ága. Az **elöl** álló `… if … else …` nem hagy ki semmit, csak eldönti, mi kerüljön a listába.

:::exercise id=pb-visszaolvas objective=o5 kind=predict ladder=try check=pb_visszaolvas
**Olvasd középről.** Futtatás nélkül írd be a három listát.

```python runnable=false
szavak = ["alma", "fa", "körte", "só"]
a = [len(szo) for szo in szavak]
b = [szo for szo in szavak if len(szo) > 2]
c = ["rövid" if len(szo) <= 2 else szo for szo in szavak]
```
:::

```python starter=pb-visszaolvas
a = "?"
b = "?"
c = "?"
```

```python solves=pb-visszaolvas
a = [4, 2, 5, 2]
b = ["alma", "körte"]
c = ["alma", "rövid", "körte", "rövid"]
```

:::hint for=pb-visszaolvas level=1
Előbb azt döntsd el, hány eleműek lesznek. Melyikben van a végén `if`, amely kihagyhat szavakat?
:::

:::solution for=pb-visszaolvas
`a` `[4, 2, 5, 2]`, `b` `["alma", "körte"]`, `c` `["alma", "rövid", "körte", "rövid"]`.

Csak a `b` lett rövidebb, mert csak annak a végén van szűrő `if`. Az `a` és a `c` minden szóhoz ad egy elemet: az első a hosszát, a másik vagy a szót, vagy a `"rövid"` szöveget.
:::

:::exercise id=pb-arak objective=o5 kind=program ladder=try check=pb_arak
**Árlista.** Írj két függvényt. Az `olcsok(arak, hatar)` azokat az árakat adja vissza listában, amelyek legfeljebb `hatar` forintba kerülnek. Az `emelt(arak, forint)` egy új árlistát ad, amelyben minden ár ennyivel magasabb. A kapott lista egyiknél se változzon. Ha elakadsz, írd meg előbb ciklussal, aztán alakítsd egysorossá.
:::

```python starter=pb-arak
arak = [620, 1200, 380, 990]
print(olcsok(arak, 990))
print(emelt(arak, 50))
```

```python solves=pb-arak
def olcsok(arak, hatar):
    return [ar for ar in arak if ar <= hatar]


def emelt(arak, forint):
    return [ar + forint for ar in arak]


arak = [620, 1200, 380, 990]
print(olcsok(arak, 990))
print(emelt(arak, 50))
```

:::hint for=pb-arak level=1
Az egyik kihagy elemeket, a másik átalakít mindet. Kezdd mindkettőt a közepével: `for ar in arak`. Mit írsz elé, és kell-e mögé `if`?
:::

:::solution for=pb-arak
Az első szűr: elöl maga az ár áll, a végén a feltétel. A második átalakít: elöl a számítás, feltétel nincs.

Ciklussal is ugyanolyan jó megoldás mindkettő. A rövid alak előnye, hogy a kapott listát nem lehet benne véletlenül megváltoztatni, mert mindig újat épít.
:::

:::concept id=fo-comprehension covers="comprehension genexp" title="Listaértelmezés és generátorkifejezés"
**Milyen problémát old meg?** Szűrni és átalakítani minden adatfeldolgozó programban kell. A négysoros ciklus helyett egy sor elég, és az olvasó azonnal látja, hogy új lista készül, más nem történik.

**Hogyan működik?** A `[kifejezés for elem in lista if feltétel]` végigmegy a listán, kihagyja azokat az elemeket, amelyekre a feltétel hamis, a többihez kiszámolja a kifejezést, és új listába teszi. Az eredeti nem változik. Szögletes zárójel nélkül, egy függvény argumentumaként ez [[generátorkifejezés]]: `sum(gb for gb in meretek if gb > 100)`. Ez nem épít listát, hanem egyesével adja az értékeket.

**Miről ismered fel?** A mondatodban ott van, hogy *azok, amelyek…* (szűrés) vagy *mindegyiknek a…* (átalakítás), és az eredmény egy új lista. Ha a kész listára nincs is szükség, csak az összegére vagy egy igen–nem válaszra, hagyd el a szögletes zárójelet: `sum(…)`, `any(…)`, `all(…)`.

**Mire figyelj?** Ha egy sorban már két feltétel és egy bonyolult számítás van, a rendes ciklus olvashatóbb. Csak azért ne írj listaértelmezést, hogy minden elemre meghívj egy `print`-et: arra a `for` való.
:::

:::claim id=c-listcomp
A listaértelmezés szögletes zárójelben egy kifejezésből, utána egy `for` részből, majd további `for` vagy `if` részekből áll. Az eredménye új lista.
:::

## Összesítés

Az összegzést és a maximumkeresést a [4. fejezetben](chapter:P4) gyűjtőváltozóval írtad meg. Listánál ezekre is van kész függvény.

```python id=ex11 level=2 vary="lassu:30:3000:10"
import statistics

lassu = 1870
valaszidok = [42, 38, 45, 40, 39, lassu, 41]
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
- L1: A `statistics` modulban van az átlag és a medián kész függvénye.
- L4: Hét kérés válaszideje ezredmásodpercben. Egy közülük nagyon lassú volt.
- L5-6: A `sum` összead, a `min` és a `max` a két szélső értéket adja. Gyűjtőváltozó egyikhez sem kell.
- L7: Az átlag 302 ms, pedig ilyen kérés nem is volt: az egyetlen lassú felhúzta.
- L8: A [[medián]] a sorba rendezett értékek közül a középső: 41 ms. Ez mutatja a tipikus kérést. Állítsd át a lassú kérés idejét, és figyeld, melyik szám mozdul vele.
- L9-10: Az `any` igaz, ha legalább egy elemre teljesül a feltétel; az `all`, ha mindegyikre.
- L11: Számlálás: minden megfelelő elem 1-et ad az összeghez.
:::

:::concept id=fo-osszesites covers="bi:sum bi:min bi:max bi:any bi:all mod:statistics" title="Lista összesítése"
**Milyen problémát old meg?** Egy mérési sorból egyetlen szám vagy igen–nem válasz kell: mennyi az összes hely, melyik a legtelibb, van-e hibás. A kész függvény rövidebb a gyűjtőváltozós ciklusnál, és nem lehet elrontani a kezdőértékét.

**Hogyan működik?** Mind végigmegy az elemeken. A `sum` összead, a `min` és a `max` a szélső értéket adja, az `any` és az `all` logikai értékeket összesít, és megáll, amint az eredmény eldőlt. A `statistics.mean` az átlag, a `statistics.median` a középső érték; páros számú elemnél a két középső átlaga.

**Miről ismered fel?** A kérdésre egyetlen érték a válasz: *mennyi összesen*, *melyik a legnagyobb*, *van-e olyan*, *igaz-e mindre*. Ha a legnagyobb **neve** is kell, a `max` is kaphat kulcsot, ahogy a rendezés a következő részben.

**Mire figyelj?** Üres listánál a `sum` 0, az `any` hamis, az `all` igaz, a `min` és a `max` viszont `ValueError`, az átlag és a medián pedig `StatisticsError`. Ha a lista üres is lehet, vizsgáld meg előbb: `if lista:`, vagy adj alapértéket: `max(lista, default=0)`. Az `all([])` igaz értéke is becsaphat: a „minden mentés sikeres” akkor is igaz, ha egyetlen mentés sem futott.
:::

:::claim id=c-median
A `statistics.median` a középső értéket adja; páros számú adatnál a két középső érték átlagát. A mediánt kevésbé befolyásolják a kiugró értékek, mint az átlagot.
:::

:::claim id=c-all-empty
Az `all` akkor is igazat ad, ha a bejárt sorozat üres.
:::

:::exercise id=pb-lepesek objective=o5 kind=program ladder=try check=pb_lepesek
**Heti lépésszám.** A `napok` lista egy hét napi lépésszámait tartalmazza, a `cel` a napi cél. Írd ki négy sorban az összes lépést, a legjobb napot, hány napon volt meg legalább a cél, és hogy minden nap megvolt-e:

`Összesen: 54750`, `Legjobb: 12050`, `Megvolt: 4 nap`, `Mindig megvolt: nem`

Az utolsó sorban `igen` vagy `nem` álljon.
:::

```python starter=pb-lepesek
napok = [8200, 6100, 9400, 12050, 7900, 8000, 3100]
cel = 8000
```

```python solves=pb-lepesek
napok = [8200, 6100, 9400, 12050, 7900, 8000, 3100]
cel = 8000
print("Összesen:", sum(napok))
print("Legjobb:", max(napok))
print("Megvolt:", sum(1 for nap in napok if nap >= cel), "nap")
if all(nap >= cel for nap in napok):
    print("Mindig megvolt: igen")
else:
    print("Mindig megvolt: nem")
```

:::hint for=pb-lepesek level=1
Négy kérdés, négy eszköz. A harmadiknál előbb szűrj, aztán számolj: a megfelelő napok listájának a hossza is jó. A negyediknél a „minden” szó mutatja, mi kell.
:::

:::solution for=pb-lepesek
Az összeg `sum`, a legjobb `max`, a számlálás `sum(1 for …)` vagy `len([…])`, a „mindig” `all`.

A pontosan 8000 lépéses nap is számít, mert a feladat „legalább”-ot ír. Az utolsó sort a harmadikból is ki lehet számolni: akkor volt meg mindig, ha a megfelelő napok száma egyenlő a napok számával.
:::

## Rendezés

A rendezés két formában létezik. A `sorted(lista)` új, rendezett listát ad vissza. A `lista.sort()` magát a listát rendezi át, és `None`-t ad vissza. Mindkettőnek megmondhatod, **mi szerint** rendezzen.

Ehhez egy kis függvényt kap, a **kulcsot**. A rendezés minden elemhez kiszámoltat vele egy értéket, ezeket hasonlítja össze, és az eredeti elemeket teszi sorba:

| Elem | Kulcs a százalék: `sz[1]` | Kulcs a százalék csökkenően, aztán a név: `(-sz[1], sz[0])` |
| --- | --- | --- |
| `("web01", 73)` | `73` | `(-73, "web01")` |
| `("log01", 91)` | `91` | `(-91, "log01")` |
| `("mail01", 40)` | `40` | `(-40, "mail01")` |
| `("db01", 91)` | `91` | `(-91, "db01")` |

A második oszlopban két 91-es áll, köztük a kulcs nem tud dönteni. A harmadikban már igen: a `-91` egyforma, de a `"db01"` a `"log01"` elé kerül.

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
- L3-4: A kulcs rendes függvényként: egy szervert kap, és a százalékát adja vissza.
- L6: Kulcs nélkül a tuple-ök az első elemük szerint rendeződnek, itt név szerint.
- L7: A `key` magát a függvényt kapja, ezért nincs mögötte zárójel: nem mi hívjuk meg, hanem a rendezés, minden elemre.
- L8: A `lambda sz: sz[1]` ugyanaz, mint a `foglaltsag`, csak név nélkül, helyben leírva. A `reverse=True` megfordítja a sorrendet.
- L9: Két szempont egy tuple-ben, ahogy a táblázat harmadik oszlopában.
- L10: A `sorted` egyik hívása sem változtatta meg az eredeti listát.
- L11-12: A `sort` viszont magát a listát rendezte át.
:::

A két 91%-os szerver a `reverse=True` sorban az eredeti sorrendben maradt (`log01`, `db01`). Ez nem véletlen: a Python rendezése [[stabil rendezés|stabil]], az egyformának számító elemek sorrendjét megtartja.

:::concept id=fo-rendezes covers="bi:sorted meth:sort lambda" title="Rendezés: sorted, sort, key, lambda"
**Milyen problémát old meg?** A jelentés elejére a legsúlyosabb eset kell, a legrégebbi mentés, a leglassabb kérés. A „három legnagyobb” is rendezéssel a legegyszerűbb: rendezés, majd `[:3]`.

**Hogyan működik?** A [[rendezési kulcs]] egy függvény, amely az elemből kiszámolja, mi alapján hasonlítsa össze a rendezés. A `lambda paraméter: kifejezés` egy ilyen kis függvény, név és `return` nélkül: a kifejezés értéke az eredménye. Ha a kulcs tuple, előbb az első elem dönt, egyezésnél a második. A `sorted` új listát ad, a `sort` a meglévőt rendezi át.

**Miről ismered fel?** *Leg*-gel kezdődő szót látsz: legsúlyosabb, legrégebbi, három legnagyobb. Vagy a kiírás sorrendje számít. Ha csak egyetlen legnagyobb kell, rendezés nélkül is megkapod: `max(szerverek, key=lambda sz: sz[1])`. A `sorted` a biztos választás; a `sort` akkor jó, ha a lista a tiéd, és a régi sorrend már nem kell.

**Mire figyelj?** A `lista = lista.sort()` után a `lista` értéke `None`. A szövegként tárolt számok betűrendben rendeződnek: a `"100"` a `"91"` elé kerül, mert az `1` kisebb, mint a `9`. A nagybetűk a kisbetűk elé rendeződnek; ha ez zavar: `key=lambda nev: nev.lower()`. Vegyes típusokat (szám és szöveg) nem lehet együtt rendezni, ez `TypeError`.
:::

:::claim id=c-sort
A `list.sort` helyben módosítja a listát, és `None`-t ad vissza, hogy ne lehessen összetéveszteni az új listát adó `sorted` függvénnyel.
:::

:::claim id=c-stable
A Python rendezése garantáltan stabil: ha több rekordnak azonos a kulcsa, az eredeti sorrendjük megmarad.
:::

**Egy sűrű sor kibontva.** A „két legtelibb szerver” így néz ki egy sorban:

`sorted(szerverek, key=lambda sz: (-sz[1], sz[0]))[:2]`

Három lépés, belülről kifelé: a `lambda` minden szerverhez elkészíti a kulcsot; a `sorted` a kulcsok szerint új listát épít; a `[:2]` ennek az elejét veszi. Ha így nehéz leírni, írd külön sorokba, az eredmény ugyanaz:

`sorrend = sorted(szerverek, key=lambda sz: (-sz[1], sz[0]))`, majd `ketto = sorrend[:2]`

:::exercise id=pb-leghosszabb objective=o4 kind=program ladder=try check=pb_leghosszabb
**A leghosszabb szavak.** Írj egy `leghosszabbak(szavak, darab)` függvényt, amely a megadott számú leghosszabb szót adja vissza listában, a leghosszabbal kezdve. Az egyforma hosszúak maradjanak az eredeti sorrendjükben. A kapott lista ne változzon meg.
:::

```python starter=pb-leghosszabb
print(leghosszabbak(["szerver", "fa", "alkalmazás", "port", "hálózat"], 3))
```

```python solves=pb-leghosszabb
def leghosszabbak(szavak, darab):
    return sorted(szavak, key=lambda szo: len(szo), reverse=True)[:darab]


print(leghosszabbak(["szerver", "fa", "alkalmazás", "port", "hálózat"], 3))
```

:::hint for=pb-leghosszabb level=1
Mi alapján kell összehasonlítani két szót? Ezt adja vissza a kulcs. Az eredmény eleje szelettel vehető le.
:::

:::solution for=pb-leghosszabb
A kulcs a szó hossza, a sorrend csökkenő, a végén egy szelet.

A `len` már maga is egy függvény, amely egy szóból számot készít, ezért a `key=len` is elég, `lambda` nélkül. Az egyforma hosszú szavak azért maradnak sorrendben, mert a rendezés stabil, a `reverse=True` mellett is.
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
- L2-3: Argumentum nélkül a `split` a szóközöknél vág. Hét mező lett, **mind szöveg**, a számok is.
- L4: Az első három mező nevet kap, a többi a `keres` listába kerül.
- L5-6: A `split(":")` a kettőspontnál vág. Számoláshoz át kell alakítani: az `int("08")` értéke 8.
- L7: A `join` az elválasztó szöveg metódusa: ezt teszi az elemek közé.
- L9: Megadott elválasztónál a két vessző között üres mező van, és az is számít.
- L10-11: Argumentum nélkül bármennyi szóköz egyetlen elválasztó; a `split(" ")` viszont minden egyes szóköznél vág.
:::

**Láncolt hívások balról jobbra.** A feldolgozó programokban gyakori az ilyen sor:

`szazalek = int(sor.split()[4].replace("%", ""))`

Kövesd úgy, hogy minden lépés után leírod, mi van a kezedben:

| Lépés | Ami ott tartunk |
| --- | --- |
| `sor` | `'/dev/sdb1 500G 455G 45G 91% /var'` |
| `.split()` | `['/dev/sdb1', '500G', '455G', '45G', '91%', '/var']` |
| `[4]` | `'91%'` |
| `.replace("%", "")` | `'91'` |
| `int(…)` | `91` |

A pontok és az indexek balról jobbra következnek, mindegyik azon dolgozik, amit az előző adott. A körbefogó `int(…)` kerül sorra utoljára. Írni is így érdemes: lépésenként bővítsd a sort, és közben `print`-tel nézd meg, hol tartasz.

:::exercise id=pb-meresek objective="o5 o6" kind=debug ladder=try check=pb_meresek
**A 9 nagyobb, mint a 100?** A program egy szenzor pontosvesszővel elválasztott méréseiből a legnagyobbat keresi, de a 9-et találja annak. Hibaüzenet nincs. Nézd meg a `print(meresek)` kimenetét: mi különös az elemeken? Javítsd ki.
:::

```python starter=pb-meresek
szoveg = "9;21;100;35"
meresek = szoveg.split(";")
print("Legnagyobb:", max(meresek))
```

```python solves=pb-meresek
szoveg = "9;21;100;35"
meresek = [int(mezo) for mezo in szoveg.split(";")]
print("Legnagyobb:", max(meresek))
```

:::hint for=pb-meresek level=1
Az elemek idézőjelben vannak. Két szöveg közül az a „nagyobb”, amelyiknek az első eltérő karaktere hátrébb van az ábécében, és a `"9"` a `"1"` után jön.
:::

:::solution for=pb-meresek
A `split` szövegeket ad, ezért a `max` betűrendben hasonlított össze.

Az átalakítás a beolvasásnál a legjobb helyen van: utána a lista már számokból áll, és a `max`, a `sum` meg a rendezés is jól működik. Ez a hiba azért veszélyes, mert egyforma hosszú számoknál nem látszik.
:::

:::exercise id=pb-monogram objective=o6 kind=program ladder=try check=pb_monogram
**A monogram újra.** Az [5. fejezet](chapter:P5) `monogram(nev)` függvénye karakterenként haladt, és meg kellett jegyeznie az előző karaktert. Írd meg újra, most mezőkre vágva: a `"kovács anna mária"` eredménye `"K. A. M."`. A tagok között több szóköz is lehet.
:::

```python starter=pb-monogram
print(monogram("kovács anna mária"))
```

```python solves=pb-monogram
def monogram(nev):
    betuk = [resz[0].upper() + "." for resz in nev.split()]
    return " ".join(betuk)


print(monogram("kovács anna mária"))
```

:::hint for=pb-monogram level=1
Három lépés: vágd szét a nevet, minden részből készíts egy betűt és egy pontot, végül fűzd össze őket szóközzel. Melyik `split` nem törődik a szóközök számával?
:::

:::solution for=pb-monogram
Vágás, átalakítás, összefűzés: a szövegfeldolgozó programok nagy része ebből a három lépésből áll. Hasonlítsd össze a régivel: ott a program karaktereket látott, és neked kellett kitalálnod, hol kezdődik egy új tag. Itt a `split` tagokat ad, és a kód ugyanarról beszél, mint a feladat.

Az argumentum nélküli `split` elnyeli a fölösleges szóközöket. A `split(" ")` üres részeket is adna, és az üres szöveg `[0]` eleme `IndexError`.
:::

:::concept id=fo-split covers="meth:split meth:join" title="split és join"
**Milyen problémát old meg?** A `find` és a szeletelés egy-két mező kivételére jó, hét mezőnél már áttekinthetetlen. A `split` egy lépésben listát ad, ahonnan index vagy kicsomagolás szerint vehetők ki a mezők.

**Hogyan működik?** A `szoveg.split()` a szóközök, tabulátorok és sorvégek mentén vág, és az üres darabokat elhagyja. A `szoveg.split(",")` pontosan a megadott jelnél vág, az üres mezőket is megtartja. A `split(":", 1)` legfeljebb egyszer vág; a `split(maxsplit=2)` szóközöknél legfeljebb kétszer, a maradék egyben marad. Az `elvalaszto.join(lista)` szövegek listájából egyetlen szöveget készít.

**Miről ismered fel?** Egy sorban több adat van, és mindig ugyanaz a jel választja el őket. Szóközzel igazított oszlopoknál (`df`, `ps`) argumentum nélkül vágj, vesszőnél vagy kettőspontnál add meg az elválasztót. Többsoros szöveget a `split("\n")` vág sorokra; a `\n` a sorvég jele. A `join` az ellenkező irány: listából egy sor.

**Mire figyelj?** Minden mező szöveg, a számokat `int`-tel vagy `float`-tal alakítod át. A `join` csak szövegeket fogad el: számoknál előbb `[str(x) for x in szamok]` kell. Az üres szöveg `split(",")` eredménye nem üres lista, hanem `[""]`, vagyis egy üres mező. Idézőjelek közé tett vesszőt a `split` nem ismer fel: az igazi CSV-fájlokhoz a [23. fejezet](chapter:P10) `csv` modulja való.
:::

:::claim id=c-split
Ha a `split` nem kap elválasztót, az egymás utáni térközöket egyetlen elválasztónak tekinti, és az eredmény elején és végén nincs üres szöveg. Megadott elválasztónál az egymás utániak között üres szövegek keletkeznek.
:::

## Előbb az adat alakja, aztán a kód

Listás feladatnál a program azon dől el, **milyen alakban tárolod az adatot**. Ha ez jó, a kérdések többsége egy sor. Ha rossz, minden kérdés külön küzdelem. Ezért ezzel kezdd, papíron.

> Egy iskolai futóversenyen minden futónak felírják a nevét, az osztályát és az idejét másodpercben. Ki van a dobogón? Hányan értek be öt percen belül? Kik indultak a 9.b-ből?

**1. Írj le egyetlen elemet, konkrét adatokkal.** Mi tartozik egy futóhoz? `("Anna", "9.b", 287)`. Három különböző szerepű érték, mindig ennyi: ez tuple.

**2. Írd le az egészet három-négy elemmel.** Sok egyforma dolog: ez lista. Az adat tehát tuple-ök listája. Ezt a kis listát használod majd próbaadatnak is.

**3. Fordítsd le a kérdéseket.** A magyar mondat szavai elárulják, melyik művelet kell:

| Ha ezt kérdezik | Ez kell hozzá | Eszköz |
| --- | --- | --- |
| *azok, amelyek…*, *kik…* | szűrés | `[… for … if …]` |
| *mindegyiknek a…* | átalakítás | `[… for …]` |
| *mennyi*, *hány*, *átlagosan* | összesítés | `sum`, `len`, `mean` |
| *van-e*, *mind…-e* | eldöntés | `any`, `all` |
| *legnagyobb*, *első három*, *sorrendben* | rendezés | `sorted`, `max`, szelet |

A dobogó rendezés, aztán szelet, aztán átalakítás, mert csak a nevek kellenek. A „hányan öt percen belül” szűrés, aztán összesítés. A „kik a 9.b-ből” szűrés és átalakítás egyszerre.

**4. Írd meg a kérdéseket egyenként,** és mindegyik után hasonlítsd össze az eredményt azzal, amit a kis listából kézzel kiolvasol.

```python id=ex20 level=3 vary="hatar:275:315:5"
futok = [
    ("Anna", "9.b", 287),
    ("Bence", "9.a", 312),
    ("Csilla", "9.b", 301),
    ("Dani", "10.a", 279),
]
hatar = 300

sorrend = sorted(futok, key=lambda futo: futo[2])
dobogo = [nev for nev, osztaly, mp in sorrend[:3]]
print("Dobogó:", ", ".join(dobogo))

belul = [futo for futo in futok if futo[2] <= hatar]
print("Időn belül:", len(belul))

print("9.b:", [nev for nev, osztaly, mp in futok if osztaly == "9.b"])
```

```output for=ex20
Dobogó: Dani, Anna, Csilla
Időn belül: 2
9.b: ['Anna', 'Csilla']
```

:::explain for=ex20
- L1-6: A próbaadat, soronként egy futóval. Négy elég ahhoz, hogy fejben is ellenőrizni tudd, mégis van benne két azonos osztály, és valaki a határon túl.
- L9-11: Rendezés, szelet, átalakítás, három külön névvel. Egy sorba is beférne, de így mindegyik lépés kiíratható.
- L13-14: Szűrés, majd a megmaradtak száma.
- L16: A `for` sorában kicsomagolva a nevek beszélnek. A `futo[1] == "9.b"` ugyanaz, csak tudni kell, mi az 1.
:::

**Ha ötleted sincs, hogyan kezdd,** válaszolj a kérdésre kézzel, a kis lista alapján, és figyeld meg, mit csinál a szemed. Végigmész rajta? Az egy `for`. Kihagysz sorokat? Az egy `if`. Fejben tartod az eddigi legjobbat? Az gyűjtőváltozó vagy `max`. A programod ugyanezt fogja tenni.

:::exercise id=pb-alak objective="o1 o3" kind=design ladder=try check=pb_alak
**Milyen alakban tárolnád?** Program még nincs, csak öt adat. Írd mindegyikhez a legegyszerűbb alakot, amelyik elég: `"egy érték"`, `"lista"`, `"tuple"` vagy `"tuple-ök listája"`.
:::

```python starter=pb-alak
# hét nap délben mért hőmérséklete, grafikonhoz
heti_homersekletek = "?"

# egy könyv címe, szerzője és kiadási éve
egy_konyv = "?"

# a könyvtár összes könyve, mindegyiknek ez a három adata
konyvtar = "?"

# hány jegyet adtak el ma; az egyes eladások nem érdekesek
eladott_jegyek = "?"

# a mai látogatók neve és érkezési ideje
latogatok = "?"
```

```python solves=pb-alak
heti_homersekletek = "lista"
egy_konyv = "tuple"
konyvtar = "tuple-ök listája"
eladott_jegyek = "egy érték"
latogatok = "tuple-ök listája"
```

:::hint for=pb-alak level=1
Két kérdést tegyél fel mindegyiknél. Egy dologról van szó, vagy sokról? Egy dologhoz egy adat tartozik, vagy több?
:::

:::solution for=pb-alak
Egy dolog egy adattal: egy érték. Sok dolog egy-egy adattal: lista. Egy dolog több adattal: tuple. Sok dolog, mindegyik több adattal: tuple-ök listája.

Az eladott jegyek számához nem kell lista, mert az egyes eladásokra később senki nem kíváncsi: egy számláló elég. Ha viszont holnap azt is megkérdezik, melyik órában volt a legtöbb eladás, az egyetlen szám már kevés. Ezért érdemes a kérdéseket előre összegyűjteni.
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
- L1-5: Háromszoros idézőjel: a szöveg több soros lehet. Az első sor a fejléc.
- L10: Sorokra vágás; a `[1:]` a fejlécet hagyja ki.
- L11: Az oszlopokat változó számú szóköz igazítja, ezért kell az argumentum nélküli `split`.
- L12-13: Az ötödik mező `73%` alakú. A jel nélkül már számmá alakítható, és a párba szám kerül.
- L16-17: A főprogram egyszer dolgozza fel a szöveget, és csökkenő foglaltság szerint megy végig rajta.
- L20: Szűrés, átalakítás és összefűzés egy sorban: csak a riasztó helyek neve, vesszővel elválasztva.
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
- L5: A percentilisnek több elterjedt számítási módja van; ez a legegyszerűbb, a legközelebbi rang módszere.
- L6: A `sorted` új listát ad, a hívó adatai nem rendeződnek át.
- L7-8: 20 mérés 95%-a: a 19. helyen álló érték. A helyet 1-től számoljuk, az indexet 0-tól, ezért kell a −1.
- L11: Az átlag 193 ms körül van. Ilyen kérés nem volt.
- L13-14: A p90 még 45 ms, a p95 már 1250: húszból két kérés több mint egy másodpercig tart. Ezt a panaszt az átlagból nem lehetett kiolvasni.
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

**Ellenőrzés** Kézzel: az öt válaszidő közül a három legnagyobb 30000, 1870 és 310, ebben a sorrendben. A `leglassabbak(lista, 10)` mind az öt kérést adja, mert a szelet a lista végén túl nem okoz hibát. Üres listára üres lista jön.

Két szokást érdemes innen elvinni. A szöveget rögtön a beolvasáskor alakítsd a megfelelő típusra, utána már minden függvény számmal dolgozik. És mivel a szövegként rendezett szám nem ad hibát, csak rossz sorrendet, olyan próbaadat kell, amelyben a számok **hossza** eltér.
:::

:::explain for=ex16
- L1-5: Öt kérés. A válaszidők hossza szándékosan eltér, kétjegyűtől ötjegyűig.
- L10-11: Soronként négy mező, négy névvel. Ha egy sor nem négymezős, itt `ValueError` jelzi, nem később egy rossz eredmény.
- L12: A két szám számként kerül be.
- L17: Rendezés a negyedik mező szerint, csökkenően, majd az első `darab` elem.
- L19-20: A tuple kicsomagolása már a `for` sorában. A jobbra igazított válaszidőnél a nagyságrend is látszik.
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
Kezdd a `beolvas` függvénnyel, és nézd meg az eredményét egy külön `print`-tel. Kétszer kell vágni: előbb a `;`, majd minden darabnál a `:` mentén. Gondold végig, mit ad a `"".split(";")`. A rendezésnél a kulcs két szempontból álló tuple lehet, ahogy a [14. példában](example:ex12).
:::

:::hint for=gy-legtelibbek level=2
A `beolvas` eleje: `if not szoveg: return []`, a ciklusban `nev, szazalek = resz.split(":")` és `eredmeny.append((nev, int(szazalek)))`. A rendezés: `sorted(szerverek, key=lambda sz: (-sz[1], sz[0]))[:darab]`. A jelentés: `", ".join([...])`, amelyben minden elem egy f-string.
:::

:::solution for=gy-legtelibbek
A három függvény három kérdésre felel: mi az adat, melyik kell belőle, hogyan írjuk le. A `beolvas` rögtön számmá alakít, így a rendezés számokat hasonlít össze. A két szempontú kulcsnál a mínusz fordítja meg a százalék sorrendjét, a név pedig növekvő marad.

Tipikus hibák, és amiről felismered őket:

- a százalék szöveg marad: a 100%-os szerver a 91%-os mögé kerül;
- az üres szöveg nincs külön kezelve: a `"".split(";")` értéke `[""]`, és a kicsomagolás `ValueError` hibát ad;
- `szerverek.sort(...)` áll a `sorted` helyén: a hívó listája is átrendeződik;
- `reverse=True` két szempontnál: a nevek is fordított sorrendbe kerülnek;
- a `[:2]` be van írva a `darab` helyett: a hívó hiába kér hármat.
:::

:::exercise id=gy-ketadat objective="o3 o4 o6" kind=modify ladder=independent follows=gy-legtelibbek check=gy_ketadat
**Megváltozott a kérés: a memória is számít.** Az ellenőrző program új változata a lemez mellett a memóriát is küldi: `web01:73:40;db01:91:88`. Alakítsd át az előző programodat:

1. A `beolvas` most `(név, lemez, memória)` tuple-öket adjon.
2. Néhány régi gép még a memória nélkül küldi az adatát (`mail01:40`). Ilyenkor a memória értéke legyen 0.
3. A `legtelibbek` a rosszabbik érték szerint rendezzen: egy 20%-os lemezű, de 95%-os memóriájú szerver megelőzi a 90%-os lemezűt. Egyezésnél továbbra is a név dönt.
4. A `jelentes` a rosszabbik értéket írja a név mellé: `db01 91%, web01 73%`.

Írás előtt nézd végig a három függvényt: melyik sor számít arra, hogy a tuple-nek pontosan két eleme van?
:::

```python solves=gy-ketadat
def beolvas(szoveg):
    """(név, lemez, memória) tuple-ök; hiányzó memóriánál 0."""
    if not szoveg:
        return []
    eredmeny = []
    for resz in szoveg.split(";"):
        nev, lemez, *tobbi = resz.split(":")
        memoria = 0
        if tobbi:
            memoria = int(tobbi[0])
        eredmeny.append((nev, int(lemez), memoria))
    return eredmeny


def rosszabbik(szerver):
    """A lemez és a memória közül a nagyobb."""
    nev, lemez, memoria = szerver
    return max(lemez, memoria)


def legtelibbek(szerverek, darab=2):
    """A legterheltebb szerverek; egyezésnél név szerint."""
    return sorted(szerverek, key=lambda sz: (-rosszabbik(sz), sz[0]))[:darab]


def jelentes(szerverek):
    """Egy sor a jelentéshez."""
    return ", ".join([f"{szerver[0]} {rosszabbik(szerver)}%" for szerver in szerverek])


adat = "web01:73:40;db01:91:88;mail01:40"
print(jelentes(legtelibbek(beolvas(adat))))
```

:::hint for=gy-ketadat level=1
A „rosszabbik érték” két helyen is kell: a rendezésnél és a kiírásnál. Ha egy kis függvénybe teszed, mindkettő ugyanazt használja. A beolvasásnál a csillagos név felfogja, ha van harmadik mező, és üres lista lesz, ha nincs.
:::

:::hint for=gy-ketadat level=2
A `beolvas` ciklusában: `nev, lemez, *tobbi = resz.split(":")`, majd a memória 0, és ha a `tobbi` nem üres, `int(tobbi[0])`. A kis függvény: `max(szerver[1], szerver[2])`. A kulcs: `(-rosszabbik(sz), sz[0])`.
:::

:::solution for=gy-ketadat
Mindhárom függvény változott, mert mindegyik a mezők **helyére** épített. Ez a tuple-ök ára: egy új mező végigfut a programon. A [7. fejezetben](chapter:P7) látsz majd rá jobbat.

A `rosszabbik` külön függvény. Ha a `max(…)` a kulcsban és a kiírásban is benne volna, egy következő kérésnél (például a processzor is számítson) könnyen csak az egyiket javítanád ki.

Tipikus hibák:

- `nev, lemez, memoria = resz.split(":")` áll a csillagos alak helyett: a régi, kétmezős sornál `ValueError` jön;
- a rendezés a rosszabbik érték szerint megy, a kiírás viszont a lemezt mutatja: a jelentés sorrendje értelmetlennek látszik;
- a két százalékot összeadod: egy kétszer 60%-os szerver megelőzi a 95%-osat.
:::

:::exercise id=gy-egyesit objective="o1 o2" kind=program ladder=independent recalls="P5.o3" check=gy_egyesit
**Egy közös szerverlista.** Az üzemeltetés minden csoportja a saját szervereinek listáját küldi. Néhány gépet két csoport is felügyel. Írj egy `egyesit` függvényt, amely ezekből egyetlen listát készít:

- akárhány listával hívható: `egyesit(web, adat)`, `egyesit(web, adat, mentes)`, de még `egyesit()` is;
- minden név egyszer szerepel, azon a helyen, ahol először felbukkant;
- a kapott listák egyike sem változik meg.

Például a `["web01", "db01"]` és a `["db01", "log01"]` eredménye `["web01", "db01", "log01"]`.
:::

```python starter=gy-egyesit
web = ["web01", "db01"]
adat = ["db01", "log01"]
print(egyesit(web, adat))
print(web)
```

```python solves=gy-egyesit
def egyesit(*listak):
    """Az összes lista nevei egyszer, az első előfordulás sorrendjében."""
    eredmeny = []
    for lista in listak:
        for nev in lista:
            if nev not in eredmeny:
                eredmeny.append(nev)
    return eredmeny


web = ["web01", "db01"]
adat = ["db01", "log01"]
print(egyesit(web, adat))
print(web)
```

:::hint for=gy-egyesit level=1
A nehéz kérdés az „akárhány”. Hogyan írsz olyan függvényt, amelyik előre nem tudja, hány argumentumot kap? Az [5. fejezet](chapter:P5) `legtelibb` függvénye két, három vagy nulla számmal is hívható volt.
:::

:::hint for=gy-egyesit level=2
A `def egyesit(*listak):` után a `listak` maga is bejárható, és minden eleme egy lista. Két egymásba tett ciklus kell: a külső a listákon, a belső egy lista nevein. Az eredmény egy új, üres listából indul.
:::

:::solution for=gy-egyesit
A csillagos paraméter összegyűjti a kapott listákat, nulla argumentumnál pedig egyszerűen üres: a külső ciklus egyszer sem fut le, és az eredmény `[]`. Külön ág nem kell rá.

Az első lista bővítése (`eredmeny = listak[0]`, majd `append`) csábító, mert rövidebb. Csakhogy az `eredmeny` ekkor a hívó `web` listájának a második neve volna, és a hívó listája is megnőne. A példa utolsó sora azért írja ki a `web` értékét, hogy ez kiderüljön.

Az ismétlődéseket a `nev not in eredmeny` szűri ki, amely minden névnél végignézi az eddigi listát. Néhány száz szervernél ez nem számít; nagy adatnál a [7. fejezet](chapter:P7) halmaza segít.
:::

:::exercise id=gy-novekvo objective="o1 o5" kind=program ladder=independent recalls="P4.o2 P5.o1" check=gy_novekvo
**Tényleg nő?** Egy lemez foglaltságát naponta feljegyzik. A figyelőprogram csak akkor küld előrejelzést, ha a foglaltság **minden** nap nőtt az előzőhöz képest. Írj egy `folyamatosan_no(meresek)` függvényt, amely erre `True` vagy `False` értéket ad:

- `[365, 380, 401, 420]` → `True`
- `[365, 380, 371, 420]` → `False`, a harmadik nap visszaesett
- `[365, 365, 380]` → `False`, mert az egyik nap nem változott

Egyetlen mérésnél és üres listánál nincs mihez hasonlítani: ilyenkor `False` legyen. A lista nem változhat meg.
:::

```python solves=gy-novekvo
def folyamatosan_no(meresek):
    """Igaz, ha minden mérés nagyobb az előzőnél."""
    if len(meresek) < 2:
        return False
    elozo = meresek[0]
    for mostani in meresek[1:]:
        if mostani <= elozo:
            return False
        elozo = mostani
    return True


print(folyamatosan_no([365, 380, 401, 420]))
print(folyamatosan_no([365, 380, 371, 420]))
```

```python solves=gy-novekvo alt="Szomszédos párok"
def folyamatosan_no(meresek):
    """Igaz, ha minden mérés nagyobb az előzőnél."""
    if len(meresek) < 2:
        return False
    return all(kesobbi > korabbi for korabbi, kesobbi in zip(meresek, meresek[1:]))


print(folyamatosan_no([365, 380, 401, 420]))
print(folyamatosan_no([365, 380, 371, 420]))
```

:::hint for=gy-novekvo level=1
Hány igaz összehasonlítás kell a `True` válaszhoz, és hány hamis elég a `False`-hoz? Ez eldönti, hol állhat a két `return`: a ciklusban vagy utána. Ha ez a rész ismeretlen, nézd meg az [5. fejezet](chapter:P5) „Kijárat a ciklusból” részét.
:::

:::hint for=gy-novekvo level=2
A ciklus egyszerre egy mérést ad, neked viszont kettő kell. Az egyik út: jegyezd meg az előzőt egy változóban, amely az első mérésről indul, ahogy a [4. fejezet](chapter:P4) gyűjtőváltozói. A másik: a `zip(meresek, meresek[1:])` a szomszédokat adja párban.
:::

:::solution for=gy-novekvo
A két válasz nem egyforma súlyú. A nemhez elég **egyetlen** visszaesés, ezért a `return False` a ciklusban állhat. Az igenhez **minden** párt látni kell, ezért a `return True` csak a ciklus után jöhet.

**A két megoldás összevetése.** A második a listát saját magával párosítja, egy hellyel eltolva:

| `meresek` | 365 | 380 | 371 |
| --- | --- | --- | --- |
| `meresek[1:]` | 380 | 371 | 420 |

A `zip` a rövidebbnél megáll, ezért az utolsó mérésnek már nem keres párt. Aki ismeri ezt a fogást, annak ez a sor úgy olvasható, mint a feladat szövege. Az elsőben könnyebb megállni és kiírni, **melyik** napon esett vissza.

Az első hibája rendszerint az, hogy az `elozo = mostani` sor elmarad. Ekkor minden mérést az elsőhöz hasonlít, és a 365, 380, 371 sorozatot is növekvőnek mondja.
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
Két tünet van: a `web02` bent marad, és az `osszes` három elemű lett.

**Miért marad bent a web02?** Az első gyanúsított a feltétel. A `"web02" in ["web01", "web02"]` igaz, tehát a feltétel jó volna, ha a ciklus eljutna a `web02`-ig. Lépésenként látszik, hogy nem jut el: a `web01` törlése után a `nev` következő értéke `db01`. A `web02` a 0. helyre csúszott, a ciklus viszont az 1.-vel folytatta.

**Miért rövidült meg az összes?** Az `eredmeny is szerverek` igaz, mert az értékadás nem másol. A törlés a hívó listájából töröl.

A javítás egy új lista azokból, amelyek nincsenek karbantartás alatt. Ez egyszerre szünteti meg mindkét hibát. Az `eredmeny = szerverek[:]` önmagában csak a másodikat javítaná: a másolaton is ugyanúgy átlépne a ciklus. A két hiba azért maradhatott sokáig észrevétlen, mert ha a karbantartott szerverek nem szomszédosak, a kiírt lista jó.
:::

:::exercise id=gy-kieses objective="o3 o4 o5" kind=program ladder=transfer check=gy_kieses
**Mennyi volt a valódi kiesés?** Egy szolgáltatás kieséseit több figyelőrendszer jelzi. Mindegyik `(kezdet, vég)` párokat ad, a nap percében számolva: a `(600, 630)` a 10:00-tól 10:30-ig tartó kiesés. Ugyanazt a leállást többen is jelenthetik, eltérő határokkal, ezért az idők átfedhetik egymást.

Az [5. fejezet](chapter:P5) SLA-számításához az kell, hány perc volt **összesen**, az átfedő perceket csak egyszer számolva. Írj egy `teljes_kieses(kiesesek)` függvényt, amely ezt a számot adja vissza. A párok sorrendje tetszőleges, a lista lehet üres, és nem változhat meg.

A `(600, 630)`, `(620, 650)` és `(700, 710)` együtt 60 perc. Rajzold fel őket egy számegyenesre, és számolj utána, mielőtt kódot írsz.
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

```python solves=gy-kieses alt="Percenként megjelölve"
def teljes_kieses(kiesesek):
    """Az összes kiesés percben, az átfedéseket egyszer számolva."""
    kiesett = [False] * 1440
    for kezdet, veg in kiesesek:
        for perc in range(kezdet, veg):
            kiesett[perc] = True
    return sum(1 for perc in kiesett if perc)


print(teljes_kieses([(600, 630), (620, 650), (700, 710)]))
```

:::hint for=gy-kieses level=1
Rajzold fel a három kiesést egy vonalra. Ha a párokat a kezdetük szerint sorba rendezed, minden új kiesésnél elég egyetlen dolgot tudni: meddig tartott az eddig megszámolt idő. Három eset van: az új később kezdődik, belelóg és túlnyúlik rajta, vagy teljesen benne van.
:::

:::hint for=gy-kieses level=2
Két gyűjtőváltozó kell: `osszes = 0` és `eddig = None`. A `sorted(kiesesek)` magától a kezdet szerint rendez. Ha `eddig is None or kezdet > eddig`, a teljes hossz számít (`veg - kezdet`). Különben, ha `veg > eddig`, csak a túlnyúló rész (`veg - eddig`). Mindkét esetben `eddig = veg`. A harmadik esetben nincs teendő.
:::

:::solution for=gy-kieses
A rendezésen múlik minden. Ha a kiesések kezdet szerint jönnek, egy új kiesés csak az eddig megszámolt idő végével fedhet át. Ezért egyetlen szám, az `eddig` elég a múltról. Vezesd végig a példát, egy negyedik, teljesen benne lévő kieséssel kiegészítve:

| Kiesés | `eddig` előtte | Melyik eset? | Hozzáad | `eddig` utána |
| --- | --- | --- | --- | --- |
| `(600, 630)` | `None` | az első, egészen új | 30 | 630 |
| `(610, 615)` | 630 | teljesen benne van | 0 | 630 |
| `(620, 650)` | 630 | túlnyúlik rajta | 20 | 650 |
| `(700, 710)` | 650 | később kezdődik, egészen új | 10 | 710 |

Az összeg 60. A második sorban az `eddig` nem mozdul: ha a 615-re állna vissza, a következő kiesésből 35 percet számolnánk 20 helyett.

**A két megoldás összevetése.** A második egy 1440 elemű listát készít, a nap minden percéhez egyet, és megjelöli a kiesett perceket. Ha egy percet ketten is megjelölnek, az akkor is egy perc: az átfedéssel nem kell külön foglalkozni, rendezni sem kell. Az ára, hogy csak egész percekkel és egyetlen nappal működik. Egy évnyi, másodpercre pontos adatnál már több mint 31 millió elem kellene; az első megoldásnak ott is elég egyetlen szám.

Tipikus hibák:

- `sum(veg - kezdet for kezdet, veg in kiesesek)`: az átfedést kétszer számolja, a példára 70-et ad;
- kimarad a rendezés: csak a fordított sorrendű adat buktatja le;
- az `eddig = veg` feltétel nélkül is lefut: egy hosszú kiesésbe eső rövid visszahúzza a határt;
- `kiesesek.sort()` áll a `sorted` helyén: a hívó listája átrendeződik.

Ugyanez a gondolatmenet jó naptári foglalások, karbantartási ablakok és műszakok összevonására.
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

:::check id=k-zip objective=o1
A `nevek` listában négy név van, a `pontok` listában csak három szám. Mit ír ki a program?

```python runnable=false
for nev, pont in zip(nevek, pontok):
    print(nev, pont)
```

- [ ] Négy sort, az utolsóban `None` áll a pont helyén.
  A `zip` nem pótolja a hiányzó értéket.
- [x] Három sort, a negyedik név kimarad.
  A `zip` a rövidebb lista végén megáll.
- [ ] `ValueError` hibát ad.
  Csak akkor, ha azt is megadod: `strict=True`.
:::

:::solution for=k-zip
Három sort.

A hiányzó adatra semmi nem figyelmeztet, ezért ahol a két listának egyforma hosszúnak kell lennie, a `zip(nevek, pontok, strict=True)` a jobb: az eltérésnél hibát ad.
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

:::check id=k-valaszt-alak objective="o3 o4" kind=choose
Egy időjárás-állomás óránként mér: időpont, hőmérséklet, páratartalom. A nap végén a három legmelegebb óra kell, időponttal. Miben gyűjtöd a méréseket?

- [ ] Három változóban: a legmelegebb, a második és a harmadik.
  Minden mérésnél cserélgetni kellene őket, és ha holnap öt óra kell, írhatod át az egészet.
- [ ] Három külön listában: időpontok, hőmérsékletek, páratartalmak.
  Ha a hőmérsékleteket rendezed, az időpontok nem mozdulnak velük.
- [x] `(időpont, fok, pára)` tuple-ök listájában.
  Rendezéskor egy mérés minden adata együtt mozog.
- [ ] Egyetlen listában, egymás után: `[8, 21, 40, 9, 22, 38]`.
  Rendezés után nem lehetne tudni, melyik szám mit jelent.
:::

:::solution for=k-valaszt-alak
Tuple-ök listájában.

Egy mérés három összetartozó adat, ebből van sok. Így a kérdés egy sor: rendezés a hőmérséklet szerint, csökkenően, majd az első három.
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

:::check id=k-valaszt-eldontes objective=o5 kind=choose
A `nevek` listában több tízezer fájlnév van. Csak azt kell tudni, van-e közöttük `.tmp` végű. Melyik illik a kérdéshez?

- [x] `any(nev.endswith(".tmp") for nev in nevek)`
  Igen–nem választ ad, és az első találatnál megáll.
- [ ] `[nev for nev in nevek if nev.endswith(".tmp")]`
  Felépíti az összes találat listáját. Akkor jó, ha a nevek is kellenek.
- [ ] `".tmp" in nevek`
  Ez egy olyan fájlt keres, amelynek a teljes neve `.tmp`.
- [ ] `sorted(nevek)[-1].endswith(".tmp")`
  Csak a betűrendben utolsó nevet nézi meg.
:::

:::solution for=k-valaszt-eldontes
Az `any`.

A „van-e” kérdésre egyetlen logikai érték a válasz. Ha a lista elején van találat, az `any` a többi nevet már meg sem nézi; a listaértelmezés mindig végigmegy.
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
- L1-4: Négy mentés, összekevert sorrendben: a legfrissebb nem az első.
- L9-11: Soronként három mező, a méret számként.
- L16: A tuple első eleme a dátum, ezért kulcs sem kell; csökkenő sorrendben a legfrissebb van elöl.
- L17: Két szelet egy tuple-ben. A határ mindkettőben ugyanaz, ezért semmi nem marad ki, és semmi nem szerepel kétszer.
- L21: Generátorkifejezés: csak a méretek adódnak össze. Üres listára 0.
- L23: A két visszaadott lista kicsomagolva.
- L25-26: A törölhetők egyenként, dátummal.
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
- Listás feladatnál előbb az adat alakját döntsd el: írj le egy elemet, aztán hármat. Utána a kérdés szavaiból kiderül, hogy szűrni, átalakítani, összesíteni vagy rendezni kell.
- A kiugró értékek az átlagot elhúzzák. A tipikus esetet a medián, a lassú végét a p95 és a p99 mutatja.
- Következik a [7. fejezet](chapter:P7): szótárak és halmazok. A mezőket a helyük helyett a nevükkel éred el, és egy szervert azonnal megtalálsz a neve alapján.
:::
