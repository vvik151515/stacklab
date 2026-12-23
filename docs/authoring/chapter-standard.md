# Fejezetszabvány (2. szabvány)

Minden csomag minden fejezete ezt a szabványt követi. A tulajdonos követelményeit
([követelmények](../engineering/requirements.md#mi-legyen-egy-fejezetben)) olyan elemekre
bontja, amelyeket a `stacklab content check` ellenőrizni tud. A döntés az
[ADR 0009](../adr/0009-chapter-standard.md) (1. szabvány) és az
[ADR 0012](../adr/0012-pedagogy-and-learning-path.md) (2. szabvány, a 19–23. elemmel). Hogy
egy elemet hogyan kell leírni, azt a [tartalomformátum](content-format.md) mondja meg. A QA
a 2. szabványt követeli meg.

A szabvány nem szab hosszkorlátot. Egy fejezet akkor elég hosszú, ha egy kezdő megérti
belőle a témát, és önállóan alkalmazni tudja. Ezt az átnézés és a tanulók eredménye dönti
el, nem az ellenőrző program. A program azt nézi, hogy minden elem megvan-e, és teljes-e.

## Az elemek

| # | Elem | Hogyan írjuk le | Mit ellenőriz a gép | Dimenzió a nyilvántartásban |
| --- | --- | --- | --- | --- |
| 1 | Tanulási célok | a fejléc `objectives` része: azonosító, szöveg, kompetencia | legalább 2; a kompetencia ismert, és a nyilvántartásban is szerepel | `theory` |
| 2 | Az előfeltételek helyben tanítva | `:::prereq chapter=<id>` összefoglalóval, minden nyilvántartott előfeltételhez egy | minden előfeltételhez van szöveges összefoglaló | `prerequisites` |
| 3 | Tankönyvi mélységű elmélet | címek és folyó szöveg; az állítások `:::claim` jelöléssel | legalább 3 rész (`##`); legalább egy állítás | `theory` |
| 4 | Szakkifejezések magyarul és angolul | a fejléc `terms` része; szójegyzék-bejegyzés `hu`, `en`, `definition` mezővel | minden felsorolt kifejezés a szójegyzékben van, teljes, és `[[kifejezés]]` alakban szerepel | `glossary` |
| 5 | Ábrák | `:::figure id src alt` (álló), `:::viz` (interaktív), ` ```plan ` blokk vagy `flow=open` egy példán (folyamatábra) | legalább egy; az ábra fájlja létezik; van `alt` szövege | `figures` |
| 6 | Fokozatosan nehezedő, futtatható példák | ` ```python id=… level=… ` vagy ` ```terminal … ` | legalább 3 futtatható példa, legalább 2 szint, a szintek nem csökkennek | `code_examples` |
| 7 | A kód magyarázata | `:::explain for=<példa azonosítója>`, `L3:` vagy `L3-5:` kezdetű tételekkel | minden futtatható példához van; a fejezetben bevezetett minden elem első használata meg van magyarázva; egy tétel legalább három szavas, teljes mondat, az összetartozó sorok pedig közös tételt kapnak ([ADR 0030](../adr/0030-checks-that-see-what-the-learner-sees.md), [ADR 0032](../adr/0032-show-what-really-happens.md)) | `line_explanations` |
| 8 | Programozás, módosítás, hibakeresés | `:::exercise id kind=program\|modify\|debug\|predict\|parsons\|design` | legalább egy `program` és egy `debug`; mindegyikhez van segítség és megoldás; a `modify` feladat kiinduló programja működik. Ajánlás: egy `modify` | `exercises` |
| 9 | Valódi rendszergazdai és vállalati példák | `:::practice id kind=sysadmin\|enterprise` | legalább egy | `practice_examples` |
| 10 | Az ügynökprojekt és a StackLab elemzése | `:::case` és `:::code-ref` | ha a nyilvántartás `cases` mezőt ad: legalább egy; az U és a T csomagban legalább egy `code-ref` | `case_analysis` |
| 11 | Más megoldások, előnyeikkel és hátrányaikkal | `:::alternatives id` táblázattal; második megoldás: ` ```python solves=<id> alt="<név>" ` | a táblázatnak vannak sorai; a QA minden második megoldást lefuttat. Ajánlás: mindkettőből egy | `alternatives` |
| 12 | Tipikus hibák és tévhitek | `:::misconception id` | legalább kettő | `misconceptions` |
| 13 | Önellenőrző kérdések | `:::check id`; `kind=choose`: melyik eszköz illik erre az igényre? | legalább öt, mindegyikhez megoldás. Ajánlás: két `kind=choose` | `quiz_exam` |
| 14 | Vizsgafeladatok | `:::exam id check=…` | legalább egy, megoldással; `check` kell hozzá, kivéve, ha szavakkal kell felelni (`kind=design\|analysis`) | `quiz_exam` |
| 15 | Részletes megoldások | `:::solution for=<id>` | minden feladathoz, kérdéshez és vizsgafeladathoz van; legalább 2 sor szöveg | `solutions` |
| 16 | Korábbi fejezetekre épülő projektek | `:::project id builds_on="P1 P2"` | ahol van: a `builds_on` korábbi fejezeteket nevez meg | `projects` |
| 17 | Összefoglaló | `:::summary` | megvan | `theory` |
| 18 | AI-asszisztens nélkül is használható | segítségek és megoldások a fejezetben; a források helyben tárolva | semmi nem küldi a tanulót AI-hoz; minden állításnak van AI-tól független bizonyítéka, az `external-doc` pedig idézetet és hash-t is tartalmaz | `self_study`, `source_verification` |
| 19 | Csak az, amit már tanítottunk | Python-blokkok; a terv a `content/syllabus.yaml` fájlban | a kód minden elemét ez a fejezet vagy egy előfeltétele vezeti be (az `ast` olvassa ki) | `prerequisites` |
| 20 | Minden új fogalom megmagyarázva | `:::concept id covers="…"`, benne **Milyen problémát old meg?**, **Hogyan működik?**, **Mire használjuk?**, **Miről ismered fel?**, **Mire figyelj?** | legalább 2; az első két rész, és a többiből legalább egy; ha egy fogalom nyelvi elemet fed le, azt is megmondja, miről ismerhető fel; a fejezetben bevezetett minden elem le van fedve | `theory` |
| 21 | A gondolkodás a feladattól a programig | `:::worked id`, benne **A feladat**, **Terv**, **Megvalósítás**, **Ellenőrzés** | legalább egy, mind a négy résszel, az első feladat előtt (a próbák nem számítanak) | `ladder` |
| 22 | Magyarázat, vezetett, majd önálló gyakorlás | `ladder=guided\|independent\|transfer` minden feladaton; `ladder=try` a magyarázatok közötti rövid próbán ([ADR 0022](../adr/0022-short-tries-between-explanations.md)) | a három fok megvan, ebben a sorrendben; legfeljebb két fogalom követi egymást úgy, hogy közben nincs mit csinálni (próba, feladat, jóslás vagy `vary=` jelölésű példa); a vezetett feladatnak számozott lépései vagy kiinduló kódja van; az első programmal megoldandó feladat előtt van példa | `ladder` |
| 23 | Egy növekvő program | `:::project thread=<id> builds_on=<előző>`; `projects/<id>.py` | a nyilvántartásban végigvonuló programhoz tartozó fejezeteknél: a projekt az előző ilyen fejezetre épül, a programfájl létezik, van `check`, legalább két segítség és megoldás (ADR 0018); egy szakasz projektfejezetében (`project` a nyilvántartásban) önálló program is van: `:::project`, amelynek van `check` és nincs `thread` mezője | `projects` |
| 24 | Mit mér egy feladat | `objective="o1 o2"` a `:::check`, `:::exercise` és `:::exam` elemen (a `:::prediction` elemen nem kötelező) | 2. szabvány: minden kérdés, feladat és vizsgafeladat ismert célt nevez meg, és minden célt legalább egy mér; az elsajátítás becslése célonként történik ([ADR 0011](../adr/0011-adaptive-learning.md)); minden célhoz két különböző helyzet tartozik, és kudarc után is elérhető ([ADR 0024](../adr/0024-every-objective-can-be-reached.md)); a munkamódszert ígérő célnak `own_work: true` jelölése és egy nem vezetett, `place=folder` feladata van ([ADR 0030](../adr/0030-checks-that-see-what-the-learner-sees.md)); az olvasós helyzettel is mért cél megmondja, hogy `writes: true` vagy `writes: false` ([ADR 0036](../adr/0036-reading-is-not-writing.md)) | `quiz_exam`, `exercises` |
| 25 | Fokozatos segítség | `:::hint for=<id> level=1`, `level=2`, … | 2. szabvány: minden feladathoz legalább két segítség (próbához legalább egy), 1, 2, … sorszámmal, az iránymutatástól a konkrét lépésig | `exercises` |
| 26 | Egy változó követelmény | `follows=<id>` a tanuló saját megoldását folytató feladaton, vagy `place=folder` | a QA megköveteli, hogy a korábbi feladat megoldása itt ne legyen elég. Ajánlás: fejezetenként egy | `exercises` |
| 27 | Egy működő program megítélése | `:::compare id of="ex1 ex2" names="… \| …"` ([tartalomformátum](content-format.md#két-működő-program)) | mindkét példa működik, és ugyanazt írja ki; az öt szempontból legalább három, mindegyik ítélettel és indokkal. Ajánlás: egy minden olyan fejezetben, amely a 20.-ra épül, és legalább öt megírandó program van benne ([ADR 0037](../adr/0037-judging-a-program-that-works.md)) | `alternatives` |
| 28 | A korábbi tudás visszatér | `recalls="P7.o5"` egy feladaton vagy vizsgafeladaton | a cél egy korábbi fejezetben létezik; a szöveg nem nevezi meg a fejezetet, egy segítség igen. Ajánlás: két ilyen feladat minden fejezetben, amely a 20.-ra épül ([ADR 0038](../adr/0038-introduced-is-not-learned.md)) | `exercises` |

A 8., 11., 13., 20., 22., 24. és 26. elemet az
[ADR 0031](../adr/0031-from-following-to-planning.md) bővítette, az
[ADR 0032](../adr/0032-show-what-really-happens.md) pedig rugalmassá tette. Az *ajánlás*
figyelmeztetésként jelenik meg: a téma dönt, és semmit nem találunk ki csak azért, hogy
teljesüljön. A `core/standard.py` fájlban a `NOT_REWORKED` sorolja fel azokat a
fejezeteket, amelyek még a korábbi szabályokat követik.

## A minőség az első

A mélység, az érthetőség és a pontosság előbbre való a sebességnél, a fejezetek számánál
és minden határidőnél ([ADR 0037](../adr/0037-judging-a-program-that-works.md)).

- **Egy új fejezet mércéje a legjobban sikerült, átdolgozott fejezet.** Írás előtt egyet
  újra el kell olvasni: P7 (szótárak), P3 (döntések), F1 (memória) vagy F2 (bitek és
  ábrák).
- **A magyarázatok nem lesznek soványabbak a tananyag haladtával.** A feladatokhoz adott
  segítség csökken. A nehezebb téma több magyarázatot, több ábrát és több gyakorlást kap,
  mint a könnyű.
- **Minden új fogalom négy kérdésre felel:** hogyan működik, miért van rá szükség, mire jó a
  gyakorlatban, és hogyan kapcsolódik ahhoz, amit a tanuló már tud. A korábbi fejezetet meg
  kell nevezni, hivatkozással.
- **A szám figyelmeztet, az olvasó dönt.** Ha egy fogalomhoz a legjobb fejezetekhez képest
  kevés szó, példa vagy feladat tartozik, azt újra el kell olvasni. Az ellenőrző
  programban ez nem szabály, mert szavakat hozzá lehet írni úgy is, hogy semmit nem
  magyaráznak meg.
- **A bemutatott fogalom még nem elsajátított tudás.** Fejezet tervezése előtt a
  `stacklab content returns` felsorolja, mit nem használt még egyetlen későbbi feladat sem.
  Ami a témához illik, azt vissza kell hozni egy olyan feladatban, amely nem nevezi meg a
  módszert.
- **A hibaüzenetet előbb elolvassuk, aztán magyarázzuk.** Először azt kell megkérdezni, mi
  történt, hol, és milyen értékkel. A magyarázat azután jön, hogy a tanulónak volt
  lehetősége elmondani.

## A követéstől a tervezésig

Egy fejezet hat lépésen vezet végig ([ADR 0031](../adr/0031-from-following-to-planning.md)).
Tervezéskor ezek adják a vázát:

| Lépés | Mit csinál a tanuló | Elem |
| --- | --- | --- |
| Megért | futtatás előtt megmondja, mit csinál egy program | `kind=predict` próbák, jóslások |
| Módosít | egy működő programot másra tanít meg | `kind=modify` |
| Javít | egy tünet mögött megkeresi az okot | `kind=debug` |
| Megír | tervez és épít, először lépésekkel, aztán egyedül | `ladder=guided`, `independent` |
| Választ | az igényből felismeri az eszközt | **Miről ismered fel?**, `kind=choose`, helyzetek |
| Kezeli a változást | megtartja, ami jó, és átírja a többit | `follows=`, növekvő programok |

A szöveg szabályai:

- **A módszert a téma választja.** Egy döntéshez változtatható érték (`vary=`) és
  folyamatábra illik, egy ciklushoz körönkénti táblázat, egy hivatkozáshoz memóriarajz, egy
  protokollhoz egy kérés és a válasza. Azt kell választani, amelyik azt mutatja meg, ami itt
  nehéz, nem mindet egyszerre.
- **A tömör alak a hosszabból születik.** Az első használatnál látszódjon, mely lépéseket
  helyettesíti, milyen sorrendben hajtja végre őket a Python, és mikor jobb a hosszabb.
- **Az odáig vezető út is látszik.** Egy kidolgozott példa azzal a kérdéssel kezdődik, hogy
  „mit tegyek, ha ötletem sincs?”: egy konkrét eset kézzel, aztán a lépései, aztán a kód, és
  ha tanulságos, az is, mivel próbálkoztunk előbb.
- **A segítség csökken.** Az első feladatok lépéseket adnak, a későbbiek irányt, az utolsók
  csak a követelményt. Egy új gondolat magyarázata ettől nem lesz rövidebb.
- **A mélység nyitva áll annak, aki kéri.** Ami a feladatokhoz nem kell, külön kis részbe
  kerül, és ezt ki is mondja.
- **A probléma jön előbb.** Először azt mutatjuk meg, mi nehéz az eszköz nélkül, utána az
  eszközt. A név a megnevezett dolog után következik.
- **Mi történik belül.** Minden eszköznél le kell írni, mit milyen sorrendben csinál a
  Python, szemmel követhető értékeken.
- **A próba közvetlenül a gyakorolt gondolat után áll**, és egyetlen célja van: az a hiba,
  amelyet egy kezdő ott valószínűleg elkövet. Egy-két percet vesz igénybe.
- **Egy sor magyarázata a szerepét és az okát adja meg**, nem a fordítását. A „kiírja az
  eredményt” nem magyarázat.
- **A megoldás a gondolkodással kezdődik**: mit ad a feladat, mit kér, melyik része dönti el
  a módszert, és csak utána jön a kód. Azt is megmutatja, miből vennénk észre egy hibát.
- **A megoldásokat indok alapján vetjük össze**: könnyebb olvasni, könnyebb módosítani, több
  bemenettel működik. A „rövidebb” önmagában nem indok.
- **Egy cél két helyzete a problémában különbözik**: más cél, más alakú adat vagy másfajta
  munka (írás, javítás, olvasás).

## Bizonyíték a `claims.yaml` fájlban (1. szabvány)

A bizonyítékok fajtáit az [ADR 0006](../adr/0006-evidence-model.md) adja meg. Minden
állításhoz kell legalább egy AI-tól független: `external-doc`, `external-data`, `hand`,
`run` vagy `code`.

```yaml
claims:
  - id: c-int
    text: Python integers have arbitrary precision.
    evidence:
      - type: external-doc
        source: Python Language Reference, 3.2 The standard type hierarchy
        url: https://docs.python.org/3.12/reference/datamodel.html
        excerpt: "These represent numbers in an unlimited range, subject to available (virtual) memory only."
        excerpt_sha256: <az idézet hash-e>
        checked: 2026-12-21
        version: "3.12"
```

- **`external-doc`**: a szó szerinti idézetet és a hash-ét tárolja. A tanuló internet nélkül
  is megnézheti, és később az is kiderül, ha a forrás megváltozott.
- **`run`**: egy futtatható példát nevez meg (`example: ex1`), amelyet a QA lefuttat.
- **`offline`** (nem kötelező, az `external-doc` mellett): a forrás olyan példánya, amely a
  Pythonnal együtt érkezik. `pydoc:<téma>` a nyelvi leírás egy témája (amit a
  `help("<téma>")` mutat), `builtin:<név>` pedig egy beépített elem vagy metódusának
  leírása, például `builtin:str.find` (`help(<név>)`). A `stacklab qa run` ilyenkor azt is
  ellenőrzi, hogy az idézet a szóközöktől eltekintve szerepel-e abban a szövegben. A tanuló
  ugyanazt a forrást internet nélkül is megnézheti.

  ```yaml
  - type: external-doc
    source: Python Language Reference 3.12, 6.7 Binary arithmetic operations
    url: https://docs.python.org/3.12/reference/expressions.html#binary-arithmetic-operations
    excerpt: "Division of integers yields a float, while floor division of integers results in an integer;"
    excerpt_sha256: <az idézet hash-e>
    checked: 2026-12-22
    offline: pydoc:binary
  ```

## A tanulási út és a tanterv (2. szabvány)

- **Sorszámok.** Egy fejezet sorszáma a nyilvántartás `stages` részében elfoglalt helye. Az
  előfeltételek mindig előbb jönnek. A fejlesztés sorrendje nem változtatja meg a számokat.
- **Kezdőtől indul.** Az első fejezetek semmilyen programozási tudást nem feltételeznek. Egy
  fejezet csak olyan elemet használhat, amelyet egy előfeltétele már tanított; a
  `stacklab content check` meg is mondja, melyik.
- **Gyakorlati példák.** Ahol a téma engedi, a példák és a feladatok naplók elemzéséről,
  szerverek és erőforrások figyeléséről, fájlok feldolgozásáról, automatizálásról és
  API-hívásokról szólnak.
- **Növekvő programok.** A tanulási úton kilenc program vonul végig, a szervermonitortól egy
  rögzített számokkal dolgozó kis nyelvi modellig
  ([ADR 0020](../adr/0020-growing-programs-for-every-topic.md)). Minden fejezet projektje
  ugyanannak a programnak az előző változatából indul.
- **Önálló programok.** Egy szakaszt a projektfejezete zár le egy olyan programmal, amelyhez
  nincs kiinduló kód, nincsenek megnevezett részek, és a fejezetben sincs hozzá hasonló
  példa. A tanuló a követelményeket kapja meg, terveket készít, és abból építkezik, amit a
  szakasz tanított.
- **Új helyzetben való használat.** Minden fejezet olyan feladattal zárja a gyakorlósort,
  amelyet nem mutatott meg, így a tanuló új problémák megoldását gyakorolja, nem csak a
  példák ismétlését.

### Összevetés az élő oldallal

A `stacklab sources check` megnyitja az összes idézett oldalt, és a hivatkozásban megnevezett
részben megkeresi az idézetet. Akkor kell futtatni, amikor egy fejezet új állításokat kap, és
kiadás előtt. Az eredmény a `qa/sources.json` fájlba kerül, és az átnézési lap is mutatja. Ez
azt bizonyítja, hogy a szavak ott vannak. Hogy alá is támasztják-e az állítást, azt el kell
olvasni: azt a részt kell idézni, amelyik az állítást hordozza, nem egy mellette lévő
töredéket, és egy összetett állítás minden részéhez saját idézet kell.

## Megbízható ellenőrzők

Az [ADR 0021](../adr/0021-checks-and-measurement-that-can-be-trusted.md) és az
[ADR 0030](../adr/0030-checks-that-see-what-the-learner-sees.md) szerint. Az első hármat a
`stacklab qa run` igazolja:

- **Minden határ mindkét oldala.** Az ellenőrző a határértéket és a mellette lévőt is
  kipróbálja, a feladatban megnevezett minden erőforrásnál.
- **Minden kezdő hiba kiderül.** A QA a mintamegoldást egyszerre egy helyen rontja el (egy
  határ, egy műveleti jel, egy túl korai `round`, egy hiányzó `strip`, egy rossz előjel), és
  megköveteli, hogy valamelyik ellenőrzés elbukjon. Ha egy változtatás nem számít, a
  `checks/mutants.yaml` megmondja, miért.
- **A másképp megírt jó program is átmegy.** Ha a feladat választást hagy, kell hozzá egy
  `checks/<ellenőrző>_ok_*.py`. A kiinduló adatot a `run_with` cserélje le, ne a program
  szövegének átírása. Megjegyzéseket és más tördelést a QA magától is kipróbál; azt kell
  nézni, mit csinál a program, nem azt, hogyan írták meg.
- **A hibás program elbukik.** Minden tipikus hibához kell egy
  `checks/<ellenőrző>_wrong_*.py`, a bemutatott példára illő, rögzített kimenethez is. A
  feladaton mondatonként kell végigmenni: mindenhez, amit kér, tartozzon egy olyan program,
  amelyből pontosan az hiányzik.
- **A feladat kimondja, amit az ellenőrző kér.** A nevek, a feliratok, a különleges esetek
  sorrendje, és hogy mi történik nullánál, üres sornál és felesleges szóközöknél, mind ott áll
  a feladatban.

Mielőtt egy fejezet kész, még egyszer el kell olvasni azért, amit egyetlen ellenőrző sem lát.

Először: tanít-e?

- a kódot letakarva, csak a magyarázatokat olvasva: megmondják-e, miért van ott egy sor, és
  mi történne nélküle?
- minden új gondolatnál: ismeri-e a tanuló a problémát az eszköz előtt, és egy ismeretlen
  feladatból rájön-e, hogy erre az eszközre van szükség?
- melyik feladatot oldaná meg a tanuló az utolsó példa másolásával? Olyan változtatás kell
  bele, amely miatt döntenie kell valamiről;
- mit ígér az egyes cél, és melyik feladat mutatja meg pontosan azt?

Utána: igaz-e?

- a szövegben lévő művelet az, amelyik a kódban van (szorzás vagy osztás);
- egy szabálynak nincs olyan kivétele, amellyel egy kezdő hamar találkozik („minden”,
  „mindig”, „soha”, „pontosan egy”, „csak”); ha csak az eddig tanultakra igaz, azt ki kell
  mondani;
- egy mezőt a helye azonosít, nem egy olyan szó, amely a szövegben is előfordulhat;
- egy lehetetlen bemenetnek (0 méret, betelt lemez) saját esete van, vagy *(egyszerűsítés)*
  jelölést kap;
- a kérdésnek pontosan egy jó válasza van, és a magyarázat nem hivatkozik egy válasz helyére,
  mert a válaszok sorrendje változik.

## Új helyzetek

A programozási feladatokat tartalmazó fejezethez legalább három helyzet kell a csomag
`situations/` mappájában ([ADR 0017](../adr/0017-new-situations.md)), és minden célhoz kettő,
amelyek a problémában különböznek, nem csak a számokban
([ADR 0031](../adr/0031-from-following-to-planning.md)). Olyan környezetet kell választani,
amelyet a fejezet nem használ, és le kell írni azokat a hibákat, amelyeket egy tanuló
valószínűleg elkövet. A formátum a [tartalomformátumban](content-format.md) van.

Amikor egy szakasz lezárul, legalább egy összetett feladatot is kap, amely a fejezeteit
korábbiakkal köti össze ([ADR 0025](../adr/0025-problems-that-do-not-name-their-method.md)).
Két feladat ugyanazzal a bemenettel és más kérdéssel többet ér két, egymástól független
történetnél.

## Kivételek

Ha egy elem nem értelmezhető, a fejlécben kell felsorolni, indokkal:

```yaml
exempt:
  figures: "Tisztán szöveges téma; a szerkezetet az összehasonlító táblázat hordozza."
```

A `stacklab content check` minden kivételt kiír. Hogy indokolt-e, azt a független átnézés
ítéli meg. Indok nélkül nincs kivétel.

## Átnézés

Négyféle ellenőrzést tartunk külön ([ADR 0013](../adr/0013-review-records.md),
[ADR 0014](../adr/0014-four-kinds-of-verification.md)):

1. **Gépi ellenőrzés:** `stacklab qa run`.
2. **Forrásokra épülő ellenőrzés:** az állítások és a bizonyítékaik (`source_verification`).
3. **Független szakmai átnézés:** a `stacklab review record <fejezet> --kind independent
   --by external-expert|peer --verdict approved|changes-requested` a jelenlegi tartalom
   hash-éhez rögzíti az ítéletet. Csak olyan ember adhatja, aki ért a témához, és nem ő írta a
   fejezetet. A nyilvántartásban látszik (`independent_review`), de egyik kapu sem vár rá.
4. **A tanuló visszajelzése:** az alkalmazásban, részenként. A tanulói adatbázisban marad, a
   repóba nem kerül, és soha nem számít jóváhagyásnak.

A `stacklab review sheet <fejezet>` a négy résszel elkészíti a `REVIEW.md` lapot. Ami csak
arra a fejezetre vonatkozik, a generált jelölőkön kívülre kell írni. Ha egy lap elavult, a
kapu elbukik.

Az olyan állítás után, amelyet sem futtatás, sem forrás nem bizonyít, *(következtetés)* áll,
a szándékos egyszerűsítés után pedig *(egyszerűsítés)*, így a lap fel tudja sorolni őket.

## A sablon

A `content/templates/chapter.md` minden elemet tartalmaz, sorrendben. Egy új fejezet ennek a
másolatából indul.
