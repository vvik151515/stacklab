<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/stacklab-sotet.svg">
  <img src="docs/img/stacklab-vilagos.svg" alt="" width="72">
</picture>

# StackLab

A StackLab helyi tanulási környezet, amelyben a programozás az alapoktól
tanulható, futtatható és ellenőrzött példákon. A tananyag szövegfájlokban
van (Markdown és YAML). A hozzá tartozó motor ellenőrzi a tananyagot,
lefuttatja a példákat, és egy böngészős tanulóalkalmazásban jeleníti meg.
Telepítés után internet nélkül fut, csak a saját gépen, és nem kell hozzá
AI-modell.

![A tanulóalkalmazás áttekintő oldala](docs/img/attekintes.png)

## Milyen problémákat old meg

Egy programozási jegyzet gyakran éppen ott hibázik, ahol a kezdő a
legkevésbé veszi észre:

- a leírt kimenet elavult;
- egy példa olyan nyelvi elemet használ, amelyet a tanuló még nem ismer;
- egy szakmai állításnak nincs forrása;
- egy feladat ellenőrzése a hibás megoldást is elfogadja.

A StackLab ezekből gépileg ellenőrizhető szabályokat csinál:

- **Lefutó példák.** Minden kódpélda le is fut, és a fejezetben leírt
  kimenet a valódi kimenet.
- **Csak tanított nyelvi elem.** Egy fejezet kódja csak olyan Python-elemet
  használhat, amelyet a tanulási út addig megtanított. A motor ezt a kód
  szintaxisfájából ellenőrzi.
- **Forrás minden kiemelt állításhoz.** Ez egy hivatalos forrás szó szerinti
  kivonata vagy egy futtatás. A telepített Python dokumentációjából vett
  kivonatot a gép minden ellenőrzéskor összeveti az eredetivel, a webes
  idézeteket egy külön parancs keresi meg az élő oldal megjelölt szakaszában.
- **Szigorú feladat-ellenőrzés.** Az ellenőrzés a mintamegoldást elfogadja,
  az ismert hibás megoldásokat elutasítja, és megnevezi a hiba okát. A gép
  a mintamegoldás minden `<` és `>=` jellegű összehasonlítását el is rontja,
  és megköveteli, hogy egy ellenőrzés észrevegye
  ([ADR 0021](docs/adr/0021-checks-and-measurement-that-can-be-trusted.md)).
- **Látható hiányok.** Amit gép nem tud eldönteni (az érthetőséget és a
  szakmai pontosságot), az külön jelölve, láthatóan nyitott marad.

## Ami már működik

### Olvasó és kódlabor

A fejezet példái szerkeszthetők és futtathatók. A billentyűzetről olvasó
programok bemenete a példa alatt adható meg. A futás eredményét az
alkalmazás összeveti a fejezetben leírt kimenettel. Az állítások mellett a
margón nyílik meg a forrás.

![Egy példa futtatása bemenettel, alatta az ábra](docs/img/olvaso.png)

Bármelyik példánál előbb le lehet írni, mit vár a tanuló a programtól, az
általa átírt változatnál is. A futás után az alkalmazás az első eltérő sort
mutatja meg, és onnan lépésenként végig lehet nézni, mi történt
([ADR 0026](docs/adr/0026-think-before-running-and-write-it-again.md)).

![Egy jóslás összevetése a valódi kimenettel](docs/img/josolas.png)

A **fókusz mód** egyszerre egy részt mutat, menük nélkül; az alsó sávval
lehet lapozni, az `Esc` lép ki belőle. A fejezet Word-fájlként letölthető, a
böngésző nyomtatásával pedig PDF-be menthető: a példák mellett a kimenet is
ott van, a segítségek és a megoldások kimaradnak belőle.

![Fókusz mód: egyszerre egy rész](docs/img/fokusz.png)

A hivatalos **Python-dokumentáció** a profiloldalról egyszer letölthető.
Onnantól a források hivatkozásai internet nélkül is megnyílnak, a helyi
példányban ([ADR 0027](docs/adr/0027-offline-documentation.md)).

![Egy állítás forrása: az idézet, az ellenőrzés napja és a cím](docs/img/forras.png)

### Keresés és jegyzetek

A `Ctrl+K` vagy a Keresés gomb bármelyik oldalon megnyitja a keresőt.
A fejezetekben, a fogalmak között és a saját jegyzetekben egyszerre keres,
az ékezetek és a legtöbb rag nem számít. A segítségekben, a megoldásokban és
az ellenőrző kérdésekben nem keres, így nem árul el semmit előre
([ADR 0023](docs/adr/0023-search-and-notes.md)).

![Keresés a „kulcs” szóra](docs/img/kereses.png)

Egy kijelölt mondat kiemelhető, és jegyzet írható hozzá; egy egész részhez a
végén írható jegyzet. A jegyzetek a tanuló profiljában vannak, vele együtt
menthetők és átvihetők, a Jegyzetek oldalról pedig Markdown-fájlként
letölthetők.

![Kiemelt mondatok, és egy új kijelölés](docs/img/jegyzet.png)

### Lépésenkénti nyomkövetés

A program soronként léptethető: látszik, melyik sor fut, mi a változók
értéke előtte és utána, és mit írt ki eddig a program. Egy soron belül is meg
lehet nézni, milyen sorrendben számolta ki a Python a részeit. A nézet külön
jelöli, ha egy feltétel hamis lett, és ha meg sem vizsgálta, az okkal együtt.
Elágazásoknál és ciklusoknál folyamatábra követi a lépéseket, a listáknál és
a szótáraknál pedig rajz mutatja, melyik név melyik objektumra mutat. A
felvétel mindig a valódi futásból készül, a program működését nem változtatja
meg ([ADR 0032](docs/adr/0032-show-what-really-happens.md)).

![Lépésenkénti nézet: az első feltétel igaz, a másodikat már nem vizsgálja](docs/img/nyomkovetes.png)

Ahol a téma megkívánja, a példa értékei csúszkával vagy listából átállíthatók,
és a magyarázat jelzi, ha az eredeti értékekről szól. A követőtáblát a tanuló tölti
ki, a helyes értékek a futásból jönnek.

### Fájlok a program mellett

A 20. fejezettől a példák mellett ott vannak a fájlok is, amelyekkel a program
dolgozik. A tartalmuk átírható, a futás után pedig látszik, melyik fájl jött
létre vagy változott meg. Minden futás külön, ideiglenes mappában történik, így
a tanuló saját fájljaihoz nem nyúl
([ADR 0035](docs/adr/0035-files-next-to-the-program.md)).

A saját próbaeset is állhat fájlokból: a tanuló átírja vagy elveszi a bemeneti
fájlt, és megmondja, mi jelenik meg a képernyőn, és mi kerül a kimeneti fájlba.

![Egy példa a bemeneti fájllal, és amit a futás a mappában megváltoztatott](docs/img/fajlok.png)

### Két működő program

A jó eredmény nem minden. A 20. fejezettől a tanuló két olyan programot is
összevet, amely ugyanazt írja ki: melyik átláthatóbb, melyiket könnyebb
karbantartani és bővíteni, melyik hatékonyabb és megbízhatóbb. Előbb ő dönt,
utána látja a szerző véleményét és az indokait. Pont nem jár érte, mert a jobb
megoldás gyakran attól függ, mi fog változni
([ADR 0037](docs/adr/0037-judging-a-program-that-works.md)).

![Két program egymás mellett, alattuk az öt szempont és az indokok](docs/img/osszevetes.png)

### Terv a kód előtt

A fejezetek a feladat szövegétől indulva mutatják meg, hogyan lesz belőle
program: mi a kérdés, milyen esetek vannak, melyik eszköz illik hozzá. A
szavakkal leírt tervből az alkalmazás folyamatábrát rajzol, amelyen az esetek
végigvezethetők, mielőtt kód születne
([ADR 0031](docs/adr/0031-from-following-to-planning.md)).

![Szavakkal leírt terv és a belőle rajzolt folyamatábra](docs/img/folyamatabra.png)

### Kipróbálható ábrák

A 9–23. fejezetben minden témának saját, kipróbálható ábrája van: kapcsolható
bitek, bájtokra bontott szöveg, a Git három helye, tesztesetek rejtett hibás
programok ellen, egy hiba útja a hívókon át, több város órája az óraátállítás
éjszakáján, az út egy egymásba ágyazott adat bármelyik értékéhez. A tanuló dönt,
az ábra pedig az ő válaszából számol tovább, akkor is, ha az rossz. Az ábrák modelljeit
a tesztek a valódi eszközzel vetik össze
([ADR 0034](docs/adr/0034-a-figure-made-for-its-topic.md)).

![Egy előzmény hat darabból felépítve, és amit bizonyítani tud](docs/img/elozmeny.png)

### Ellenőrzött feladatok

A magyarázatok között rövid próbák vannak, egy-két percre: egy érték
megjóslása, egy döntés, néhány sornyi kód átírása vagy megírása
([ADR 0022](docs/adr/0022-short-tries-between-explanations.md)). A fejezet
végi feladatok vezetett, önálló és transzfer szinten épülnek egymásra. Van
köztük hibakeresés, tervezés kód nélkül, és olyan is, amelyben egy kész
megoldást kell átírni, mert megváltozott a kérés. Aki elakad, a segítségek után
a megoldást összekevert darabokból is összerakhatja
([ADR 0033](docs/adr/0033-practice-between-hint-and-solution.md)). Az
ellenőrzés más bemenetekkel is lefuttatja a megoldást, és minden elbukott
szempontnál megmondja, mi a hiba. A képen egy ismert hibás megoldás
ellenőrzése látható.

![Egy hibás megoldás ellenőrzése](docs/img/feladat.png)

![Egy rövid próba a magyarázat után, az első kísérlet ellenőrzésével](docs/img/proba.png)

### Feladat a saját gépen

A 12. fejezettől a tanuló a saját szerkesztőjében és termináljában is
dolgozik. Az ilyen feladatnál a mappa helyét kell megadni; az ellenőrzés a
mappa másolatán fut, a fájlokat nem módosítja. Hibakereső feladathoz az
alkalmazás elkészíti a hibás kiinduló mappát. A fejezetekben látható
terminálpárbeszédeket a QA valóban begépeli, és összeveti a kimenetüket
([ADR 0029](docs/adr/0029-work-in-the-learners-own-folder.md)).

![Egy mappás feladat az első ellenőrzés után](docs/img/mappa.png)

### Saját program, saját tervvel

Minden fejezet végén a tanuló a saját programját írja tovább: a Python-
fejezetekben egy szervermonitort, a számítógépről szólókban egy
adatvizsgálót, amely méreteket, számokat és szövegeket boncol. A
szerkesztő azzal a változattal nyílik meg, amelyet legutóbb ő írt. A leírás
csak azt mondja meg, mit tudjon a program; a felbontás a tanuló dolga.
Ezért a kód előtt rövid terv készül: mi a bemenet és a kimenet, milyen
lépésekből áll, és mivel lehet kipróbálni. Az ellenőrzés a teljes programot
futtatja több bemenettel, így bármilyen felépítés jó, amely helyesen
működik.

Egy-egy szakaszt önálló program zár, amelyhez nincs kiinduló kód:
létszámfigyelő a 4., eszköznyilvántartó a 7., két forrásból összemásolt
névsor tisztítása a 10., rejtjeles képeslapok megfejtése a 11. fejezet
végén
([ADR 0018](docs/adr/0018-the-learner-designs-the-program.md)).

![Egy önálló program terve, mielőtt a szerkesztő megnyílik](docs/img/terv.png)

### Ellenőrzöttség és saját értékelés

Minden fejezet fejléce külön mutatja a négyféle ellenőrzést: az
automatikus, a forrásokkal alátámasztott, a független szakmai és a tanulói
értékelést. A független szakmai felülvizsgálat hiánya látható marad:
amíg nincs ilyen, a fejezet nem minősül szakmailag jóváhagyottnak.

![A négyféle ellenőrzés egy fejezetnél](docs/img/ellenorzottseg.png)

A tanuló minden rész végén értékelheti az érthetőséget és a nehézséget,
és megjelölheti, mi okozott gondot. Az értékelés csak a saját gépén, a
tanulói adatbázisban tárolódik. A profiloldalon egy kattintással
kimásolható.

![Egy rész értékelése](docs/img/ertekeles.png)

### A megértés mérése

A fejezet elején egy nem kötelező előteszt van, visszajelzés nélkül, a
végén utóteszt ugyanazokkal a kérdésekkel. A kettő különbsége mutatja,
mennyit hozott a fejezet. Minden kérdés és feladat megnevezi, melyik
tanulási célt méri, így a „Megértés” panel célonként becsül, az elméletet
(kérdések, jóslások) és a gyakorlatot (feladatok) külön. Kérdésenként csak
az első válasz számít, mert a visszajelzés utáni második próba már a
magyarázatot méri. Ugyanezért az utóteszt csak a haladást mutatja, a
becslést nem emeli, a válaszok sorrendje pedig minden alkalommal más. A becslés klasszikus, magyarázható módszer (Bayes-féle
tudáskövetés), a tanuló gépén, AI nélkül.

![Az utóteszt eredménye az előteszthez képest](docs/img/utoteszt.png)

![Célonkénti becslés, elmélet és gyakorlat külön](docs/img/megertes.png)

### Új helyzetek

A fejezet feladatai megmutatják, hogy a tanult példa megy-e. Az „Új
helyzetek” oldal olyan gyakorlati feladatokat ad, amelyek egyik fejezetben
sem szerepelnek: lejáró tanúsítványokat, akkumulátoros üzemidőt, elgépelt
sorozatszámokat. Az adatok minden alkalommal mások. A program olyan
bemenetekkel is lefut, amelyeket a feladat nem mutat, és ha egy ismert
hibát követ el, az ellenőrzés megnevezi. Az eredmény a harmadik becslés az
elmélet és a gyakorlat mellett. Egy cél addig nem számít elsajátítottnak,
amíg egy új helyzetét a tanuló meg nem oldotta. Ha elsőre nem sikerült,
legalább három nappal a megoldás megnézése után, új adatokkal pótolhatja.
Ha a cél munkamódszerről szól (például commitok készítéséről), ahhoz a
saját mappában elvégzett, ellenőrzött munka is kell. Van olyan helyzet is,
amelyben nem írni, hanem olvasni kell egy programot, és leírni, mit ír ki.
Ha a cél írást is ígér, ez magában nem elég hozzá, egy önállóan megírt
program is kell ([ADR 0036](docs/adr/0036-reading-is-not-writing.md)).

![Egy új helyzet: az ellenőrzés megnevezi az ismert hibát](docs/img/helyzet.png)

Az áttekintő oldal ezekből az eredményekből ajánl következő lépést, és
mindegyiknél megmondja, miért
([ADR 0017](docs/adr/0017-new-situations.md)).

### Összetett feladatok

Egy ismerős feladatot meg lehet oldani egy megjegyzett mintával is. Az
összetett feladatok ezért legalább három fejezet tudását kapcsolják össze,
és nem mondják meg, melyikét, sem azt, milyen eszköz kell hozzájuk. A
tanuló először saját próbaeseteket ír: egy bemenetet, és azt, mit kell rá
kiírnia a programnak. Az alkalmazás megmondja, jól gondolja-e, és azt is,
hány gyakori hibát buktatna le ezzel. Utána lépésekre bontja a feladatot,
eszközt választ, és csak ezután nyílik meg a szerkesztő.

Aki elakad, három fokozatban kérhet segítséget: egy kérdést, a részekre
bontást, végül az eszközöket. Az eredmény külön mutatja, mi sikerült
önállóan és mi segítséggel. Jelenleg nyolc ilyen feladat van, az első az 1–3.
fejezet gyakorlása után nyílik meg
([ADR 0025](docs/adr/0025-problems-that-do-not-name-their-method.md)).

![Egy összetett feladat: saját próbaesetek és terv a kód előtt](docs/img/osszetett.png)

### Időzített ismétlés

A megtanult célok 1, 3, 7, 16, 35, majd 90 nap múlva térnek vissza: az
elmélet kérdéssel, a gyakorlat új adatokkal kapott feladattal. Hibás válasz
után a cél az első lépcsőre kerül vissza. Egy menet legfeljebb nyolc kérdés
és egy feladat ([ADR 0019](docs/adr/0019-spaced-review.md)).

![Egy ismétlő kérdés](docs/img/ismetles.png)

Egy megoldott feladat legalább hét nap múlva egyszer visszatér, és üres
szerkesztőben kell újra megírni. A régi megoldás csak a sikeres ellenőrzés
után jelenik meg, az új mellett. Ez a becslést nem emeli, mert ismert
feladat: azt mutatja meg, mi maradt meg belőle
([ADR 0026](docs/adr/0026-think-before-running-and-write-it-again.md)).

![Egy újraírt feladat: a régi és a mostani megoldás egymás mellett](docs/img/ujrairas.png)

### Tanulás a hibákból

A „Hibáim” oldal összegyűjti, mi nem sikerült: a rosszul megválaszolt
kérdéseket a választott válasszal, a feladatokat az elbukott
ellenőrzésekkel. A tanuló egy mondatban leírhatja, mi volt a félreértés, és
az ismétlés később ezt is megmutatja neki. Egy hiba nem attól lesz
kijavítva, hogy a tanuló elolvasta a magyarázatot. A feladatot a megoldás
megnézése nélkül kell megoldania, vagy egy későbbi napon kell jól
válaszolnia, illetve egy hozzá tartozó új feladatot megoldania. Elöl
azok állnak, amelyekben a tanuló biztos volt
([ADR 0024](docs/adr/0024-every-objective-can-be-reached.md)).

![A Hibáim oldal: a rossz válasz és a tanuló saját magyarázata](docs/img/hibaim.png)

### Tanulói profilok

Indításkor az alkalmazás megkérdezi, ki tanul. Minden tanulónak külön
haladása, tudásszintje, feladatmegoldása és projektje van, és ott
folytatja, ahol abbahagyta. A profiloldalon:

- **Mentés:** naponta automatikusan készül, kézzel bármikor. Egy korábbi
  állapot visszaállítható, és a visszaállítás is visszavonható.
- **Átvitel:** a profil egyetlen fájlba letölthető, és egy másik gép
  kezdőképernyőjén betölthető.
- **Újrakezdés:** egy feladat, egy fejezet, a teljes tudásprofil vagy
  minden. Előtte mindig mentés készül.

A profilok elkülönítik a tanulókat, de jelszó nem védi őket
([ADR 0016](docs/adr/0016-learner-profiles.md)).

![A kezdőképernyő két profillal](docs/img/kezdes.png)

![A profiloldal: tudásszint fejezetenként](docs/img/profil.png)

### Tananyag

A tanulási út első huszonhárom fejezete elkészült, és gépileg ellenőrzött: a
Python alapjai, az adatszerkezetek, az, hogyan tárol a gép számot és
szöveget, egy megszámolt szópárokból álló, saját nyelvi modell, és a saját
fejlesztői munkahely első része: szerkesztő és terminál, hivatalos leírások,
műszaki angol, Git, saját tesztek,
hibakeresés, AI által írt kód ellenőrzése, két régi program továbbfejlesztése.
A 20. fejezettel elkezdődött az ötödik szakasz: a programok valódi fájlokkal
dolgoznak, hiba esetén sem rontják el a korábbi eredményt, több ország
gépeinek naplóját is egyetlen időrendbe teszik, és más programokkal is
adatot cserélnek: CSV-, JSON- és TOML-fájlokkal.

| # | Fejezet | Példák (lefuttatva) | Ellenőrzött feladatok |
| --- | --- | --- | --- |
| 1 | Az első program: kifejezések, változók, kiírás | 16 | 16 |
| 2 | Típusok, szövegek, bemenet és átalakítás | 17 | 16 |
| 3 | Döntések: feltételek és logikai kifejezések | 20 | 21 |
| 4 | Ismétlés: ciklusok | 17 | 19 |
| 5 | Függvények | 18 | 16 |
| 6 | Listák és tuple-ök | 20 | 24 |
| 7 | Szótárak és halmazok | 27 | 25 |
| 8 | Hogyan működik a számítógép | 21 | 26 |
| 9 | Számrendszerek és adatábrázolás | 31 | 28 |
| 10 | Szövegkódolás: ASCII, Unicode, UTF-8 | 23 | 23 |
| 11 | Az első nyelvi modell: a következő szó megszámolva | 22 | 21 |
| 12 | Saját szerkesztő, terminál és projektmappa | 15 | 15 |
| 13 | Önálló tanulás: dokumentáció, szabványok, RFC-k olvasása | 13 | 18 |
| 14 | Műszaki angol I: hibaüzenetek és dokumentáció | 9 | 17 |
| 15 | Git I: saját előzmények a gépen | 13 | 16 |
| 16 | Első saját tesztek: assert, határértékek, regresszió | 12 | 17 |
| 17 | Hibakeresés I: előidézés, szűkítés, nyomkövetés | 10 | 19 |
| 18 | AI által írt kód ellenőrzése I: egyetlen függvény | 8 | 16 |
| 19 | Projektszakasz: két régi program saját repóban | 12 | 16 |
| 20 | Fájlok és szövegfeldolgozás | 30 | 24 |
| 21 | Kivételek és hibakezelés | 30 | 21 |
| 22 | Idő, időzóna, időbélyeg | 24 | 22 |
| 23 | JSON, CSV és konfigurációs fájlok | 31 | 26 |

A feladatok száma a rövid próbákat, a vizsgafeladatot és a fejezetzáró
programokat is tartalmazza.

![Egy betű útja a bájtokig, a 10. fejezetben](docs/img/szovegkodolas.png)

A fejezetenkénti készültséget a generált
[állapotoldal](docs/curriculum/STATUS.md) mutatja.

### Egyéb

- **Word-export** fejezetenként. A QA minden fejezetnél ellenőrzi, hogy a
  Word-fájl a teljes szöveget sorrendben és minden ábrát tartalmaz.
- **Munkafelület** a saját program fejlesztéséhez.
- **Lejátszó** lépésenkénti bemutatókhoz.
- **Világos és sötét téma.**
- **Stabil tanulási csatorna:** a tanuláshoz használt példány a legújabb
  kiadott verzióról fut, a fejlesztés alatt álló kód nem éri el. A
  `StackLab.cmd` ezt indítja, ha telepítve van, és induláskor az új kiadásra
  is frissíti.
- **Gyakorlómásolat (`stacklab lab`):** a StackLab elkülönített klónja
  kísérletezéshez, például egy javítás előtti állapotban, saját
  adatmappával; a tanulói adatokhoz és az eredeti repóhoz nem nyúl.

## Fejlesztés alatt (v0.5)

- **Az 1–23. fejezet átnézése, az elsőtől sorban:** részletesebb magyarázatok,
  kérdés a hibaüzenetek előtt, nyomkövető táblázatok és olyan feladatok,
  amelyekhez régebbi fejezet tudása is kell ([ütemterv](docs/roadmap.md)). Új
  fejezet csak ez után készül.
- **A tanulási út folytatása:** az ötödik szakasz további része: keresés
  szövegben minta alapján, idegen kód olvasása, hálózati alapok
  (24–29. fejezet).

## Tervezett

- **Offline forráspolc:** a Python-dokumentáció után a többi szabad licencű
  forrás, elsőként az RFC-k helyi példánya.
- **Olvasó:** diák, tartalomtérkép, akadálymentesség.
- **A teljes tanulási út:** 186 fejezet 19 szakaszban, a Python-alapoktól
  az AI-rendszerek üzemeltetéséig. Minden szakasz projekttel zárul, és
  megmondja, mit tud a tanuló a végén önállóan megtervezni, megvalósítani,
  ellenőrizni és üzemeltetni. A sorrend és az előfeltételek a
  [nyilvántartásban](content/registry.yaml) vannak, a mérföldkövek a
  [roadmapben](docs/roadmap.md).
- **Rövidebb út:** öt állomás ugyanazokból a fejezetekből, csak a
  céljaikhoz szükségesekkel. Öt önálló próba is van benne, ismeretlen
  könyvtártól egy teljesen új technológiáig
  ([ADR 0028](docs/adr/0028-learning-path-of-small-steps.md)).
- **Növekvő program minden témakörben:** a szervermonitorból szolgáltatás
  lesz, amelyet a tanuló később maga üzemeltet, lát el webes felülettel és
  véd meg; mellette készül egy kis nyelvi modell,
  kézzel követhető számokkal
  ([ADR 0020](docs/adr/0020-growing-programs-for-every-topic.md)).
- **Személyre szabott tanulási út:** magyarázható, klasszikus algoritmusokkal
  ([ADR 0011](docs/adr/0011-adaptive-learning.md)).
- **Esettanulmányok:** valódi rendszerek felépítése, hibái és döntései,
  köztük magáé a StackLabé
  ([ADR 0007](docs/adr/0007-tanoda-as-case-study.md)).

## Telepítés és indítás

Kell hozzá:

- Windows 10/11 (a parancssor és a tesztek Linuxon és macOS-en is
  futnak);
- Python 3.12 és [uv](https://docs.astral.sh/uv/);
- Git;
- Node.js 24 a webes felület egyszeri felépítéséhez (futtatáshoz nem kell).

```powershell
git clone <repó-cím> stacklab
cd stacklab
uv sync
npm --prefix web ci
npm --prefix web run build
```

Indítás: dupla kattintás a repó gyökerében lévő `StackLab.cmd` fájlra. Ez
megnyitja az alkalmazást a böngészőben (`stacklab learn`): a stabil
példányt, ha telepítve van, különben a repó mostani állapotát. A
fejlesztői példány parancssorból:

```console
> uv run stacklab serve --open
StackLab: http://127.0.0.1:8765/  (stop with Ctrl+C)
```

A stabil példányt egyszer kell telepíteni (`stacklab stable update`): a
tanulói adatok helyén, a `stable` mappában készül egy klón a legújabb kiadási
címkéről. Ezután a `StackLab.cmd` induláskor magától frissíti, ha a repóban
újabb kiadás van. Ha a frissítés nem sikerül, a korábbi változat indul el.

A `uv run` csak a repó mappájából találja meg a projektet; máshonnan ezt a
hibát adja: `error: Failed to spawn: stacklab`. Bármelyik mappából működik:
`scripts\stacklab.ps1 serve --open`.

## Használat a parancssorból

Egy fejezet teljes ellenőrzése: a példák futtatása, a kimenetek, a
bizonyítékok és a feladat-ellenőrzések (rövidítve):

```console
> uv run stacklab qa run P4
qa P4: content_hash f36ee1e43619
  examples: 16/16 passed
  …
qa P4: OK
```

A tananyag-nyilvántartás ellenőrzése:

```console
> uv run stacklab registry check
registry: OK - 186 chapters in 19 stages, 22 dimensions (feature level v0.4)
```

A többi parancs (mérföldkő-kapu, ellenőrzési lapok, adatvédelmi őrök) a
kimenetükkel együtt: [docs/parancsok.md](docs/parancsok.md).

## Felépítés

![A StackLab felépítése: tartalom, motor, böngésző, tanulói adatok és a fejlesztési kapu](docs/img/architektura.svg)

- **Tartalom.** A tartalom adat: a fejezetek, az állítások, a feladatok
  ellenőrzései és a fejezetről fejezetre növő programok.
- **Motor.** A motor (`engine/stacklab`) a fejezetet JSON szintaxisfává
  alakítja, ellenőrzi a fejezetszabvány szerint, és lefuttatja a
  példákat.
- **Ellenőrzési eredmények.** A QA-futtatás és az átnézés eredménye a
  fejezet mellé kerül, a tartalom hash-éhez kötve. Ha a fejezet utána
  változik, az eredmény elavultként jelenik meg.
- **Szerver és tanulói adatok.** A helyi szerver csak a `127.0.0.1` címen
  figyel. A tanulói adatok a repón kívüli SQLite-adatbázisba kerülnek.

Részletesen: [architektúra](docs/architecture.md),
[tartalomformátum](docs/content-format.md),
[fejezetszabvány](docs/chapter-standard.md).

## Ellenőrzés és minőség

A tananyag négyféle ellenőrzését a rendszer külön tartja nyilván
([ADR 0014](docs/adr/0014-four-kinds-of-verification.md)):

1. **Automatikus ellenőrzés:** a példák és a feladatok futtatása, a
   fejezetszabvány.
2. **Hivatalos forrásokkal alátámasztott ellenőrzés:** az állítások és a
   bizonyítékaik.
3. **Független szakmai felülvizsgálat:** egy témához értő ember, aki nem
   írta a fejezetet. Eddig egyik fejezeten sincs ilyen.
4. **Tanulói értékelés:** az érthetőség, a használhatóság és a nehézség.
   Ez nem szakmai jóváhagyás.

Minden fejezethez generált ellenőrzési lap tartozik (`REVIEW.md`). A lap
azt is felsorolja, mit kell a független átnézőnek elolvasnia.

A kódra egy helyi kapu (`scripts\check.ps1`) vigyáz. Ez lefuttatja:

- a ruffot és a mypy-t (strict);
- a teszteket;
- az adatvédelmi szkennert;
- a tartalom és az új helyzetek ellenőrzését, köztük azt, hogy minden
  tanulási cél mérhető és hibázás után is elérhető-e;
- a webes típusellenőrzést.

A git hookok minden commit és push előtt futtatják a kaput. Saját GitHub
Actions-munkafolyamat nem fut, minden ellenőrzés helyben történik
([ADR 0008](docs/adr/0008-local-gate-only.md)). A javító commitokhoz olyan
regressziós teszt tartozik, amely a javítás előtti állapotban elbukik.

## Adatvédelem

- **Csak a saját gépen.** A szerver kívülről nem érhető el, és indításonként
  új tokent használ. A lapok csak ezt a szervert érhetik el.
- **Külső szolgáltatás nélkül.** Internet a telepítéshez és a karbantartáshoz
  kell, a tanuláshoz nem. A [hálózathasználat leírása](docs/halozat.md)
  tételesen felsorolja, mi mikor és mivel kommunikál, és mi fut a GitHubon.
- **Adatok a repón kívül.** A tanulói adatok, a saját értékelések, a helyi
  konfiguráció és a privát tananyagcsomagok a repón kívül vannak, és nem
  kerülnek a gitbe ([ADR 0004](docs/adr/0004-privacy-zones.md)).
- **Őrök.** Commit és push előtt adatvédelmi szkenner fut. Push csak
  akkor megy ki, ha a GitHub-repó bizonyíthatóan privát.

## Dokumentáció

- **Használat:**
  - [Parancsok](docs/parancsok.md);
  - [hálózat és külső szolgáltatások](docs/halozat.md);
  - [állapotoldal](docs/curriculum/STATUS.md);
  - [roadmap](docs/roadmap.md);
  - [változásnapló](CHANGELOG.md).
- **Tananyagírás:**
  - [tartalomformátum](docs/content-format.md);
  - [fejezetszabvány](docs/chapter-standard.md).
- **Fejlesztés:**
  - [követelmények](docs/requirements.md);
  - [architektúra](docs/architecture.md);
  - [fejlesztési szabályok](docs/development.md);
  - [dizájnrendszer](docs/design-system.md);
  - [döntési jegyzőkönyvek (ADR)](docs/adr/).

A fejlesztési dokumentumok és a döntési jegyzőkönyvek egy része angol
nyelvű. Az új dokumentáció magyarul készül.

## Hogyan készül

A StackLabot a tulajdonos egy AI-kódolóasszisztenssel fejleszti. A célokat,
a követelményeket és a döntéseket a tulajdonos adja. A kódot és a
tananyag első változatát az asszisztens írja. A tulajdonos kezdőként
tanul a tananyagból, és tanulóként értékeli. A szakmai helyességet ezért
nem az ő jóváhagyása igazolja, hanem a gépi és a forrásalapú ellenőrzés.
A független szakmai felülvizsgálat még hátravan. A StackLab futtatásához
nem kell AI-modell
([ADR 0010](docs/adr/0010-general-purpose-and-ai-free.md)).

## Állapot

A projekt korai fejlesztési szakaszban van. A legutóbbi kiadás a
**v0.4.3** (az 1–21. fejezet); a munka a **v0.5**-ön folyik. A repó
privát, licenc még nincs választva.
