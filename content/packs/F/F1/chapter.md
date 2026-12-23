---
id: F1
title: "Hogyan működik a számítógép"
title_en: "How a computer works"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Végigköveted, hogyan hajt végre a processzor egy programot: betöltés, értelmezés, végrehajtás, ugrás.", competency: computing-fundamentals, writes: false}
  - {id: o2, text: "Nagyságrendileg megmondod, mennyibe kerül egy adat elérése a gyorsítótárból, a memóriából, a háttértárról és a hálózatról, és mikor segít a gyorsítótár.", competency: computing-fundamentals}
  - {id: o3, text: "Helyesen váltasz át bit, bájt, GB és GiB között, és megbecsülöd egy adatátvitel idejét.", competency: computing-fundamentals}
  - {id: o4, text: "Elmagyarázod, mit ad az operációs rendszer a programnak: folyamatot, időszeletet, saját címteret és rendszerhívást.", competency: computing-fundamentals}
  - {id: o5, text: "Megmondod, mi marad meg egy áramszünet után, és miért foglal egy fájl több helyet, mint a tartalma.", competency: computing-fundamentals}
  - {id: o6, text: "Mérési adatokból megnevezed a szűk keresztmetszetet, és kiszámolod, segít-e a bővítés.", competency: computing-fundamentals}
terms: [processzor, utasítás-végrehajtási ciklus, regiszter, órajel, mag, memória, háttértár, gyorsítótár, bájt, operációs rendszer, folyamat, időszelet, virtuális memória, memórialap, lapcsere, rendszerhívás, szűk keresztmetszet]
exempt: {}
---

# Hogyan működik a számítógép

Az első hét fejezetben a program volt a főszereplő. A gép, amely futtatja, eddig a háttérben maradt, pedig sok kérdésre ott van a válasz. Miért vesznek el a monitor adatai, amikor bezárod? Miért lassul le egy gép, amelyen a processzor alig dolgozik? Miért látszik a boltban vett 1 TB-os lemez csak 931-nek? Miért tart nyolcszor tovább a másolás, mint amit kiszámoltál?

Ez a fejezet nem alkatrészeket sorol fel. A számítógép négy részét és a köztük lévő **sebességkülönbséget** mutatja meg, mert a legtöbb teljesítménygond ebből ered. Amit lehet, kis Python-programokkal játszunk el: lesz saját processzorunk, gyorsítótárunk, ütemezőnk és áramszünetünk. Mindegyikhez hozzányúlhatsz, átállíthatod, és lépésenként is végignézheted.

Új Python-elem ebben a fejezetben nincs. Annál többet számolsz és becsülsz: mielőtt egy programot megírsz, papíron is tudni fogod, nagyjából mi fog kijönni.

A végén új program indul, az **adatvizsgáló**. A mostani változata méretekkel számol; a következő fejezetekben megtanulja a biteket, a bájtokat és a szövegkódolást is.

:::prereq chapter=P7
A [7. fejezetből](chapter:P7) és az előzőekből ezekre lesz szükség:

- A lista eleme hely szerint érhető el (`lista[3]`); a memória is így működik.
- A szótár kulcshoz értéket rendel; ilyen lesz az operációs rendszer laptáblája.
- `//` és `%`: hányszor van meg, és mennyi marad. Ebben a fejezetben sokszor kell.
- `while` ciklus és `break`; függvény, amely értéket ad vissza.
- `1024**3` hatványozás, és a kiírás formázása: `f"{ertek:.1f}"`.
:::

## A gép négy része

:::figure id=f-gep src=gep.svg alt="Négy doboz egymás mellett, balról jobbra egyre lassabb és nagyobb. Processzor: regiszterek és gyorsítótár, kb. 1 ns, néhány MB. Memória: a futó programok és adataik, kb. 100 ns, 8–64 GB, kikapcsoláskor elveszik. Háttértár, SSD vagy merevlemez: fájlok, 0,1–10 ms, 0,5–20 TB, megmarad. Hálózat: más gépek, 0,5–150 ms. Alattuk egy széles sáv: az operációs rendszer, amely elosztja mind a négyet a folyamatok között."
Balról jobbra minden lépés nagyobb és lassabb tárolót jelent. A processzor csak azzal tud dolgozni, ami már nála van; minden mást oda kell hozni. Alul az operációs rendszer osztja el mind a négyet a futó programok között.
:::

- A [[processzor]] (CPU) hajtja végre az utasításokat. Néhány számot tud egyszerre fejben tartani, a [[regiszter|regisztereiben]].
- A [[memória]] (RAM) a futó programokat és az adataikat tárolja. A változóid itt élnek. Kikapcsoláskor kiürül.
- A [[háttértár]] (SSD vagy merevlemez) a fájlokat őrzi, kikapcsolva is.
- A hálózaton más gépek érhetők el. A programod szempontjából ez még egy, nagyon távoli tároló.

:::exercise id=pb-hol objective="o2 o5" kind=predict ladder=try check=pb_hol
**Hol van most?** Négy dolog egy hétköznapi délutánból. Írd be mindegyikhez, hol van éppen: `"processzor"`, `"memória"`, `"háttértár"` vagy `"hálózat"`.
:::

```python starter=pb-hol
# két szám, amelyet a gép ebben a pillanatban ad össze
osszeadas = "?"

# egy félig megírt levél, amelyet még nem mentettél el
level = "?"

# a tegnap letöltött számla, amelyet ma még nem nyitottál meg
szamla = "?"

# egy weboldal, amelyen még soha nem jártál
weboldal = "?"
```

```python solves=pb-hol
osszeadas = "processzor"
level = "memória"
szamla = "háttértár"
weboldal = "hálózat"
```

:::hint for=pb-hol level=1
Kapcsold ki gondolatban a gépet, és húzd ki a hálózati kábelt. Melyik van meg utána is?
:::

:::solution for=pb-hol
Az összeadott számok a processzor regisztereiben vannak, a félkész levél a memóriában, a letöltött számla a háttértáron, az ismeretlen weboldal pedig egy másik gépen, a hálózat túlsó végén.

A levélen látszik, miért számít a különbség: amíg nem mented el, egyetlen áramszünet elviszi. Amikor megnyitod a számlát, a tartalma a memóriába **másolódik**, tehát egyszerre két helyen lesz.
:::

## Mit csinál a processzor?

A processzor nem érti a Pythont. Nagyon egyszerű utasításokat ismer: tölts be egy számot, adj hozzá egy másikat, írd vissza, ugorj máshova. A Python értelmezője is ilyen utasításokból áll, és az fut a processzoron. A mi mini processzorunk egyetlen regiszterrel és három utasítással indul:

```python id=ex1 level=1 vary="elso:0:50, masodik:-20:20"
elso = 5
masodik = 7
program = [
    ("TOLT", elso),
    ("HOZZAAD", masodik),
    ("KIIR", None),
]
regiszter = 0
for muvelet, adat in program:
    if muvelet == "TOLT":
        regiszter = adat
    elif muvelet == "HOZZAAD":
        regiszter = regiszter + adat
    elif muvelet == "KIIR":
        print("Kimenet:", regiszter)
    print(f"{muvelet:<8} után a regiszter: {regiszter}")
```

```output for=ex1
TOLT     után a regiszter: 5
HOZZAAD  után a regiszter: 12
Kimenet: 12
KIIR     után a regiszter: 12
```

:::explain for=ex1
- L3-7: A program itt adat: utasítások listája. Egy utasítás a művelet neve és egy szám. A `KIIR` nem kér számot, ezért áll mellette `None`.
- L8: A regiszter a processzor „zsebe”. Itt egyetlen van belőle: amivel számolni akar, annak előbb ide kell kerülnie.
- L9: Az utasítások sorban jönnek, és mindegyik rögtön két részre bomlik.
- L10-11: Betöltésnél a regiszter régi tartalma elveszik.
- L12-13: Hozzáadni csak ahhoz lehet, ami már a regiszterben van. Az eredmény is ott marad.
- L16: Minden utasítás után megnézzük a regisztert. A harmadik után nem változik: a kiírás csak olvassa.
:::

Kivonó utasítás nincs, és nem is hiányzik: húzd a `masodik` értékét nulla alá.

Ez a három lépés ismétlődik másodpercenként több milliárdszor: vedd elő a következő utasítást, értsd meg, hajtsd végre. A neve [[utasítás-végrehajtási ciklus]].

:::exercise id=pb-regiszter objective=o1 kind=predict ladder=try check=pb_regiszter
**Egyetlen zseb.** Vezesd végig fejben vagy papíron ezt a programot az előbbi processzoron, és írd be, mi jelenik meg.

```python runnable=false
program = [
    ("TOLT", 4),
    ("HOZZAAD", 3),
    ("KIIR", None),
    ("TOLT", 10),
    ("HOZZAAD", -4),
    ("KIIR", None),
]
```
:::

```python starter=pb-regiszter
elso_kiiras = "?"
masodik_kiiras = "?"
```

```python solves=pb-regiszter
elso_kiiras = 7
masodik_kiiras = 6
```

:::hint for=pb-regiszter level=1
Írj egy oszlopot a papírra: mi van a regiszterben az első, a második, a harmadik utasítás után? Mi történik a régi számmal, amikor új `TOLT` jön?
:::

:::solution for=pb-regiszter
7, aztán 6.

A második `TOLT` nem hozzáad, hanem felülír: a 7 nyomtalanul eltűnik. Aki 13-at írt, az továbbvitte a régi értéket. Ha mindkét részeredmény kellene, az elsőt el kellene tenni valahová, mielőtt az új szám betöltődik. Erre való a memória, mindjárt az is jön.
:::

:::exercise id=pb-utasitas objective=o1 kind=modify ladder=try check=pb_utasitas
**Tanuljon új utasítást.** A processzor most függvény: a `futtat(program)` a kiírt számok listáját adja vissza. Három utasítást ismer. Tanítsd meg neki még kettőt:

- `("KIVON", n)`: a regiszterből kivonja az `n` számot;
- `("TOROL", None)`: a regiszterbe nulla kerül.
:::

```python starter=pb-utasitas
def futtat(program):
    """Végrehajtja a programot, és a kiírt számok listáját adja vissza."""
    kimenet = []
    regiszter = 0
    for muvelet, adat in program:
        if muvelet == "TOLT":
            regiszter = adat
        elif muvelet == "HOZZAAD":
            regiszter = regiszter + adat
        elif muvelet == "KIIR":
            kimenet.append(regiszter)
    return kimenet


print(futtat([("TOLT", 9), ("HOZZAAD", 1), ("KIIR", None)]))
```

```python solves=pb-utasitas
def futtat(program):
    """Végrehajtja a programot, és a kiírt számok listáját adja vissza."""
    kimenet = []
    regiszter = 0
    for muvelet, adat in program:
        if muvelet == "TOLT":
            regiszter = adat
        elif muvelet == "HOZZAAD":
            regiszter = regiszter + adat
        elif muvelet == "KIVON":
            regiszter = regiszter - adat
        elif muvelet == "TOROL":
            regiszter = 0
        elif muvelet == "KIIR":
            kimenet.append(regiszter)
    return kimenet


print(futtat([("TOLT", 9), ("KIVON", 4), ("KIIR", None), ("TOROL", None), ("KIIR", None)]))
```

:::hint for=pb-utasitas level=1
A `for` és a `return` marad. Az elágazás kap két új ágat. Melyik meglévő ágra hasonlít a `KIVON`, és melyikre a `TOROL`?
:::

:::solution for=pb-utasitas
Két új `elif`, más nem változik. A `KIVON` a `HOZZAAD` párja, a `TOROL` pedig olyan, mint egy `TOLT`, amely mindig nullát tölt be.

A processzorgyártók ugyanezt döntik el: mi legyen külön utasítás, és mi legyen kirakható a meglévőkből. A `TOROL` helyett `("TOLT", 0)` is jó volna, a `KIVON` helyett pedig negatív szám hozzáadása. Minél több az utasítás, annál rövidebb a program, de annál bonyolultabb az áramkör.
:::

### Hol tart a program? Az utasításszámláló

Az előbb a program külön listában állt, és a `for` hozta sorban az utasításokat. A valódi gépben nincs `for`. A program **ugyanabban a memóriában** van, mint az adatai: a memória egyforma, számozott rekeszek sora, és a rekesz száma a **címe**. Ebből két dolog következik:

- Az utasításban nem a szám áll, hanem az, hogy *hányadik rekeszben* van a szám.
- A processzornak tudnia kell, hol tart. Ezt egy külön regiszter mutatja, az **utasításszámláló**: a következő utasítás címe.

```python id=ex16 level=1 memory=open
memoria = [
    ("TOLT", 4),  # 0. rekesz
    ("HOZZAAD", 5),
    ("KIIR", None),
    ("ALLJ", None),
    5,  # 4. rekesz: innentől adatok
    7,
]
regiszter = 0
szamlalo = 0
while True:
    muvelet, cim = memoria[szamlalo]
    szamlalo += 1
    if muvelet == "TOLT":
        regiszter = memoria[cim]
    elif muvelet == "HOZZAAD":
        regiszter += memoria[cim]
    elif muvelet == "KIIR":
        print("Kimenet:", regiszter)
    elif muvelet == "ALLJ":
        break
print("A számláló a végén:", szamlalo)
```

```output for=ex16
Kimenet: 12
A számláló a végén: 4
```

:::explain for=ex16
- L2-3: A `("TOLT", 4)` most azt jelenti: töltsd be, ami a **4. rekeszben** van. A 4 cím, nem az a szám, amellyel számolunk.
- L6-7: Az adatok közvetlenül a program után állnak, ugyanabban a sorban. Semmi nem jelzi, hogy ezek már nem utasítások.
- L11-12: **Elővenni:** az a rekesz jön, amelyre a számláló mutat, és `muvelet`, `cim` lesz belőle.
- L13: A számláló rögtön a következő rekeszre lép, még a végrehajtás előtt.
- L14-15: **Értelmezni és végrehajtani:** a `cim` rekesz tartalma kerül a regiszterbe.
- L20-21: Az `ALLJ` nélkül a 4. rekesz jönne, és a gép az 5-öst próbálná utasításként kettébontani.
:::

:::trace id=kt-szamlalo for=ex16 watch="szamlalo, regiszter" line=12
**Légy te a processzor.** Mielőtt elővesz egy utasítást: melyik rekeszre mutat a számláló, és mi van a regiszterben? Négyszer kerül erre a sorra. Használd a rekeszek számát, ne a programsorokét.
:::

Ha megvan, gondold végig: mit töltene be az első utasítás, ha a 4 helyén 5 állna?

### Ugrás: ebből lesz az `if` és a `while`

Eddig a számláló mindig eggyel lépett. Ha egy utasítás **átírja**, a program máshol folytatódik. Egyetlen ilyen utasítás elég: `UGRIK 0` azt jelenti, hogy ha a regiszterben nem nulla van, folytasd a 0. rekesznél. A következő program 3 + 2 + 1-et számol. Előbb a térképe, mellette az, amit Pythonban írnál:

| Rekesz | Mi van benne | Pythonul |
| --- | --- | --- |
| 0–2. | `TOLT 10`, `HOZZAAD 11`, `TAROL 10` | `eredmeny += hatra` |
| 3–5. | `TOLT 11`, `HOZZAAD 12`, `TAROL 11` | `hatra += -1` |
| 6. | `UGRIK 0` | vissza az elejére, amíg `hatra != 0` |
| 7–9. | `TOLT 10`, `KIIR`, `ALLJ` | `print(eredmeny)` |
| 10., 11., 12. | 0, 3, −1 | `eredmeny`, `hatra`, és a mínusz egy |

```python id=ex2 level=2 vary="hanyszor:1:10"
hanyszor = 3
memoria = [
    ("TOLT", 10),  # 0. rekesz: a ciklus eleje
    ("HOZZAAD", 11),
    ("TAROL", 10),
    ("TOLT", 11),
    ("HOZZAAD", 12),
    ("TAROL", 11),
    ("UGRIK", 0),  # 6. rekesz
    ("TOLT", 10),
    ("KIIR", None),
    ("ALLJ", None),
    0,  # 10. rekesz: az eredmény
    hanyszor,  # 11. rekesz: mennyi van hátra
    -1,  # 12. rekesz
]
regiszter = 0
szamlalo = 0
lepes = 0
while True:
    muvelet, cim = memoria[szamlalo]
    szamlalo += 1
    lepes += 1
    if muvelet == "TOLT":
        regiszter = memoria[cim]
    elif muvelet == "HOZZAAD":
        regiszter += memoria[cim]
    elif muvelet == "TAROL":
        memoria[cim] = regiszter
    elif muvelet == "UGRIK" and regiszter != 0:
        szamlalo = cim
    elif muvelet == "KIIR":
        print("Kimenet:", regiszter)
    elif muvelet == "ALLJ":
        break
print("Végrehajtott utasítások:", lepes)
print("Az adatok a végén:", memoria[10:])
```

:::prediction id=pred-gep objective=o1 for=ex2 lines=1
Mielőtt futtatod: mit ír ki a `KIIR`? Vezess papíron egy háromoszlopos táblázatot (10. rekesz, 11. rekesz, regiszter), és kövesd az első két kört.
:::

```output for=ex2
Kimenet: 6
Végrehajtott utasítások: 24
Az adatok a végén: [6, 0, -1]
```

:::explain for=ex2
- L3-5: `eredmeny += hatra`, gépi lépésekben. Összeadni csak a regiszterben lehet, ezért kell hozzá három utasítás: betölteni, hozzáadni, visszaírni.
- L6-8: `hatra += -1`, ugyanígy. A kivonás itt is negatív szám hozzáadása.
- L9: A regiszterben éppen a „hátra” értéke áll, mert az előző utasítás azt írta vissza. Amíg nem nulla, vissza a 0. rekeszhez.
- L10-12: Ide csak akkor jut a program, ha már semmi nincs hátra.
- L28-29: A `TAROL` a `TOLT` fordítottja: a regiszter tartalma kerül a megadott rekeszbe.
- L30-31: Az ugrás ennyi: a számláló új értéket kap. Ha a regiszter nulla, az `and` miatt ez az ág kimarad, és a következő rekesz jön.
- L36: Tíz utasításból 24 lépés lett: háromszor hét a ciklusban, és három a végén.
:::

:::trace id=kt-tarol for=ex2 watch="cim, regiszter" line=29
A `TAROL` hatszor fut le: melyik rekeszbe, mit ír? Ha a jóslatnál vezettél táblázatot, most ellenőrizheted. A 10. rekeszbe az eddigi összeg kerül, a 11.-be az, ami még hátravan.
:::

Futtasd **Lépésenként** is, és figyeld a `szamlalo` értékét a 6. rekesznél: hétre lép, aztán az ugrás nullára írja át. A csúszka azért 1-ről indul, mert nullával soha nem állna meg: az első kör után −1 volna hátra, aztán −2, és a regiszter sosem lenne nulla.

:::exercise id=pb-ugras objective=o1 kind=predict ladder=try check=pb_ugras
**Melyik rekesz marad ki?** Ugyanez a processzor kapja ezt a memóriát. Kövesd a számlálót papíron.

```python runnable=false
memoria = [
    ("TOLT", 6),  # 0.
    ("HOZZAAD", 7),
    ("UGRIK", 4),
    ("KIIR", None),  # 3.
    ("KIIR", None),
    ("ALLJ", None),
    3,  # 6.
    2,  # 7.
]
```

Az utolsó kérdésnél a 7. rekeszben 2 helyett −3 áll.
:::

```python starter=pb-ugras
# mit ír ki?
kimenet = "?"
# hány sort ír ki?
sorok = "?"
# hány sort ír ki, ha a 7. rekeszben -3 van?
sorok_masik = "?"
```

```python solves=pb-ugras
kimenet = 5
sorok = 1
sorok_masik = 2
```

:::hint for=pb-ugras level=1
Mi van a regiszterben, amikor a 2. rekeszhez ér? Az ugrás csak akkor történik meg, ha az nem nulla.
:::

:::solution for=pb-ugras
Az első esetben 3 + 2 = 5 van a regiszterben, tehát a program a 4. rekeszre ugrik. A 3. rekesz kimarad, és egyetlen 5-ös jelenik meg. A másodikban 3 + (−3) = 0, nincs ugrás, mindkét `KIIR` lefut, és két nulla látszik.

Ez az `if`: egy feltételtől függ, hogy egy rész lefut-e vagy kimarad. Előre ugorva elágazás lesz belőle, visszafelé ugorva ciklus. A processzornak a kettő ugyanaz.
:::

:::concept id=fo-processzor title="A processzor és az utasításciklus"
**Milyen problémát old meg?** Egy áramkör, amely egyetlen feladatra készült, csak azt tudja. A processzor viszont utasításokat hajt végre, és az utasítások a memóriában vannak, ezért ugyanaz a gép egyszer szövegszerkesztő, máskor webszerver.

**Hogyan működik?** Az utasításszámláló megmondja, honnan kell elővenni a következő utasítást. A processzor betölti, értelmezi, végrehajtja, és lép tovább. A számolás a regiszterekben történik; a memóriából előbb be kell tölteni az adatot, az eredményt pedig vissza kell írni. Az elágazás és a ciklus is az utasításszámláló átírása.

**Miről ismered fel?** „Miért csinálta ezt a program?” A válasz mindig ugyanaz a két adat: hol tartott, és mi volt a regiszterekben. A Lépésenként nézet ugyanezt mutatja a Python szintjén: melyik sor jön, és mi van a változókban.

**Mire figyelj?** A processzor nem tudja, mit jelent, amit csinál. Ha a program rossz címre ugrik, az adatot is utasításnak nézi. Próbáld ki a [3. példában](example:ex2): ha az `ALLJ` sort `("UGRIK", 10)`-re cseréled, a regiszter nem nulla, a gép a 10. rekeszben lévő számot próbálja utasításként kettébontani, és hibával leáll.
:::

:::claim id=c-tarolt-program
A memória a program adatait és utasításait is tárolja. Az, hogy az utasítások is a memóriában vannak, a Neumann-elvű gép tárolt programú modelljének lényege.
:::

:::claim id=c-szamlalo
Az utasításszámláló (program counter) a következő végrehajtandó utasítás memóriacímét tartalmazza.
:::

### Órajel és magok

Az [[órajel]] adja az ütemet. A 3,5 GHz másodpercenként 3,5 milliárd ütést jelent. Hogy ez mennyi, azt a fénnyel lehet érzékelni:

```python id=ex3 level=2 vary="orajel_ghz:1:6:0.5"
orajel_ghz = 3.5
egy_utem_ns = 1 / orajel_ghz
print(f"Egy ütem: {egy_utem_ns:.2f} ns")

FENY_CM_PER_NS = 30
ut_cm = FENY_CM_PER_NS * egy_utem_ns
print(f"Ezalatt a fény {ut_cm:.1f} cm-t tesz meg.")

MEMORIA_NS = 100
utemek = MEMORIA_NS / egy_utem_ns
print(f"Egy memóriaolvasás: {utemek:.0f} ütem várakozás.")
```

```output for=ex3
Egy ütem: 0.29 ns
Ezalatt a fény 8.6 cm-t tesz meg.
Egy memóriaolvasás: 350 ütem várakozás.
```

:::explain for=ex3
- L2: A nanoszekundum (ns) a másodperc milliárdod része. 1 GHz-nél egy ütem éppen 1 ns, nagyobb órajelnél rövidebb.
- L5: A fény másodpercenként kb. 300 000 km-t tesz meg, vagyis nanoszekundumonként 30 cm-t.
- L6: Egy ütem alatt a jel ki sem ér az alaplap széléig. Ezen a sebességen már a **távolság** is számít.
- L9-10: Hányszor fér bele egy ütem a memória válaszidejébe? Ennyi utasítást hajthatna végre a processzor, amíg vár.
:::

Húzd az órajelet 1-ről 6-ra. Az ütem rövidebb lesz, a memória viszont ugyanannyi ideig keresi az adatot, tehát a gyorsabb processzor **több ütemet vár végig**.

:::misconception id=m-ghz
**Tévhit:** A nagyobb órajelű processzor gyorsabb. **Valójában:** az órajel csak az ütem; az is számít, mennyi munka fér egy ütembe, és mennyit vár a processzor az adatra. **Miért fontos:** két különböző generációjú processzor GHz-ben nem hasonlítható össze.
:::

Az órajel húsz éve alig nő, mert a fogyasztás és a hő túl nagy lenne. Helyette több [[mag]] kerül a processzorba: mindegyik önálló processzor, saját regiszterekkel. Egy nyolcmagos gép egyszerre nyolc programot futtat, de **egy** programot nem gyorsít fel nyolcszorosra, csak akkor, ha a program a munkát fel tudja osztani. Egy szokásos Python-program egyetlen magot használ.

:::claim id=c-magok
A kétezres évek eleje után az órajelet már nem lehetett a fogyasztás jelentős növelése nélkül emelni. Ez vezetett a többmagos processzorokhoz, amelyeknél a programozónak kell a munkát párhuzamosítania ahhoz, hogy egy program gyorsabb legyen.
:::

:::claim id=c-gil
A CPython értelmezője egyszerre csak egy szálon hajt végre Python-bájtkódot.
:::

Ebből következik egy gyakori üzemeltetési jelenség: a nyolcmagos gépen a feladatkezelő 12–13%-os terhelést mutat, a program mégsem bír többet. Egy mag 100%-on dolgozik, a többi áll. 100 / 8 = 12,5.

:::misconception id=m-tobb-mag
**Tévhit:** Nyolc magon a programom nyolcszor gyorsabb. **Valójában:** egy szál egy magot használ, és a szokásos Python-program egyetlen szálon fut. **Miért fontos:** ha lassú, előbb az algoritmust és a várakozást nézd meg, ne magot vegyél hozzá.
:::

:::exercise id=pb-magok objective="o1 o6" kind=program ladder=try check=pb_magok
**Hány mag dolgozik?** A feladatkezelő az összes mag átlagát mutatja. Neked az kell, hány magnyi munka folyik valójában. A program a két kiinduló számból írja ki ezt egy tizedesjegyre, például így: `1.0 magnyi munka`. Az ellenőrzés más gépekkel is kipróbálja.
:::

```python starter=pb-magok
magok = 8
terheles_szazalek = 12.5
```

```python solves=pb-magok
magok = 8
terheles_szazalek = 12.5
magnyi = magok * terheles_szazalek / 100
print(f"{magnyi:.1f} magnyi munka")
```

:::hint for=pb-magok level=1
Kezdd könnyű számokkal: egy 8 magos gép 50%-on hány magnyi munkát végez? Milyen művelettel jött ki?
:::

:::solution for=pb-magok
A magok számának a terhelés szerinti százaléka: 8 · 12,5 / 100 = 1.

Próbáld ki 16 maggal és 6 százalékkal: megint kb. 1. Ha az eredmény egy körül van, és a program mégis lassú, szinte biztos, hogy egyetlen szálon fut. Ilyenkor hiába adsz a géphez még nyolc magot.
:::

## Közel vagy távol: a tárolók sebessége

Az adatok helye nagyobb különbséget okoz, mint bármilyen processzorcsere. A nanoszekundumokat nehéz érezni, ezért nyújtsuk meg az időt: legyen egy utasítás **egy másodperc**.

```python id=ex4 level=2
kesleltetes_ns = {
    "egy utasítás": 1,
    "L2 gyorsítótár": 7,
    "memória": 100,
    "SSD, véletlen helyről": 150000,
    "merevlemez, fejmozgással": 8000000,
    "Európa–Amerika oda-vissza": 150000000,
}
EGYSEGEK = [("év", 365 * 24 * 3600), ("nap", 24 * 3600), ("óra", 3600), ("perc", 60)]

def emberi(masodperc):
    """A legnagyobb egység, amelyből legalább egy kitelik."""
    for nev, hossz in EGYSEGEK:
        if masodperc >= hossz:
            return f"{masodperc / hossz:.1f} {nev}"
    return f"{masodperc} másodperc"

for hely, ns in kesleltetes_ns.items():
    print(f"{hely:<28}{emberi(ns):>14}")
```

```output for=ex4
egy utasítás                   1 másodperc
L2 gyorsítótár                 7 másodperc
memória                           1.7 perc
SSD, véletlen helyről              1.7 nap
merevlemez, fejmozgással          92.6 nap
Európa–Amerika oda-vissza           4.8 év
```

:::explain for=ex4
- L2: Ez a viszonyítási alap, a többi ehhez képest értendő.
- L5: Egy kis blokk olvasása az SSD tetszőleges helyéről.
- L6: A merevlemezben az olvasófejnek oda kell mozdulnia, és meg kell várnia, amíg a lemez alá fordul.
- L9: Az egységek a legnagyobbtól lefelé állnak. A sorrend számít, mert az első találat dönt.
- L13-15: Az első olyan egység kell, amelyből legalább egy kitelik. A `return` a ciklusból is kilép.
- L16: Ide az jut, ami egy percnél is rövidebb.
- L18-19: A nanoszekundum helyére másodpercet gondolunk: a szám marad, csak a neve más.
:::

Ha egy utasítás egy másodperc, a memóriára majdnem két percet, a merevlemezre **három hónapot** kell várni. Ezért nem az a kérdés, hány utasítást hajt végre a program, hanem az, **hányszor kell messzire mennie** az adatért.

Egyetlen olvasást egyik helyről sem veszel észre. A baj akkor kezdődik, amikor sok van belőle:

```python id=ex17 level=2 vary="darab:1000:50000:1000, honnan:memória|SSD|merevlemez"
EGY_OLVASAS_NS = {"memória": 100, "SSD": 150000, "merevlemez": 8000000}
darab = 10000
honnan = "SSD"

osszes_ns = darab * EGY_OLVASAS_NS[honnan]
masodperc = osszes_ns / 1000**3
print(f"{darab} olvasás, honnan: {honnan}")
print(f"Várakozás: {masodperc:.3f} másodperc")
```

```output for=ex17
10000 olvasás, honnan: SSD
Várakozás: 1.500 másodperc
```

:::explain for=ex17
- L5: Az összes idő egyszerű szorzás: egy olvasás ideje, annyiszor, ahány olvasás van. Ez csak akkor igaz, ha egymás után jönnek.
- L6: Nanoszekundumból másodperc: osztás ezerrel háromszor (ezred, milliomod, milliárdod).
:::

Állítsd át `merevlemez`-re, aztán `memória`-ra. Ugyanaz a program, ugyanannyi munka; az egyik változat végigvárat egy percet, a másikat észre sem veszed.

:::exercise id=pb-fejben objective=o2 kind=predict ladder=try check=pb_fejben
**Fejben, program nélkül.** Az ilyen becsléshez elég három szám: memória 100 ns, SSD 150 000 ns, merevlemez 8 ms ugrásonként. Számold ki papíron a hármat, és csak a számot írd be. (1 ms = 1 000 000 ns, 1 s = 1000 ms.)
:::

```python starter=pb-fejben
# 500 olvasás a merevlemez különböző helyeiről: hány másodperc?
merevlemez_s = "?"

# 10 000 olvasás a memóriából: hány ezredmásodperc?
memoria_ms = "?"

# hány memóriaolvasás fér bele egyetlen merevlemez-ugrás idejébe?
hanyszor = "?"
```

```python solves=pb-fejben
merevlemez_s = 4
memoria_ms = 1
hanyszor = 80000
```

:::hint for=pb-fejben level=1
Előbb szorozz a megadott egységben, és csak a végén válts. Az első: 500 · 8 ms. A harmadiknál mindkét idő legyen nanoszekundumban, mielőtt osztasz.
:::

:::solution for=pb-fejben
500 · 8 ms = 4000 ms = **4 s**. 10 000 · 100 ns = 1 000 000 ns = **1 ms**. 8 000 000 ns / 100 ns = **80 000**.

A harmadik szám a legfontosabb. Ha egy program akár egyetlen lemezugrást megspórol, azzal annyi időt nyer, mint nyolcvanezer memóriaolvasással. Ezért éri meg egyszerre beolvasni, amire később úgyis szükség lesz.
:::

*(egyszerűsítés)* A számok nagyságrendek, nem egy adott gép mérései. Egy mai SSD ennél gyorsabb is lehet, a sorrend viszont nem változik.

:::claim id=c-kesleltetes
Egy szokásos gépen egy utasítás kb. 1 ns, egy olvasás az L2 gyorsítótárból 7 ns, a memóriából 100 ns, a merevlemezen egy új hely megkeresése 8 ms; egy csomag útja Amerikából Európába és vissza 150 ms.
:::

:::claim id=c-ssd
Egy 4 KB-os blokk véletlenszerű olvasása SSD-ről kb. 150 000 ns.
:::

### Miért nem készül minden a leggyorsabból?

Mert drága és kevés fér el belőle. A gép ezért rétegekből áll: kevés gyors, sok lassú. A trükk, hogy a program ritkán ugrál összevissza. Amit most használt, azt hamarosan megint fogja, és ami mellette van, arra is szükség lesz. A [[gyorsítótár]] (cache) erre épít: amit egyszer elhoztunk, annak a másolatát közel tartja, és mindjárt a szomszédait is elhozza. Úgy, ahogy a könyvtárból sem egy oldalt hozol el, hanem az egész könyvet.

Kövessünk végig nyolc olvasást. A memóriát nyolcas csoportokra, **sorokra** osztjuk: a 0–7. cím a 0. sor, a 8–15. az 1. sor. Közel egyszerre két sor fér el.

```python id=ex18 level=2 memory=open vary="sor_hossz:1:8, helyek:1:4"
cimek = [0, 1, 2, 8, 9, 0, 1, 17]
sor_hossz = 8
helyek = 2
gyorsitotar = []
for cim in cimek:
    sor = cim // sor_hossz
    if sor in gyorsitotar:
        print(f"{cim:>2}. cím: megvan")
    else:
        print(f"{cim:>2}. cím: LASSÚ, elhozom ezt a sort: {sor}")
        gyorsitotar.append(sor)
        if len(gyorsitotar) > helyek:
            gyorsitotar.pop(0)
print("A végén közel van:", gyorsitotar)
```

```output for=ex18
 0. cím: LASSÚ, elhozom ezt a sort: 0
 1. cím: megvan
 2. cím: megvan
 8. cím: LASSÚ, elhozom ezt a sort: 1
 9. cím: megvan
 0. cím: megvan
 1. cím: megvan
17. cím: LASSÚ, elhozom ezt a sort: 2
A végén közel van: [1, 2]
```

:::explain for=ex18
- L6: Melyik sorban van a cím? Az egész osztás a sor számát adja: `9 // 8` az 1. sor.
- L7-8: **Találat.** Az 1. és a 2. címért már nem kell messzire menni, mert a 0. címmel együtt az egész sor megérkezett.
- L9-11: **Nincs meg.** Lassú olvasás jön, és a sor száma felkerül a listára.
- L12-13: Ha nem fér el, a legrégebben behozott sor kiesik. A 17. címnél ez a 0. sor.
:::

:::trace id=kt-gyorsitotar for=ex18 watch="cim, gyorsitotar" line=7 first="0 | []"
**Légy te a gyorsítótár.** Az `if` sornál, az eredeti értékekkel (8 rekeszes sorok, két hely): melyik címet kéri a processzor, és mi van ekkor a gyorsítótárban? A listát úgy írd, ahogy a Python: `[0, 1]`.
:::

Állítsd a `sor_hossz` értékét 1-re: ilyenkor a szomszédok nem jönnek, és minden új cím lassú. Aztán a `helyek` értékét 1-re, és nézd meg, mi történik a második 0. címnél.

:::exercise id=pb-talalat objective=o2 kind=predict ladder=try check=pb_talalat
**Három hely vagy kettő?** Most egy sor **4** rekesz hosszú. A program sorban ezeket a címeket kéri: `0, 3, 4, 8, 1, 5`. Vezesd papíron, melyik sorok vannak közel.
:::

```python starter=pb-talalat
# hány LASSÚ olvasás lesz, ha két sor fér el közel?
lassu_ket_hely = "?"

# és ha három?
lassu_harom_hely = "?"
```

```python solves=pb-talalat
lassu_ket_hely = 5
lassu_harom_hely = 3
```

:::hint for=pb-talalat level=1
Előbb írd minden cím alá a sorát (`cim // 4`): 0, 0, 1, … Utána már csak a sorok számát kell követni.
:::

:::solution for=pb-talalat
A címek sorai: 0, 0, 1, 2, 0, 1. Három hellyel mindhárom sor elfér: három lassú olvasás, a többi találat. Két hellyel a 2. sor kiszorítja a 0.-at, a 0. az 1.-et, az 1. pedig a 2.-at; hatból csak egyetlen találat marad.

Egyetlen hely hiányzott, és a gyorsítótár szinte semmit nem ért. Ez a jelenség a valóságban is ilyen éles: amíg az adatok beleférnek, a program gyors, egy kicsivel nagyobb adatnál pedig hirtelen belassul.
:::

A bejárás **sorrendje** is számít. Ugyanazt a 64 rekeszt olvassuk el kétféleképpen, és megszámoljuk a lassú olvasásokat. Az előbbi ciklus most függvény, hogy kétszer is használhassuk:

```python id=ex5 level=2 vary="SOR_HOSSZ:1:16, HELYEK:1:9"
SOR_HOSSZ = 8
HELYEK = 4

def lassu_olvasasok(cimek):
    """Hányszor kell a memóriáig menni, ha HELYEK darab sor fér el közel."""
    gyorsitotar = []
    lassu = 0
    for cim in cimek:
        sor = cim // SOR_HOSSZ
        if sor not in gyorsitotar:
            lassu += 1
            gyorsitotar.append(sor)
            if len(gyorsitotar) > HELYEK:
                gyorsitotar.pop(0)
    return lassu

sorban = list(range(64))
ugralva = []
for kezdet in range(8):
    for lepes in range(8):
        ugralva.append(kezdet + 8 * lepes)

for nev, cimek in [("sorban", sorban), ("ugrálva", ugralva)]:
    lassu = lassu_olvasasok(cimek)
    gyors = len(cimek) - lassu
    ido_ns = lassu * 100 + gyors * 1
    print(f"{nev:<8}{cimek[:9]} … lassú: {lassu}, idő: {ido_ns} ns")
```

```output for=ex5
sorban  [0, 1, 2, 3, 4, 5, 6, 7, 8] … lassú: 8, idő: 856 ns
ugrálva [0, 8, 16, 24, 32, 40, 48, 56, 1] … lassú: 64, idő: 6400 ns
```

:::explain for=ex5
- L10-11: Itt a találatot nem írjuk ki, csak a lassú olvasást számoljuk.
- L17: Az első sorrend: 0, 1, 2, 3 és így tovább.
- L18-21: A második ugyanezt a 64 rekeszt olvassa, csak nyolcasával lépked, aztán eggyel arrébb kezdi újra.
- L25-26: Egy lassú olvasás 100 ns, egy gyors 1 ns.
- L27: Ugyanaz a munka, ugyanazok az adatok, mégis több mint hétszeres az idő.
:::

Az ugráló sorrend nyolc sort használ felváltva, és csak négy fér el, ezért mire egy sor újra kellene, már kiesett. Növeld a `HELYEK` értékét egyesével: hétnél még semmi nem változik, nyolcnál egyszerre eltűnik a különbség.

:::concept id=fo-gyorsitotar title="A gyorsítótár"
**Milyen problémát old meg?** A gyors tároló kicsi, a nagy tároló lassú. A gyorsítótár a kettő közé áll, és a leggyakrabban kellő adatokat a gyors oldalon tartja.

**Hogyan működik?** Kéréskor előbb a gyorsítótárban keres. Ha ott van (találat), azonnal válaszol. Ha nincs, elhozza a lassú helyről, eltesz belőle egy másolatot, és ha nincs hely, kidob egy régit. Azért éri meg, mert a programok többnyire ugyanahhoz az adathoz vagy a szomszédjához nyúlnak.

**Miről ismered fel?** Ugyanazt a dolgot kéred többször egy lassú helyről, és közben nem változik: egy termék árát, egy gép nevét, egy beállítást. A gép minden szintjén ott van ez az ötlet: a processzorban, az operációs rendszerben (a fájlok tartalma a szabad memóriában marad), a böngészőben, a webszerverek előtt. A saját programodban egy szótár is elég hozzá.

**Mire figyelj?** A másolat elavulhat: az eredeti megváltozott, a gyorsítótár még a régit adja. Ezért „jó nálam, nálad miért nem” hibáknál az egyik első kérdés, hogy honnan jött a válasz. A másik buktató, ha az adatok nem férnek bele: ilyenkor csak dolgozik, de nem segít, ahogy az ugráló bejárásnál láttad.
:::

:::claim id=c-lokalitas
A programok hajlamosak ugyanazt az adatot rövid időn belül újra elérni (időbeli lokalitás), és olyan adatot elérni, amely a korábban használt közelében van (térbeli lokalitás).
:::

:::claim id=c-hierarchia
A rendszerekben vannak gyors eszközök, és vannak nagy kapacitásúak, de egyetlen eszköz sem tudja mindkettőt. Ezt a kompromisszumot hívják memóriahierarchiának.
:::

### Mennyit ér egy jó találati arány?

Azt mondják, a gyorsítótár 90%-ban eltalálja, mi kell. Ez jól hangzik. Számoljuk ki, mennyi ebből egy átlagos olvasás:

```python id=ex19 level=2 vary="talalat_szazalek:0:100"
talalat_szazalek = 90
GYORS_NS = 1
LASSU_NS = 100

kozelrol = talalat_szazalek / 100 * GYORS_NS
tavolrol = (100 - talalat_szazalek) / 100 * LASSU_NS
print(f"A találatok része: {kozelrol:.2f} ns")
print(f"A lassúak része: {tavolrol:.2f} ns")
print(f"Átlagosan: {kozelrol + tavolrol:.2f} ns")
```

```output for=ex19
A találatok része: 0.90 ns
A lassúak része: 10.00 ns
Átlagosan: 10.90 ns
```

:::explain for=ex19
- L5: Száz olvasásból kilencven gyors: az átlaghoz ennyivel járulnak hozzá.
- L6: A maradék tíz lassú, és mindegyik százszor annyi ideig tart.
- L9: A két rész összege egy olvasás átlagos ideje.
:::

A tíz százaléknyi lassú olvasás viszi el az idő több mint kilencven százalékát. Állítsd a találatot 99-re: az átlag az ötödére esik, pedig csak kilenc százalékponttal javult. Ezért érdemes a ritka, de drága esetekre figyelni, nem a gyakori olcsókra.

:::exercise id=pb-arlista objective=o2 kind=modify ladder=try check=pb_arlista
**Ne kérdezd meg kétszer.** A `vegosszeg` minden rendelésnél a lemezről kéri le az árat, akkor is, ha ugyanaz a termék már volt. Írd át úgy, hogy egy termék árát **csak egyszer** kérje le, és onnantól közelről vegye. Az `ar_a_lemezrol` függvény maradjon, ahogy van; a `naplo` mutatja, hányszor hívtad.
:::

```python starter=pb-arlista
LEMEZ = {"csavar": 12, "anya": 8, "alátét": 3}
naplo = []


def ar_a_lemezrol(termek):
    """Lassú: minden hívás egy ugrás a merevlemezen."""
    naplo.append(termek)
    return LEMEZ[termek]


def vegosszeg(rendelesek):
    osszeg = 0
    for termek in rendelesek:
        osszeg += ar_a_lemezrol(termek)
    return osszeg


print(vegosszeg(["csavar", "anya", "csavar", "csavar", "anya"]))
print("Lassú olvasások:", len(naplo))
```

```python solves=pb-arlista
LEMEZ = {"csavar": 12, "anya": 8, "alátét": 3}
naplo = []


def ar_a_lemezrol(termek):
    """Lassú: minden hívás egy ugrás a merevlemezen."""
    naplo.append(termek)
    return LEMEZ[termek]


def vegosszeg(rendelesek):
    arak = {}
    osszeg = 0
    for termek in rendelesek:
        if termek not in arak:
            arak[termek] = ar_a_lemezrol(termek)
        osszeg += arak[termek]
    return osszeg


print(vegosszeg(["csavar", "anya", "csavar", "csavar", "anya"]))
print("Lassú olvasások:", len(naplo))
```

:::hint for=pb-arlista level=1
Mi volt a [7. példa](example:ex18) két ága? Itt is ez kell: megvan már, vagy el kell hozni. Mi alapján keresel, és mi tartozik hozzá?
:::

:::solution for=pb-arlista
Egy szótár a gyorsítótár: a kulcs a termék, az érték az ára. Ha a termék még nincs benne, egyszer elhozzuk és eltesszük; utána minden ágon a szótárból olvasunk. Öt rendeléshez két lassú olvasás elég.

Az ára, hogy ha az ár közben a lemezen megváltozik, a program a régivel számol tovább. Egy végösszegnél ez jó is: ne változzon az ár a számla közepén. Egy egész nap futó programnál viszont időnként újra kell kérdezni.
:::

:::exercise id=pb-szamlal objective=o2 kind=debug ladder=try recalls="P5.o2" check=pb_szamlal
**Hányszor mentünk messzire?** Az `ar` függvény már gyorsítótárral dolgozik, és számolná is a lassú olvasásokat. Futtasd: hibával leáll, pedig a `kozel` szótárba gond nélkül tud írni. Javítsd ki úgy, hogy mindkét kiírt sor helyes legyen. Más rendeléslistával is kipróbáljuk.
:::

```python starter=pb-szamlal
LEMEZ = {"csavar": 12, "anya": 8, "alátét": 3}
rendelesek = ["csavar", "anya", "csavar"]
kozel = {}
lassu = 0


def ar(termek):
    if termek not in kozel:
        kozel[termek] = LEMEZ[termek]
        lassu += 1
    return kozel[termek]


osszeg = 0
for termek in rendelesek:
    osszeg += ar(termek)
print("Összesen:", osszeg)
print("Lassú olvasások:", lassu)
```

```python solves=pb-szamlal
LEMEZ = {"csavar": 12, "anya": 8, "alátét": 3}
rendelesek = ["csavar", "anya", "csavar"]
kozel = {}
lassu = 0


def ar(termek):
    global lassu
    if termek not in kozel:
        kozel[termek] = LEMEZ[termek]
        lassu += 1
    return kozel[termek]


osszeg = 0
for termek in rendelesek:
    osszeg += ar(termek)
print("Összesen:", osszeg)
print("Lassú olvasások:", lassu)
```

```python solves=pb-szamlal alt="Külön számláló nélkül"
LEMEZ = {"csavar": 12, "anya": 8, "alátét": 3}
rendelesek = ["csavar", "anya", "csavar"]
kozel = {}


def ar(termek):
    if termek not in kozel:
        kozel[termek] = LEMEZ[termek]
    return kozel[termek]


osszeg = 0
for termek in rendelesek:
    osszeg += ar(termek)
print("Összesen:", osszeg)
print("Lassú olvasások:", len(kozel))
```

:::hint for=pb-szamlal level=1
Hasonlítsd össze a két sort az `if` alatt. Az egyik egy meglévő szótárba tesz valamit, a másik egy **névnek ad új értéket**. Mit gondol a Python egy névről, amely a függvényben kap értéket? Az [5. fejezetben](chapter:P5) ugyanezzel a hibaüzenettel találkoztál.
:::

:::solution for=pb-szamlal
A `kozel[termek] = …` nem a `kozel` nevet írja át, hanem a szótár tartalmát, ehhez a függvény a külső szótárt is eléri. A `lassu += 1` viszont új értéket ad a `lassu` névnek, ezért a függvényben helyi változó lesz belőle, amelynek az olvasáskor még nincs értéke. A `global lassu` kimondja, hogy a külsőről van szó.

A második megoldásban nincs mit elrontani: ha a gyorsítótárból semmi nem esik ki, akkor pontosan annyi lassú olvasás volt, ahány termék benne van. Mielőtt új számlálót vezetsz be, érdemes megnézni, nem mondja-e meg a válasz egy már meglévő adat is. Ha a gyorsítótárnak lenne mérethatára, ez már nem volna igaz, és kellene a számláló.
:::

## Mennyi az annyi: bit, bájt, GB, GiB

A bit egyetlen igen–nem érték, a [[bájt]] nyolc bit. Eddig egyszerű. A bajt két szokás okozza:

1. A gyártók és a szabvány szerint a kilo ezer. A memória viszont kettő hatványaiban nő, ezért ott 1024-gyel szokás számolni. Erre külön jelölés van: **KiB, MiB, GiB**. A Windows 1024-gyel oszt, mégis GB-ot ír ki.
2. A tárolást **bájtban**, a hálózat sebességét **bitben** adják meg másodpercenként: 100 Mbit/s.

```python id=ex6 level=2 vary="terabajt:1:20"
terabajt = 1
bajt = terabajt * 1000**4
gib = bajt / 1024**3
print(f"A dobozon: {terabajt} TB, vagyis {bajt} bájt")
print(f"A Windows ezt írja ki: {gib:.0f} GB")
```

```output for=ex6
A dobozon: 1 TB, vagyis 1000000000000 bájt
A Windows ezt írja ki: 931 GB
```

:::explain for=ex6
- L2: A gyártó ezres váltással számol: egy billió bájt, pontosan annyi, amennyit ígért.
- L3: A Windows ugyanezt a bájtszámot 1024-gyel osztja, háromszor egymás után. Az eredmény valójában **GiB**.
- L5: Nem veszett el semmi: a bájtok száma ugyanaz, csak más egységben, rossz felirattal látod.
:::

Mekkora a különbség az egyes lépcsőkön?

```python id=ex20 level=2
parok = [("kB", "KiB"), ("MB", "MiB"), ("GB", "GiB"), ("TB", "TiB")]
for hatvany, (tizes, kettes) in enumerate(parok, 1):
    ezres = 1000**hatvany
    binaris = 1024**hatvany
    tobblet = binaris / ezres * 100 - 100
    print(f"1 {kettes} = {binaris:>13} bájt, {tobblet:4.1f}%-kal több, mint 1 {tizes}")
```

```output for=ex20
1 KiB =          1024 bájt,  2.4%-kal több, mint 1 kB
1 MiB =       1048576 bájt,  4.9%-kal több, mint 1 MB
1 GiB =    1073741824 bájt,  7.4%-kal több, mint 1 GB
1 TiB = 1099511627776 bájt, 10.0%-kal több, mint 1 TB
```

:::explain for=ex20
- L2: Az `enumerate(parok, 1)` egytől számoz, és ez a szám éppen a hatványkitevő. A második elem maga is egy pár, ezért bomlik tovább zárójelben.
- L5: Hány százaléka a nagyobb a kisebbnek, mínusz a száz: ennyivel több.
- L6: Kilónál még elhanyagolható, teránál már tíz százalék. Egy lemezkvóta beállításakor ez sokat számít.
:::

:::exercise id=pb-kvota objective=o3 kind=program ladder=try check=pb_kvota
**Túllépte?** A szerződés szerint egy ügyfélnek 500 **GB** tárhely jár. A szerver szerint a mappája 470 **GiB**. Az ügyfél szerint 470 kevesebb, mint 500, tehát rendben van. A program döntse el: `Belefér` vagy `Túllépte`. Ha pontosan annyi, belefér. Az ellenőrzés más számokkal is kipróbálja.
:::

```python starter=pb-kvota
kvota_gb = 500
foglalt_gib = 470
```

```python solves=pb-kvota
kvota_gb = 500
foglalt_gib = 470
kvota_bajt = kvota_gb * 1000**3
foglalt_bajt = foglalt_gib * 1024**3
if foglalt_bajt <= kvota_bajt:
    print("Belefér")
else:
    print("Túllépte")
```

:::hint for=pb-kvota level=1
Két különböző egységű számot nem lehet összehasonlítani. Melyik az az egység, amelyre mindkettő biztosan, kerekítés nélkül átváltható?
:::

:::solution for=pb-kvota
Túllépte: 470 GiB = 504 658 657 280 bájt, a kvóta pedig 500 000 000 000.

Mindkét méretet bájtra váltjuk, és a bájtokat hasonlítjuk össze. Így nem kell fejben tartani, melyik irányba kell osztani, és egész számok maradnak. A vita a szerződésnél kezdődött: a „GB” mellé oda kellett volna írni, hogy bájtban mennyi.
:::

:::claim id=c-binaris
Egy bájt 8 bit. Egy megabájt (MB) 1 000 000 bájt, egy mebibájt (MiB) 1 048 576 bájt; egy gigabájt (GB) 1 000 000 000, egy gibibájt (GiB) 1 073 741 824 bájt.
:::

A második szokás drágább hiba. Mennyi idő letölteni egy 4,7 GB-os telepítőt 100 Mbit/s sebességű vonalon?

```python id=ex7 level=2 vary="meret_gb:0.5:20:0.1, mbit_per_s:10:1000:10"
meret_gb = 4.7
mbit_per_s = 100

bajt = meret_gb * 1000**3
bit = bajt * 8
bit_per_s = mbit_per_s * 1000**2

print(f"Hibásan, bájt osztva bittel: {bajt / bit_per_s:.0f} másodperc")
masodperc = round(bit / bit_per_s)
print(f"Helyesen, bit osztva bittel: {masodperc} másodperc")

perc = masodperc // 60
maradek = masodperc % 60
print(f"Vagyis {perc} perc {maradek} másodperc")
print(f"A vonal másodpercenként {mbit_per_s / 8} MB-ot visz át")
```

```output for=ex7
Hibásan, bájt osztva bittel: 47 másodperc
Helyesen, bit osztva bittel: 376 másodperc
Vagyis 6 perc 16 másodperc
A vonal másodpercenként 12.5 MB-ot visz át
```

:::explain for=ex7
- L4-5: A méret előbb bájtban, aztán bitben: egy bájt nyolc bit.
- L6: A vonal sebessége eleve **bit** per másodperc, itt csak a mega ezres váltása kell.
- L8: Ha a nyolcas szorzó kimarad, hihető szám jön ki. Ezért olyan gyakori ez a hiba: semmi nem jelzi.
- L9: Ugyanaz az egység van fent és lent, tehát az osztás eredménye valóban másodperc.
- L12-13: Hány egész perc van benne, és mennyi marad.
- L15: Fejben így a legkönnyebb: a Mbit/s értéket oszd nyolccal, és MB/s lesz belőle.
:::

### Osszak vagy szorozzak?

Ha nem tudod, melyik kell, ne a képletet próbáld felidézni. Írd ki az egységeket is, és vidd végig őket a számoláson. Ami fent és lent is szerepel, kiesik:

| Mit teszel | Szám | Milyen egység marad |
| --- | --- | --- |
| a méret | 4,7 | GB |
| × 1 000 000 000 bájt/GB | 4 700 000 000 | bájt |
| × 8 bit/bájt | 37 600 000 000 | bit |
| ÷ 100 000 000 bit/másodperc | 376 | másodperc |

Ha a végén nem az az egység áll, amit kérdeztek, a számolás biztosan hibás, bármilyen szép szám jött ki. A `Hibásan` sorban ez maradt volna: *bájt · másodperc / bit*. Ilyen mennyiség nincs.

:::exercise id=pb-egyseg objective=o3 kind=design ladder=try check=pb_egyseg
**Szorozz vagy ossz?** Négy átváltás. Írd be mindegyikhez a műveletet, ahogy a szám mögé kerülne: `"* 8"`, `"/ 8"`, `"* 1000"`, `"/ 1000"`, `"* 1024"` vagy `"/ 1024"`.
:::

```python starter=pb-egyseg
# egy fájl mérete bájtban van, bitben kell
bajtbol_bit = "?"

# a vonal 200 Mbit/s; hány MB/s ez?
mbitbol_mbyte = "?"

# egy virtuális gép memóriája 16 GiB; hány MiB?
gibbol_mib = "?"

# a mentés 350 MB; hány GB?
mbbol_gb = "?"
```

```python solves=pb-egyseg
bajtbol_bit = "* 8"
mbitbol_mbyte = "/ 8"
gibbol_mib = "* 1024"
mbbol_gb = "/ 1000"
```

:::hint for=pb-egyseg level=1
Döntsd el előbb, nagyobb vagy kisebb számnak kell-e kijönnie. Kisebb egységből több kell ugyanahhoz a mennyiséghez.
:::

:::solution for=pb-egyseg
`* 8`, `/ 8`, `* 1024`, `/ 1000`.

Az irányt nem kell megjegyezni: kisebb egységből mindig **több** darab kell. A bit kisebb a bájtnál, tehát a szám nő; a GB nagyobb az MB-nál, tehát a szám csökken. A váltószámot a betű adja: ahol `i` van benne (MiB, GiB), ott 1024, ahol nincs, ott 1000, bit és bájt között pedig 8.
:::

*(egyszerűsítés)* A valóságban ennél valamivel lassabb: a csomagok fejlécei is helyet foglalnak, és a vonalon mások is osztoznak. Becsléshez számolj a névleges sebesség 80–90%-ával.

:::concept id=fo-egysegek title="Bit, bájt és az előtagok"
**Milyen problémát old meg?** Ugyanaz a mennyiség két egységben kétféle számnak látszik. Ha tudod, melyik egységben beszél a másik fél, a „hiányzó” 69 GB és a „nyolcszor lassabb” hálózat magától megoldódik.

**Hogyan működik?** 1 B = 8 bit. A kilo, mega, giga, tera ezres lépés: 1000, 1000², 1000³, 1000⁴. A kibi, mebi, gibi, tebi 1024-es lépés. Átváltani bájton keresztül érdemes: előbb bájt, aztán a cél egysége.

**Miről ismered fel?** Két szám „ugyanarról” nem egyezik, és a hányadosuk 8, 1,024, 1,07 vagy 1,1 körül van. Ilyenkor szinte biztosan egységhiba, nem elveszett adat. Lemezvásárlásnál, kvótánál, mentési idő becslésénél és felhőszámlánál mindig előjön.

**Mire figyelj?** A kis `b` bit, a nagy `B` bájt: a Mb/s és a MB/s között nyolcszoros a különbség. A `GB` felirat sokszor GiB-ot takar. Ha pontos szám kell, írd ki bájtban.
:::

## Az operációs rendszer

Egyszerre több tucat program fut a gépeden, de a memória közös, a lemez közös, és processzormagból is kevesebb van, mint programból. Az [[operációs rendszer]] a program és a hardver között áll: eloszt, elválaszt és közvetít.

Előbb egy szétválasztás. A **program** egy fájl a lemezen. A [[folyamat]] (process) ennek egy futó példánya: saját memóriával és azzal az állapottal, hogy éppen hol tart. Egy programból több folyamat is indulhat. Amikor a feladatkezelőt nézed, folyamatokat látsz.

:::exercise id=pb-peldanyok objective=o4 kind=program ladder=try recalls="P6.o6 P7.o3" check=pb_peldanyok
**Egy program, több folyamat.** A böngésző lapjai külön folyamatok, ezért a feladatkezelőben sokszor szerepel ugyanaz a név. Egyenként egyik sem látszik nagynak. Írj egy `osszesit(szoveg)` függvényt, amely programonként összeadja őket.

A szöveg soronként egy folyamat: név, folyamatazonosító, memória MiB-ban. Az eredmény `(név, példány, összes MiB)` hármasok listája, a legtöbb memóriát foglaló programmal kezdve; egyezésnél a név dönt. A lenti adatokra:

`[("böngésző", 3, 543), ("adatbázis", 1, 420), ("webszerver", 2, 192)]`

Üres szövegre üres lista jár.
:::

```python starter=pb-peldanyok
folyamatok = """webszerver 812 96
böngésző 4120 310
adatbázis 1044 420
böngésző 4388 145
webszerver 813 96
böngésző 5012 88"""
print(osszesit(folyamatok))
```

```python solves=pb-peldanyok
def osszesit(szoveg):
    """(név, példány, összes MiB) hármasok, a legnagyobbal kezdve."""
    if not szoveg:
        return []
    programok = {}
    for sor in szoveg.split("\n"):
        nev, azonosito, mib = sor.split()
        peldany, osszes = programok.get(nev, (0, 0))
        programok[nev] = (peldany + 1, osszes + int(mib))
    harmasok = [(nev, peldany, osszes) for nev, (peldany, osszes) in programok.items()]
    return sorted(harmasok, key=lambda h: (-h[2], h[0]))


folyamatok = """webszerver 812 96
böngésző 4120 310
adatbázis 1044 420
böngésző 4388 145
webszerver 813 96
böngésző 5012 88"""
print(osszesit(folyamatok))
```

:::hint for=pb-peldanyok level=1
Három külön lépés: a sor mezőkre bontása, a gyűjtés és a rendezés. Kezdd az elsővel, és írasd ki, mit kaptál. A mezők szövegek, ez a [6. fejezetben](chapter:P6) is okozott meglepetést. A „programonként” szóról jusson eszedbe a [7. fejezet](chapter:P7): mi a kulcs, és most két dolog is gyűlik mellé.
:::

:::solution for=pb-peldanyok
A kulcs a program neve, az érték két szám együtt: hány példány, és mennyi memória. A megoldás ezt egy tuple-ben tartja, és minden sornál újat készít; két külön szótár vagy egy kis rekord ugyanolyan jó.

A böngésző egyik folyamata sem a legnagyobb (310, 145, 88), együtt mégis első. Ezért félrevezető, ha a feladatkezelőben csak a sorok nagyságát nézed: egy program memóriája az összes folyamatáé együtt.

Az üres szöveg külön ágat kap, mert a `"".split("\n")` nem üres lista, hanem egyetlen üres sor, és annak a kicsomagolása `ValueError` hibával megállna.
:::

### Mindenki sorra kerül: ütemezés

Ha több folyamat van, mint mag, az operációs rendszer felváltva engedi őket a processzorra, rövid [[időszelet|időszeletekre]]. Olyan gyorsan vált, hogy egyszerre futónak látszanak. A legegyszerűbb szabály a körbeforgó:

```python id=ex8 level=2 vary="SZELET:1:6"
SZELET = 2
varakozok = [("mentés", 5), ("webszerver", 2), ("naplózó", 3)]
savok = {"mentés": "", "webszerver": "", "naplózó": ""}

ora = 0
while varakozok:
    nev, hatralevo = varakozok.pop(0)
    futott = min(SZELET, hatralevo)
    ora += futott
    for masik in savok:
        jel = "#" if masik == nev else "."
        savok[masik] += jel * futott
    if hatralevo > futott:
        varakozok.append((nev, hatralevo - futott))
    else:
        print(f"{ora}. időegység: {nev} kész")

for nev, sav in savok.items():
    print(f"{nev:<11}{sav}")
```

```output for=ex8
4. időegység: webszerver kész
9. időegység: naplózó kész
10. időegység: mentés kész
mentés     ##....##.#
webszerver ..##......
naplózó    ....##..#.
```

:::explain for=ex8
- L2: Folyamatok, és mindegyik mellett, mennyi idő kell még neki.
- L6-7: Amíg van várakozó, a sor elején álló kapja a processzort.
- L8: Vagy a teljes szeletet kapja, vagy amennyi még kell neki, ha az kevesebb.
- L10-12: Rajz az idővonalhoz: aki fut, `#` jelet kap, a többi pontot, annyit, ahány időegység eltelt.
- L13-14: Ha nem lett kész, a sor **végére** áll, a maradék idővel. Új tuple kell, mert a régi nem módosítható.
- L18-19: Minden oszlop egy időegység. Egy oszlopban egyetlen `#` lehet, mert itt egy mag van.
:::

:::trace id=kt-utemezo for=ex8 watch="nev, hatralevo, ora" line=8
**Légy te az ütemező.** Ki áll a sor elején, mennyi idő kell még neki, és hol tart az óra, amikor megkapja a processzort? Az eredeti értékekkel számolj: a szelet 2. Papíron vezesd mellette a sort is: aki nem lett kész, a végére kerül.
:::

A webszerver a 4. időegységben végez. Húzd a szeletet 5-re: a mentés egy darabban lefut, és a webszervernek a 7.-ig kell várnia. Az összes munka mindkétszer tíz időegység, tehát az ütemezés a gépet nem teszi gyorsabbá, a rövid feladatokat viszont nem tartja fel a hosszú.

Akkor miért nem egy a szelet? Mert a váltásnak ára van: a folyamat állapotát el kell tenni, a másikét elő kell venni. Túl rövid szeletnél a gép főleg váltogat.

:::exercise id=pb-koros objective=o4 kind=predict ladder=try check=pb_koros
**Ki mikor végez?** Három feladat vár: `[("levél", 1), ("videó", 4), ("kép", 2)]`, a szelet 2. Rajzold le az idővonalat papíron, és írd be, hányadik időegységben végez a három.
:::

```python starter=pb-koros
level = "?"
video = "?"
kep = "?"
```

```python solves=pb-koros
level = 1
video = 7
kep = 5
```

:::hint for=pb-koros level=1
A levélnek nem kell a teljes szelet: ha előbb kész, a következő azonnal jön. A videó az első köre után hová áll a sorban?
:::

:::solution for=pb-koros
A levél az 1., a kép az 5., a videó a 7. időegységben végez. Az idővonal: levél 1, videó 2, kép 2, videó 2.

A kép később érkezett, mint a videó, mégis előbb kész, mert a videó az első szelete után a sor végére került. Aki a levélnek is két egységet adott, mindenhol eggyel többet kapott.
:::

:::claim id=c-folyamat
A folyamat egy program futó példánya: a végrehajtható kód, az adatok és a végrehajtás állapota.
:::

:::claim id=c-idoszelet
Időosztásnál az operációs rendszer a folyamatokat felváltva, rövid időre engedi a processzorra. A legtöbb rendszerben egy időszelet néhány ezredmásodperc.
:::

### Mindenkinek saját memória

Mi történne, ha két program ugyanabba a rekeszbe írna? Azért nem történik meg, mert egyik sem a valódi címeket látja. A [[virtuális memória]] minden folyamatnak saját, nullától induló címteret ad. A memória egyforma [[memórialap|lapokra]] van osztva (jellemzően 4 KiB), és az operációs rendszer folyamatonként egy táblában tartja, melyik lap hol van valójában.

A keresés olyan, mint egy könyvben, amelynek minden lapján 50 sor van. A 230. sor hol van? `230 // 50`, tehát a 4. lapon, azon belül `230 % 50`, a 30. sor (nullától számolva). A gép ugyanezt csinálja a címekkel, csak egy lapja 4096 bájt.

:::figure id=f-cimter src=cimter.svg alt="Bal oldalon az A folyamat címtere három lappal, jobb oldalon a B folyamaté két lappal, középen a fizikai memória kilenc kerettel. Az A 0. lapja az 5. keretre, 1. lapja a 2. keretre mutat, 2. lapja a lemezen van. A B 0. lapja a 7. keretre, 1. lapja a 4. keretre mutat. Ugyanaz a 0. lap a két folyamatnál két különböző keret."
Mindkét folyamatnak van 0. lapja, de ezek a memória két különböző keretében vannak. A folyamat a másik lapjait meg sem tudja nevezni. Az A 2. lapja éppen a lemezen van; ha szükség lesz rá, az operációs rendszer behozza.
:::

```python id=ex9 level=2 vary="cim:0:12000:100"
LAP = 4096
laptabla = {
    "A": {0: 5, 1: 2},
    "B": {0: 7, 1: 4},
}
cim = 100
lap = cim // LAP
eltolas = cim % LAP
print(f"{cim}. cím: {lap}. lap, azon belül {eltolas}")

for folyamat, lapok in laptabla.items():
    if lap in lapok:
        keret = lapok[lap]
        valodi = keret * LAP + eltolas
        print(f"{folyamat} folyamat: {keret}. keret, valódi cím {valodi}")
    else:
        print(f"{folyamat} folyamat: ez a lap nincs a memóriában")
```

```output for=ex9
100. cím: 0. lap, azon belül 100
A folyamat: 5. keret, valódi cím 20580
B folyamat: 7. keret, valódi cím 28772
```

:::explain for=ex9
- L2-5: Folyamatonként egy szótár: lapszám → melyik keretben van a valódi memóriában.
- L7-8: Hányadik lap, és azon belül hányadik bájt. Ezt a számolást a valóságban a processzor végzi, minden memóriaelérésnél.
- L12-13: Mindkét folyamat **a saját** tábláját kérdezi ugyanarra a lapra.
- L14: A keret eleje, plusz a lapon belüli hely. Ugyanaz a 100. cím két különböző valódi helyre mutat.
- L16-17: Ilyenkor a valóságban laphiba keletkezik, és az operációs rendszer dönt: behozza a lapot a lemezről, vagy leállítja a programot.
:::

Húzd a címet 4100-ra: már az 1. lapon jársz, és az eltolás újra kicsi. 8200-nál a 2. lap jönne, az pedig egyik táblában sincs.

:::exercise id=pb-lap objective=o4 kind=predict ladder=try check=pb_lap
**Számolj címet kézzel.** Hogy fejben is menjen, legyen most egy lap **1000** rekesz. Egy folyamat laptáblája: `{0: 3, 1: 7}`. A program az 1250. címet kéri.
:::

```python starter=pb-lap
# melyik lapon van az 1250. cím?
lap = "?"

# hol van a valódi memóriában?
valodi = "?"

# benne van-e a memóriában a 2100. cím? True vagy False
van_2100 = "?"
```

```python solves=pb-lap
lap = 1
valodi = 7250
van_2100 = False
```

:::hint for=pb-lap level=1
Az 1000-es lapmérettel a cím ezresei adják a lapot, az utolsó három számjegye az eltolást. A tábla a lapot cseréli le keretre, az eltoláshoz nem nyúl.
:::

:::solution for=pb-lap
Az 1250. cím az 1. lap 250. rekesze. Az 1. lap a 7. keretben van, tehát a valódi hely 7000 + 250 = 7250. A 2100. cím a 2. lapon volna, amelyhez nincs bejegyzés.

A folyamat ebből semmit sem lát: ő az 1250. rekeszt kérte, és megkapta. Ezért mozgathatja az operációs rendszer a lapokat a háta mögött.
:::

Ha elfogy a memória, az operációs rendszer a régen használt lapokat a lemezre teszi, és ha kellenek, visszahozza. Ez a [[lapcsere]] (swap). Életmentő, ha ritka, és bénító, ha folyamatos: a memória 100 ns-os elérése helyére a lemezé kerül. Nézd meg újra az [5. példa](example:ex4) kimenetét, hogy érezd, mekkora ugrás ez. Ha már ott sincs hely, a rendszer elutasítja az új kéréseket, vagy leállít egy folyamatot.

:::misconception id=m-memoria-tele
**Tévhit:** Ha a memória 90%-on áll, baj van, és üríteni kell. **Valójában:** az operációs rendszer a szabad memóriát gyorsítótárnak használja, és azonnal visszaadja, ha kell. **Miért fontos:** az üres memória kárba vész. A baj jele nem a magas érték, hanem a folyamatos lapcsere.
:::

### Kérni kell: rendszerhívás

Egy szokásos program nem nyúlhat közvetlenül a lemezhez vagy a hálózati kártyához. Megkéri az operációs rendszert, és ez a [[rendszerhívás]]. Amikor a Python `print` sora megjelenik, vagy a [20. fejezetben](chapter:P8) fájlt olvasol majd, a háttérben ilyen kérés megy. Így tudja a rendszer ellenőrizni a jogosultságot, és így nem tudja egy hibás program elrontani a többit.

:::concept id=fo-operacios-rendszer title="Folyamat, címtér, rendszerhívás"
**Milyen problémát old meg?** Sok program osztozik egy gépen. Valakinek el kell döntenie, ki mikor fut, melyik memória kié, és ki férhet a fájlokhoz, úgy, hogy egy hibás program ne rántsa magával a többit.

**Hogyan működik?** Minden futó program külön folyamat, saját virtuális címtérrel. Az ütemező időszeleteket oszt. A hardverhez csak az operációs rendszer magja (kernel) fér hozzá; a folyamat rendszerhívással kér, a kernel ellenőrzi, és elvégzi helyette.

**Miről ismered fel?** Egy lassú vagy hibás gépnél ezzel a térképpel érdemes kérdezni: *melyik folyamat* eszi a memóriát, *mire vár* (processzorra, lemezre, hálózatra), és *kinek a nevében* fut, tehát mihez van joga. A konténerek ([99. fejezet](chapter:O8a)) is ugyanezekre az eszközökre épülnek.

**Mire figyelj?** A program és a folyamat nem ugyanaz: a fájl frissítése a már futó folyamatot nem változtatja meg, ezért kell frissítés után újraindítani a szolgáltatást. A feladatkezelő „memória” oszlopa sem egyetlen igazság: a folyamatok közös lapjait többször is számolhatja.
:::

:::claim id=c-virtualis
A virtuális memória minden folyamatnak saját, elkülönített logikai címteret ad. A folyamatok nem férnek hozzá egymás címterének tartalmához.
:::

:::claim id=c-laptabla
Az operációs rendszer folyamatonként laptáblát tart fenn, amely a virtuális lapszámokhoz a fizikai keretek számát rendeli.
:::

:::claim id=c-rendszerhivas
Ha egy alkalmazás fájlba akar írni, rendszerhívást intéz az operációs rendszerhez, amely az írást elvégzi helyette.
:::

## Ami megmarad, és ami elvész

A változóid a folyamat memóriájában vannak. Ha a folyamat kilép, a memóriáját a rendszer visszaveszi. Ezért felejt el mindent a szervermonitor, amikor bezárod. Ami később is kell, azt a háttértárra kell írni.

De mikor van *tényleg* a lemezen? Az írás lassú, ezért az operációs rendszer előbb csak a memóriában jegyzi fel, és a programnak azt mondja, kész. A lemezre néhány másodperccel később kerül.

```python id=ex10 level=2 memory=open
lemez = {}
memoria = {}

def ir(nev, tartalom):
    """Gyors: csak a memóriában lévő másolat változik."""
    memoria[nev] = tartalom

def kiurites():
    """Lassú: minden függő írás a lemezre kerül."""
    lemez.update(memoria)

ir("rendeles-1", "kifizetve")
kiurites()
ir("rendeles-2", "kifizetve")
print("A program ezt látja:", sorted(memoria))

memoria = dict(lemez)
print("Áramszünet után:", sorted(memoria))
```

```output for=ex10
A program ezt látja: ['rendeles-1', 'rendeles-2']
Áramszünet után: ['rendeles-1']
```

:::explain for=ex10
- L1-2: Két szótár a két tárolónak: ami a `lemez`-ben van, az áram nélkül is megmarad.
- L4-6: Az írás a program szemével: azonnal kész, mert a lemezhez nem nyúl.
- L8-10: A valódi kiírás: a lemez megkap mindent, ami addig összegyűlt.
- L12-14: Az első rendelés után volt kiürítés, a második után nem.
- L15: A program mindkettőt látja, mert a memóriából olvas. Innen nem derül ki, hogy baj lehet.
- L17-18: Áramszünet után a gép a lemez tartalmával indul újra. A második rendelés eltűnt, pedig a program sikeresnek hitte.
:::

Az adatbázisok ezért külön megkérik a rendszert, hogy a fontos írást azonnal vigye ki, és csak utána mondják, hogy a művelet kész. Ezért lassabb egy adatbázisba írni, mint egy szótárba, és ezért nem szabad a pendrive-ot leválasztás nélkül kihúzni.

:::misconception id=m-torles
**Tévhit:** Ha a program kiírta, hogy „mentve”, az adat biztonságban van. **Valójában:** lehet, hogy még csak a memóriában van, és egy áramszünetben elvész. **Miért fontos:** a fontos írásnál a tartós kiírást külön kell kérni, és a mentés egy másik eszközön legyen.
:::

:::exercise id=pb-rendeles objective=o5 kind=debug ladder=try check=pb_rendeles
**Visszaigazolt, aztán eltűnt.** Egy webáruház csak olyan rendelésről küldhet visszaigazolást, amely egy áramszünetet is túlél. Most a vevő megkapja a levelet, a rendelés mégis elveszhet. Nézd meg, mi történik a `rendel` függvényben, és javítsd ki. A többi függvény jó.
:::

```python starter=pb-rendeles
lemez = {}
memoria = {}
levelek = []


def ir(szam, tartalom):
    """Gyors: csak a memóriába kerül."""
    memoria[szam] = tartalom


def kiurites():
    """Lassú: ami a memóriában van, a lemezre kerül."""
    lemez.update(memoria)


def visszaigazol(szam):
    """Levél a vevőnek; ezt már nem lehet visszavonni."""
    levelek.append(szam)


def rendel(szam, tartalom):
    ir(szam, tartalom)
    visszaigazol(szam)


rendel(101, "2 csavar")
print("Levelet kapott:", levelek)
print("A lemezen van:", sorted(lemez))
```

```python solves=pb-rendeles
lemez = {}
memoria = {}
levelek = []


def ir(szam, tartalom):
    """Gyors: csak a memóriába kerül."""
    memoria[szam] = tartalom


def kiurites():
    """Lassú: ami a memóriában van, a lemezre kerül."""
    lemez.update(memoria)


def visszaigazol(szam):
    """Levél a vevőnek; ezt már nem lehet visszavonni."""
    levelek.append(szam)


def rendel(szam, tartalom):
    ir(szam, tartalom)
    kiurites()
    visszaigazol(szam)


rendel(101, "2 csavar")
print("Levelet kapott:", levelek)
print("A lemezen van:", sorted(lemez))
```

:::hint for=pb-rendeles level=1
Képzelj áramszünetet a `rendel` minden két sora közé. Melyik résben van már levél, de még nincs rendelés a lemezen?
:::

:::solution for=pb-rendeles
Hiányzott a `kiurites()`, és a helye is számít: az írás után, de a levél **előtt**. Ha a végére kerül, a levél és a kiírás között marad egy rés, és a rossz pillanatban jött áramszünet ugyanazt okozza.

A módszer máshol is működik: képzeld el, hogy a program két lépés között megáll. Milyen állapot marad utána? Amit nem lehet visszavonni (levél, fizetés, törlés), az kerüljön a végére.
:::

:::claim id=c-fsync
Az `fsync` a fájl minden módosított, memóriában lévő adatát a lemezre írja, hogy az összeomlás vagy újraindítás után is visszaolvasható legyen; a hívás addig vár, amíg az eszköz jelzi, hogy az átvitel kész.
:::

### Egy fájl több helyet foglal, mint a tartalma

A lemez helyét blokkokban osztják ki, és egy blokk egy fájlé. A Windows fájlrendszerénél ez alapesetben 4 KiB. Olyan ez, mint amikor tízes dobozokban szállítasz: tizenegy tojáshoz is két doboz kell.

```python id=ex21 level=2 vary="meret:0:20000:100"
import math

BLOKK = 4096
meret = 4100
hanyados = meret / BLOKK
blokkok = math.ceil(hanyados)
foglalt = blokkok * BLOKK
print(f"{meret} / {BLOKK} = {hanyados:.3f}, felfelé kerekítve {blokkok} blokk")
print(f"A lemezen {foglalt} bájt, ebből üres: {foglalt - meret}")
```

```output for=ex21
4100 / 4096 = 1.001, felfelé kerekítve 2 blokk
A lemezen 8192 bájt, ebből üres: 4092
```

:::explain for=ex21
- L5: Hányszor telik meg egy blokk? Itt egyszer, és egy kicsi átlóg.
- L6: A megkezdett blokk is egész blokk, ezért **felfelé** kell kerekíteni. A `round` lefelé vinné, és a fájl vége lemaradna.
- L7: A lemez ennyit vesz el, akkor is, ha az utolsó blokk majdnem üres.
:::

:::exercise id=pb-blokk objective=o5 kind=debug ladder=try check=pb_blokk
**A határon téved.** Ez a függvény `import` nélkül oldja meg a felfelé kerekítést. A legtöbb méretre jó, de a pontosan 4096 bájtos fájlra 2 blokkot ad, az üresre pedig egyet, pedig annak nem kell blokk. Javítsd ki.
:::

```python starter=pb-blokk
BLOKK = 4096


def blokkok(meret):
    return meret // BLOKK + 1


for meret in [0, 1, 4095, 4096, 4097]:
    print(meret, blokkok(meret))
```

```python solves=pb-blokk
BLOKK = 4096


def blokkok(meret):
    egesz = meret // BLOKK
    if meret % BLOKK > 0:
        egesz += 1
    return egesz


for meret in [0, 1, 4095, 4096, 4097]:
    print(meret, blokkok(meret))
```

:::hint for=pb-blokk level=1
A plusz egy a megkezdett blokk miatt van. Honnan tudod, hogy van-e megkezdett blokk? Az osztás melyik másik eredménye mondja meg?
:::

:::solution for=pb-blokk
Plusz egy csak akkor kell, ha maradt valami az egész blokkok után, vagyis ha a maradék nem nulla. A `math.ceil(meret / BLOKK)` ugyanezt adja.

A „mindig adj hozzá egyet” a leggyakoribb hiba a kerekítésnél, és a kipróbált véletlen méretek szinte sosem mutatják meg. A határt külön kell kipróbálni: pontosan annyi, eggyel kevesebb, eggyel több. A programban lévő ciklus éppen ezt teszi.
:::

Sok apró fájlnál a különbség nagyobb lehet, mint maga az adat:

```python id=ex11 level=2
import math

BLOKK = 4096

def foglalt_hely(meret):
    """A fájl által elfoglalt hely, egész blokkokra kerekítve."""
    return math.ceil(meret / BLOKK) * BLOKK

for darab, meret in [(1000, 100), (1, 100000), (1, 4096), (1, 4097)]:
    tartalom = darab * meret
    foglalt = darab * foglalt_hely(meret)
    print(f"{darab:>4} × {meret:>6} bájt: tartalom {tartalom:>6}, a lemezen {foglalt:>7}")
```

```output for=ex11
1000 ×    100 bájt: tartalom 100000, a lemezen 4096000
   1 × 100000 bájt: tartalom 100000, a lemezen  102400
   1 ×   4096 bájt: tartalom   4096, a lemezen    4096
   1 ×   4097 bájt: tartalom   4097, a lemezen    8192
```

:::explain for=ex11
- L5-7: Az előbbi három lépés egyetlen sorban, függvénybe téve: osztás, felfelé kerekítés, vissza bájtra.
- L9: Ugyanaz a 100 000 bájt ezer kis fájlban és egyetlen nagyban, aztán két eset a blokkhatáron.
- L10-11: A hasznos adat, és amennyit a lemezből elvesz.
- L12: Ezer apró fájl negyvenszer annyi helyet foglal, mint a tartalma, egyben viszont alig veszít.
:::

*(egyszerűsítés)* A fájlrendszerek a legkisebb fájlokat néha a nyilvántartásukban tárolják, és van tömörítés is, ezért a valódi érték eltérhet. A Windows a fájl tulajdonságlapján mindkét számot mutatja: „Méret” és „Méret a lemezen”.

:::claim id=c-blokk
Az NTFS alapértelmezett foglalási egysége (cluster) 4 KB.
:::

:::concept id=fo-tartos title="Memória és háttértár"
**Milyen problémát old meg?** A gyors tároló felejt, a tartós tároló lassú. A programnak mindkettő kell, és tudnia kell, melyik adata hol van.

**Hogyan működik?** A folyamat a memóriában dolgozik. A fájlba írt adat előbb az operációs rendszer írási gyorsítótárába kerül, onnan később a lemezre; az azonnali kiírást külön kérni kell. A lemezen a hely blokkokból áll, ezért a foglalt méret a blokkméret többszöröse.

**Miről ismered fel?** Két kérdés hozza elő. Mi történik, ha most kimegy az áram: melyik adat hiányozna? Miért fogyott el a hely, ha a fájlok összege jóval kevesebb? Az elsőből derül ki, mit kell menteni és milyen gyakran, a második a sok apró fájlra utal.

**Mire figyelj?** A „sikeres írás” nem jelenti, hogy az adat túlél egy áramszünetet. A „mentve” felirat és a mentés pedig külön dolog: ha ugyanazon a lemezen van a másolat, a lemezzel együtt vész el.
:::

## A gyakorlatban

:::practice id=pr-lassu kind=sysadmin
**„Lassú a szerver.”** A bejelentés sosem mondja meg, mi lassú. A rendszer viszont megmondja, mire várnak a folyamatok. A Linux `vmstat` parancsa például ezeket írja ki: hány folyamat vár processzorra (`r`), mennyi memória jön vissza a lemezről és kerül ki oda (`si`, `so`), a processzor idejének hány százaléka munka (`us`, `sy`), és hány százaléka lemezre várás (`wa`). Négy mérésből négy különböző diagnózis lesz.
:::

A négy szám egymást is befolyásolja, ezért a kérdések **sorrendje** a lényeg. A lapcsere lemezforgalmat okoz; ha előbb a lemezt nézed, a tünetet látod, nem az okot:

```plan
ha folyamatos a lapcsere:
    MEMÓRIA a korlát
különben ha sok a várás a lemezre:
    LEMEZ a korlát
különben ha a processzor tele van, és sorban állnak érte:
    PROCESSZOR a korlát
különben:
    a gépen kívül keresd
```

```python id=ex12 level=3
MAGOK = 4
meresek = [
    {"mikor": "hétfő 9:00", "r": 14, "si": 0, "so": 0, "us": 88, "sy": 9, "wa": 1},
    {"mikor": "hétfő 11:00", "r": 2, "si": 850, "so": 1200, "us": 8, "sy": 14, "wa": 48},
    {"mikor": "éjfél", "r": 1, "si": 0, "so": 0, "us": 5, "sy": 3, "wa": 71},
    {"mikor": "kedd 14:00", "r": 1, "si": 0, "so": 0, "us": 9, "sy": 3, "wa": 2},
]

def diagnozis(m):
    """A legvalószínűbb szűk keresztmetszet egy mérésből."""
    if m["si"] + m["so"] > 100:
        return "MEMÓRIA: folyamatos lapcsere, ettől vár a lemezre is"
    if m["wa"] >= 20:
        return "LEMEZ: a processzor az olvasásra-írásra vár"
    if m["r"] > MAGOK and m["us"] + m["sy"] >= 90:
        return f"PROCESSZOR: {m['r']} futásra kész folyamat {MAGOK} magra"
    return "A gép ráér: külső válaszra vár (hálózat, adatbázis), vagy egy szál a korlát"

for m in meresek:
    print(f"{m['mikor']:<12} {diagnozis(m)}")
```

```output for=ex12
hétfő 9:00   PROCESSZOR: 14 futásra kész folyamat 4 magra
hétfő 11:00  MEMÓRIA: folyamatos lapcsere, ettől vár a lemezre is
éjfél        LEMEZ: a processzor az olvasásra-írásra vár
kedd 14:00   A gép ráér: külső válaszra vár (hálózat, adatbázis), vagy egy szál a korlát
```

:::explain for=ex12
- L1: Ennyi mag van a gépben. Enélkül a várakozók száma nem értelmezhető: négy várakozó négy magra még nem sor.
- L2-7: Egy mérés egy rekord, a mérések listában állnak.
- L11-12: **Ezt kell először nézni.** A második mérésnél a `wa` is magas, de a lapcsere miatt. Aki csak a `wa` értékét nézi, gyorsabb lemezt vesz, pedig memória kell.
- L13-14: Ide csak lapcsere nélküli mérés jut, tehát a várakozás valóban a lemezé.
- L15-16: Két feltétel együtt: tele van a processzor, **és** többen várnak rá, mint ahány mag van.
- L17: Egyik sem. A gépet hiába bővítenéd, nem ő a lassú.
:::

*(egyszerűsítés)* A határértékek tájékoztató számok. Éles rendszeren a szokásos értékhez hasonlíts: ami az egyik gépen baj, a másikon hétköznap.

:::exercise id=pb-diagnozis objective=o6 kind=predict ladder=try check=pb_diagnozis
**Négy új mérés.** Menj végig a kérdéseken mindegyiknél, és írd be, mi a korlát: `"memória"`, `"lemez"`, `"processzor"` vagy `"kívül"`. Mindegyik gépben 8 mag van.

| Gép | `r` | `si` + `so` | `us` + `sy` | `wa` |
| --- | --- | --- | --- | --- |
| levelező | 2 | 0 | 12 | 55 |
| webszerver | 1 | 2400 | 20 | 60 |
| számoló | 31 | 0 | 99 | 0 |
| címtár | 0 | 0 | 3 | 1 |
:::

```python starter=pb-diagnozis
levelezo = "?"
webszerver = "?"
szamolo = "?"
cimtar = "?"
```

```python solves=pb-diagnozis
levelezo = "lemez"
webszerver = "memória"
szamolo = "processzor"
cimtar = "kívül"
```

:::hint for=pb-diagnozis level=1
Ne a legnagyobb számot keresd, hanem kezdd minden sort ugyanazzal a kérdéssel: van-e lapcsere?
:::

:::solution for=pb-diagnozis
Levelező: lemez. Webszerver: memória. Számoló: processzor. Címtár: a gépen kívül.

A levelező és a webszerver `wa` értéke majdnem egyforma, a teendő mégis más. A különbséget a lapcsere oszlopa adja. A címtárnál minden szám alacsony: ez nem azt jelenti, hogy nincs baj, hanem azt, hogy ez a gép valaki másra vár.
:::

:::claim id=c-vmstat
A `vmstat` kimenetében az `r` a futásra kész folyamatok száma, az `si` és az `so` a lemezről visszahozott és a lemezre kitett memória másodpercenként, a `wa` a lemezműveletre várással töltött idő.
:::

:::practice id=pr-mentes kind=enterprise
**Belefér a mentés az éjszakába?** Egy cég 6 TB adatot ment este tíz és reggel hat között egy másik telephelyre. A mentés az utóbbi hetekben reggel kilenckor is fut még. A javaslat: vegyünk gyorsabb hálózatot. Az adat végigmegy a forráslemezen, a hálózaton és a céllemezen, és a leglassabb szem szabja meg a sebességet. Ez a [[szűk keresztmetszet]]. Mielőtt bárki rendelne valamit, számoljuk ki, mi történik a csere **után**.
:::

```python id=ex13 level=3 vary="halozat_gbit:1:10, cellemez:100:600:50"
ADAT_MB = 6 * 1000**2
ABLAK_ORA = 8
halozat_gbit = 1
cellemez = 200

halozat = halozat_gbit * 1000 / 8
lanc = {"forráslemez": 500, "hálózat": halozat, "céllemez": cellemez}
szuk = min(lanc, key=lambda nev: lanc[nev])

masodperc = ADAT_MB / lanc[szuk]
ora = masodperc / 3600
print(f"Korlát: {szuk}, {lanc[szuk]:.0f} MB/s")
print(f"Idő: {ora:.1f} óra")
if ora <= ABLAK_ORA:
    print("Belefér az éjszakába.")
else:
    print("NEM fér bele az éjszakába.")
```

```output for=ex13
Korlát: hálózat, 125 MB/s
Idő: 13.3 óra
NEM fér bele az éjszakába.
```

:::explain for=ex13
- L1: 6 TB megabájtban, hogy a sebességekkel egy egységben legyen.
- L6: Gigabitből megabit, aztán osztás nyolccal: MB/s. Innentől a lánc minden tagja ugyanabban az egységben van.
- L8: A `min` a szótár **kulcsai** közül választ, de a `key` miatt a sebességüket hasonlítja össze. Az eredmény a leglassabb láncszem neve.
- L10-11: Az egész lánc a leglassabb tagjával halad. Másodpercből óra: osztás 3600-zal.
:::

Húzd a hálózatot 10-re. A tízszer gyorsabb vonal a mentést nem gyorsítja tízszeresére: 13,3 óráról csak 8,3-ra csökken, és továbbra sem fér bele. A korlát **átkerült** a céllemezre. Egy szűk keresztmetszet megszüntetése után mindig van egy következő, és csak az a kérdés, elég messze van-e.

Most keresd meg a legszerényebb bővítést, amellyel belefér. Aztán gondold végig, hogyan lehetett volna próbálgatás nélkül megtalálni.

:::exercise id=pb-csere objective=o6 kind=program ladder=try check=pb_csere
**Fordítsd meg a kérdést.** Ne azt számold, mennyi ideig tart, hanem azt, mekkora sebesség **kell**. Írj egy `cserelendo(lanc, adat_mb, ora)` függvényt. A `lanc` szótár: név → sebesség MB/s-ban. Az eredmény azoknak a láncszemeknek a listája, amelyek lassabbak a szükségesnél, a szótár sorrendjében. Ami éppen elég gyors, azt nem kell cserélni.
:::

```python starter=pb-csere
def cserelendo(lanc, adat_mb, ora):
    """A túl lassú láncszemek nevei."""
    return []


lanc = {"forráslemez": 500, "hálózat": 125, "céllemez": 200}
print(cserelendo(lanc, 6000000, 8))
```

```python solves=pb-csere
def cserelendo(lanc, adat_mb, ora):
    """A túl lassú láncszemek nevei."""
    szukseges = adat_mb / (ora * 3600)
    return [nev for nev, sebesseg in lanc.items() if sebesseg < szukseges]


lanc = {"forráslemez": 500, "hálózat": 125, "céllemez": 200}
print(cserelendo(lanc, 6000000, 8))
```

:::hint for=pb-csere level=1
Ha 6 000 000 MB-nak 8 óra alatt kell átmennie, hány MB jut egy másodpercre? Ha ez megvan, már csak minden láncszemet össze kell vele hasonlítani.
:::

:::solution for=pb-csere
6 000 000 / (8 · 3600) ≈ 208 MB/s kell. A hálózat (125) és a céllemez (200) is lassabb ennél, tehát mindkettőt cserélni kell. A forráslemez jó.

Az eredeti kérdés egyenként mutatta meg a korlátokat: kicseréled az egyiket, és kiderül, hogy a másik is kevés. A megfordított kérdés egyszerre adja meg mindet. Ha egy számítás azt mondja meg, mi *lesz*, gyakran érdemes megnézni, nem azt akarod-e tudni, mi *kell*.
:::

:::concept id=fo-szuk title="A szűk keresztmetszet"
**Milyen problémát old meg?** A bővítés pénzbe kerül. Ha nem azt a részt gyorsítod, amelyik visszafogja a többit, a pénz elment, a lassúság maradt.

**Hogyan működik?** Ha a munka több részen halad át, a leglassabb szabja meg a tempót. Ha pedig a részek egymás után jönnek, az összidő legnagyobb tagját érdemes csökkenteni. Mindkettőnél a mérés az első lépés, nem a tipp.

**Miről ismered fel?** Valaki bővítést javasol, mielőtt bárki mért volna. A kérdések, amelyek döntenek: a processzor dolgozik, vagy vár? Ha vár, mire? Van lapcsere? Mi változna, ha ezt a részt végtelen gyorsra cserélném, és mi lesz utána a korlát?

**Mire figyelj?** A magas kihasználtság önmagában nem baj: egy számítás használja csak ki a processzort. A baj a sorban állás. Az alacsony kihasználtság sem jelenti, hogy minden rendben van, ahogy a kedd délutáni mérés mutatta.
:::

:::alternatives id=alt-bovites
| Mit lassú? | Mit látsz? | Mi segít? | Mi nem segít? |
| --- | --- | --- | --- |
| Processzor | tartósan 90% felett, sok futásra kész folyamat | kevesebb munka (jobb algoritmus), több mag, ha a munka osztható | több memória |
| Egyetlen szál | 8 magon 12–13% összterhelés, egy mag tele | jobb algoritmus, a munka szétosztása, gyorsabb mag | több mag önmagában |
| Memória | folyamatos lapcsere, magas `wa` | több memória, a pazarló folyamat megkeresése | gyorsabb processzor |
| Lemez | magas `wa`, lapcsere nélkül | SSD, kevesebb és nagyobb olvasás, gyorsítótár | több mag |
| Hálózat vagy távoli szolgáltatás | a gép ráér, a válasz mégis késik | kevesebb oda-vissza kérés, közelebbi kiszolgáló | bármilyen helyi bővítés |
:::

## Becslés: egy kérdésből számítás

„Bele fog férni?” „Megéri?” „Miért ilyen lassú?” Az ilyen kérdésben nincs képlet, és elsőre adat sincs. Ha nem tudod, hol kezdd, tedd fel sorban ezt az öt kérdést:

1. **Mit kérdeznek, és milyen egységben kell a válasz?** Másodperc, óra, GB, igen vagy nem.
2. **Milyen lépésekből áll a munka?** Írd le szavakkal, program nélkül.
3. **Egymás után mennek, vagy egyszerre?** Ettől függ, hogyan állnak össze az idők.
4. **Mennyi egy lépés, és hányszor történik meg?** Kerek számok kellenek, nem pontosak.
5. **Melyik a legnagyobb tag?** Általában egyetlen szám dönt, a többi elhanyagolható.

A harmadik kérdésnél lehet a legnagyobbat tévedni:

```plan
ha a lépések egymás után mennek:
    add össze az idejüket
különben:
    a leglassabb ideje számít, a többi közben lefut
```

Nézzük végig egy példán. *Egy program induláskor 300 kis fájlt olvas be merevlemezről, aztán 200 millió utasítással feldolgozza őket. Mennyi idő, mire elindul?*

| Kérdés | Válasz |
| --- | --- |
| egység | másodperc |
| lépések | beolvasás, feldolgozás |
| hogyan mennek | egymás után, tehát összeadjuk |
| egyenként | 300 · 8 ms = 2,4 s; 200 millió · 1 ns = 0,2 s |
| a nagy tag | a beolvasás; összesen 2,6 s |

A válasz tehát „két-három másodperc”, és azt is tudjuk, hol érdemes javítani: ha a 300 fájl egyetlen fájlban volna, a 2,4 másodperc szinte teljesen eltűnne. A tizedek nem számítanak. Ha a mérés mégis 40 másodpercet mutat, akkor nem a becslés rossz, hanem **olyan lépés is van, amelyről nem tudsz**, és azt kell megkeresni.

:::exercise id=pb-becsles objective="o2 o6" kind=design ladder=try check=pb_becsles
**Miért lassú az oldal?** Egy weboldalhoz 40 kép tartozik. A böngésző egyenként kéri el őket egy tengerentúli kiszolgálótól: a következőt csak akkor, amikor az előző megjött. Egy kérés oda-vissza 150 ms. Ha minden kép megvan, a kirajzolás még 300 ms. A képek kicsik, a letöltésük ideje elhanyagolható. Előbb papíron válaszold meg az öt kérdést, aztán töltsd ki.
:::

```python starter=pb-becsles
# hogyan állnak össze az idők? "összeg" vagy "leghosszabb"
hogyan = "?"

# mennyi idő alatt van kész az oldal, másodpercben?
ido_s = "?"

# melyik a nagy tag? "hálózat" vagy "kirajzolás"
nagy_tag = "?"

# mennyi volna, ha mind a 40 képet egyszerre kérné el?
egyszerre_s = "?"
```

```python solves=pb-becsles
hogyan = "összeg"
ido_s = 6.3
nagy_tag = "hálózat"
egyszerre_s = 0.45
```

:::hint for=pb-becsles level=1
A kérések egymásra várnak. Hányszor 150 ms ez? Az utolsó kérdésnél a 40 kérés egyszerre fut, tehát közülük csak a leghosszabb számít; a kirajzolás viszont utána jön.
:::

:::solution for=pb-becsles
40 · 0,15 s = 6 s, plusz 0,3 s kirajzolás: **6,3 s**. A nagy tag a hálózat, pontosabban a negyven oda-vissza út. Ha egyszerre indulnak, 0,15 + 0,3 = **0,45 s**.

Az utolsó válaszban a kétféle összeállás egyszerre szerepel: a kérések egymás mellett futnak (leghosszabb), a kirajzolás utánuk jön (összeg). A gyorsabb gép vagy a nagyobb sávszélesség itt semmit nem segítene, mert nem az adat mennyisége, hanem az utak száma a sok. A böngészők a valóságban több kérést is indítanak egyszerre.
:::

## Feladatok

:::worked id=mo-arlista
**A feladat** Egy éjszakai program 10 000 rendeléshez keresi ki a termék árát. Minden rendelésnél megnyitja a merevlemezen az árlistát, a megfelelő helyre ugrik, és kiolvassa az árat. 80 másodpercig fut. A kérés: „kerüljön gyorsabb processzor a gépbe”. Jó ötlet?

**Terv** Tízezer rendelést nem lehet elképzelni, egyet viszont igen. Mi történik **egyetlen** rendelésnél? A lemez a megfelelő helyre ugrik (8 ms), aztán a program számol valamennyit; ha ez ezer utasítás, az 1000 ns, vagyis 0,001 ms. Már itt látszik a lényeg: a várakozás nyolcezerszer hosszabb, mint a számolás.

A két lépés egymás után jön, tehát összeadódik, és tízezerszer ismétlődik. Ezután kiszámoljuk, mit hoz a kétféle javítás: a gyorsabb processzor, illetve az, hogy az 5 MB-os árlistát egyszer, egyben beolvassuk egy szótárba (egy ugrás, aztán folyamatos olvasás, megabájtonként 20 ms).

**Megvalósítás**

```python id=ex14 level=3 vary="rendeles:1000:50000:1000"
rendeles = 10000
FEJMOZGAS_MS = 8
SZAMOLAS_MS = 0.001
ARLISTA_MB = 5
OLVASAS_MS_PER_MB = 20

szamolas = rendeles * SZAMOLAS_MS / 1000
varakozas = rendeles * FEJMOZGAS_MS / 1000
print(f"Ma: {szamolas:.2f} s számolás + {varakozas:.2f} s várakozás")

gyors_processzor = szamolas / 2 + varakozas
print(f"Kétszer gyorsabb processzorral: {gyors_processzor:.3f} s")

beolvasas = (FEJMOZGAS_MS + ARLISTA_MB * OLVASAS_MS_PER_MB) / 1000
egyszer_olvasva = beolvasas + szamolas
print(f"Egyszer beolvasva: {egyszer_olvasva:.3f} s")
```

```output for=ex14
Ma: 0.01 s számolás + 80.00 s várakozás
Kétszer gyorsabb processzorral: 80.005 s
Egyszer beolvasva: 0.118 s
```

**Ellenőrzés** Kézzel: 10 000 × 8 ms = 80 s, ez megegyezik a mért idővel, tehát a modell jól írja le a helyzetet. A számolás egy század másodperc; a gyorsabb processzor ennek a felét spórolná meg. Az átszervezés ugyanazon a gépen több mint hatszázszoros javulás. Húzd a rendelések számát 50 000-re: az első két sor ötszörösére nő, a harmadik alig.

A tanulság:

- előbb becsüld meg, hova megy az idő;
- a sok apró, távoli kérés helyett egy nagy;
- amit többször használsz, tartsd közel.

Ugyanez a minta tér majd vissza az adatbázisoknál és az API-hívásoknál, csak ott a hálózat a lassú.
:::

:::explain for=ex14
- L7-8: Egy rendelés két tagja, tízezerszer, ezredmásodpercből másodpercre váltva.
- L11: A gyorsabb processzor csak a kis tagot felezi, a nagyhoz nem nyúl.
- L14: Egyetlen ugrás, utána öt megabájt folyamatos olvasás. Ez a rendelések számától **nem függ**.
- L15: A várakozás eltűnt: nem gyorsabban várunk, hanem kevesebbszer. A szótárban keresés tízezerszer 100 ns, ezt elhagytuk.
:::

:::exercise id=gy-atvitel objective="o3" kind=program ladder=guided check=gy_atvitel
**Meddig tart az átvitel?** Írj három függvényt, amelyekkel bármilyen másolás ideje megbecsülhető. A lépések:

1. A `bajtban(mennyiseg, egyseg)` adja vissza a méretet bájtban, **egész számként**, kerekítve. Az egység ezek egyike: `B`, `kB`, `MB`, `GB`, `TB` (ezres) vagy `KiB`, `MiB`, `GiB`, `TiB` (1024-es). Ismeretlen egységre `None` az eredmény.
2. A `masodperc(bajtok, mbit)` adja meg, hány másodperc alatt megy át ennyi bájt `mbit` Mbit/s sebességgel. Vigyázz, a méret bájtban, a sebesség bitben van.
3. A `felirat(mp)` ebből olvasható szöveget készít: `"1 ó 5 p 3 mp"`. A másodpercet előbb **felfelé** kerekítsd egészre. Mindhárom rész mindig szerepel, akkor is, ha nulla.
:::

```python starter=gy-atvitel
import math

EGYSEG = {"B": 1, "kB": 1000, "KiB": 1024}  # egészítsd ki


# 1. Méret bájtban, vagy None.
def bajtban(mennyiseg, egyseg):
    return 0


# 2. Bájt és Mbit/s: vigyázz a nyolcas szorzóra.
def masodperc(bajtok, mbit):
    return 0


# 3. "1 ó 5 p 3 mp"
def felirat(mp):
    return ""


print(felirat(masodperc(bajtban(4.7, "GB"), 100)))
```

```python solves=gy-atvitel
import math

EGYSEG = {"B": 1}
for hatvany, betu in enumerate("kMGT", 1):
    EGYSEG[betu + "B"] = 1000**hatvany
    EGYSEG[betu.upper() + "iB"] = 1024**hatvany


def bajtban(mennyiseg, egyseg):
    """A méret bájtban, egészre kerekítve; ismeretlen egységre None."""
    if egyseg not in EGYSEG:
        return None
    return round(mennyiseg * EGYSEG[egyseg])


def masodperc(bajtok, mbit):
    """Ennyi bájt átvitelének ideje mbit Mbit/s sebességgel."""
    return bajtok * 8 / (mbit * 1000**2)


def felirat(mp):
    """Óra, perc, másodperc; a tört másodperc felfelé kerekítve."""
    egesz = math.ceil(mp)
    return f"{egesz // 3600} ó {egesz % 3600 // 60} p {egesz % 60} mp"


print(felirat(masodperc(bajtban(4.7, "GB"), 100)))
```

:::hint for=gy-atvitel level=1
Az első függvényhez egy szótár kell: egység → hány bájt. A hiányzó kulcsot kérdezd meg előbb, `in`-nel. A másodiknál írd a papírra az egységeket: bájt · (bit / bájt) / (bit / másodperc). A harmadiknál előbb kerekíts, csak azután bontsd részekre.
:::

:::hint for=gy-atvitel level=2
`return round(mennyiseg * EGYSEG[egyseg])`. A második: `bajtok * 8 / (mbit * 1000**2)`. A harmadik: `egesz = math.ceil(mp)`, az óra `egesz // 3600`, a perc az órák utáni maradékból `egesz % 3600 // 60`, a másodperc `egesz % 60`.
:::

:::solution for=gy-atvitel
A kilenc egység egy szótárban áll, így a függvényben nincs elágazás. A minta ciklussal tölti fel, mert a hatványkitevő eggyel nő; ha kézzel írtad be mind a kilencet, az ugyanolyan jó.

A példa eredménye `0 ó 6 p 16 mp`.

Tipikus hibák:

- kimarad a nyolcas szorzó, és 47 másodperc jön ki;
- a MiB is ezres váltással számol;
- a kerekítés a felbontás után történik, és `60 mp` is megjelenhet;
- a perc `egesz // 60`, amely egy óra felett már 65.
:::

:::exercise id=gy-ablak objective="o3 o6" kind=modify ladder=independent follows=gy-atvitel check=gy_ablak
**Megváltozott a kérés: csak éjszaka mehet.** A kollégák használják a kalkulátort, és két dologban nem egyezik a valósággal. A vonalon mások is osztoznak, és a másolás csak éjszakánként futhat; reggel megszakad, este onnan folytatódik.

- A `masodperc` kapjon egy harmadik paramétert: `szazalek`, a névleges sebesség hány százaléka jut a másolásra. Aki csak két értéket ad meg, annak az eredmény **ne változzon**.
- Írj egy új függvényt: `ejszakak(mp, ora)`, hány éjszaka kell `mp` másodpercnyi másoláshoz, ha egy éjszaka `ora` órát mehet. A megkezdett éjszaka is számít.

A `bajtban` és a `felirat` maradjon olyan, amilyen. Írás előtt számold ki papíron: 6 TB, 1000 Mbit/s, 80 százalék, 8 óra. Hány éjszaka?
:::

```python starter=gy-ablak
import math

EGYSEG = {"B": 1}
for hatvany, betu in enumerate("kMGT", 1):
    EGYSEG[betu + "B"] = 1000**hatvany
    EGYSEG[betu.upper() + "iB"] = 1024**hatvany


def bajtban(mennyiseg, egyseg):
    """A méret bájtban, egészre kerekítve; ismeretlen egységre None."""
    if egyseg not in EGYSEG:
        return None
    return round(mennyiseg * EGYSEG[egyseg])


def masodperc(bajtok, mbit):
    """Ennyi bájt átvitelének ideje mbit Mbit/s sebességgel."""
    return bajtok * 8 / (mbit * 1000**2)


def felirat(mp):
    """Óra, perc, másodperc; a tört másodperc felfelé kerekítve."""
    egesz = math.ceil(mp)
    return f"{egesz // 3600} ó {egesz % 3600 // 60} p {egesz % 60} mp"


print(felirat(masodperc(bajtban(6, "TB"), 1000)))
```

```python solves=gy-ablak
import math

EGYSEG = {"B": 1}
for hatvany, betu in enumerate("kMGT", 1):
    EGYSEG[betu + "B"] = 1000**hatvany
    EGYSEG[betu.upper() + "iB"] = 1024**hatvany


def bajtban(mennyiseg, egyseg):
    """A méret bájtban, egészre kerekítve; ismeretlen egységre None."""
    if egyseg not in EGYSEG:
        return None
    return round(mennyiseg * EGYSEG[egyseg])


def masodperc(bajtok, mbit, szazalek=100):
    """Ennyi bájt átvitelének ideje, ha a névleges sebesség ennyi százaléka jut rá."""
    bit_per_s = mbit * 1000**2 * szazalek / 100
    return bajtok * 8 / bit_per_s


def ejszakak(mp, ora):
    """Hány éjszaka kell, ha egy éjszaka ennyi órát mehet."""
    return math.ceil(mp / (ora * 3600))


def felirat(mp):
    """Óra, perc, másodperc; a tört másodperc felfelé kerekítve."""
    egesz = math.ceil(mp)
    return f"{egesz // 3600} ó {egesz % 3600 // 60} p {egesz % 60} mp"


ido = masodperc(bajtban(6, "TB"), 1000, 80)
print(felirat(ido), "- éjszakák:", ejszakak(ido, 8))
```

:::hint for=gy-ablak level=1
Hogyan lehet egy függvénynek új paramétert adni úgy, hogy a régi hívások ne vegyék észre? Az éjszakáknál ugyanaz a kérdés, mint a blokkoknál: hányszor telik meg, és mi legyen a maradékkal?
:::

:::hint for=gy-ablak level=2
`def masodperc(bajtok, mbit, szazalek=100):`, és a sebességet szorozd `szazalek / 100`-zal, mielőtt osztasz vele. Az éjszaka hossza másodpercben `ora * 3600`; ezzel osztod az időt, és felfelé kerekítesz.
:::

:::solution for=gy-ablak
A példában 16 óra 40 perc a tiszta idő, nyolcórás éjszakákkal **három** éjszaka. Két éjszaka 16 óra volna, a maradék negyven perc miatt kell a harmadik.

A `szazalek=100` alapérték őrzi meg a régi működést: aki eddig két értékkel hívta, ugyanazt kapja. Ha kötelező paraméter volna, minden régi hívás hibával állna le.

Tipikus hibák:

- az *időt* szorozzák 80 százalékkal, pedig lassabb vonalon több idő kell, nem kevesebb;
- a `round` a 2,08 éjszakából kettőt csinál;
- a kerekítés a `masodperc` függvénybe kerül, és a régi eredmények is megváltoznak.
:::

:::exercise id=gy-gep objective="o1" kind=debug ladder=independent check=gy_gep
**A mini processzor rosszul számol.** A `futtat(memoria)` függvény végrehajtja a memóriában lévő programot, és a kiírt számok listáját adja vissza. A beépített program 3 + 2 + 1-et számol, tehát kétszer egymás után `[6]` volna a helyes válasz. Ehelyett mindkétszer `[2]` jön. Két hiba van. Az egyik az ugrásnál, ezt azonnal látod; a másik csak az első kijavítása után jelenik meg, és azzal kapcsolatos, hogy a program adatai a memóriában vannak. A függvény neve, paramétere és az utasítások jelentése maradjon.
:::

```python starter=gy-gep
def futtat(memoria):
    """Végrehajtja a programot, és a kiírt számok listáját adja vissza."""
    kimenet = []
    regiszter = 0
    szamlalo = 0
    while True:
        muvelet, cim = memoria[szamlalo]
        if muvelet == "TOLT":
            regiszter = memoria[cim]
        elif muvelet == "HOZZAAD":
            regiszter += memoria[cim]
        elif muvelet == "TAROL":
            memoria[cim] = regiszter
        elif muvelet == "UGRIK" and regiszter != 0:
            szamlalo = cim
        elif muvelet == "KIIR":
            kimenet.append(regiszter)
        elif muvelet == "ALLJ":
            return kimenet
        szamlalo += 1


osszeg = [
    ("TOLT", 14),  # 0-1: a számláló a kezdőértéket kapja
    ("TAROL", 13),
    ("TOLT", 12),  # 2: itt kezdődik a ciklus
    ("HOZZAAD", 13),
    ("TAROL", 12),
    ("TOLT", 13),
    ("HOZZAAD", 15),
    ("TAROL", 13),
    ("UGRIK", 2),
    ("TOLT", 12),
    ("KIIR", 0),
    ("ALLJ", 0),
    0,  # 12: összeg
    0,  # 13: számláló
    3,  # 14: kezdőérték
    -1,  # 15
]
print(futtat(osszeg))
print(futtat(osszeg))
```

```python solves=gy-gep
def futtat(memoria):
    """Végrehajtja a programot egy másolaton, és a kiírt számok listáját adja vissza."""
    memoria = list(memoria)
    kimenet = []
    regiszter = 0
    szamlalo = 0
    while True:
        muvelet, cim = memoria[szamlalo]
        szamlalo += 1
        if muvelet == "TOLT":
            regiszter = memoria[cim]
        elif muvelet == "HOZZAAD":
            regiszter += memoria[cim]
        elif muvelet == "TAROL":
            memoria[cim] = regiszter
        elif muvelet == "UGRIK" and regiszter != 0:
            szamlalo = cim
        elif muvelet == "KIIR":
            kimenet.append(regiszter)
        elif muvelet == "ALLJ":
            return kimenet


osszeg = [
    ("TOLT", 14),  # 0-1: a számláló a kezdőértéket kapja
    ("TAROL", 13),
    ("TOLT", 12),  # 2: itt kezdődik a ciklus
    ("HOZZAAD", 13),
    ("TAROL", 12),
    ("TOLT", 13),
    ("HOZZAAD", 15),
    ("TAROL", 13),
    ("UGRIK", 2),
    ("TOLT", 12),
    ("KIIR", 0),
    ("ALLJ", 0),
    0,  # 12: összeg
    0,  # 13: számláló
    3,  # 14: kezdőérték
    -1,  # 15
]
print(futtat(osszeg))
print(futtat(osszeg))
```

:::hint for=gy-gep level=1
Futtasd **Lépésenként**, és figyeld a `szamlalo` értékét az `UGRIK` előtt és után. Melyik utasítás jön az ugrás után, és melyiknek kellene? Ha ezt kijavítottad, a második sor `[12]` lesz: nézd meg, mi van az `osszeg` lista végén az első hívás előtt és után.
:::

:::hint for=gy-gep level=2
Az ugrás beírja a 2-t, aztán a ciklus alja még hozzáad egyet, ezért a 2. utasítás kimarad. A számlálót a betöltés után rögtön növeld, így az ugrás felülírhatja. A második: a `TAROL` a kapott listába ír, tehát a hívó adatát változtatja. Dolgozz másolaton: `memoria = list(memoria)`.
:::

:::solution for=gy-gep
**Miért lesz 2 a 6 helyett?** Az ugrás beírja a számlálóba a 2-t, de a ciklus végén a `szamlalo += 1` is lefut. A program ezért a 3. rekesznél folytatódik, és kimarad az eddigi összeg betöltése. A javítás: a számláló rögtön az utasítás elővétele után lép, mint a valódi processzorokban. Így az ugrás felülírhatja.

**Miért ad ugyanaz a hívás másodszorra 12-t?** A program a saját memóriájában gyűjti az összeget, és ez a lista a hívóé. A második futás nem nulláról indul, hanem a megmaradt 6-ról. A javítás: másolat a függvény elején.

A két hiba más-más fajta. Az elsőt egyetlen futás is megmutatja, a másodikat csak az, ha kétszer futtatod. Az operációs rendszer ugyanezért ad minden folyamatnak saját másolatot a program adataiból.
:::

:::exercise id=gy-aramszunet objective=o5 kind=program ladder=independent check=gy_aramszunet
**Mi marad a lemezen?** Egy gép eseménynaplójából kell kideríteni, milyen fájlok vannak meg egy áramszünet után. Az események (művelet, fájlnév) párok, időrendben:

- `("ír", név)`: a fájl elkészül, de egyelőre csak a memóriában;
- `("töröl", név)`: a fájlt törlik, ez is csak a memóriában történik meg; ami nincs, azt törölni sem hiba;
- `("kiürít", "")`: a lemez pontosan olyan lesz, mint a memória;
- `("áramszünet", "")`: a memória elvész, és a gép a lemez tartalmával indul újra.

Írj egy `allapot(esemenyek)` függvényt, amely két rendezett listát ad vissza egy tuple-ben: milyen fájlokat lát a program az utolsó esemény után, és mi van ekkor a lemezen. Kezdetben mindkettő üres.

Mielőtt írni kezdesz, vezesd végig papíron a kiinduló példát két oszloppal: memória, lemez.
:::

```python starter=gy-aramszunet
def allapot(esemenyek):
    """(amit a program lát, ami a lemezen van), mindkettő rendezett lista."""
    return [], []


naplo = [
    ("ír", "a.txt"),
    ("kiürít", ""),
    ("ír", "b.txt"),
    ("töröl", "a.txt"),
    ("áramszünet", ""),
    ("ír", "c.txt"),
]
print(allapot(naplo))
```

```python solves=gy-aramszunet
def allapot(esemenyek):
    """(amit a program lát, ami a lemezen van), mindkettő rendezett lista."""
    memoria = []
    lemez = []
    for muvelet, nev in esemenyek:
        if muvelet == "ír" and nev not in memoria:
            memoria.append(nev)
        elif muvelet == "töröl" and nev in memoria:
            memoria.remove(nev)
        elif muvelet == "kiürít":
            lemez = list(memoria)
        elif muvelet == "áramszünet":
            memoria = list(lemez)
    return sorted(memoria), sorted(lemez)


naplo = [
    ("ír", "a.txt"),
    ("kiürít", ""),
    ("ír", "b.txt"),
    ("töröl", "a.txt"),
    ("áramszünet", ""),
    ("ír", "c.txt"),
]
print(allapot(naplo))
```

:::hint for=gy-aramszunet level=1
Két gyűjtemény kell, és egy ciklus, amely az eseményeket sorban lejátssza. Minden eseménynél az a kérdés, melyik gyűjtemény változik. Mi lesz ugyanannak a fájlnak a kétszeri írásából?
:::

:::hint for=gy-aramszunet level=2
A kiürítés és az áramszünet ugyanaz a másolás, ellenkező irányban. Másolat kell: a `lemez = memoria` után a két név ugyanarra a listára mutatna, és minden későbbi írás a lemezen is megjelenne. Írd így: `lemez = list(memoria)`.
:::

:::solution for=gy-aramszunet
A példa eredménye `(['a.txt', 'c.txt'], ['a.txt'])`. Az `a.txt` törlése nem jutott ki a lemezre, ezért az áramszünet után **visszajött**, a `b.txt` pedig nyomtalanul eltűnt. A `c.txt` már az újraindulás után készült, és a következő áramszünetig él.

A feladat veszélyes pontja a másolás. `lemez = memoria` esetén a program az egyszerű példákon jónak látszik, mert egy eseménnyel később még egyezik a kettő; csak akkor derül ki a baj, ha a kiürítés után is történik valami. A Lépésenként nézet memóriaképén azonnal látszik: két nyíl vezet ugyanahhoz a dobozhoz.

Halmazzal is megy, és ott az ismételt írással nem kell külön foglalkozni. A lista mellett az szól, hogy a sorrendet is megőrizné, ha egyszer arra is szükség lesz.
:::

:::exercise id=gy-szivargas objective="o4 o6" kind=program ladder=transfer check=gy_szivargas
**Ki eszi meg a memóriát?** Egy szerver néhány naponta belassul, és újraindítás után megjavul. A gyanú memóriaszivárgás: egy folyamat egyre többet foglal, és soha nem ad vissza. Óránként mérted a folyamatok memóriáját, MiB-ban. Írj két függvényt:

- `szivargok(mintak)`: a `mintak` szótár, folyamatnév → mérések listája. Szivárog az a folyamat, amelynek **legalább három** mérése van, és **minden** mérése nagyobb az előzőnél. Az eredmény szótár: folyamatnév → átlagos növekedés óránként (az utolsó és az első mérés különbsége, osztva az eltelt órák számával).
- `megtelik(mintak, meret)`: hány **egész** óra múlva haladja meg először a folyamatok összes memóriája a `meret` értéket, ha a szivárgók így nőnek tovább, a többiek pedig az utolsó mérésüknél maradnak? Ha már most meghaladja, 0. Ha nincs szivárgó, `None`.

A fejezet ilyet nem mutatott. Kezdd azzal, hogy a példa adataira papíron kiszámolod a választ.
:::

```python starter=gy-szivargas
def szivargok(mintak):
    """Folyamatnév -> átlagos növekedés óránként, csak a szivárgókra."""
    return {}


def megtelik(mintak, meret):
    """Hány egész óra múlva fogy el a memória; None, ha senki sem szivárog."""
    return None


mintak = {
    "adatbázis": [4000, 4100, 4050, 4080],
    "webapp": [800, 950, 1130, 1250],
    "ügynök": [60, 60, 60, 60],
}
print(szivargok(mintak))
print("Megtelik ennyi óra múlva:", megtelik(mintak, 8192))
```

```python solves=gy-szivargas
def szivargok(mintak):
    """Folyamatnév -> átlagos növekedés óránként, csak a szivárgókra."""
    eredmeny = {}
    for nev, meresek in mintak.items():
        novekszik = all(elozo < kovetkezo for elozo, kovetkezo in zip(meresek, meresek[1:]))
        if len(meresek) >= 3 and novekszik:
            eredmeny[nev] = (meresek[-1] - meresek[0]) / (len(meresek) - 1)
    return eredmeny


def megtelik(mintak, meret):
    """Hány egész óra múlva fogy el a memória; None, ha senki sem szivárog."""
    foglalt = sum(meresek[-1] for meresek in mintak.values())
    if foglalt > meret:
        return 0
    novekedes = sum(szivargok(mintak).values())
    if novekedes == 0:
        return None
    return int((meret - foglalt) // novekedes) + 1


mintak = {
    "adatbázis": [4000, 4100, 4050, 4080],
    "webapp": [800, 950, 1130, 1250],
    "ügynök": [60, 60, 60, 60],
}
print(szivargok(mintak))
print("Megtelik ennyi óra múlva:", megtelik(mintak, 8192))
```

```python solves=gy-szivargas alt="Óráról órára lépve"
def szivargok(mintak):
    """Folyamatnév -> átlagos növekedés óránként, csak a szivárgókra."""
    eredmeny = {}
    for nev, meresek in mintak.items():
        szivarog = len(meresek) >= 3
        for hely in range(1, len(meresek)):
            if meresek[hely] <= meresek[hely - 1]:
                szivarog = False
        if szivarog:
            eredmeny[nev] = (meresek[-1] - meresek[0]) / (len(meresek) - 1)
    return eredmeny


def megtelik(mintak, meret):
    """Hány egész óra múlva fogy el a memória; None, ha senki sem szivárog."""
    foglalt = 0
    for meresek in mintak.values():
        foglalt += meresek[-1]
    novekedes = sum(szivargok(mintak).values())
    if foglalt <= meret and novekedes == 0:
        return None
    ora = 0
    while foglalt + ora * novekedes <= meret:
        ora += 1
    return ora


mintak = {
    "adatbázis": [4000, 4100, 4050, 4080],
    "webapp": [800, 950, 1130, 1250],
    "ügynök": [60, 60, 60, 60],
}
print(szivargok(mintak))
print("Megtelik ennyi óra múlva:", megtelik(mintak, 8192))
```

:::hint for=gy-szivargas level=1
A növekedésnél szomszédos méréseket kell összehasonlítani, nem csak az elsőt az utolsóval: az adatbázis utolsó mérése is nagyobb az elsőnél, mégsem szivárog. A második függvényben három szám kell: mennyi foglalt most, mennyivel nő óránként, és mennyi a méret. Melyik eset az, amikor nincs mit osztani?
:::

:::hint for=gy-szivargas level=2
Szomszédos párok: `zip(meresek, meresek[1:])`, a feltétel rájuk `all(...)`. Négy mérés között három óra telt el, ezért `len(meresek) - 1` az osztó. A `megtelik` sorrendje: előbb a 0, aztán a `None`, végül a számolás. A „meghaladja” szigorú: ha a hely pontosan `h` óra alatt telik meg, akkor `h + 1` a válasz, ezért `(meret - foglalt) // novekedes + 1`.
:::

:::solution for=gy-szivargas
Az eredmény `{'webapp': 150.0}` és 19 óra. Kézzel: foglalt most 4080 + 1250 + 60 = 5390, szabad 2802, óránként 150 fogy, 2802 / 150 = 18,68, tehát a 19. órában lépi túl.

Tipikus hibák:

- csak az első és az utolsó mérés összevetése, amitől az ingadozó adatbázis is gyanús;
- az osztó a mérések száma, nem az eltelt óráké;
- kerekítés `round`-dal, ami néha egy órával korábbi választ ad;
- nincs szivárgó, és nullával osztunk;
- a `0` és a `None` összemosása, pedig az egyik azt jelenti, hogy most baj van, a másik azt, hogy nem lesz.

A második megoldás nem képletet használ, hanem eljátssza az órákat: addig lép, amíg a hely elfogy. Lassabb, viszont nem kell megfejteni hozzá, hová kerül a plusz egy, és mit jelent a határon a „meghaladja”. Ha a képletedben bizonytalan vagy, írj mellé egy ilyet, és hasonlítsd össze a kettőt sok számon: ahol eltérnek, ott a hiba.

A számítás becslés: a szivárgás ritkán egyenletes. A haszna mégis nagy, mert megmondja, hogy a következő ügyeletben vagy a jövő héten kell-e lépni, és melyik folyamat fejlesztőjét kell hívni. Az ideiglenes megoldás a szolgáltatás éjszakai újraindítása, a végleges a hiba javítása.
:::

## Ellenőrző kérdések

:::check id=k-szamlalo objective=o1
Miből tudja a processzor, melyik utasítás következik?

- [ ] A program minden utasításának végén ott van a következő neve.
  Csak az ugrások neveznek meg másik helyet.
- [x] Az utasításszámláló tartalmazza a következő utasítás címét.
  Végrehajtás közben eggyel lép, az ugrás pedig átírja.
- [ ] Az operációs rendszer minden utasítás előtt megmondja.
  Az operációs rendszer folyamatok között vált, nem utasításonként irányít.
:::

:::solution for=k-szamlalo
Az utasításszámláló.

Az `if`, a `while` és a függvényhívás is végül ennek a számnak az átírása. Ha ezt érted, a „hova ugrik most a program” kérdés minden nyelven ugyanaz.
:::

:::check id=k-ciklus-lepes objective=o1
A [3. példa](example:ex2) programjában a 11. rekesz kezdőértékét 3-ról 5-re írod. Mit ír ki a program?

- [ ] 6, mert a program nem változott.
  Az adat is a memóriában van, és az eredmény ettől függ.
- [x] 15
  5 + 4 + 3 + 2 + 1.
- [ ] 5
  Ennyiszer fut le a ciklus, az eredmény viszont az összeg.
:::

:::solution for=k-ciklus-lepes
15.

A lépések száma is nő: körönként 7 utasítás, plusz a végén 3, tehát 5 · 7 + 3 = 38. Ugyanaz a program más adattal több munkát végez.
:::

:::check id=k-merevlemez objective=o2
Egy program 1000 különböző helyről olvas egy-egy kis adatot merevlemezről. Nagyjából mennyi ideig tart?

- [ ] 0,1 milliszekundumig
  Ennyi a memóriából volna: 1000 × 100 ns.
- [x] 8 másodpercig
  Ugrásonként kb. 8 ms, ezerszer.
- [ ] 8 percig
  Ehhez ugrásonként fél másodperc kellene.
:::

:::solution for=k-merevlemez
Kb. 8 másodpercig.

Ugyanez SSD-ről, 150 µs-mal számolva 0,15 másodperc. A merevlemez nem általában lassú, hanem ugrálva lassú; egy nagy fájlt folyamatosan olvasva jóval kisebb a hátránya.
:::

:::check id=k-cache-elavult objective=o2
Átírtál egy weboldalon egy képet, de a kollégád még a régit látja. Mi a legvalószínűbb ok?

- [ ] A kolléga gépe lassú.
  Lassú gépen is az új kép jelenne meg, csak később.
- [x] Valahol útközben egy gyorsítótár a régi másolatot adja.
  A másolat elavult; a böngésző frissítése vagy a gyorsítótár ürítése megmutatja.
- [ ] A fájl két blokkra került a lemezen.
  Ez a tartalmon nem változtat.
:::

:::solution for=k-cache-elavult
Egy gyorsítótár.

Ez a gyorsítótár ára: a gyorsaságért cserébe a válasz régi lehet. Hibakeresésnél ezért kérdezd meg, honnan jött az adat, ne csak azt, hogy mi az.
:::

:::check id=k-931 objective=o3
Miért mutat a Windows 931 GB-ot egy 1 TB-os lemezre?

- [ ] A hiányzó részt a fájlrendszer foglalja el.
  A fájlrendszer is foglal helyet, de ennél jóval kevesebbet.
- [x] 1024-gyel osztja a bájtokat, és az eredményt GB-nak írja.
  Valójában 931 GiB, vagyis ugyanaz az egybillió bájt.
- [ ] A gyártó kevesebb helyet épített be.
  A bájtok száma megegyezik az ígérttel.
:::

:::solution for=k-931
Az egység más.

1000⁴ / 1024³ ≈ 931. A gyártó ezres, a Windows 1024-es váltással számol. Kvóta vagy szerződés írásakor add meg, melyiket érted alatta.
:::

:::check id=k-mbit objective=o3
Egy 250 MB-os fájlt töltesz le 50 Mbit/s sebességgel. Mennyi idő?

- [ ] 5 másodperc
  Itt bájtot osztottál bittel.
- [x] 40 másodperc
  250 × 8 = 2000 Mbit, osztva 50-nel.
- [ ] 400 másodperc
  Egy nullával több.
:::

:::solution for=k-mbit
40 másodperc.

Fejben: 50 / 8 ≈ 6 MB/s, és 250 / 6 ≈ 40. A valóságban számolj 45–50 másodperccel.
:::

:::check id=k-program-folyamat objective=o4
Frissítetted egy szolgáltatás programfájlját, de a hiba megmaradt. Mit felejtettél el?

- [ ] Kitörölni a régi fájlt.
  A fájl már az új, ezzel nincs baj.
- [x] Újraindítani a szolgáltatást, mert a futó folyamat a régi kóddal dolgozik.
  A folyamat a saját memóriájában lévő programot futtatja.
- [ ] Több memóriát adni a gépnek.
  A hibának nincs köze a memóriához.
:::

:::solution for=k-program-folyamat
Az újraindítást.

A program fájl a lemezen, a folyamat egy futó példánya. A csere csak az új folyamatokra hat.
:::

:::check id=k-cimter objective=o4
Két folyamat egyszerre ír a saját 100-as memóriacímére. Mi történik?

- [ ] Felülírják egymás adatát.
  Ez akkor volna így, ha valódi címeket látnának.
- [x] Semmi baj, a két cím a valódi memória két különböző helye.
  A laptábla folyamatonként más.
- [ ] A második hibával leáll.
  Mindkét cím érvényes a saját címterében.
:::

:::solution for=k-cimter
Nem zavarják egymást.

Ezért nem rántja magával egy összeomló program a többit. Ha két folyamatnak mégis közös adat kell, azt külön kell kérni: fájlon, hálózaton vagy közös memórián keresztül.
:::

:::check id=k-kilepes objective=o5
Miért nem emlékszik a szervermonitor a tegnapi szerverekre?

- [ ] Mert a Python lassú.
  A sebességnek nincs köze hozzá.
- [x] Mert az adatai a folyamat memóriájában voltak, és a kilépéskor megszűntek.
  Ami később is kell, azt fájlba vagy adatbázisba kell írni.
- [ ] Mert a szótár csak egy napig őrzi az adatot.
  A szótár a folyamattal együtt szűnik meg, nem idő szerint.
:::

:::solution for=k-kilepes
A folyamat memóriája megszűnt.

A fájlba írást a [20. fejezet](chapter:P8) tanítja; onnantól a monitor is emlékezni fog.
:::

:::check id=k-aprofajl objective=o5
Egy mappában 100 000 fájl van, egyenként 200 bájt. Nagyjából mennyi helyet foglal 4 KiB-os blokkokkal?

- [ ] 20 MB
  Ennyi a tartalom, a foglalt hely ennél több.
- [x] 410 MB
  Minden fájl egy teljes blokkot kap: 100 000 × 4096 bájt.
- [ ] 4 GB
  Ehhez tíz blokk kellene fájlonként.
:::

:::solution for=k-aprofajl
Kb. 410 MB, a tartalom hússzorosa.

Ezért érdemes a sok apró fájlt egy archívumba csomagolni mentés előtt. A másolás is gyorsabb lesz, mert nem kell fájlonként külön helyre ugrani.
:::

:::check id=k-valaszt-tarolo objective="o2 o5" kind=choose
Egy webáruház minden oldalletöltésnél megnézi, be van-e jelentkezve a vásárló: másodpercenként több ezerszer. Ha ez az adat elvész, mindenkinek újra be kell lépnie, más baj nem történik. Hol tartanád?

- [ ] Merevlemezen, és minden változás után azonnal kiíratnám.
  Biztonságos, de másodpercenként száz-egynéhány ugrás fér bele, nem több ezer.
- [x] A memóriában, és legfeljebb időnként menteném.
  Gyakran kell, és az elvesztése csak kellemetlen: itt a sebesség fontosabb a tartósságnál.
- [ ] Egy távoli archívumban, hogy biztosan meglegyen.
  Minden oldalletöltés egy távoli válaszra várna.
- [ ] Sehol, minden kérésnél újra kérném a jelszót.
  Működik, de a vásárló minden kattintásnál gépelne.
:::

:::solution for=k-valaszt-tarolo
A memóriában.

Két kérdés dönt: milyen gyakran kell, és mi történik, ha elvész. A kifizetett rendelésnél a második válasz egészen más, ott a lassabb, de tartós írás a jó. Ugyanabban a programban mindkettő előfordul, adatonként más döntéssel.
:::

:::check id=k-wa-swap objective=o6 kind=choose
Egy szerveren magas a lemezre várás (`wa` 50%), és közben folyamatos a lapcsere. Mivel kezdenéd?

- [ ] Gyorsabb lemezzel
  Enyhítené a tünetet, de a lemezt a memóriahiány terheli.
- [x] A memóriával: melyik folyamat fogyasztja, és elég-e, ami van
  A lapcsere megszűnésével a lemezforgalom is elmarad.
- [ ] Több maggal
  A processzor most is vár, több mag több várakozót jelentene.
:::

:::solution for=k-wa-swap
A memóriával kell kezdeni.

A tünetek egymásból következnek: kevés a memória → lapcsere → lemezforgalom → várakozás. A lánc elejét keresd, ne a leghangosabb számot.
:::

:::check id=k-egy-mag objective="o1 o6"
Egy 16 magos gépen egy adatfeldolgozó program órák óta fut, a processzor összterhelése 6%. Mi a legvalószínűbb?

- [ ] A program lefagyott.
  Akkor 0% volna a terhelése.
- [x] Egy szálon fut, és egy magot teljesen kihasznál.
  100 / 16 ≈ 6%.
- [ ] Kevés a memória.
  Akkor lapcserét és lemezre várást látnál.
:::

:::solution for=k-egy-mag
Egy mag tele van.

Nézd meg magonkénti bontásban is. A megoldás a program munkájának csökkentése vagy szétosztása; a gép cseréje csak annyit segít, amennyivel egyetlen magja gyorsabb.
:::

## Vizsgafeladat

:::exam id=v-archivum objective="o2 o3 o5 o6" check=v_archivum
**Költözik a képarchívum.** Kétmillió kis kép (egyenként 2000 bájt) egy merevlemezen van, és egy másik telephelyre kell átvinni 100 Mbit/s sebességű vonalon.

1. Mennyi a tartalom, és mennyi helyet foglal a lemezen 4 KiB-os blokkokkal?
2. Mennyi ideig tart a képek beolvasása, ha fájlonként egy fejmozgás kell (8 ms)?
3. Mennyi ideig tart a hálózati átvitel?
4. Ha a két lépés egyszerre folyik, melyik a szűk keresztmetszet, és mennyi lesz a teljes idő?
5. Valaki 1 Gbit/s vonalat javasol. Mennyit segít? Te mit javasolnál, ha a képek egyetlen nagy fájlba csomagolva is átvihetők, és a folyamatos olvasás 50 MB/s?

Menj végig a becslés öt kérdésén, és számolj előbb kézzel. Aztán írj `koltozes(darab, meret, mbit, egyben=False)` függvényt, amely más darabszámra és vonalra is megadja a két lépés idejét másodpercben, `{"lemez": …, "hálózat": …}` alakban. Az `egyben=True` az egyetlen nagy fájlt jelenti. A program írja ki a szűk keresztmetszetet is.
:::

:::solution for=v-archivum
Kézzel: a tartalom 2 000 000 × 2000 = 4 GB; a lemezen fájlonként egy blokk, 8,2 GB. A beolvasás 2 000 000 × 8 ms = 16 000 s, majdnem négy és fél óra. A hálózat 32 000 Mbit / 100 = 320 s. A szűk keresztmetszet a merevlemez fejmozgása, ezért a teljes idő kb. 4,4 óra, és a tízszer gyorsabb vonal **semmit** nem javít rajta.

```python id=ex15 level=3
import math

FEJMOZGAS_S = 0.008
FOLYAMATOS_MB_S = 50
BLOKK = 4096

def koltozes(darab, meret, mbit, egyben=False):
    """A két lépés ideje másodpercben."""
    tartalom = darab * meret
    if egyben:
        olvasas = FEJMOZGAS_S + tartalom / (FOLYAMATOS_MB_S * 1000**2)
    else:
        olvasas = darab * FEJMOZGAS_S
    atvitel = tartalom * 8 / (mbit * 1000**2)
    return {"lemez": olvasas, "hálózat": atvitel}

darab = 2000000
meret = 2000
tartalom_gb = darab * meret / 1000**3
foglalt_gb = darab * math.ceil(meret / BLOKK) * BLOKK / 1000**3
print(f"Tartalom: {tartalom_gb:.1f} GB, a lemezen: {foglalt_gb:.1f} GB")

for terv, mbit, egyben in [("ma", 100, False), ("1 Gbit/s", 1000, False), ("egy fájlban", 100, True)]:
    lepesek = koltozes(darab, meret, mbit, egyben)
    szuk = max(lepesek, key=lambda lepes: lepesek[lepes])
    perc = lepesek[szuk] / 60
    print(f"{terv}: lemez {lepesek['lemez']:.0f} s, hálózat {lepesek['hálózat']:.0f} s")
    print(f"   a korlát: {szuk}, összesen {perc:.1f} perc")
```

```output for=ex15
Tartalom: 4.0 GB, a lemezen: 8.2 GB
ma: lemez 16000 s, hálózat 320 s
   a korlát: lemez, összesen 266.7 perc
1 Gbit/s: lemez 16000 s, hálózat 32 s
   a korlát: lemez, összesen 266.7 perc
egy fájlban: lemez 80 s, hálózat 320 s
   a korlát: hálózat, összesen 5.3 perc
```

A csomagolás után a lemez 80 másodperc, és a hálózat lesz a korlát, öt és fél perccel. **Most** már segítene a gyorsabb vonal is. A csomagoláshoz egyszer persze végig kell olvasni a fájlokat, és ez ugyanaz a 4,4 óra; ezt viszont előre, munkaidőben is el lehet végezni, a költözés napján pedig csak a gyors rész marad. Jó válasz az is, hogy a csomagot a keletkezéskor kell készíteni, nem utólag.
:::

:::explain for=ex15
- L7: Az `egyben` kapcsoló a javaslat: egyetlen csomag. Alapból a mostani helyzetet számolja.
- L10-11: Csomagolva egyetlen ugrás, utána folyamatos olvasás.
- L12-13: Külön fájloknál fájlonként egy ugrás. Mellette maga az olvasás elhanyagolható.
- L14: A hálózatnál jön a nyolcas szorzó.
- L20: Fájlonként egész blokkok, aztán bájtból GB.
- L25: A két lépés egyszerre folyik, ezért a **leghosszabb** szabja meg az időt, nem az összegük.
:::

## A saját programod

:::project id=pj-vizsgalo builds_on="P7" thread=inspector check=pj_vizsgalo
**Az adatvizsgáló, 1. változat.** Új program indul. A célja, hogy bármilyen adatról megmondja, mi van benne *valójában*, a bájtok szintjén. Most a méretekkel kezdi: ha valaki beír egy méretet, megmutatja mindkét mértékegységben, és megbecsüli, mit jelent a gyakorlatban. A [9. fejezetben](chapter:F2) számokat és biteket, a [10. fejezetben](chapter:F3) szövegeket is vizsgál majd.

**Mit tudjon a program?** Soronként egy méretet kérjen, üres sorra fejezze be.

- Elfogadott alakok: `1500000` (bájt), `700 MiB`, `4.7 GB`. A szám és az egység között egy vagy több szóköz áll. Az egység kis- és nagybetűje nem számít (`4.7 gb` is jó), és a tizedesvessző is megengedett (`4,7 GB`). Egységek: `B`, `kB`, `MB`, `GB`, `TB`, `KiB`, `MiB`, `GiB`, `TiB`.
- Minden mérethez négy sor, ezekkel a kezdetekkel:

| Sor eleje | Tartalma | `4.7 GB` esetén |
| --- | --- | --- |
| `Bájt:` | a pontos méret, egészre kerekítve | `Bájt: 4700000000` |
| `Méret:` | ezres és 1024-es egységben, két tizedessel; mindkettőnél a legnagyobb egység, amelyből legalább egy kitelik | `Méret: 4.70 GB = 4.38 GiB` |
| `Lemezen:` | hány 4096 bájtos blokk, és az hány bájt | `Lemezen: 1147461 blokk, 4700000256 bájt` |
| `Átvitel 100 Mbit/s vonalon:` | másodperc, felfelé kerekítve | `Átvitel 100 Mbit/s vonalon: 376 s` |

- Ezer bájt alatt a `Méret:` sorban `B` legyen az egység, például `Méret: 512.00 B = 512.00 B`.
- Érthetetlen sorra (`alma`, `5 XB`, `GB`, `-3 MB`) olyan sor jelenjen meg, amelyben szerepel: `Nem értem`; a program kérdezzen tovább.
- A végén egy sor: `Összesen: 2 méret, 4701500000 bájt`. A hibás sorok nem számítanak.

**Amit te döntesz el:** milyen függvényekre bontod, hol tárolod az egységeket, és hogyan ismered fel a hibás sort. Számíts rá, hogy a programot két fejezeten át bővíted: melyik rész marad meg akkor is, ha méret helyett számot vagy szöveget vizsgál?
:::

:::hint for=pj-vizsgalo level=1
Három külön munka van: a szövegből bájtszám, a bájtszámból kiírandó sorok, és a kérdezgetés. Kezdd a középsővel, egy kézzel beírt bájtszámmal, mert azt a legkönnyebb ellenőrizni. A beolvasásnál döntsd el, mit ad vissza a függvényed, ha a sor érthetetlen. A „legnagyobb egység, amelyből legalább egy kitelik” ugyanaz a minta, mint a [5. példa](example:ex4) `emberi` függvénye.
:::

:::hint for=pj-vizsgalo level=2
Beolvasás: `reszek = sor.replace(",", ".").split()`; egy rész esetén az egység `B`. A szótár kulcsa legyen kisbetűs (`"mib"`), és `egyseg.lower()`-rel keress benne. A szám ellenőrzéséhez vedd ki az egyetlen pontot, és nézd meg, csak számjegy maradt-e: `szam.replace(".", "", 1).isdecimal()`. Kiírás: egy függvény kapja meg a bájtszámot, a lépést (1000 vagy 1024) és az egységek listáját, és addig oszt, amíg az érték legalább egy lépésnyi, és van nagyobb egység.
:::

:::solution for=pj-vizsgalo
A minta három részből áll. A `bajtban` a szövegből számot vagy `None`-t ad; a `None` jelenti, hogy a sor érthetetlen, így a hibaüzenetről a főciklus dönt. A `sorok` a bájtszámból kész sorokat készít, és semmit nem kérdez, ezért billentyűzet nélkül is kipróbálható. A főciklus csak olvas, választ és összegez.

A `nagysag` függvény ugyanaz a két egységrendszerre, csak a lépés és a nevek mások. Ha két külön függvényt írtál, nézd meg, miben különböznek: ami csak adatban, abból paraméter lehet.

Érdemes a határokat kipróbálni: `999`, `1000`, `1023`, `1024`, `0`. Hibásan szokott viselkedni az `1.2.3 MB` és a szóköz nélküli `5MB`; az utóbbit a feladat nem kéri, a minta érthetetlennek veszi. A te programod lehet elnézőbb.
:::

:::summary
- A processzor a memóriából veszi elő az utasításokat, és egyenként végrehajtja őket. Az utasításszámláló mutatja, hol tart; az elágazás és a ciklus ennek az átírása.
- A sebesség fő kérdése, hol van az adat. Memória: 100 ns. SSD: 0,15 ms. Merevlemez: 8 ms ugrásonként. Óceánon túl: 150 ms.
- A gyorsítótár a gyakran kellő adatot tartja közel. Akkor segít, ha ismétlődik vagy szomszédos a kérés; az ára, hogy a másolat elavulhat.
- 1 bájt = 8 bit. A GB ezres, a GiB 1024-es váltás. A hálózat bitben, a fájl bájtban mér.
- Az operációs rendszer minden futó programnak folyamatot, időszeletet és saját címteret ad; a hardverhez rendszerhívással lehet hozzáférni.
- A memória tartalma a folyamattal vagy az árammal együtt vész el. A lemezre írás késhet; a hely blokkokban fogy.
- Lassúságnál előbb mérj: processzor, memória, lemez, vagy valami a gépen kívül? A leglassabb láncszemet cseréld, és számold ki előre, mi lesz utána a korlát.
- Becslésnél írd ki az egységeket, és döntsd el, egymás után vagy egyszerre mennek-e a lépések: az egyiknél összeadod, a másiknál a leghosszabb számít.
- Következik a [9. fejezet](chapter:F2): hogyan lesz a bitekből szám, és miért ad a `0.1 + 0.2` furcsa eredményt.
:::
