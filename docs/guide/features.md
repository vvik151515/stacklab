# Funkciók

Mit tud a StackLab, és hogyan segíti a tanulást. A képek az alkalmazásból
valók. A leírások végén lévő ADR-hivatkozás ahhoz a döntéshez vezet, amely
megindokolja, miért így működik a funkció (angolul).

- [Olvasó és kódlabor](#olvasó-és-kódlabor)
- [Keresés és jegyzetek](#keresés-és-jegyzetek)
- [Lépésenkénti nyomkövetés](#lépésenkénti-nyomkövetés)
- [Fájlok a program mellett](#fájlok-a-program-mellett)
- [Két működő program](#két-működő-program)
- [Terv a kód előtt](#terv-a-kód-előtt)
- [Kipróbálható ábrák](#kipróbálható-ábrák)
- [Ellenőrzött feladatok](#ellenőrzött-feladatok)
- [Feladat a saját gépen](#feladat-a-saját-gépen)
- [Saját program, saját tervvel](#saját-program-saját-tervvel)
- [Ellenőrzöttség és saját értékelés](#ellenőrzöttség-és-saját-értékelés)
- [A megértés mérése](#a-megértés-mérése)
- [Új helyzetek](#új-helyzetek)
- [Összetett feladatok](#összetett-feladatok)
- [Időzített ismétlés](#időzített-ismétlés)
- [Tanulás a hibákból](#tanulás-a-hibákból)
- [Tanulói profilok](#tanulói-profilok)
- [Egyéb](#egyéb)

## Olvasó és kódlabor

A fejezet példái szerkeszthetők és futtathatók. A billentyűzetről olvasó
programok bemenete a példa alatt adható meg. A futás eredményét az
alkalmazás összeveti a fejezetben leírt kimenettel. Az állítások mellett a
margón nyílik meg a forrás.

![Egy példa futtatása bemenettel, alatta az ábra](../img/olvaso.png)

Bármelyik példánál előbb le lehet írni, mit vár a tanuló a programtól, az
általa átírt változatnál is. A futás után az alkalmazás az első eltérő sort
mutatja meg, és onnan lépésenként végig lehet nézni, mi történt
([ADR 0026](../adr/0026-think-before-running-and-write-it-again.md)).

![Egy jóslás összevetése a valódi kimenettel](../img/josolas.png)

A **fókusz mód** egyszerre egy részt mutat, menük nélkül; az alsó sávval
lehet lapozni, az `Esc` lép ki belőle. A fejezet Word-fájlként letölthető, a
böngésző nyomtatásával pedig PDF-be menthető: a példák mellett a kimenet is
ott van, a segítségek és a megoldások kimaradnak belőle.

![Fókusz mód: egyszerre egy rész](../img/fokusz.png)

A hivatalos **Python-dokumentáció** a profiloldalról egyszer letölthető.
Onnantól a források hivatkozásai internet nélkül is megnyílnak, a helyi
példányban ([ADR 0027](../adr/0027-offline-documentation.md)).

![Egy állítás forrása: az idézet, az ellenőrzés napja és a cím](../img/forras.png)

## Keresés és jegyzetek

A `Ctrl+K` vagy a Keresés gomb bármelyik oldalon megnyitja a keresőt.
A fejezetekben, a fogalmak között és a saját jegyzetekben egyszerre keres,
az ékezetek és a legtöbb rag nem számít. A segítségekben, a megoldásokban és
az ellenőrző kérdésekben nem keres, így nem árul el semmit előre
([ADR 0023](../adr/0023-search-and-notes.md)).

![Keresés a „kulcs” szóra](../img/kereses.png)

Egy kijelölt mondat kiemelhető, és jegyzet írható hozzá; egy egész részhez a
végén írható jegyzet. A jegyzetek a tanuló profiljában vannak, vele együtt
menthetők és átvihetők, a Jegyzetek oldalról pedig Markdown-fájlként
letölthetők.

![Kiemelt mondatok, és egy új kijelölés](../img/jegyzet.png)

## Lépésenkénti nyomkövetés

A program soronként léptethető: látszik, melyik sor fut, mi a változók
értéke előtte és utána, és mit írt ki eddig a program. Egy soron belül is meg
lehet nézni, milyen sorrendben számolta ki a Python a részeit. A nézet külön
jelöli, ha egy feltétel hamis lett, és ha meg sem vizsgálta, az okkal együtt.
Elágazásoknál és ciklusoknál folyamatábra követi a lépéseket, a listáknál és
a szótáraknál pedig rajz mutatja, melyik név melyik objektumra mutat. A
felvétel mindig a valódi futásból készül, a program működését nem változtatja
meg ([ADR 0032](../adr/0032-show-what-really-happens.md)).

![Lépésenkénti nézet: az első feltétel igaz, a másodikat már nem vizsgálja](../img/nyomkovetes.png)

Ahol a téma megkívánja, a példa értékei csúszkával vagy listából átállíthatók,
és a magyarázat jelzi, ha az eredeti értékekről szól. A követőtáblát a tanuló tölti
ki, a helyes értékek a futásból jönnek.

## Fájlok a program mellett

A 20. fejezettől a példák mellett ott vannak a fájlok is, amelyekkel a program
dolgozik. A tartalmuk átírható, a futás után pedig látszik, melyik fájl jött
létre vagy változott meg. Minden futás külön, ideiglenes mappában történik, így
a tanuló saját fájljaihoz nem nyúl
([ADR 0035](../adr/0035-files-next-to-the-program.md)).

A saját próbaeset is állhat fájlokból: a tanuló átírja vagy elveszi a bemeneti
fájlt, és megmondja, mi jelenik meg a képernyőn, és mi kerül a kimeneti fájlba.

![Egy példa a bemeneti fájllal, és amit a futás a mappában megváltoztatott](../img/fajlok.png)

## Két működő program

A jó eredmény nem minden. A 20. fejezettől a tanuló két olyan programot is
összevet, amely ugyanazt írja ki: melyik átláthatóbb, melyiket könnyebb
karbantartani és bővíteni, melyik hatékonyabb és megbízhatóbb. Előbb ő dönt,
utána látja a szerző véleményét és az indokait. Pont nem jár érte, mert a jobb
megoldás gyakran attól függ, mi fog változni
([ADR 0037](../adr/0037-judging-a-program-that-works.md)).

![Két program egymás mellett, alattuk az öt szempont és az indokok](../img/osszevetes.png)

## Terv a kód előtt

A fejezetek a feladat szövegétől indulva mutatják meg, hogyan lesz belőle
program: mi a kérdés, milyen esetek vannak, melyik eszköz illik hozzá. A
szavakkal leírt tervből az alkalmazás folyamatábrát rajzol, amelyen az esetek
végigvezethetők, mielőtt kód születne
([ADR 0031](../adr/0031-from-following-to-planning.md)).

![Szavakkal leírt terv és a belőle rajzolt folyamatábra](../img/folyamatabra.png)

## Kipróbálható ábrák

A 9–23. fejezetben minden témának saját, kipróbálható ábrája van: kapcsolható
bitek, bájtokra bontott szöveg, a Git három helye, tesztesetek rejtett hibás
programok ellen, egy hiba útja a hívókon át, több város órája az óraátállítás
éjszakáján, az út egy egymásba ágyazott adat bármelyik értékéhez. A tanuló dönt,
az ábra pedig az ő válaszából számol tovább, akkor is, ha az rossz. Az ábrák modelljeit
a tesztek a valódi eszközzel vetik össze
([ADR 0034](../adr/0034-a-figure-made-for-its-topic.md)).

![Egy előzmény hat darabból felépítve, és amit bizonyítani tud](../img/elozmeny.png)

## Ellenőrzött feladatok

A magyarázatok között rövid próbák vannak, egy-két percre: egy érték
megjóslása, egy döntés, néhány sornyi kód átírása vagy megírása
([ADR 0022](../adr/0022-short-tries-between-explanations.md)). A fejezet
végi feladatok vezetett, önálló és transzfer szinten épülnek egymásra. Van
köztük hibakeresés, tervezés kód nélkül, és olyan is, amelyben egy kész
megoldást kell átírni, mert megváltozott a kérés. Aki elakad, a segítségek után
a megoldást összekevert darabokból is összerakhatja
([ADR 0033](../adr/0033-practice-between-hint-and-solution.md)). Az
ellenőrzés más bemenetekkel is lefuttatja a megoldást, és minden elbukott
szempontnál megmondja, mi a hiba. A képen egy ismert hibás megoldás
ellenőrzése látható.

![Egy hibás megoldás ellenőrzése](../img/feladat.png)

![Egy rövid próba a magyarázat után, az első kísérlet ellenőrzésével](../img/proba.png)

## Feladat a saját gépen

A 12. fejezettől a tanuló a saját szerkesztőjében és termináljában is
dolgozik. Az ilyen feladatnál a mappa helyét kell megadni; az ellenőrzés a
mappa másolatán fut, a fájlokat nem módosítja. Hibakereső feladathoz az
alkalmazás elkészíti a hibás kiinduló mappát. A fejezetekben látható
terminálpárbeszédeket a QA valóban begépeli, és összeveti a kimenetüket
([ADR 0029](../adr/0029-work-in-the-learners-own-folder.md)).

![Egy mappás feladat az első ellenőrzés után](../img/mappa.png)

## Saját program, saját tervvel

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
([ADR 0018](../adr/0018-the-learner-designs-the-program.md)).

![Egy önálló program terve, mielőtt a szerkesztő megnyílik](../img/terv.png)

## Ellenőrzöttség és saját értékelés

Minden fejezet fejléce külön mutatja a négyféle ellenőrzést: az
automatikus, a forrásokkal alátámasztott, a független szakmai és a tanulói
értékelést. A független szakmai felülvizsgálat hiánya látható marad:
amíg nincs ilyen, a fejezet nem minősül szakmailag jóváhagyottnak.

![A négyféle ellenőrzés egy fejezetnél](../img/ellenorzottseg.png)

A tanuló minden rész végén értékelheti az érthetőséget és a nehézséget,
és megjelölheti, mi okozott gondot. Az értékelés csak a saját gépén, a
tanulói adatbázisban tárolódik. A profiloldalon egy kattintással
kimásolható.

![Egy rész értékelése](../img/ertekeles.png)

## A megértés mérése

A fejezet elején egy nem kötelező előteszt van, visszajelzés nélkül, a
végén utóteszt ugyanazokkal a kérdésekkel. A kettő különbsége mutatja,
mennyit hozott a fejezet. Minden kérdés és feladat megnevezi, melyik
tanulási célt méri, így a „Megértés” panel célonként becsül, az elméletet
(kérdések, jóslások) és a gyakorlatot (feladatok) külön. Kérdésenként csak
az első válasz számít, mert a visszajelzés utáni második próba már a
magyarázatot méri. Ugyanezért az utóteszt csak a haladást mutatja, a
becslést nem emeli, a válaszok sorrendje pedig minden alkalommal más. A
becslés klasszikus, magyarázható módszer (Bayes-féle tudáskövetés), a tanuló
gépén, AI nélkül.

![Az utóteszt eredménye az előteszthez képest](../img/utoteszt.png)

![Célonkénti becslés, elmélet és gyakorlat külön](../img/megertes.png)

## Új helyzetek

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
program is kell ([ADR 0036](../adr/0036-reading-is-not-writing.md)).

![Egy új helyzet: az ellenőrzés megnevezi az ismert hibát](../img/helyzet.png)

Az áttekintő oldal ezekből az eredményekből ajánl következő lépést, és
mindegyiknél megmondja, miért
([ADR 0017](../adr/0017-new-situations.md)). A fejezetek listájában egy
sáv mutatja, mennyit sajátított el a tanuló az adott fejezet céljaiból, és
mennyi van folyamatban.

## Összetett feladatok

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
([ADR 0025](../adr/0025-problems-that-do-not-name-their-method.md)).

![Egy összetett feladat: saját próbaesetek és terv a kód előtt](../img/osszetett.png)

## Időzített ismétlés

A megtanult célok 1, 3, 7, 16, 35, majd 90 nap múlva térnek vissza: az
elmélet kérdéssel, a gyakorlat új adatokkal kapott feladattal. Hibás válasz
után a cél az első lépcsőre kerül vissza. Egy menet legfeljebb nyolc kérdés
és egy feladat ([ADR 0019](../adr/0019-spaced-review.md)).

![Egy ismétlő kérdés](../img/ismetles.png)

Egy megoldott feladat legalább hét nap múlva egyszer visszatér, és üres
szerkesztőben kell újra megírni. A régi megoldás csak a sikeres ellenőrzés
után jelenik meg, az új mellett. Ez a becslést nem emeli, mert ismert
feladat: azt mutatja meg, mi maradt meg belőle
([ADR 0026](../adr/0026-think-before-running-and-write-it-again.md)).

![Egy újraírt feladat: a régi és a mostani megoldás egymás mellett](../img/ujrairas.png)

## Tanulás a hibákból

A „Hibáim” oldal összegyűjti, mi nem sikerült: a rosszul megválaszolt
kérdéseket a választott válasszal, a feladatokat az elbukott
ellenőrzésekkel. A tanuló egy mondatban leírhatja, mi volt a félreértés, és
az ismétlés később ezt is megmutatja neki. Egy hiba nem attól lesz
kijavítva, hogy a tanuló elolvasta a magyarázatot. A feladatot a megoldás
megnézése nélkül kell megoldania, vagy egy későbbi napon kell jól
válaszolnia, illetve egy hozzá tartozó új feladatot megoldania. Elöl
azok állnak, amelyekben a tanuló biztos volt
([ADR 0024](../adr/0024-every-objective-can-be-reached.md)).

![A Hibáim oldal: a rossz válasz és a tanuló saját magyarázata](../img/hibaim.png)

## Tanulói profilok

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
([ADR 0016](../adr/0016-learner-profiles.md)).

![A kezdőképernyő két profillal](../img/kezdes.png)

![A profiloldal: tudásszint fejezetenként](../img/profil.png)

## Egyéb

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
