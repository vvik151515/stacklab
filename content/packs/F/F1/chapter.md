---
id: F1
title: "Hogyan működik a számítógép"
title_en: "How a computer works"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Végigköveted, hogyan hajt végre a processzor egy programot: betöltés, értelmezés, végrehajtás, ugrás.", competency: computing-fundamentals}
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

Ez a fejezet nem alkatrészeket sorol fel. A számítógép négy részét és a köztük lévő **sebességkülönbséget** mutatja meg, mert a legtöbb teljesítménygond ebből ered. Amit lehet, kis Python-programokkal játszunk el: lesz saját processzorunk, gyorsítótárunk, ütemezőnk és áramszünetünk.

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

## Mit csinál a processzor?

A processzor nem érti a Pythont. Nagyon egyszerű utasításokat ismer: tölts be egy számot, adj hozzá egy másikat, írd vissza, ugorj máshova. A Python értelmezője is ilyen utasításokból áll, és az fut a processzoron. A mi mini processzorunk egyetlen regiszterrel és három utasítással indul:

```python id=ex1 level=1
program = [
    ("TOLT", 5),
    ("HOZZAAD", 7),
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
- L1: A program adat: utasítások listája.
- L2: Minden utasítás egy művelet és egy hozzá tartozó szám.
- L3: A `HOZZAAD` a regiszterhez ad.
- L4: A `KIIR` nem kér számot, ezért `None` áll ott.
- L5: Itt ér véget a program.
- L6: A processzor egyetlen „zsebe”. Amivel számolni akar, annak előbb ide kell kerülnie.
- L7: Vedd a következő utasítást, és bontsd két részre.
- L8: Ismerd fel, melyik művelet ez.
- L9: Betöltésnél a szám a regiszterbe kerül, a régi érték elveszik.
- L10: Összeadásnál
- L11: az eredmény is a regiszterben marad.
- L12: Kiíráskor
- L13: a regiszter tartalma megjelenik.
- L14: Minden utasítás után megnézzük, mi van a regiszterben.
:::

Ez a három lépés ismétlődik másodpercenként több milliárdszor: vedd elő a következő utasítást, értsd meg, hajtsd végre. A neve [[utasítás-végrehajtási ciklus]].

Egy fontos dolog hiányzik még. A valódi gépben a program **ugyanabban a memóriában** van, mint az adatai, és a processzor egy számlálóból tudja, hol tart. Ha egy utasítás átírja ezt a számlálót, a program máshol folytatódik. Ebből lesz az `if` és a `while`:

```python id=ex2 level=2
memoria = [
    ("TOLT", 10),  # 0. rekesz
    ("HOZZAAD", 11),
    ("TAROL", 10),
    ("TOLT", 11),
    ("HOZZAAD", 12),
    ("TAROL", 11),
    ("UGRIK", 0),  # 6. rekesz
    ("TOLT", 10),
    ("KIIR", 0),
    ("ALLJ", 0),
    0,  # 10. rekesz: eredmény
    3,  # 11. rekesz: hányszor még
    -1,  # 12. rekesz
]
regiszter, szamlalo, lepes = 0, 0, 0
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
- L1: A memória egyetlen számozott rekeszsor. A program a 0. rekeszben kezdődik.
- L2: Az utasítás második fele itt már **cím**: melyik rekeszben van az adat. Töltsd be a 10. rekeszt,
- L3: add hozzá a 11.-et,
- L4: és írd vissza a 10.-be. Eddig annyi, mint `eredmeny += hanyszor`.
- L5: Most a számláló jön:
- L6: hozzáadunk mínusz egyet,
- L7: és visszaírjuk.
- L8: Ha a regiszter nem nulla, a program a 0. rekesznél folytatódik. Ez a ciklus.
- L9: Ha nulla, továbbmegyünk: betöltjük az eredményt,
- L10: kiírjuk,
- L11: és megállunk.
- L12: Innentől adatok vannak. A processzor számára ez is csak egy rekesz.
- L13: Háromszor kell körbemenni.
- L14: A kivonás is összeadás, negatív számmal.
- L15: A memória vége.
- L16: Regiszter, utasításszámláló, és a mi lépésszámlálónk.
- L17: Addig dolgozik, amíg az `ALLJ` le nem állítja.
- L18: **Betöltés:** az utasítás abból a rekeszből jön, amelyre a számláló mutat.
- L19: A számláló rögtön a következőre lép.
- L20: Ezt csak a statisztika kedvéért számoljuk.
- L21: **Értelmezés:** melyik művelet ez?
- L22: **Végrehajtás:** a címen lévő érték a regiszterbe kerül.
- L23: Összeadás
- L24: a memóriában lévő számmal.
- L25: Tárolás:
- L26: a regiszter a megadott rekeszbe íródik.
- L27: Az ugrás feltételes: nullánál nem történik semmi.
- L28: Az ugrás ennyi: a számláló új értéket kap.
- L29: Kiíráskor
- L30: a regiszter tartalma jelenik meg.
- L31: Leállításkor
- L32: kilépünk.
- L33: Tíz utasításból huszonnégy lépés lett, mert a ciklus háromszor futott le.
- L34: Az eredmény 3 + 2 + 1. A számláló nullán áll.
:::

Futtasd **Lépésenként** is, és figyeld a `szamlalo` értékét: hatról nullára ugrik, amíg a regiszter nem nulla.

:::concept id=fo-processzor title="A processzor és az utasításciklus"
**Milyen problémát old meg?** Egy áramkör, amely egyetlen feladatra készült, csak azt tudja. A processzor viszont utasításokat hajt végre, és az utasítások a memóriában vannak, ezért ugyanaz a gép egyszer szövegszerkesztő, máskor webszerver.

**Hogyan működik?** Az utasításszámláló megmondja, honnan kell elővenni a következő utasítást. A processzor betölti, értelmezi, végrehajtja, és lép tovább. A számolás a regiszterekben történik; a memóriából előbb be kell tölteni az adatot, az eredményt pedig vissza kell írni. Az elágazás és a ciklus is az utasításszámláló átírása.

**Mire használjuk?** Arra, hogy megértsd, mi drága és mi olcsó. Összeadni olcsó; az adatra várni drága. Egy Python-sor sok gépi utasítás, ezért a jó algoritmus többet ér, mint egy kicsit gyorsabb processzor.

**Mire figyelj?** A processzor nem tudja, mit jelent, amit csinál. Ha a program rossz címre ugrik, az adatot is utasításnak nézi. Próbáld ki az `ex2` példában: ha az `ALLJ` sort `("UGRIK", 10)`-re cseréled, a regiszter nem nulla, a gép a 10. rekeszben lévő számot próbálja utasításként kettébontani, és hibával leáll.
:::

:::claim id=c-tarolt-program
A memória a program adatait és utasításait is tárolja. Az, hogy az utasítások is a memóriában vannak, a Neumann-elvű gép tárolt programú modelljének lényege.
:::

:::claim id=c-szamlalo
Az utasításszámláló (program counter) a következő végrehajtandó utasítás memóriacímét tartalmazza.
:::

### Órajel és magok

Az [[órajel]] adja az ütemet. A 3,5 GHz másodpercenként 3,5 milliárd ütést jelent. Hogy ez mennyi, azt a fény sebességével lehet érzékelni:

```python id=ex3 level=2
orajel_ghz = 3.5
egy_utem_ns = 1 / orajel_ghz
feny_meter_masodpercenkent = 299792458
ut_cm = feny_meter_masodpercenkent * egy_utem_ns / 10**9 * 100
print(f"Egy ütem: {egy_utem_ns:.2f} ns, ezalatt a fény {ut_cm:.1f} cm-t tesz meg.")

memoria_ns = 100
print(f"Egy memóriaolvasás: kb. {memoria_ns / egy_utem_ns:.0f} ütem várakozás.")
```

```output for=ex3
Egy ütem: 0.29 ns, ezalatt a fény 8.6 cm-t tesz meg.
Egy memóriaolvasás: kb. 350 ütem várakozás.
```

:::explain for=ex3
- L1: Egy mai asztali processzor szokásos órajele.
- L2: 1 GHz-nél egy ütem 1 nanoszekundum, a másodperc milliárdod része. Nagyobb órajelnél rövidebb.
- L3: A fény ennyit tesz meg egy másodperc alatt, légüres térben.
- L4: Nanoszekundumból másodperc (`/ 10**9`), méterből centiméter (`* 100`).
- L5: Ennyi idő alatt a jel ki sem ér az alaplap túlsó széléig. A távolság itt már számít.
- L7: Nagyságrendi érték, a következő részben visszatér.
- L8: Amíg a memória válaszol, a processzor több száz utasítást végezhetne el.
:::

Az órajel húsz éve alig nő, mert a fogyasztás és a hő túl nagy lenne. Helyette több [[mag]] kerül a processzorba: mindegyik önálló processzor, saját regiszterekkel. Egy nyolcmagos gép egyszerre nyolc programot futtat, de **egy** programot nem gyorsít fel nyolcszorosra, csak akkor, ha a program a munkát fel tudja osztani. Egy szokásos Python-program egyetlen magot használ.

:::claim id=c-magok
A kétezres évek eleje után az órajelet már nem lehetett a fogyasztás jelentős növelése nélkül emelni. Ez vezetett a többmagos processzorokhoz, amelyeknél a programozónak kell a munkát párhuzamosítania ahhoz, hogy egy program gyorsabb legyen.
:::

:::claim id=c-gil
A CPython értelmezője egyszerre csak egy szálon hajt végre Python-bájtkódot.
:::

Ebből következik egy gyakori üzemeltetési jelenség: a nyolcmagos gépen a feladatkezelő 12–13%-os terhelést mutat, a program mégis nem bírja tovább. Egy mag 100%-on dolgozik, a többi áll. 100 / 8 = 12,5.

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
- L1: Hely és idő párok, nanoszekundumban.
- L2: Ez a viszonyítási alap.
- L3: A processzoron belüli gyorsítótár második szintje.
- L4: A memóriamodulok az alaplapon.
- L5: Egy kis blokk olvasása az SSD tetszőleges helyéről.
- L6: Merevlemeznél az olvasófejnek oda kell mozdulnia, és meg kell várnia, amíg a lemez alá fordul.
- L7: Egy üzenet Amerikába és vissza.
- L8: Kész a táblázat.
- L9: Egységek a legnagyobbtól lefelé; a sorrend számít.
- L11: A nanoszekundum helyére másodpercet gondolunk.
- L12: Leírás.
- L13: Megkeressük az első egységet,
- L14: amelyből kitelik legalább egy.
- L15: Egy tizedesjegy elég, ezek nagyságrendek.
- L16: Egy perc alatt marad a másodperc.
- L18: Minden sorra
- L19: a hely és a megnyújtott idő.
:::

Ha egy utasítás egy másodperc, a memóriára majdnem két percet, a merevlemezre **három hónapot** kell várni. Ezért nem az a kérdés, hány utasítást hajt végre a program, hanem az, hányszor kell messzire mennie az adatért.

*(egyszerűsítés)* A számok nagyságrendek, nem egy adott gép mérései. Egy mai SSD ennél gyorsabb is lehet, a sorrend viszont nem változik.

:::claim id=c-kesleltetes
Egy szokásos gépen egy utasítás kb. 1 ns, egy olvasás az L2 gyorsítótárból 7 ns, a memóriából 100 ns, a merevlemezen egy új hely megkeresése 8 ms; egy csomag útja Amerikából Európába és vissza 150 ms.
:::

:::claim id=c-ssd
Egy 4 KB-os blokk véletlenszerű olvasása SSD-ről kb. 150 000 ns.
:::

### Miért nem készül minden a leggyorsabból?

Mert drága és kevés fér el belőle. A gép ezért rétegekből áll: kevés gyors, sok lassú. A trükk, hogy a program ritkán ugrál összevissza. Amit most használt, azt hamarosan megint fogja, és ami mellette van, arra is szükség lesz. A [[gyorsítótár]] (cache) erre épít: amit egyszer elhoztunk, annak a másolatát közel tartja, és mindjárt a szomszédait is elhozza.

```python id=ex5 level=2
def lassu_olvasasok(cimek, sor_hossz=8, sorok=4):
    """Hányszor kell a memóriához fordulni, ha 4 darab, 8 rekeszes sor fér a gyorsítótárba."""
    gyorsitotar = []
    lassu = 0
    for cim in cimek:
        sor = cim // sor_hossz
        if sor not in gyorsitotar:
            lassu += 1
            gyorsitotar.append(sor)
            if len(gyorsitotar) > sorok:
                gyorsitotar.pop(0)
    return lassu

sorban = list(range(64))
ugralva = [kezdet + 8 * lepes for kezdet in range(8) for lepes in range(8)]
print("Sorban:", sorban[:10])
print("Ugrálva:", ugralva[:10])
for nev, cimek in [("sorban", sorban), ("ugrálva", ugralva)]:
    lassu = lassu_olvasasok(cimek)
    print(f"{nev:<8}{len(cimek)} olvasás, ebből lassú: {lassu:>2}, idő: {lassu * 100 + (len(cimek) - lassu)} ns")
```

```output for=ex5
Sorban: [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
Ugrálva: [0, 8, 16, 24, 32, 40, 48, 56, 1, 9]
sorban  64 olvasás, ebből lassú:  8, idő: 856 ns
ugrálva 64 olvasás, ebből lassú: 64, idő: 6400 ns
```

:::explain for=ex5
- L1: A sor hossza és a sorok száma paraméter, hogy kísérletezhess velük.
- L2: Leírás.
- L3: Melyik sorok vannak most közel.
- L4: Ennyiszer kellett a memóriáig menni.
- L5: Végigmegyünk a kért címeken.
- L6: Nyolc szomszédos rekesz egy sor: a 0–7. cím a 0. sor, a 8–15. az 1. sor.
- L7: Nincs közel?
- L8: Akkor lassú olvasás jön,
- L9: és az **egész** sort elhozzuk, nem csak a kért rekeszt.
- L10: Ha megtelt a hely,
- L11: a legrégebben behozott sor esik ki.
- L12: Az eredmény a lassú olvasások száma.
- L14: Az első bejárás: 0, 1, 2, 3 …
- L15: A második ugyanazt a 64 rekeszt olvassa, csak nyolcasával ugrálva.
- L16: Az elejük jól mutatja a különbséget.
- L17: Az ugráló bejárás minden lépésben másik sorba nyúl.
- L18: Mindkettőt lemérjük
- L19: ugyanazzal a függvénnyel.
- L20: A lassú olvasás 100 ns, a gyors 1 ns. Ugyanaz a munka, mégis több mint hétszeres az idő.
:::

:::concept id=fo-gyorsitotar title="A gyorsítótár"
**Milyen problémát old meg?** A gyors tároló kicsi, a nagy tároló lassú. A gyorsítótár a kettő közé áll, és a leggyakrabban kellő adatokat a gyors oldalon tartja.

**Hogyan működik?** Kéréskor előbb a gyorsítótárban keres. Ha ott van (találat), azonnal válaszol. Ha nincs, elhozza a lassú helyről, eltesz belőle egy másolatot, és ha nincs hely, kidob egy régit. Azért éri meg, mert a programok többnyire ugyanahhoz az adathoz vagy a szomszédjához nyúlnak.

**Mire használjuk?** Ugyanez az ötlet a gép minden szintjén megvan: a processzorban, az operációs rendszerben (a fájlok tartalma a szabad memóriában marad), a böngészőben, a névfeloldásnál, a webszerverek előtt. A saját programodban is: ha egyszer beolvastál valamit, tedd el egy szótárba.

**Mire figyelj?** A másolat elavulhat: az eredeti megváltozott, a gyorsítótár még a régit adja. Ezért „jó nálam, nálad miért nem” hibáknál az egyik első kérdés, hogy honnan jött a válasz. A másik buktató, ha az adatok nem férnek bele: ilyenkor csak dolgozik, de nem segít, ahogy az ugráló bejárásnál láttad.
:::

:::claim id=c-lokalitas
A programok hajlamosak ugyanazt az adatot rövid időn belül újra elérni (időbeli lokalitás), és olyan adatot elérni, amely a korábban használt közelében van (térbeli lokalitás).
:::

:::claim id=c-hierarchia
A rendszerekben vannak gyors eszközök, és vannak nagy kapacitásúak, de egyetlen eszköz sem tudja mindkettőt. Ezt a kompromisszumot hívják memóriahierarchiának.
:::

## Mennyi az annyi: bit, bájt, GB, GiB

A bit egyetlen igen–nem érték, a [[bájt]] nyolc bit. Eddig egyszerű. A bajt két szokás okozza:

1. A gyártók és a szabvány szerint a kilo ezer. A memória viszont kettő hatványaiban nő, ezért ott 1024-gyel szokás számolni. Erre külön jelölés van: **KiB, MiB, GiB**. A Windows 1024-gyel oszt, mégis GB-ot ír ki.
2. A tárolást **bájtban**, a hálózat sebességét **bitben** adják meg másodpercenként: 100 Mbit/s.

```python id=ex6 level=2
bajt = 1 * 1000**4
print(f"1 TB = {bajt} bájt")
print(f"A Windows ezt írja ki: {bajt / 1024**3:.0f} GB (valójában GiB)")

tizes = ["kB", "MB", "GB", "TB"]
kettes = ["KiB", "MiB", "GiB", "TiB"]
for hatvany, (t, k) in enumerate(zip(tizes, kettes), 1):
    elteres = (1024**hatvany / 1000**hatvany - 1) * 100
    print(f"1 {k} = {1024**hatvany:>13} bájt, {elteres:4.1f}%-kal több, mint 1 {t}")
```

```output for=ex6
1 TB = 1000000000000 bájt
A Windows ezt írja ki: 931 GB (valójában GiB)
1 KiB =          1024 bájt,  2.4%-kal több, mint 1 kB
1 MiB =       1048576 bájt,  4.9%-kal több, mint 1 MB
1 GiB =    1073741824 bájt,  7.4%-kal több, mint 1 GB
1 TiB = 1099511627776 bájt, 10.0%-kal több, mint 1 TB
```

:::explain for=ex6
- L1: A dobozon álló 1 TB ezres váltással.
- L2: Egy billió bájt, pontosan annyi, amennyit ígértek.
- L3: Ugyanez 1024-es váltással 931. Nem veszett el semmi, csak más az egység.
- L5: Ezres előtagok,
- L6: és a kettes párjaik.
- L7: A `zip` párba állítja őket, az `enumerate` pedig egytől számozza: ez a hatványkitevő.
- L8: Hány százalékkal nagyobb a kettes egység.
- L9: Kilónál még elhanyagolható, teránál már tíz százalék. Egy lemezkvóta beállításakor ez sokat számít.
:::

:::claim id=c-binaris
Egy bájt 8 bit. Egy megabájt (MB) 1 000 000 bájt, egy mebibájt (MiB) 1 048 576 bájt; egy gigabájt (GB) 1 000 000 000, egy gibibájt (GiB) 1 073 741 824 bájt.
:::

A második szokás drágább hiba. Mennyi idő letölteni egy 4,7 GB-os telepítőt 100 Mbit/s sebességű vonalon?

```python id=ex7 level=2
meret_bajt = 4.7 * 1000**3
vonal_bit_per_s = 100 * 1000**2

rossz = meret_bajt / vonal_bit_per_s
jo = meret_bajt * 8 / vonal_bit_per_s
print(f"Bájt osztva bittel: {rossz:.0f} másodperc")
print(f"Bit osztva bittel: {jo:.0f} másodperc, azaz {jo // 60:.0f} perc {jo % 60:.0f} másodperc")
print(f"100 Mbit/s = {vonal_bit_per_s / 8 / 1000**2} MB/s")
```

```output for=ex7
Bájt osztva bittel: 47 másodperc
Bit osztva bittel: 376 másodperc, azaz 6 perc 16 másodperc
100 Mbit/s = 12.5 MB/s
```

:::explain for=ex7
- L1: A fájl mérete bájtban.
- L2: A vonal sebessége **bit** per másodpercben.
- L4: Itt bájtot osztunk bittel, tehát az eredmény értelmetlen, mégis hihetőnek látszik.
- L5: Előbb a méretet is bitre váltjuk: egy bájt nyolc bit.
- L6: Ez az a becslés, amely után valaki nyolcszor tovább ül a gép előtt.
- L7: A helyes idő, perc és másodperc alakban.
- L8: Fejben így a legkönnyebb: a Mbit/s értéket oszd nyolccal, és megkapod a MB/s-t.
:::

*(egyszerűsítés)* A valóságban ennél valamivel lassabb: a csomagok fejlécei is helyet foglalnak, és a vonalon mások is osztoznak. Becsléshez számolj a névleges sebesség 80–90%-ával.

:::concept id=fo-egysegek title="Bit, bájt és az előtagok"
**Milyen problémát old meg?** Ugyanaz a mennyiség két egységben kétféle számnak látszik. Ha tudod, melyik egységben beszél a másik fél, a „hiányzó” 69 GB és a „nyolcszor lassabb” hálózat magától megoldódik.

**Hogyan működik?** 1 B = 8 bit. A kilo, mega, giga, tera ezres lépés: 1000, 1000², 1000³, 1000⁴. A kibi, mebi, gibi, tebi 1024-es lépés. Átváltani mindig bájton keresztül érdemes: előbb bájt, aztán a cél egysége.

**Mire használjuk?** Lemezvásárláskor, kvótánál, mentési idő becslésénél, felhőszámlánál, letöltésnél.

**Mire figyelj?** A kis `b` bit, a nagy `B` bájt: a Mb/s és a MB/s között nyolcszoros a különbség. A `GB` felirat sokszor GiB-ot takar. Ha pontos szám kell, írd ki bájtban.
:::

## Az operációs rendszer

Egyszerre több tucat program fut a gépeden, de a memória közös, a lemez közös, és processzormagból is kevesebb van, mint programból. Az [[operációs rendszer]] a program és a hardver között áll: eloszt, elválaszt és közvetít.

Előbb egy szétválasztás. A **program** egy fájl a lemezen. A [[folyamat]] (process) ennek egy futó példánya: saját memóriával és azzal az állapottal, hogy éppen hol tart. Egy programból több folyamat is indulhat. Amikor a feladatkezelőt nézed, folyamatokat látsz.

### Mindenki sorra kerül: ütemezés

Ha több folyamat van, mint mag, az operációs rendszer felváltva engedi őket a processzorra, rövid [[időszelet|időszeletekre]]. Olyan gyorsan vált, hogy egyszerre futónak látszanak. A legegyszerűbb szabály a körbeforgó:

```python id=ex8 level=2
SZELET = 2
varakozok = [("mentés", 5), ("webszerver", 2), ("naplózó", 3)]

ora = 0
idovonal = []
while varakozok:
    nev, hatralevo = varakozok.pop(0)
    futott = min(SZELET, hatralevo)
    ora += futott
    idovonal.append(f"{nev} {futott}")
    if hatralevo > futott:
        varakozok.append((nev, hatralevo - futott))
    else:
        print(f"{ora}. időegység: a(z) {nev} kész")
print(" | ".join(idovonal))
```

```output for=ex8
4. időegység: a(z) webszerver kész
9. időegység: a(z) naplózó kész
10. időegység: a(z) mentés kész
mentés 2 | webszerver 2 | naplózó 2 | mentés 2 | naplózó 1 | mentés 1
```

:::explain for=ex8
- L1: Egyszerre legfeljebb ennyi ideig futhat valaki.
- L2: Folyamatok és a még szükséges idejük.
- L4: Az eltelt idő.
- L5: Ki mikor futott.
- L6: Amíg van várakozó,
- L7: a sor elején álló kapja a processzort.
- L8: Vagy a teljes szeletet, vagy amennyi még kell neki.
- L9: Telik az idő.
- L10: Feljegyezzük.
- L11: Ha nem lett kész,
- L12: a sor **végére** áll, a maradékkal.
- L13: Ha kész,
- L14: kiírjuk, mikor.
- L15: A teljes sorrend egy sorban.
:::

A webszerver a 4. időegységben végez. Ha a mentés egy darabban futna le, a 7.-ig kellene várnia. Az ütemezés a gépet nem teszi gyorsabbá, a rövid feladatokat viszont nem tartja fel a hosszú. A váltásnak ára is van: a folyamat állapotát el kell tenni, a másikét elő kell venni.

:::claim id=c-folyamat
A folyamat egy program futó példánya: a végrehajtható kód, az adatok és a végrehajtás állapota.
:::

:::claim id=c-idoszelet
Időosztásnál az operációs rendszer a folyamatokat felváltva, rövid időre engedi a processzorra. A legtöbb rendszerben egy időszelet néhány ezredmásodperc.
:::

### Mindenkinek saját memória

Mi történne, ha két program ugyanabba a rekeszbe írna? Azért nem történik meg, mert egyik sem a valódi címeket látja. A [[virtuális memória]] minden folyamatnak saját, nullától induló címteret ad. A memória egyforma [[memórialap|lapokra]] van osztva (jellemzően 4 KiB), és az operációs rendszer folyamatonként egy táblában tartja, melyik lap hol van valójában.

:::figure id=f-cimter src=cimter.svg alt="Bal oldalon az A folyamat címtere három lappal, jobb oldalon a B folyamaté két lappal, középen a fizikai memória kilenc kerettel. Az A 0. lapja az 5. keretre, 1. lapja a 2. keretre mutat, 2. lapja a lemezen van. A B 0. lapja a 7. keretre, 1. lapja a 4. keretre mutat. Ugyanaz a 0. lap a két folyamatnál két különböző keret."
Mindkét folyamatnak van 0. lapja, de ezek a memória két különböző keretében vannak. A folyamat a másik lapjait meg sem tudja nevezni. Az A 2. lapja éppen a lemezen van; ha szükség lesz rá, az operációs rendszer behozza.
:::

```python id=ex9 level=2
LAP = 4096
laptabla = {
    "A": {0: 5, 1: 2},
    "B": {0: 7, 1: 4},
}

def fizikai_cim(folyamat, cim):
    """A valódi memóriacím, vagy None, ha a lap nincs a memóriában."""
    lap = cim // LAP
    eltolas = cim % LAP
    keret = laptabla[folyamat].get(lap)
    if keret is None:
        return None
    return keret * LAP + eltolas

for folyamat, cim in [("A", 100), ("B", 100), ("A", 5000), ("A", 9000)]:
    print(f"{folyamat} folyamat, {cim:>4}. cím -> {fizikai_cim(folyamat, cim)}")
```

```output for=ex9
A folyamat,  100. cím -> 20580
B folyamat,  100. cím -> 28772
A folyamat, 5000. cím -> 9096
A folyamat, 9000. cím -> None
```

:::explain for=ex9
- L1: A lapméret bájtban, 4 KiB.
- L2: Folyamatonként külön tábla: lapszám → keret a valódi memóriában.
- L3: Az A folyamat 0. lapja az 5. keretben van, az 1. a 2.-ban.
- L4: A B folyamaté máshol.
- L5: Kész a tábla.
- L7: Ezt a számolást a valóságban a processzor végzi, minden memóriaeléréskor.
- L8: Leírás.
- L9: Melyik lapon van a cím?
- L10: Azon belül hányadik bájt?
- L11: Hol van ez a lap most?
- L12: Nincs a memóriában:
- L13: a valóságban ilyenkor laphiba keletkezik, és az operációs rendszer intézkedik.
- L14: A keret eleje, plusz a lapon belüli hely.
- L16: Négy próba. Az első kettő **ugyanaz** a cím, két folyamatban.
- L17: Különböző helyre mutatnak. A 9000. cím a 2. lapon volna, amely nincs a memóriában.
:::

Ha elfogy a memória, az operációs rendszer a régen használt lapokat a lemezre teszi, és ha kellenek, visszahozza. Ez a [[lapcsere]] (swap). Életmentő, ha ritka, és bénító, ha folyamatos: a memória 100 ns-os elérése helyére a lemezé kerül. Nézd meg újra az `ex4` kimenetét, hogy érezd, mekkora ugrás ez. Ha már ott sincs hely, a rendszer elutasítja az új kéréseket, vagy leállít egy folyamatot.

### Kérni kell: rendszerhívás

Egy szokásos program nem nyúlhat közvetlenül a lemezhez vagy a hálózati kártyához. Megkéri az operációs rendszert, és ez a [[rendszerhívás]]. Amikor a Python `print` sora megjelenik, vagy a [20. fejezetben](chapter:P8) fájlt olvasol majd, a háttérben ilyen kérés megy. Így tudja a rendszer ellenőrizni a jogosultságot, és így nem tudja egy hibás program elrontani a többit.

:::concept id=fo-operacios-rendszer title="Folyamat, címtér, rendszerhívás"
**Milyen problémát old meg?** Sok program osztozik egy gépen. Valakinek el kell döntenie, ki mikor fut, melyik memória kié, és ki férhet a fájlokhoz, úgy, hogy egy hibás program ne rántsa magával a többit.

**Hogyan működik?** Minden futó program külön folyamat, saját virtuális címtérrel. Az ütemező időszeleteket oszt. A hardverhez csak az operációs rendszer magja (kernel) fér hozzá; a folyamat rendszerhívással kér, a kernel ellenőrzi, és elvégzi helyette.

**Mire használjuk?** Hibakeresésnél ez a térkép: *melyik folyamat* eszi a memóriát, *mire vár* (processzorra, lemezre, hálózatra), *kinek a nevében* fut, ezért mihez van joga. A konténerek ([99. fejezet](chapter:O8a)) is ugyanezekre az eszközökre épülnek.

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

```python id=ex10 level=2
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
- L1: Ami itt van, az áram nélkül is megmarad.
- L2: Az operációs rendszer írási gyorsítótára.
- L4: Az írás, ahogy a program látja.
- L5: Leírás.
- L6: Azonnal kész, mert a lemezhez nem nyúl.
- L8: A valódi kiírás.
- L9: Leírás.
- L10: A lemez megkap mindent, ami addig összegyűlt.
- L12: Első rendelés,
- L13: és rögtön kiírjuk.
- L14: Második rendelés, kiürítés nélkül.
- L15: A program szempontjából mindkettő megvan.
- L17: Áramszünet: a memória elvész, újrainduláskor csak a lemez tartalma tér vissza.
- L18: A második rendelés eltűnt, pedig a program sikeresnek hitte.
:::

Az adatbázisok ezért külön megkérik a rendszert, hogy a fontos írást azonnal vigye ki, és csak utána mondják, hogy a művelet kész. Ezért lassabb egy adatbázisba írni, mint egy szótárba, és ezért nem szabad a pendrive-ot leválasztás nélkül kihúzni.

:::claim id=c-fsync
Az `fsync` a fájl minden módosított, memóriában lévő adatát a lemezre írja, hogy az összeomlás vagy újraindítás után is visszaolvasható legyen; a hívás addig vár, amíg az eszköz jelzi, hogy az átvitel kész.
:::

### Egy fájl több helyet foglal, mint a tartalma

A lemez helyét blokkokban osztják ki, és egy blokk egy fájlé. A Windows fájlrendszerénél ez alapesetben 4 KiB. Sok apró fájlnál a különbség nagyobb lehet, mint maga az adat:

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
- L1: A felfelé kerekítéshez kell.
- L3: Egy blokk mérete.
- L5: Mennyi helyet vesz el egy ekkora fájl?
- L6: Leírás.
- L7: Hány blokk kell? Felfelé kerekítünk, mert megkezdett blokk is egész blokk.
- L9: Sok kicsi, egy nagy, és két eset a határon.
- L10: A hasznos adat,
- L11: és amennyit a lemezből elvesz.
- L12: Ezer apró fájl negyvenszer annyi helyet foglal, mint a tartalma. Egyetlen fájlban ugyanez alig veszít. A 4097. bájt pedig egy új blokkot nyit.
:::

*(egyszerűsítés)* A fájlrendszerek a legkisebb fájlokat néha a nyilvántartásukban tárolják, és van tömörítés is, ezért a valódi érték eltérhet. A Windows a fájl tulajdonságlapján mindkét számot mutatja: „Méret” és „Méret a lemezen”.

:::claim id=c-blokk
Az NTFS alapértelmezett foglalási egysége (cluster) 4 KB.
:::

:::concept id=fo-tartos title="Memória és háttértár"
**Milyen problémát old meg?** A gyors tároló felejt, a tartós tároló lassú. A programnak mindkettő kell, és tudnia kell, melyik adata hol van.

**Hogyan működik?** A folyamat a memóriában dolgozik. A fájlba írt adat előbb az operációs rendszer írási gyorsítótárába kerül, onnan később a lemezre; az azonnali kiírást külön kérni kell. A lemezen a hely blokkokból áll, ezért a foglalt méret a blokkméret többszöröse.

**Mire használjuk?** Annak eldöntésére, mit kell menteni és milyen gyakran; mentési stratégiánál; annak megértésére, miért fogy el a hely sok apró fájltól.

**Mire figyelj?** A „sikeres írás” nem jelenti, hogy az adat túlél egy áramszünetet. A „mentve” felirat és a mentés pedig külön dolog: ha ugyanazon a lemezen van a másolat, a lemezzel együtt vész el.
:::

## A gyakorlatban

:::practice id=pr-lassu kind=sysadmin
**„Lassú a szerver.”** A bejelentés sosem mondja meg, mi lassú. A rendszer viszont megmondja, mire várnak a folyamatok. A Linux `vmstat` parancsa például ezeket írja ki: hány folyamat vár processzorra (`r`), mennyi memória jön vissza a lemezről és kerül ki oda (`si`, `so`), a processzor idejének hány százaléka munka (`us`, `sy`), és hány százaléka lemezre várás (`wa`). Négy mérésből négy különböző diagnózis lesz.
:::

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
- L1: Ennyi mag van a gépben; e nélkül a várakozók száma nem értelmezhető.
- L2: Négy időpont mérése, rekordok listájában.
- L3: Sok futásra kész folyamat, a processzor tele.
- L4: Intenzív lapcsere.
- L5: Lapcsere nincs, mégis a lemezre várunk.
- L6: Szinte semmi sem történik, mégis lassúnak érzik.
- L7: Ennyi mérésünk van.
- L9: Egy mérésből egy mondat.
- L10: Leírás.
- L11: **Ezt kell először nézni.** A lapcsere lemezforgalmat okoz, ezért a `wa` is magas.
- L12: Aki csak a `wa` értéket nézi, gyorsabb lemezt venne, pedig memória kell.
- L13: Ha lapcsere nincs, a várakozás tényleg a lemezé.
- L14: Éjfélkor jellemzően a mentés.
- L15: Két feltétel együtt: tele van a processzor, **és** sorban is állnak érte.
- L16: Itt segít több mag, vagy a feladatok széthúzása.
- L17: Egyik sem: a gépet hiába bővítenéd.
- L19: Minden mérésre
- L20: egy sor.
:::

*(egyszerűsítés)* A határértékek tájékoztató számok. Éles rendszeren a szokásos értékhez hasonlíts: ami az egyik gépen baj, a másikon hétköznap.

:::claim id=c-vmstat
A `vmstat` kimenetében az `r` a futásra kész folyamatok száma, az `si` és az `so` a lemezről visszahozott és a lemezre kitett memória másodpercenként, a `wa` a lemezműveletre várással töltött idő.
:::

:::practice id=pr-mentes kind=enterprise
**Belefér a mentés az éjszakába?** Egy cég 6 TB adatot ment este tíz és reggel hat között egy másik telephelyre. A mentés az utóbbi hetekben reggel kilenckor is fut még. A javaslat: vegyünk gyorsabb hálózatot. Az adat végigmegy a forráslemezen, a hálózaton és a céllemezen, és a leglassabb szem szabja meg a sebességet. Ez a [[szűk keresztmetszet]]. Mielőtt bárki rendelne valamit, számoljuk ki, mi történik a csere **után**.
:::

```python id=ex13 level=3
ADAT_MB = 6 * 1000**2
ABLAK_ORA = 8

def mentes(lanc):
    """A leglassabb láncszem neve és a teljes idő órában."""
    szuk = min(lanc, key=lambda nev: lanc[nev])
    return szuk, ADAT_MB / lanc[szuk] / 3600

ma = {"forráslemez": 500, "hálózat": 1000 / 8, "céllemez": 200}
gyors_halozat = dict(ma)
gyors_halozat["hálózat"] = 10000 / 8
mindketto = dict(gyors_halozat)
mindketto["céllemez"] = 450

for nev, lanc in [("ma", ma), ("10 Gbit/s hálózat", gyors_halozat), ("hálózat és céllemez", mindketto)]:
    szuk, ora = mentes(lanc)
    itelet = "belefér" if ora <= ABLAK_ORA else "NEM fér bele"
    print(f"{nev:<20}{ora:>5.1f} óra, {itelet:<12} (korlát: {szuk}, {lanc[szuk]:.0f} MB/s)")
```

```output for=ex13
ma                   13.3 óra, NEM fér bele (korlát: hálózat, 125 MB/s)
10 Gbit/s hálózat     8.3 óra, NEM fér bele (korlát: céllemez, 200 MB/s)
hálózat és céllemez   3.7 óra, belefér      (korlát: céllemez, 450 MB/s)
```

:::explain for=ex13
- L1: 6 TB megabájtban, hogy a sebességekkel egy egységben legyen.
- L2: Este tíztől reggel hatig.
- L4: A lánc egy szótár: láncszem → sebesség MB/s-ban.
- L5: Leírás.
- L6: A legkisebb sebességű láncszem **neve**.
- L7: Az egész lánc ennyivel halad. Másodpercből óra.
- L9: A hálózat 1 Gbit/s, ezért osztunk nyolccal: 125 MB/s.
- L10: Másolatot módosítunk, hogy a mostani állapot megmaradjon az összehasonlításhoz.
- L11: Tízszeres hálózat.
- L12: A harmadik változat az előzőre épül,
- L13: és a céllemezt is cseréli.
- L15: Három terv egymás mellett.
- L16: A függvény mindkettőt visszaadja.
- L17: A döntéshez igen vagy nem kell.
- L18: A korlátot is kiírjuk, mert ebből derül ki, mit kellene legközelebb cserélni.
:::

A tízszer gyorsabb hálózat a mentést nem gyorsítja tízszeresére, sőt az éjszakába sem fér bele. A korlát átkerült a céllemezre. Egy szűk keresztmetszet megszüntetése után mindig van egy következő, és csak az a kérdés, elég messze van-e.

:::concept id=fo-szuk title="A szűk keresztmetszet"
**Milyen problémát old meg?** A bővítés pénzbe kerül. Ha nem azt a részt gyorsítod, amelyik visszafogja a többit, a pénz elment, a lassúság maradt.

**Hogyan működik?** Ha a munka több részen halad át, a leglassabb szabja meg a tempót. Ha pedig a részek egymás után jönnek, az összidő legnagyobb tagját érdemes csökkenteni. Mindkettőnél a mérés az első lépés, nem a tipp.

**Mire használjuk?** Lassú gépnél, lassú weboldalnál, lassú programnál egyaránt. Az öt kérdés: a processzor dolgozik, vagy vár? Ha vár, mire? Van lapcsere? Mi változna, ha ezt a részt végtelen gyorsra cserélném? Mi lesz utána a korlát?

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

:::misconception id=m-memoria-tele
**Tévhit:** Ha a memória 90%-on áll, baj van, és üríteni kell. **Valójában:** az operációs rendszer a szabad memóriát gyorsítótárnak használja, és azonnal visszaadja, ha kell. **Miért fontos:** az üres memória kárba vész. A baj jele nem a magas érték, hanem a folyamatos lapcsere.
:::

:::misconception id=m-ghz
**Tévhit:** A nagyobb órajelű processzor gyorsabb. **Valójában:** az órajel csak az ütem; az is számít, mennyi munka fér egy ütembe, és mennyit vár a processzor az adatra. **Miért fontos:** két különböző generációjú processzor GHz-ben nem hasonlítható össze.
:::

:::misconception id=m-tobb-mag
**Tévhit:** Nyolc magon a programom nyolcszor gyorsabb. **Valójában:** egy szál egy magot használ, és a szokásos Python-program egyetlen szálon fut. **Miért fontos:** ha lassú, előbb az algoritmust és a várakozást nézd meg, ne magot vegyél hozzá.
:::

:::misconception id=m-torles
**Tévhit:** Ha a program kiírta, hogy „mentve”, az adat biztonságban van. **Valójában:** lehet, hogy még csak a memóriában van, és egy áramszünetben elvész. **Miért fontos:** a fontos írásnál a tartós kiírást külön kell kérni, és a mentés egy másik eszközön legyen.
:::

## Feladatok

:::worked id=mo-arlista
**A feladat** Egy éjszakai program 10 000 rendeléshez keresi ki a termék árát. Minden rendelésnél megnyitja a merevlemezen az árlistát, a megfelelő helyre ugrik, és kiolvassa az árat. 80 másodpercig fut. A kérés: „kerüljön gyorsabb processzor a gépbe”. Jó ötlet?

**Terv** Nem tippelünk, számolunk. Mire megy el az idő? Két részből áll: a számolásból és az adatra várásból. Mindkettőt megbecsüljük a nagyságrendi táblázatból, aztán kiszámoljuk, mit hoz a kétféle javítás: a gyorsabb processzor, illetve az, hogy az 5 MB-os árlistát egyszer, egyben beolvassuk egy szótárba.

**Megvalósítás**

```python id=ex14 level=3
RENDELES = 10000
SZAMOLAS_NS = 1000
MEMORIA_NS = 100
FEJMOZGAS_NS = 8 * 1000**2
OLVASAS_NS_PER_MB = 20 * 1000**2
ARLISTA_MB = 5

def masodperc(ns):
    return ns / 1000**3

szamolas = masodperc(RENDELES * SZAMOLAS_NS)
varakozas = masodperc(RENDELES * FEJMOZGAS_NS)
print(f"Ma: számolás {szamolas:.2f} s + várakozás {varakozas:.2f} s")
print(f"Kétszer gyorsabb processzorral: {szamolas / 2 + varakozas:.3f} s")

beolvasas = masodperc(FEJMOZGAS_NS + ARLISTA_MB * OLVASAS_NS_PER_MB)
kereses = masodperc(RENDELES * MEMORIA_NS)
print(f"Egyszer beolvasva: {beolvasas:.3f} + {kereses:.3f} + {szamolas:.3f} = {beolvasas + kereses + szamolas:.3f} s")
```

```output for=ex14
Ma: számolás 0.01 s + várakozás 80.00 s
Kétszer gyorsabb processzorral: 80.005 s
Egyszer beolvasva: 0.108 + 0.001 + 0.010 = 0.119 s
```

**Ellenőrzés** Kézzel: 10 000 × 8 ms = 80 s, ez megegyezik a mért idővel, tehát a modell jól írja le a helyzetet. A számolás egy század másodperc; a gyorsabb processzor ennek a felét spórolná meg. Az átszervezés ugyanazon a gépen több mint hatszázszoros javulás. A tanulság: (1) előbb becsüld meg, hova megy az idő; (2) a sok apró, távoli kérés helyett egy nagy; (3) amit többször használsz, tartsd közel. Ugyanez a minta tér majd vissza az adatbázisoknál és az API-hívásoknál, csak ott a hálózat a lassú.
:::

:::explain for=ex14
- L1: Ennyiszer kell árat keresni.
- L2: Egy rendelés számolása ezer utasítás, tehát kb. 1000 ns. Bőkezű becslés.
- L3: Egy olvasás a memóriából,
- L4: egy ugrás a merevlemezen: 8 ms,
- L5: és egy megabájt folyamatos olvasása: 20 ms.
- L6: Az árlista mérete.
- L8: Kis átváltó, hogy ne kelljen mindenhol nullákat számolni.
- L9: Nanoszekundumból másodperc.
- L11: A tiszta számolási idő,
- L12: és amit a lemezre várunk.
- L13: Egymás mellett látszik, melyik a nagy tag.
- L14: A processzor csak a kis tagot felezi.
- L16: Egyetlen ugrás, utána folyamatos olvasás.
- L17: Innentől minden ár a memóriából jön.
- L18: A várakozás eltűnt, mert nem gyorsabban várunk, hanem kevesebbszer.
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

A példa eredménye `0 ó 6 p 16 mp`. Tipikus hibák: (1) kimarad a nyolcas szorzó, és 47 másodperc jön ki; (2) a MiB is ezres váltással számol; (3) a kerekítés a felbontás után történik, és `60 mp` is megjelenhet; (4) a perc `egesz // 60`, amely egy óra felett már 65.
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
**Az első hiba tünete:** `[2]` a `[6]` helyett. **Ok:** ugrás után a `szamlalo += 1` is lefut, ezért a program a 3. rekesznél folytatódik, és kimarad az eddigi összeg betöltése. **Javítás:** a számláló közvetlenül a betöltés után lép, mint a valódi processzorokban; az ugrás ezt írja felül.

**A második hiba tünete:** ugyanaz a hívás másodszorra `[12]`-t ad. **Ok:** a program a saját memóriájában gyűjti az összeget, és ez a lista a hívóé. A második futás nem nulláról indul, hanem a megmaradt 6-ról. **Javítás:** másolat a függvény elején.

A két hiba más-más fajta. Az elsőt egyetlen futás is megmutatja, a másodikat csak az, ha kétszer futtatod. Az operációs rendszer ugyanezért ad minden folyamatnak saját másolatot a program adataiból.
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

:::hint for=gy-szivargas level=1
A növekedésnél szomszédos méréseket kell összehasonlítani, nem csak az elsőt az utolsóval: az adatbázis utolsó mérése is nagyobb az elsőnél, mégsem szivárog. A második függvényben három szám kell: mennyi foglalt most, mennyivel nő óránként, és mennyi a méret. Melyik eset az, amikor nincs mit osztani?
:::

:::hint for=gy-szivargas level=2
Szomszédos párok: `zip(meresek, meresek[1:])`, a feltétel rájuk `all(...)`. Négy mérés között három óra telt el, ezért `len(meresek) - 1` az osztó. A `megtelik` sorrendje: előbb a 0, aztán a `None`, végül a számolás. A „meghaladja” szigorú: ha a hely pontosan `h` óra alatt telik meg, akkor `h + 1` a válasz, ezért `(meret - foglalt) // novekedes + 1`.
:::

:::solution for=gy-szivargas
Az eredmény `{'webapp': 150.0}` és 19 óra. Kézzel: foglalt most 4080 + 1250 + 60 = 5390, szabad 2802, óránként 150 fogy, 2802 / 150 = 18,68, tehát a 19. órában lépi túl.

Tipikus hibák: (1) csak az első és az utolsó mérés összevetése, amitől az ingadozó adatbázis is gyanús; (2) az osztó a mérések száma, nem az eltelt óráké; (3) kerekítés `round`-dal, ami néha egy órával korábbi választ ad; (4) nincs szivárgó, és nullával osztunk; (5) a `0` és a `None` összemosása, pedig az egyik azt jelenti, hogy most baj van, a másik azt, hogy nem lesz.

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
Az `ex2` programjában a 11. rekesz kezdőértékét 3-ról 5-re írod. Mit ír ki a program?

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

:::check id=k-wa-swap objective=o6
Egy szerveren magas a lemezre várás (`wa` 50%), és közben folyamatos a lapcsere. Mit vennél?

- [ ] Gyorsabb lemezt
  Enyhítené a tünetet, de a lemezt a memóriahiány terheli.
- [x] Több memóriát, vagy megkeresném, melyik folyamat fogyasztja
  A lapcsere megszűnésével a lemezforgalom is elmarad.
- [ ] Több magot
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

Számolj előbb kézzel, aztán írj `koltozes(darab, meret, mbit, egyben=False)` függvényt, amely más darabszámra és vonalra is megadja a két lépés idejét másodpercben, `{"lemez": …, "hálózat": …}` alakban. Az `egyben=True` az egyetlen nagy fájlt jelenti. A program írja ki a szűk keresztmetszetet is.
:::

:::solution for=v-archivum
Kézzel: a tartalom 2 000 000 × 2000 = 4 GB; a lemezen fájlonként egy blokk, 8,2 GB. A beolvasás 2 000 000 × 8 ms = 16 000 s, majdnem négy és fél óra. A hálózat 32 000 Mbit / 100 = 320 s. A szűk keresztmetszet a merevlemez fejmozgása, ezért a teljes idő kb. 4,4 óra, és a tízszer gyorsabb vonal **semmit** nem javít rajta.

```python id=ex15 level=3
import math

FEJMOZGAS_S = 0.008
FOLYAMATOS_MB_S = 50
BLOKK = 4096

def koltozes(darab, meret, mbit, egyben=False):
    """A lépések ideje másodpercben; egyszerre folynak, ezért a leghosszabb számít."""
    tartalom = darab * meret
    if egyben:
        olvasas = FEJMOZGAS_S + tartalom / (FOLYAMATOS_MB_S * 1000**2)
    else:
        olvasas = darab * FEJMOZGAS_S
    return {"lemez": olvasas, "hálózat": tartalom * 8 / (mbit * 1000**2)}

darab, meret = 2000000, 2000
foglalt = darab * math.ceil(meret / BLOKK) * BLOKK
print(f"Tartalom: {darab * meret / 1000**3:.1f} GB, a lemezen: {foglalt / 1000**3:.1f} GB")
for nev, mbit, egyben in [("ma", 100, False), ("1 Gbit/s", 1000, False), ("egy fájlban", 100, True)]:
    lepesek = koltozes(darab, meret, mbit, egyben)
    szuk = max(lepesek, key=lambda lepes: lepesek[lepes])
    print(f"{nev:<12} lemez {lepesek['lemez']:>7.0f} s, hálózat {lepesek['hálózat']:>4.0f} s -> {szuk}: {lepesek[szuk] / 60:.1f} perc")
```

```output for=ex15
Tartalom: 4.0 GB, a lemezen: 8.2 GB
ma           lemez   16000 s, hálózat  320 s -> lemez: 266.7 perc
1 Gbit/s     lemez   16000 s, hálózat   32 s -> lemez: 266.7 perc
egy fájlban  lemez      80 s, hálózat  320 s -> hálózat: 5.3 perc
```

A csomagolás után a lemez 80 másodperc, és a hálózat lesz a korlát, öt és fél perccel. **Most** már segítene a gyorsabb vonal is. A csomagoláshoz egyszer persze végig kell olvasni a fájlokat, és ez ugyanaz a 4,4 óra; ezt viszont előre, munkaidőben is el lehet végezni, a költözés napján pedig csak a gyors rész marad. Jó válasz az is, hogy a csomagot a keletkezéskor kell készíteni, nem utólag.
:::

:::explain for=ex15
- L1: Felfelé kerekítéshez.
- L3: Egy fejmozgás ideje,
- L4: a folyamatos olvasás sebessége,
- L5: és a blokkméret: a feladat adatai egy helyen.
- L7: Az `egyben` kapcsoló a javaslatod: egyetlen csomag.
- L8: Leírás.
- L9: A hasznos adat mérete bájtban.
- L10: Csomagolva
- L11: egyetlen ugrás, utána folyamatos olvasás.
- L12: Külön fájloknál
- L13: fájlonként egy ugrás; mellette maga az olvasás elhanyagolható.
- L14: A két lépés ideje, névvel. A hálózatnál jön a nyolcas szorzó.
- L16: A mostani archívum.
- L17: Fájlonként egész blokkok.
- L18: Tartalom és foglalt hely.
- L19: Három terv.
- L20: A lépések ideje az adott tervben.
- L21: Ha egyszerre folynak, a leghosszabb szabja meg az időt.
- L22: A kiírás a korlátot is megnevezi.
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
Három külön munka van: a szövegből bájtszám, a bájtszámból kiírandó sorok, és a kérdezgetés. Kezdd a középsővel, egy kézzel beírt bájtszámmal, mert azt a legkönnyebb ellenőrizni. A beolvasásnál döntsd el, mit ad vissza a függvényed, ha a sor érthetetlen. A „legnagyobb egység, amelyből legalább egy kitelik” ugyanaz a minta, mint az `ex4` példa `emberi` függvénye.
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
- Következik a [9. fejezet](chapter:F2): hogyan lesz a bitekből szám, és miért ad a `0.1 + 0.2` furcsa eredményt.
:::
