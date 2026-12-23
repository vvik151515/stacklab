---
id: K4
title: "Projektszakasz: két régi program saját repóban"
title_en: "Stage project: two earlier programs in a repository of their own"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Mielőtt egy működő programhoz nyúlsz, jellemző teszttel rögzíted, mit csinál most.", competency: software-testing, own_work: true}
  - {id: o2, text: "Egy kényelmetlen követelményt két lépésre bontasz: átalakítás változatlan viselkedéssel, aztán az új működés, külön commitban.", competency: git-github, own_work: true}
  - {id: o3, text: "Hibát úgy javítasz, hogy előbb elbukó tesztet írsz, és az előzményből bizonyítható, hogy a javítás oldotta meg.", competency: software-testing, own_work: true}
  - {id: o4, text: "Olyan állapotban adod át a repót, hogy más a leírás alapján elindítja és ellenőrzi.", competency: developer-tools, own_work: true}
terms: [jellemző teszt, követelmény, átalakítás, előkészítő átalakítás, bizonyított javítás, átadás]
exempt: {}
---

# Projektszakasz: két régi program saját repóban

Eddig mindig te döntötted el, mikor van kész egy program. A valóságban a program elkészül, működik, és három hónap múlva valaki azt mondja: *„nagyon jó, csak télen máshogy kellene”*. A kódra már alig emlékszel, a változás pedig két-három helyen is belenyúlna abba, ami most jól működik.

Ebben a fejezetben nincs új nyelvi elem, és új eszköz sem. Azt gyakorlod, hogyan kerül egymás mellé az, amit az elmúlt hét fejezetben külön tanultál: saját mappa, Git, teszt, hibakeresés, átnézés. Végignézünk egy teljes változtatást egy apró programon, aztán ugyanezt megcsinálod a **saját** két programoddal.

:::prereq chapter=D2
A [16. fejezetből](chapter:D2): teszt táblázattal, külön fájlban, és a regressziós teszt.
:::

:::prereq chapter=O7a
A [15. fejezetből](chapter:O7a): commit, `git status`, `git show`, és egy régi fájl visszahozása a `git restore --source` paranccsal.
:::

:::prereq chapter=E1a
A [17. fejezetből](chapter:E1a): előidézés, a legkisebb példa, tünet és ok.
:::

:::prereq chapter=E2a
A [18. fejezetből](chapter:E2a): a kérés követelményekre bontása, és hogy az ellenpéldának a kódtól függetlennek kell lennie.
:::

## Mielőtt hozzányúlsz

A példaprogram megmondja, melyik szobanövényt kell ma meglocsolni. Az első parancsok mindig ugyanazok: tiszta-e a mappa, mi történt eddig, és elindul-e.

```terminal id=t1 level=1 start=locsolo
> git status --short
> git log --oneline
fc7e962 Kaktusz a növények között
cf4e2a5 Leírja az indítást
4cb0e8e Megmondja, ki kér ma vizet
> Get-Content locsolas.py -Encoding utf8
"""Melyik szobanövényt kell ma meglocsolni?"""

NOVENYEK = {"fikusz": 7, "páfrány": 3, "kaktusz": 14}


def mai(utoljara, ma):
    """Akiknek ma jár víz. utoljara: név -> az utolsó locsolás napja."""
    return sorted(nev for nev, napok in NOVENYEK.items() if ma - utoljara[nev] >= napok)


def kesesek(utoljara, ma):
    """Név -> hány napja vár."""
    return {
        nev: ma - utoljara[nev] - napok
        for nev, napok in NOVENYEK.items()
        if ma - utoljara[nev] > napok
    }
> python program.py
Ma vizet kér: fikusz, páfrány
fikusz: 1 napja vár
páfrány: 1 napja vár
```

:::explain for=t1
- L1: Nincs kimenete: minden változás commitolva van. Ha volna itt valami, azt kellene először rendbe tenni.
- L2: Mi történt eddig, legfrissebb elöl.
- L6: A számoló rész. A napokat az év hányadik napjaként kapja.
- L24: Elindul. A 48. napon kettő kér vizet, és mindkettő egy napja vár.
:::

Teszt nincs. Bármit módosítasz, honnan fogod tudni, hogy a többi ugyanúgy működik? Leírás sincs, amelyből a várt értékeket vehetnéd. Ilyenkor kivételesen a **program** mondja meg őket.

:::concept id=fo-jellemzo title="Jellemző teszt"
**Milyen problémát old meg?** Régi programnál gyakran senki nem tudja már pontosan, mit kell tennie, csak azt, hogy „jól működik”. Ha megváltoztatod, észre kell venned, ha közben valami más is megváltozott.

**Hogyan működik?** A [[jellemző teszt]] azt rögzíti, amit a program **most** csinál. Kiválasztasz néhány bemenetet, lefuttatod, és a kapott eredményt írod be várt értéknek. Előtte azért megnézed, hihető-e: ha furcsát látsz, azt felírod, de most nem javítod.

**Mire használjuk?** Védőhálónak a változtatás előtt. Két-három perc, és utána minden lépés után megkérdezheted: ugyanaz maradt?

**Mire figyelj?** Ez a teszt nem azt mondja, hogy a program **jó**, csak azt, hogy nem változott. Egy benne lévő hibát is rögzít. Ezért más, mint a [18. fejezet](chapter:E2a) körkörös tesztje: ott valaki helyességet állított vele, itt a változást figyeljük.
:::

:::claim id=c-jellemzo
A jellemző teszt célja a rendszer tényleges viselkedésének rögzítése, nem annak ellenőrzése, amit szeretnénk, hogy tegyen.
:::

A bemeneteket a váltásoknál érdemes felvenni: az utolsó nap, amikor még nem kell víz, és az első, amikor már igen.

```python id=ex1 level=1
NOVENYEK = {"fikusz": 7, "páfrány": 3, "kaktusz": 14}

def mai(utoljara, ma):
    return sorted(nev for nev, napok in NOVENYEK.items() if ma - utoljara[nev] >= napok)

MIND = {"fikusz": 100, "páfrány": 100, "kaktusz": 100}
elozo = []
for ma in range(100, 120):
    most = mai(MIND, ma)
    if most != elozo:
        print(f"{ma}. nap: {most}")
    elozo = most
```

```output for=ex1
103. nap: ['páfrány']
107. nap: ['fikusz', 'páfrány']
114. nap: ['fikusz', 'kaktusz', 'páfrány']
```

:::explain for=ex1
- L1: Az időközök napokban.
- L3-4: A vizsgált függvény, változtatás nélkül: azokat a növényeket adja vissza, amelyeknél eltelt az időköz.
- L6-7: Mindhármat a 100. napon locsoltuk. Az `elozo` az előző nap eredményét őrzi, eleinte üres.
- L8-9: Húsz napot végigjátszunk, és minden napra megkérdezzük a függvényt.
- L10-12: Csak akkor írunk ki valamit, ha az eredmény **változott**. Ezek a váltások a függvény határai, és éppen ezekre érdemes jellemző tesztet írni.
:::

Három váltás van, tehát ezekből és az előttük lévő napokból lesz a teszt. Új fájlba kerül, és **önálló commitként** megy be. A program ebben a commitban egyetlen betűt sem változik.

```terminal id=t2 level=1 start=locsolo_teszt
> Get-Content teszt_locsolas.py -Encoding utf8
from locsolas import kesesek, mai

ESETEK = [
    (100, 102, [], {}),
    (100, 103, ["páfrány"], {}),
    (100, 106, ["páfrány"], {"páfrány": 3}),
    (100, 107, ["fikusz", "páfrány"], {"páfrány": 4}),
    (100, 113, ["fikusz", "páfrány"], {"fikusz": 6, "páfrány": 10}),
    (100, 114, ["fikusz", "kaktusz", "páfrány"], {"fikusz": 7, "páfrány": 11}),
]

for nap, ma, vart_mai, vart_keses in ESETEK:
    utoljara = {"fikusz": nap, "páfrány": nap, "kaktusz": nap}
    kapott = mai(utoljara, ma)
    assert kapott == vart_mai, f"{nap} -> {ma}: {vart_mai} kellene, de {kapott} lett"
    kapott = kesesek(utoljara, ma)
    assert kapott == vart_keses, f"{nap} -> {ma}: {vart_keses} kellene, de {kapott} lett"
print("rendben")
> python teszt_locsolas.py
rendben
> git show --stat --format=%s HEAD
Jellemző teszt a mostani működéshez

 teszt_locsolas.py | 18 ++++++++++++++++++
 1 file changed, 18 insertions(+)
```

:::explain for=t2
- L1: Egy sor: mikor locsoltunk utoljára, melyik nap van ma, és a két függvény mostani eredménye.
- L20: Lefut, mert a várt értékek a programból valók.
- L22: Egyetlen új fájl. A `locsolas.py` nincs a listában.
:::

:::exercise id=pb-rogzit objective="o1" kind=program ladder=try check=pb_rogzit
**Rögzítés és összevetés.** Írj két függvényt. A `rogzit(f, bemenetek)` minden bemenethez elmenti a függvény mostani eredményét: `(bemenet, eredmény)` párok listája. Az `elteresek(f, rogzitett)` megmondja, mi változott azóta: `(bemenet, régi, új)` hármasok listája, csak az eltérőkről.
:::

```python starter=pb-rogzit
def rogzit(f, bemenetek):
    return []


def elteresek(f, rogzitett):
    return []


regi = lambda szal: szal * 500
uj = lambda szal: szal * 500 if szal < 10 else szal * 450
print(elteresek(uj, rogzit(regi, [0, 1, 9, 10, 11])))
```

```python solves=pb-rogzit
def rogzit(f, bemenetek):
    return [(bemenet, f(bemenet)) for bemenet in bemenetek]


def elteresek(f, rogzitett):
    return [(bemenet, regi, f(bemenet)) for bemenet, regi in rogzitett if f(bemenet) != regi]


regi = lambda szal: szal * 500
uj = lambda szal: szal * 500 if szal < 10 else szal * 450
print(elteresek(uj, rogzit(regi, [0, 1, 9, 10, 11])))
```

:::hint for=pb-rogzit level=1
A rögzítés a **régi** függvénnyel készül, az összevetés az újjal. A második függvénynek a régire már nincs szüksége: az eredményei ott vannak a párokban.
:::

:::solution for=pb-rogzit
A kiírt két sor (a 10 és a 11 szál) pontosan a kedvezmény határa.

Ha a változtatás szándékos volt, az eltérések listáját kell elolvasni: **csak** az van benne, amit a követelmény kért? A 9 szál hiánya itt legalább olyan fontos, mint a 10 jelenléte.
:::

## Egy követelmény, amely nem fér bele

A kérés: *„Decemberben, januárban és februárban a növényeknek feleannyi víz kell: az időköz legyen kétszer akkora.”* Egyszerű mondat. A program viszont egy növényhez egyetlen számot tárol, és ezt a számot két külön függvény is közvetlenül olvassa.

:::concept id=fo-kovetelmeny title="Mi nem fér bele?"
**Milyen problémát old meg?** A [[követelmény]] mondatából nem látszik, mekkora munka. A „legyen piros a gomb” és a „legyen kétszer akkora télen” egyforma hosszú.

**Hogyan működik?** Tedd fel a kérdést: a program melyik **feltételezését** töri meg? Itt ezt: *az időköz csak a növénytől függ*. Utána keresd meg az összes helyet, ahol a kód erre a feltételezésre épít. Ha egy hely van, írd át. Ha több, akkor a változás még nem fér bele: előbb helyet kell csinálni neki.

**Mire használjuk?** Becsléshez és tervezéshez. És a határok tisztázásához: melyik nap az első téli nap? Mi legyen, ha valakit novemberben locsoltunk, és december van?

**Mire figyelj?** A csábító megoldás az, hogy mindkét függvénybe bemásolod ugyanazt az `if` ágat. Működni fog. A következő kérésnél már három helyen kell módosítani, és az egyik ki fog maradni.
:::

A helyet az [[átalakítás]] csinálja meg. Az időköz kiszámolása saját függvénybe kerül, amely egyelőre ugyanazt adja, mint eddig. A programnak ettől a **viselkedése nem változik**, tehát a jellemző tesztnek módosítás nélkül át kell mennie.

```python id=ex2 level=2
NOVENYEK = {"fikusz": 7, "páfrány": 3, "kaktusz": 14}

def regi_mai(utoljara, ma):
    return sorted(nev for nev, napok in NOVENYEK.items() if ma - utoljara[nev] >= napok)

def idokoz(nev, ma):
    return NOVENYEK[nev]

def mai(utoljara, ma):
    return sorted(nev for nev in NOVENYEK if ma - utoljara[nev] >= idokoz(nev, ma))

elter = 0
for utolso in range(1, 366):
    for ma in range(utolso, 366):
        mikor = {"fikusz": utolso, "páfrány": utolso, "kaktusz": utolso}
        elter += regi_mai(mikor, ma) != mai(mikor, ma)
print("eltérés:", elter)
```

```output for=ex2
eltérés: 0
```

:::explain for=ex2
- L1: A tárolt adat nem változik.
- L3-4: A régi változat az összehasonlításhoz marad meg. Közvetlenül a szótárból olvassa a számot.
- L6-7: Az új, közös hely, ahol az időköz eldől. Egyelőre a régi választ adja, a `ma` paramétert még nem használja: azt a téli szabály fogja.
- L9-10: Az új változat az időközt már a függvénytől kérdezi. Minden más ugyanaz.
- L12-15: Végigmegyünk az év minden napján, mintha akkor locsoltunk volna utoljára, és minden későbbi napon, mintha az lenne a mai.
- L16: Az összehasonlítás `True` vagy `False`; összeadva 1 vagy 0, tehát az eltéréseket számoljuk.
- L17: A mintegy 67 ezer helyzetben egyszer sem tér el. Ez a bizonyíték arra, hogy az átalakítás tényleg csak átalakítás volt.
:::

:::concept id=fo-elokeszito title="Előkészítő átalakítás"
**Milyen problémát old meg?** Ha egyszerre rendezed át a kódot és teszel bele újat, egy elbukó tesztnél nem tudod, melyik volt az oka.

**Hogyan működik?** Az [[előkészítő átalakítás]] úgy rendezi át a kódot, hogy az új működés utána egyetlen helyen elférjen. Első commit: más szerkezet, **ugyanaz** a viselkedés, a teszt egy betűt sem változik. Második commit: új viselkedés, új tesztesetek, minimális kód. Kent Beck tömör összefoglalása: *tedd könnyűvé a változást, aztán végezd el a könnyű változást*.

**Mire használjuk?** Minden követelménynél, amely több helyet érintene. Az átnézőnek is könnyebb: az egyik commitnál azt kérdezi, *tényleg ugyanaz maradt-e*, a másiknál azt, *jó-e az új*.

**Mire figyelj?** Csak annyi helyet csinálj, amennyi a **mostani** kéréshez kell. A „hátha egyszer kell még” miatt épített rugalmasság többnyire sosem kell, viszont mindenkinek el kell olvasnia.
:::

:::claim id=c-konnyu
Kent Beck tanácsa: előbb tedd könnyűvé a változást, aztán végezd el a könnyű változást.
:::

:::claim id=c-atalakitas
Az átalakítás a meglévő kód belső szerkezetét változtatja meg, a külső viselkedését nem.
:::

:::claim id=c-kulon
Az átalakítást általában érdemes külön változtatásként beküldeni, nem az új funkcióval vagy a hibajavítással együtt.
:::

```terminal id=t3 level=2 start=locsolo_atalakitas
> git show --format=%s HEAD
Átalakítás: az időköz egy helyen dől el

diff --git a/locsolas.py b/locsolas.py
index 446f865..42c4ee1 100644
--- a/locsolas.py
+++ b/locsolas.py
@@ -3,15 +3,20 @@
 NOVENYEK = {"fikusz": 7, "páfrány": 3, "kaktusz": 14}


+def idokoz(nev, ma):
+    """Hány naponta kell víz; ma: az év hányadik napja."""
+    return NOVENYEK[nev]
+
+
 def mai(utoljara, ma):
     """Akiknek ma jár víz. utoljara: név -> az utolsó locsolás napja."""
-    return sorted(nev for nev, napok in NOVENYEK.items() if ma - utoljara[nev] >= napok)
+    return sorted(nev for nev in NOVENYEK if ma - utoljara[nev] >= idokoz(nev, ma))


 def kesesek(utoljara, ma):
     """Név -> hány napja vár."""
     return {
-        nev: ma - utoljara[nev] - napok
-        for nev, napok in NOVENYEK.items()
-        if ma - utoljara[nev] > napok
+        nev: ma - utoljara[nev] - idokoz(nev, ma)
+        for nev in NOVENYEK
+        if ma - utoljara[nev] > idokoz(nev, ma)
     }
> python teszt_locsolas.py
rendben
```

:::explain for=t3
- L1: Az átalakítás commitja. Csak a `locsolas.py` szerepel benne, a teszt nem.
- L33: Ugyanaz a teszt, ugyanaz az eredmény.
:::

:::exercise id=pb-idokoz objective="o2" kind=program ladder=try check=pb_idokoz
**Csinálj helyet!** Egy szerszámkölcsönző napi 400 forintot kér, és ez a szám két függvényben is szerepel. Hamarosan a napi díj a napok számától fog függni. Ezt még **ne** írd meg! Csak készítsd elő: legyen egy `napidij(napok)` függvény, amely most mindig 400-at ad, és a másik kettő ezt használja. Kívülről semmi nem változhat.
:::

```python starter=pb-idokoz
def dij(napok):
    return napok * 400


def ajanlat(napok):
    return f"{napok} nap: {napok * 400} Ft"


print(dij(3), "|", ajanlat(3))
```

```python solves=pb-idokoz
def napidij(napok):
    return 400


def dij(napok):
    return napok * napidij(napok)


def ajanlat(napok):
    return f"{napok} nap: {dij(napok)} Ft"


print(dij(3), "|", ajanlat(3))
```

:::hint for=pb-idokoz level=1
Az `ajanlat` ugyanazt a szorzást végzi, mint a `dij`. Elég, ha a kettő közül az egyik ismeri a napi díjat.
:::

:::solution for=pb-idokoz
Az ellenőrzés a `napidij` függvényedet kicserélte egy másikra, és megnézte, mindkét függvény észreveszi-e. Ez a próba jól használható a saját kódodon is: **egy** helyen módosítok; mindenhol megváltozik?

Az `ajanlat` a `dij` függvényt hívja, nem a szorzást ismétli. Így a későbbi szabályok (kedvezmény, felső határ) is maguktól megjelennek az ajánlatban.
:::

## Az új működés: előbb a teszt

Most jön a tél. Az új esetek kerülnek be **először**, a követelményből számolva, nem a programból. A teszt elbukik, és ez jó hír: azt bizonyítja, hogy az új eset tényleg olyat kérdez, amit a program még nem tud.

```terminal id=t4 level=2 start=locsolo_teli_teszt
> git diff
diff --git a/teszt_locsolas.py b/teszt_locsolas.py
index 74c989f..85b4c37 100644
--- a/teszt_locsolas.py
+++ b/teszt_locsolas.py
@@ -7,6 +7,10 @@ ESETEK = [
     (100, 107, ["fikusz", "páfrány"], {"páfrány": 4}),
     (100, 113, ["fikusz", "páfrány"], {"fikusz": 6, "páfrány": 10}),
     (100, 114, ["fikusz", "kaktusz", "páfrány"], {"fikusz": 7, "páfrány": 11}),
+    (10, 15, [], {}),
+    (10, 16, ["páfrány"], {}),
+    (56, 59, [], {}),
+    (57, 60, ["páfrány"], {}),
 ]

 for nap, ma, vart_mai, vart_keses in ESETEK:
> python teszt_locsolas.py
Traceback (most recent call last):
  File "…\tanulas\teszt_locsolas.py", line 19, in <module>
    assert kapott == vart_mai, f"{nap} -> {ma}: {vart_mai} kellene, de {kapott} lett"
           ^^^^^^^^^^^^^^^^^^
AssertionError: 10 -> 15: [] kellene, de ['páfrány'] lett
```

:::explain for=t4
- L1: Négy új sor. A páfrány időköze 3 nap, télen 6: az 5. napon még nem kell víz, a 6. napon már igen. Az utolsó kettő a váltás: az 59. nap még tél, a 60. már nem.
- L17: Elbukik az első új eseten. A régiek átmentek, különben meg sem érkezett volna idáig.
:::

Utána a program. A változás most már egyetlen függvényt érint:

```terminal id=t5 level=2 start=locsolo_tel
> git show --format=%s HEAD -- locsolas.py
Télen kétszer akkora az időköz

diff --git a/locsolas.py b/locsolas.py
index 42c4ee1..9c94ad5 100644
--- a/locsolas.py
+++ b/locsolas.py
@@ -5,7 +5,8 @@ NOVENYEK = {"fikusz": 7, "páfrány": 3, "kaktusz": 14}

 def idokoz(nev, ma):
     """Hány naponta kell víz; ma: az év hányadik napja."""
-    return NOVENYEK[nev]
+    tel = ma <= 59 or ma >= 335
+    return NOVENYEK[nev] * 2 if tel else NOVENYEK[nev]


 def mai(utoljara, ma):
> python teszt_locsolas.py
rendben
> git log --oneline
5897b33 Télen kétszer akkora az időköz
bbaa6a7 Átalakítás: az időköz egy helyen dől el
666f20c Jellemző teszt a mostani működéshez
fc7e962 Kaktusz a növények között
cf4e2a5 Leírja az indítást
4cb0e8e Megmondja, ki kér ma vizet
```

:::explain for=t5
- L1: Ennyi az új működés. A `mai` és a `kesesek` hozzá sem nyúlva követi, mert mindkettő az `idokoz` függvényt kérdezi. A 335. nap december 1.
- L18: A régi és az új esetek együtt.
- L20: Az előzmény elmeséli a munkát: védőháló, hely, új működés.
:::

:::figure id=f-lepesek src=lepesek.svg alt="Négy commit egymás után: jellemző teszt, átalakítás, új működés, javítás. Alattuk két sor. A program viselkedése: az első kettőnél ugyanaz, a harmadiknál új, a negyediknél javított. A teszt: az elsőnél létrejön, a másodiknál változatlan, a harmadiknál és a negyediknél új esetet kap, amely előbb elbukik."
Minden commit egy kérdésre felel. Ha egy oszlopban a viselkedés és a szerkezet egyszerre változna, nem lehetne egyenként ellenőrizni.
:::

## Hibajavítás bizonyítékkal

Januárban jön a bejelentés: *„Karácsony előtt locsoltam utoljára, a program mégsem kér senkinek vizet.”* A legkisebb példa: `utoljara` 340, `ma` 10. A különbség −330, és ez semmilyen időköznél nem nagyobb. Az ok: az év napjai januárban újrakezdődnek.

:::concept id=fo-bizonyitott title="Bizonyított javítás"
**Milyen problémát old meg?** „Kijavítottam, nálam már jó.” Honnan tudod, hogy a javítás oldotta meg, és nem egyszerűen más adatot próbáltál ki?

**Hogyan működik?** A [[bizonyított javítás]] egyetlen commit: benne van a javítás és az a teszteset, amely nélküle elbukik. Bárki, bármikor ellenőrizheti két futtatással. Az új teszt a **régi** programmal elbukik, az új programmal lefut. A Git mindkét változatot megőrzi, ezért a bizonyíték évek múlva is előállítható.

**Mire használjuk?** Minden hibajavításnál. A StackLab saját fejlesztésében is ez a szabály: javítás csak olyan teszttel kerülhet be, amely az előző változaton elbukik.

**Mire figyelj?** Ha az új teszt a régi programmal is átmegy, akkor nem ezt a hibát fogja meg. Ilyenkor nem a javítás kész, hanem az előidézés hibás.
:::

Az új eset bekerül a tesztbe, elbukik, jön a javítás, aztán a kettő **együtt** egy commitba. A próba visszafelé így néz ki:

```terminal id=t6 level=3 start=locsolo_javitva
> git show --stat --format=%s HEAD
Javítás: év elején is jól számolja az eltelt napokat

 locsolas.py       | 11 ++++++++---
 teszt_locsolas.py |  1 +
 2 files changed, 9 insertions(+), 3 deletions(-)
> git restore --source=HEAD~1 locsolas.py
> python teszt_locsolas.py
Traceback (most recent call last):
  File "…\tanulas\teszt_locsolas.py", line 20, in <module>
    assert kapott == vart_mai, f"{nap} -> {ma}: {vart_mai} kellene, de {kapott} lett"
           ^^^^^^^^^^^^^^^^^^
AssertionError: 340 -> 10: ['fikusz', 'kaktusz', 'páfrány'] kellene, de [] lett
> git restore locsolas.py
> python teszt_locsolas.py
rendben
> git show --format= HEAD -- locsolas.py
diff --git a/locsolas.py b/locsolas.py
index 9c94ad5..002eb87 100644
--- a/locsolas.py
+++ b/locsolas.py
@@ -9,15 +9,20 @@ def idokoz(nev, ma):
     return NOVENYEK[nev] * 2 if tel else NOVENYEK[nev]


+def eltelt(utolso, ma):
+    """Hány nap telt el; az év végén újrakezdődik a számozás."""
+    return (ma - utolso) % 365
+
+
 def mai(utoljara, ma):
     """Akiknek ma jár víz. utoljara: név -> az utolsó locsolás napja."""
-    return sorted(nev for nev in NOVENYEK if ma - utoljara[nev] >= idokoz(nev, ma))
+    return sorted(nev for nev in NOVENYEK if eltelt(utoljara[nev], ma) >= idokoz(nev, ma))


 def kesesek(utoljara, ma):
     """Név -> hány napja vár."""
     return {
-        nev: ma - utoljara[nev] - idokoz(nev, ma)
+        nev: eltelt(utoljara[nev], ma) - idokoz(nev, ma)
         for nev in NOVENYEK
-        if ma - utoljara[nev] > idokoz(nev, ma)
+        if eltelt(utoljara[nev], ma) > idokoz(nev, ma)
     }
```

:::explain for=t6
- L1: Két fájl együtt: a program és a teszt.
- L7: A program a javítás **előtti** állapotba kerül, a teszt marad az új.
- L8: Elbukik. Ez a bizonyíték első fele.
- L14: A program vissza a legutóbbi commit szerint.
- L15: Lefut: ez a második fele.
- L17: Maga a javítás: az eltelt napok száma is saját függvényt kapott, és a `% 365` az évváltáson is jó számot ad: (10 − 340) maradéka 35.
:::

Szökőévben egy nap eltérés marad. A megoldás a dátumok használata volna, amelyekkel későbbi fejezetben dolgozol; addig ez egy ismert korlát, és a README-ben a helye.

:::claim id=c-tesztegyutt
A logikát hozzáadó vagy módosító változtatáshoz új vagy frissített teszt tartozik, ugyanabban a változtatásban.
:::

:::exercise id=pb-bizonyit objective="o3" kind=program ladder=try check=pb_bizonyit
**Bizonyíték vagy sem?** Írj egy `bizonyit(teszt, regi, uj)` függvényt. A `teszt(f)` egy függvényt kap, és `True` értéket ad, ha az átmegy. A `regi` a javítás előtti, az `uj` a javított függvény. Az eredmény:

- `"a teszt nem fogja meg a hibát"`, ha a régi is átmegy rajta;
- `"a javítás nem jó"`, ha a régi elbukik, de az új is;
- `"bizonyított"`, ha a régi elbukik, az új átmegy.
:::

```python starter=pb-bizonyit
def bizonyit(teszt, regi, uj):
    return "bizonyított"


regi = lambda utolso, ma: ma - utolso
uj = lambda utolso, ma: (ma - utolso) % 365
print(bizonyit(lambda f: f(100, 107) == 7, regi, uj))
print(bizonyit(lambda f: f(340, 10) == 35, regi, uj))
```

```python solves=pb-bizonyit
def bizonyit(teszt, regi, uj):
    if teszt(regi):
        return "a teszt nem fogja meg a hibát"
    if not teszt(uj):
        return "a javítás nem jó"
    return "bizonyított"


regi = lambda utolso, ma: ma - utolso
uj = lambda utolso, ma: (ma - utolso) % 365
print(bizonyit(lambda f: f(100, 107) == 7, regi, uj))
print(bizonyit(lambda f: f(340, 10) == 35, regi, uj))
```

:::hint for=pb-bizonyit level=1
Előbb a régit futtasd. Ha az átmegy, az új eredménye már nem érdekes.
:::

:::solution for=pb-bizonyit
Az első próba nem bizonyít semmit: a 100. és a 107. nap között nincs évváltás, ezért a régi változat is jó rajta.

Ez a leggyakoribb hiba javításkor: jó teszt, csak nem **erről** a hibáról. A bejelentés adataiból induljon az új eset.
:::

## Átadás

A munka akkor van kész, amikor nélküled is működik. Az a kérdés, hogy valaki, aki most látja először a mappát, el tudja-e indítani, és meg tud-e győződni róla, hogy jó.

```terminal id=t7 level=3 start=locsolo_atadas
> git status --short
> Get-Content README.md -Encoding utf8
# Locsoló

Megmondja, melyik szobanövény kér ma vizet. Télen (december 1. és
február 28. között) kétszer akkora időközzel számol.

    python program.py

Az utolsó locsolások a `program.py` elején vannak, az év hányadik
napjaként. A tesztek:

    python teszt_locsolas.py

Ismert korlát: szökőévben február 28. után egy napot téved.
> python program.py
Ma vizet kér: senki
> python teszt_locsolas.py
rendben
```

:::explain for=t7
- L1: Tiszta. Ami a gépeden működik, az van a repóban is.
- L2: Mit csinál, hogyan indul, hogyan ellenőrizhető, és mit nem tud.
- L16: Az első parancs **a README-ből másolva**. Február van, télen hosszabb az időköz, ezért ma senki nem kér vizet.
- L18: A második parancs, szintén a README-ből.
:::

:::concept id=fo-atadas title="Átadható repó"
**Milyen problémát old meg?** Egy program értéke elvész, ha csak a szerzője tudja elindítani. Fél év múlva ráadásul te is idegen leszel benne.

**Hogyan működik?** Az [[átadás]] előtt négy dolgot nézz meg. A `git status` üres. A README elmondja, mire való, hogyan indul, hogyan futnak a tesztek, és mit nem tud. Minden parancsa működik, ha **kimásolod és lefuttatod**. Nincs benne jelszó, személyes adat vagy gépedhez kötött útvonal.

**Mire használjuk?** Mielőtt másnak odaadod, és mielőtt hónapokra félreteszed. Három perc, és ezt a három percet a következő megnyitáskor mind visszakapod.

**Mire figyelj?** Ne emlékezetből ellenőrizd. A szerző fejben mindig hozzáteszi azt, ami a leírásból hiányzik. Másold át a mappát máshová, és ott csak azt tedd, amit a README mond.
:::

:::claim id=c-readme
A README jellemzően azt írja le, mit csinál a projekt, miért hasznos, és hogyan lehet elkezdeni használni.
:::

## A gyakorlatban

:::practice id=pr-kapu kind=enterprise
**Egy átalakítás, amelyből új kód is lett.** A StackLab előzményeit átnéző ellenőrzés egyre lassabb lett, mert minden bejegyzéshez külön Git-folyamatot indított: 862 bejegyzésnél 148,5 másodpercig tartott. A cél nem új működés volt, hanem **ugyanaz**, gyorsabban. Először ezért nem a kód változott, hanem kiderült, mi az, aminek azonosnak kell maradnia: a talált esetek listája. A régi és az új változat ugyanazt az előzményt vizsgálta, és a két listának egyeznie kellett. Az új 0,6 másodperc alatt végzett. Ha az eredmény nem egyezett volna, a sebesség mit sem ér.
:::

:::practice id=pr-pentek kind=sysadmin
**„Csak egy sor.”** Pénteken egy mentőszkriptben át kellett írni a célmappát. Ha már ott jártak, átneveztek két változót, és rendbe tették a behúzást is. Hétfőre nem volt mentés: az egyik régi név a szkript végén maradt. A visszaállítással a jó célmappa is elveszett, mert minden egyetlen commitban volt. Két külön commitnál az átnevezést egyedül lehetett volna visszavonni. A tanulság nem az, hogy ne nyúlj a kódhoz, hanem az, hogy egyszerre egyféleképpen nyúlj hozzá.
:::

### Melyiket mikor?

:::alternatives id=alt-valtozas
| Helyzet | Mit tegyél | Mit ne |
| --- | --- | --- |
| egy helyen elfér a kérés | teszteset, változtatás, commit | nem kell hozzá átalakítás |
| két-három helyet érint | jellemző teszt, átalakítás, aztán az új működés | másolt `if` ágak |
| a kód érthetetlen, teszt nincs | jellemző teszt a széleken, kis átalakítások | nagy átírás védőháló nélkül |
| olcsóbb újraírni | a jellemző teszt az új változat ellenőrzője | a régi törlése, amíg az új nem egyezik |
| nem tudod, mit kér | visszakérdezel egy konkrét példával | megírod mindkét értelmezést |
:::

:::misconception id=m-ujrairom
**Tévhit:** A régi kód csúnya, gyorsabb nulláról újraírni. **Valójában:** a csúnya sorok egy része valódi eseteket kezel, amelyekről már senki nem beszél. **Miért fontos:** ezek az újraírásnál sorra visszajönnek hibaként. Jellemző teszttel előbb megtudod, mik ezek.
:::

:::misconception id=m-kesobb
**Tévhit:** A tesztet megírom a végén, ha már jó. **Valójában:** a végén írt teszt azt rögzíti, ami lett, és nem derül ki belőle, elbukott volna-e a hibás változaton. **Miért fontos:** a sorrend adja a bizonyítékot, nem a teszt puszta léte.
:::

## Feladatok

:::worked id=mo-jatek
**A feladat** Egy társasjátékos program a pontokból egy győztest hirdet: `kozlemeny({"Anna": 12, "Béla": 9})` → `Győztes: Anna`. Új követelmény: *„Holtversenynél minden győztest írjon ki, ábécérendben: Győztesek: Anna, Béla.”*

**Terv** (1) Melyik feltételezés törik meg? *Pontosan egy győztes van.* (2) Rögzítem a mostani viselkedést, a holtversenyt is. (3) Átalakítás: a győztes keresése külön függvénybe, amely már **listát** ad, de még egyetlen névvel. (4) Új működés: a lista több nevet is tartalmazhat. (5) Megnézem, mely rögzített sorok változtak: csak a holtverseny változhat.

**Megvalósítás** A három változat egymás mellett, hogy össze lehessen vetni őket; a repóban ez három commit volna:

```python id=ex3 level=3
def regi(pontok):
    return "Győztes: " + max(pontok, key=lambda nev: pontok[nev])

def gyoztesek_1(pontok):
    return [max(pontok, key=lambda nev: pontok[nev])]

def gyoztesek_2(pontok):
    legtobb = max(pontok.values())
    return sorted(nev for nev, pont in pontok.items() if pont == legtobb)

def kozlemeny(pontok, gyoztesek):
    nevek = gyoztesek(pontok)
    if len(nevek) == 1:
        return "Győztes: " + nevek[0]
    return "Győztesek: " + ", ".join(nevek)

HELYZETEK = [{"Anna": 12, "Béla": 9}, {"Béla": 7}, {"Cili": 5, "Anna": 5, "Béla": 3}]
rogzitett = [regi(pontok) for pontok in HELYZETEK]
for nev, gyoztesek in [("átalakítás", gyoztesek_1), ("új működés", gyoztesek_2)]:
    most = [kozlemeny(pontok, gyoztesek) for pontok in HELYZETEK]
    print(nev, [(a, b) for a, b in zip(rogzitett, most) if a != b])
```

```output for=ex3
átalakítás []
új működés [('Győztes: Cili', 'Győztesek: Anna, Cili')]
```

**Ellenőrzés** Az átalakítás után nincs eltérés. Az új működésnél pontosan egy van, és az a holtverseny, amelyet a követelmény kért. A jellemző teszt ezen egyetlen sorát **szándékosan** át kell írni, ugyanabban a commitban, amely az új működést hozza. Ha másik sor is változott volna, az hiba.
:::

:::explain for=ex3
- L1-2: A mostani változat egyetlen nevet választ; holtversenynél az elsőt.
- L4-5: Az első lépés ugyanezt a nevet adja, csak listában. A viselkedés még nem változik, a szerkezet már igen.
- L7-9: A második lépés az új működés: mindenki győztes, akinek a legtöbb pontja van.
- L11-12: A közlemény paraméterként kapja, melyik változat válassza ki a győzteseket, így mindkettővel kipróbálható.
- L13-14: Egy győztesnél a régi szöveg marad.
- L15: Több győztesnél új szöveg kell. Az első lépésben ide még soha nem jut el a program.
- L17-18: Szokásos helyzet, egyetlen játékos és holtverseny. A jellemző teszt várt értékeit a régi változat adja.
- L19-21: Mindkét lépést lemérjük, és csak az eltérő párokat írjuk ki. Az átalakításnál üres listát várunk, az új működésnél pontosan egy eltérést, a holtversenynél.
:::

:::exercise id=gy-konyvtar objective="o1 o2" kind=program ladder=guided check=gy_konyvtar place=folder start=konyvtar
**A késedelmi díj.** Hozd létre a kiinduló mappát: ez egy kész repó egy könyvtári programmal. A `kovetelmeny.txt` írja le, mi változik. Három commitot készíts.

1. **Jellemző teszt.** `teszt_dijak.py` a mostani viselkedésről, a széleken is. A `dijak.py` ebben a commitban nem változik.
2. **Átalakítás.** Csinálj helyet az új szabálynak. A teszt nem változik, és lefut. Az üzenet így kezdődjön: `Átalakítás`.
3. **Új működés.** Előbb az új tesztesetek, aztán a program, egy commitban.

Az ellenőrzés az előzményt is megnézi: minden commitból kiveszi a programot és a tesztet, és összepróbálja őket.
:::

:::hint for=gy-konyvtar level=1
Melyik két függvény számolja ki ugyanazt? Az átalakítás után csak az egyik számoljon, a másik kérdezze meg.
:::

:::hint for=gy-konyvtar level=2
A tesztbe: 0, 1 és egy nagyobb nap, mindkét függvényre. A harmadik lépésben a felső határ a felnőttekre is érvényes, ezért egy régi várt érték is megváltozhat: 2000 forint 40 napnál jön ki. Gyereknél 100 napnál.
:::

:::solution for=gy-konyvtar
Az átalakítás egyetlen sor: az `ertesito` a `napok * NAPIDIJ` helyett a `dij(napok)` eredményét írja ki. Utána az új szabály csak a `dij` függvényt érinti, az `ertesito` pedig továbbadja a `gyerek` értékét.

A `gyerek=False` alapérték azért kell, hogy a `program.py` régi hívásai változtatás nélkül működjenek. Ha a tesztedben volt 40 napnál hosszabb késés, annak a várt értékét szándékosan kellett átírnod. Ezt az üzenet második sorában vagy a README-ben is érdemes megemlíteni, mert egy olvasó is változásnak fogja látni.
:::

:::exercise id=gy-mozi objective="o3" kind=debug ladder=independent check=gy_mozi place=folder start=mozi
**Két bejelentés a moziból.** A kiinduló mappa egy repó: `jegyek.py`, egy hiányos `teszt_jegyek.py`, és a `bejelentesek.txt` két panasszal.

Javítsd ki mindkettőt **két külön commitban**. Mindkét üzenet így kezdődjön: `Javítás`. Mindkét commitban legyen benne a javítás és az a teszteset, amely az előző programmal elbukik. A végén a munkamappa legyen tiszta.
:::

:::hint for=gy-mozi level=1
Mindkét bejelentésből készíts egy hívást, és számold ki kézzel, mennyi lenne a helyes összeg. Egyszerre csak az egyikkel foglalkozz.
:::

:::hint for=gy-mozi level=2
A második bejelentésben több jegy van, mint öt, tehát a kedvezmény életbe lép. Melyik jegyet veszi le a program a rendezett listáról: a legolcsóbbat vagy a legdrágábbat? Az első javításnál ügyelj rá, hogy az új eseted csak az első hibától függjön: öt **egyforma** jegynél mindegy, melyik marad ki.
:::

:::solution for=gy-mozi
Az első hiba a határ: `len(arak) > 5` helyett `>= 5`. A második a rossz vég: a növekvő listából az `arak[:-1]` a legdrágábbat hagyja el, az `arak[1:]` a legolcsóbbat.

A nehezebb rész a szétválasztás. Ha az első commit tesztje öt **különböző** árú jegyet használ, a második hiba miatt a határ javítása után is elbukik. Két hiba két külön legkisebb példát kíván, és ha ez nem sikerül elsőre, az azt jelenti, hogy még egymásba érnek.
:::

:::exercise id=gy-atadas objective="o4" kind=program ladder=transfer check=gy_atadas
**Átadás előtti ellenőrző.** Írj egy `hianyok(fajlok)` függvényt. A `fajlok` szótár: fájlnév → a fájl szövege. Az eredmény a hiányosságok listája, ebben a sorrendben, ezekkel a szövegekkel:

- `"nincs README.md"`;
- `"nincs teszt"`, ha egyetlen fájl neve sem `teszt_` kezdetű és `.py` végű;
- minden README-parancsra, amely nem létező fájlt indít: `"nincs ilyen program: <név>"`, a README sorrendjében;
- `"a README nem írja le az indítást"`, ha van README, de nincs benne olyan parancs, amely létező, nem teszt programot indít;
- `"a README nem írja le a tesztet"`, ha van README és van teszt, de egyetlen parancs sem indít létező tesztet.

Parancs az a sor, amely a szélső szóközök nélkül `python ` szöveggel kezdődik; a következő szó a fájl neve.
:::

```python starter=gy-atadas
def hianyok(fajlok):
    return []


print(hianyok({
    "README.md": "# Locsoló\n\n    python program.py\n    python teszt_locsolo.py\n",
    "program.py": "print('kész')",
    "teszt_locsolas.py": "assert True",
}))
```

```python solves=gy-atadas
def teszt_e(nev):
    return nev.startswith("teszt_") and nev.endswith(".py")


def hianyok(fajlok):
    hibak = []
    van_teszt = any(teszt_e(nev) for nev in fajlok)
    if "README.md" not in fajlok:
        hibak.append("nincs README.md")
    if not van_teszt:
        hibak.append("nincs teszt")
    if "README.md" not in fajlok:
        return hibak
    programok = []
    for sor in fajlok["README.md"].split("\n"):
        szavak = sor.split()
        if len(szavak) >= 2 and szavak[0] == "python":
            programok.append(szavak[1])
    for nev in programok:
        if nev not in fajlok:
            hibak.append(f"nincs ilyen program: {nev}")
    letezo = [nev for nev in programok if nev in fajlok]
    if all(teszt_e(nev) for nev in letezo):
        hibak.append("a README nem írja le az indítást")
    if van_teszt and not any(teszt_e(nev) for nev in letezo):
        hibak.append("a README nem írja le a tesztet")
    return hibak


print(hianyok({
    "README.md": "# Locsoló\n\n    python program.py\n    python teszt_locsolo.py\n",
    "program.py": "print('kész')",
    "teszt_locsolas.py": "assert True",
}))
```

:::hint for=gy-atadas level=1
Szedd ki először a README-ből az összes indított fájl nevét egy listába. Minden további kérdés erről a listáról és a szótárról szól.
:::

:::hint for=gy-atadas level=2
Ha nincs README, az utolsó három pontot nem kell vizsgálni, de a tesztet igen. Az üres listára az `all` igaz, az `any` hamis: ezzel az „egyáltalán nincs parancs” eset magától rendben van.
:::

:::solution for=gy-atadas
A példában a README egy elírt tesztfájlt indítana. Ettől egyszerre két dolog hiányzik: a megadott program nem létezik, és a valódi teszt nincs leírva.

A program azt nézi meg, amit a szerző magától nem vesz észre, mert tudja, mire **gondolt**. Azt viszont nem látja, hogy érthető-e a leírás. Ehhez továbbra is egy másik ember kell, vagy te magad két hét múlva.
:::

## Ellenőrző kérdések

:::check id=k-varterték objective=o1
Jellemző tesztnél honnan jön a várt érték?

- [ ] A követelményből, kézzel számolva.
  Ez az új működés tesztje. A réginél sokszor nincs is leírás.
- [x] A program mostani eredményéből, amelyet megnéztél, hogy hihető-e.
  A cél az, hogy a változást észrevedd.
- [ ] Abból, amit szerinted a programnak adnia kellene.
  Így azonnal elbukna ott, ahol a program mást tesz, és nem tudnád, a te változtatásod okozta-e.
:::

:::solution for=k-varterték
A mostani eredményből.

Ha közben hibát találsz, írd fel. A javítása külön commit lesz, külön teszttel, miután az átalakítás elkészült.
:::

:::check id=k-hiba-rogzul objective=o1
A jellemző teszt írása közben kiderül, hogy a program 0 napra −50 forintot ad. Mit tegyél most?

- [ ] Kijavítom gyorsan, és azt írom a tesztbe, hogy 0.
  Ezzel a védőháló commitjába viselkedésváltozás került.
- [ ] Kihagyom ezt az esetet.
  Akkor senki nem fogja tudni, hogy itt gond van.
- [x] Rögzítem a −50-et egy megjegyzéssel, felírom hibának, és külön commitban javítom.
  Így az átalakítás alatt sem változik észrevétlenül, és a javításnak is lesz bizonyítéka.
:::

:::solution for=k-hiba-rogzul
Rögzíteni, felírni, külön javítani.

Előfordul, hogy valahol máshol a kód már számít erre a −50-re. Ezt a külön javításnál, a saját tesztjével veszed észre.
:::

:::check id=k-atalakitas objective=o2
Az átalakítás commitjában egy tesztesetet is át kellett írnod, hogy lefusson. Mit jelent ez?

- [x] Hogy a viselkedés is megváltozott, tehát ez nem csak átalakítás.
  A változatlan teszt a bizonyíték. Ha hozzá kell nyúlni, nincs bizonyíték.
- [ ] Semmi különöset, a teszt követi a kódot.
  Az új működésnél igen; átalakításnál nem.
- [ ] Hogy a jellemző teszt rossz volt.
  Néha túl szoros, de ezt külön commitban, indoklással kell lazítani.
:::

:::solution for=k-atalakitas
Változott a viselkedés.

Nézd meg, melyik eset változott, és miért. Lehet, hogy az új működés egy darabja csúszott bele előbb; akkor bontsd ketté.
:::

:::check id=k-ket-commit objective=o2
Miért jó, ha az átalakítás és az új működés külön commit?

- [ ] Mert így több a commit, és látványosabb az előzmény.
  A darabszám önmagában semmit nem ér.
- [x] Mert külön ellenőrizhető, és külön vonható vissza.
  Az egyiknél azt kérdezed, ugyanaz maradt-e; a másiknál azt, jó-e az új.
- [ ] Mert a Git egy commitban csak egy fájlt enged módosítani.
  Bármennyit enged.
:::

:::solution for=k-ket-commit
Külön ellenőrizhető és visszavonható.

Ha a téli szabályt a megrendelő mégsem kéri, egyetlen `git revert` elég, és az átalakítás haszna megmarad.
:::

:::check id=k-elobb-bukik objective=o3
Megírtad a hiba tesztjét, lefuttattad a még hibás programmal, és **lefutott**. Mi a következő lépés?

- [ ] Kijavítom a programot, úgyis tudom, hol a hiba.
  Nem lesz bizonyítékod, hogy a javítás oldotta meg.
- [x] A tesztet javítom: a bejelentés pontos adataiból indulok ki újra.
  Az eset nem azt a helyzetet idézi elő.
- [ ] Lezárom a bejelentést: nincs hiba.
  Egyetlen, talán rosszul választott eset ezt nem mutatja meg.
:::

:::solution for=k-elobb-bukik
Az előidézéssel van gond.

Nézd meg, miben tér el a te eseted a bejelentésétől: másik nap, másik darabszám, más sorrend?
:::

:::check id=k-regi-proba objective=o3
Hogyan mutatod meg egy kollégának, hogy a tegnapi javítás tényleg szükséges volt?

- [ ] Elmondom, mit javítottam.
  Ez állítás.
- [ ] Lefuttatom előtte a teszteket: mind zöld.
  Ez azt mutatja, hogy most jó. Azt nem, hogy előtte rossz volt.
- [x] A programot az előző commitból hozom vissza, és azzal futtatom az új tesztet.
  Elbukik, a mostanival lefut. Ezt a kolléga a saját gépén is megismételheti.
:::

:::solution for=k-regi-proba
Az új teszt a régi programmal.

A `git restore --source=HEAD~1 fájl` hozza vissza a régit, a `git restore fájl` a mostanit. Előtte győződj meg róla, hogy a munkamappa tiszta.
:::

:::check id=k-atadas objective=o4
Melyik ellenőrzés mutatja meg legjobban, hogy a README elég?

- [ ] Elolvasom még egyszer.
  A hiányzó lépést fejben automatikusan pótlod.
- [x] Átmásolom a mappát egy új helyre, és csak a README parancsait futtatom.
  Ha valami kimaradt, itt azonnal kiderül.
- [ ] Megnézem, van-e benne minden fájl neve.
  A felsorolásból nem derül ki, mit kell tenni velük.
:::

:::solution for=k-atadas
A másolat.

Még jobb, ha valaki más csinálja, és te csak nézed. Ahol megáll, ott hiányzik egy mondat.
:::

:::check id=k-korlat objective=o4
A programod szökőévben egy napot téved, és ezt most nem javítod. Mi legyen vele az átadáskor?

- [ ] Nem említem, ritkán számít.
  Aki február végén belefut, órákig keresheti.
- [ ] Megjegyzést írok a kódba.
  Jó, de aki csak használja a programot, soha nem fogja látni.
- [x] Leírom a README-ben, mint ismert korlátot.
  Így a használó dönthet, hogy neki ez számít-e.
:::

:::solution for=k-korlat
A README-ben a helye.

Az ismert korlát leírása nem szégyen. Az a program megbízható, amelyikről tudni lehet, hol ér véget.
:::

## Vizsgafeladat

:::exam id=v-szauna objective="o1 o2 o3" check=v_szauna
**A szauna díja.** Egy uszodában minden megkezdett félóra 900 forint. A mostani program:

```
def dij(perc):
    return (perc // 30 + 1) * 900
```

Két dolog érkezett egyszerre. Bejelentés: *„Pontosan egy óráért három félórát fizettem.”* Követelmény: *„A bérleteseknek az első félóra ingyen van. Nulla percért senki nem fizet.”* A régi `dij(perc)` hívások maradjanak érvényesek, a bérletet a `dij(perc, berletes=True)` jelezze. A `perc` nemnegatív egész.

Írd meg a `dij` és a `teszt(dij)` függvényt. Az ellenőrzés a tesztedet egy jó és hat hibás változaton próbálja ki.

Szövegben: sorold fel, milyen commitokra bontanád a munkát, és mindegyikhez írd le, mit mutat meg a teszt.
:::

:::solution for=v-szauna
A megkezdett félórákat a felfelé kerekítő osztás adja meg; a bérlet ebből vesz le egyet, de nulla alá nem mehet.

```python id=ex4 level=3
def felorak(perc):
    return -(-perc // 30)

def dij(perc, berletes=False):
    fizetendo = felorak(perc)
    if berletes and fizetendo > 0:
        fizetendo -= 1
    return fizetendo * 900

def teszt(dij):
    esetek = [
        (0, 0, 0),
        (1, 900, 0),
        (29, 900, 0),
        (30, 900, 0),
        (31, 1800, 900),
        (60, 1800, 900),
        (61, 2700, 1800),
    ]
    for perc, alap, berlettel in esetek:
        kapott = dij(perc)
        assert kapott == alap, f"{perc} perc: {alap} kellene, de {kapott} lett"
        kapott = dij(perc, berletes=True)
        assert kapott == berlettel, f"{perc} perc bérlettel: {berlettel} kellene, de {kapott} lett"

teszt(dij)
print("rendben")
```

```output for=ex4
rendben
```

**A szöveges kérdés.** Egy jó felbontás: (1) *Jellemző teszt a díjszámításhoz*: 1, 29, 31 és 59 perc; mind lefut a régi programon. (2) *Javítás: egész félóránál nem számol pluszt*: a 30 és a 60 perces eset az előző programmal elbukik, a javítottal lefut. (3) *Átalakítás: a félórák száma külön függvényben*: a teszt nem változik. (4) *Az első félóra bérlettel ingyenes*: új esetek a bérletre, és a régiek változatlanul átmennek. A 3. lépés elhagyható, ha megindokolod, hogy a követelmény enélkül is egy helyen elfér.

**Értékelés.** A megoldás jó, ha a határok (0, 30, 60) és a bérlet is helyes, a régi hívás működik, a teszt pedig mind a hat hibás változatot megfogja. A szöveges rész akkor teljes, ha a javítás és az új működés **külön** commit, és a javításnál leírod, hogy a teszt az előző változaton elbukik.
:::

:::explain for=ex4
- L1-2: Felfelé kerekítő osztás, úgy, mint a zsákoknál a [17. fejezetben](chapter:E1a). Külön függvény lett belőle, mert ez az egyetlen hely, amely a félórákról tud.
- L4: Az alapérték miatt a régi, egy argumentumos hívások érvényesek maradnak.
- L5-7: A megkezdett félórákból a bérlet egyet vesz le, ha van miből. A feltétel nélkül nulla percért negatív díj járna.
- L8: A fizetendő félórák ára.
- L10-11: Egy eset három számból áll: perc, alapdíj, díj bérlettel. Így minden időtartamra mindkét szabály ellenőrzést kap.
- L12-14: Nulla percért senki nem fizet; az első perc már egy félóra; a 29. még ugyanaz.
- L15-16: Az első határ: pontosan 30 percnél tévedett a régi program, 31 percnél már valóban két félóra jár.
- L17-19: A bejelentett eset, a pontosan egy óra, és az utána következő perc.
- L20-24: Minden sorból két hívás lesz: a régi formájú, és az új, bérlettel. Az üzenetből kiderül, melyik tért el.
- L26-27: Futtatjuk a tesztet, és jelezzük, hogy lefutott.
:::

## A saját programod

:::project id=pj-ket-program objective="o1 o2 o3 o4" builds_on="O7a D2" check=pj_ket_program place=folder
**A szakasz záró projektje.** Vedd elő a közös mappát, amelyben a [12. fejezet](chapter:D1) óta a két saját programod él. Mindkettőnek van már repója és tesztje. Most mindkettő kap egy valódi változást, és mindkettőt átadható állapotba hozod.

Az egyik programhoz válassz egy **kényelmetlen követelményt**: olyat, amely legalább két helyet érintene, vagy megtöri a program egyik feltételezését. Ha nincs ötleted: *eddig egy volt belőle, mostantól több lehet; eddig mindenkire ugyanaz a szabály vonatkozott, mostantól függ valamitől; eddig a képernyőre írt, mostantól az eredményt máshol is használni kell*.

A másikban keress egy **valódi hibát**. Próbáld ki üres, ismétlődő, fordított sorrendű és határon lévő adattal; hét fejezet után szinte biztosan találsz.

Követelmények a közös mappára:

- mindkét program külön repó, tiszta munkamappával;
- mindkettőben van `README.md`, amelyben szerepel az indítás és a teszt futtatása, külön sorban, `python …` alakban; mindkét parancsban létező fájl áll, a program hibaüzenet nélkül elindul, és a teszt hiba nélkül lefut;
- valamelyik repóban van `Átalakítás` kezdetű commit: Python-fájl változik benne, teszt nem, és a tesztek ebben az állapotban lefutnak;
- valamelyik repóban van `Javítás` kezdetű commit: program és teszt is változik benne; a teszt az előző commit programjával elbukik, az új programmal lefut. Az előző programmal a teszt a **hibánál** álljon meg, ne azért, mert egy új függvény ott még nincs meg.

**Amit te döntesz el:** mit változtatsz és miért. Mielőtt elkezded, írd le három mondatban: mi a követelmény, melyik feltételezést töri meg, és milyen commitokra bontod.
:::

:::hint for=pj-ket-program level=1
Kezdd a jellemző teszttel, akkor is, ha már van teszted: a változás által érintett részt fedi le? Ha a commit után veszed észre, hogy a teszt kimaradt, a [15. fejezet](chapter:O7a) visszavonó commitjával kezdheted újra, az előzmény átírása nélkül.
:::

:::hint for=pj-ket-program level=2
A `Javítás` próbája kézzel: `git restore --source=HEAD~1 program.py`, futtasd a tesztet, majd `git restore program.py`. A tesztfájlok neve kezdődjön `teszt_` szöveggel, és a projekt mappájában legyenek, ahogy a [16. fejezetben](chapter:D2).
:::

:::solution for=pj-ket-program
Nincs egyetlen jó megoldás. Egy lehetséges felosztás. *Eszköznyilvántartó*, a követelmény: egy eszközből több darab is lehet. A megtört feltételezés: egy névhez egy ember tartozik. Commitok: jellemző teszt; `Átalakítás: a kint lévők listája egy helyen készül`; új működés. *Rendszerfigyelő*, a hiba: két azonos nevű szervernél az egyik eltűnik a jelentésből. Commit: `Javítás: azonos nevű szerver is megjelenik`.

Utána tegyél még egy próbát: nyisd meg két nap múlva a repót, és csak a `git log` meg a README alapján mondd el, mi történt. Ha sikerül, akkor nem csak a program lett jobb, hanem a munkamódszered is.
:::

:::summary
- Változtatás előtt jellemző teszt: azt rögzíti, ami most van, nem azt, ami jó.
- A kényelmetlen követelmény egy feltételezést tör meg. Keresd meg, hány helyen épít rá a kód.
- Átalakítás: új szerkezet, régi viselkedés, változatlan teszt. Az új működés külön commit.
- Bizonyított javítás: a teszt az előző programmal elbukik, az újjal lefut, és a kettő együtt van.
- Átadás: tiszta munkamappa, kipróbált parancsok, leírt korlátok.
- Ezzel a negyedik szakasz lezárult. Következik a [20. fejezet](chapter:P8), ahol a programjaid fájlokat olvasnak és írnak, tehát az adatok végre megmaradnak a leállás után is.
:::
