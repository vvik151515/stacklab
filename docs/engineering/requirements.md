# Követelmények

A projekt indulásakor rögzítve (2026-12-21). A későbbi változásokról ADR készül, és a
változásnaplóba is bekerülnek.

## Cél

Általános célú, helyben futó tanulási környezet, amely az alapoktól tanít programozást,
AI-t és platformüzemeltetést. A tanuló a végén értse, tervezze, építse, ellenőrizze,
tesztelje, üzemeltesse és bővítse a tananyagban szereplőkhöz hasonló rendszereket, azokat
is, amelyek AI segítségével készültek. A kompetenciák általános iparági tudást jelentenek,
nem egy állás vagy munkáltató profilját
([ADR 0010](../adr/0010-general-purpose-and-ai-free.md)).

A motor nem kötődhet egy tananyaghoz: egy másik nyelv, egyetemi tárgy vagy céges képzés
új tartalomcsomag.

## Miért

- Az első tananyag 1. fejezete Word-dokumentumként indult. Az átnézés négy szakmai hibát
  talált benne:
  - egy hosszkorlát karaktereket számolt az egységek helyett;
  - két kódút összekeverte a hőmérsékletet és a véletlenmagot;
  - egy elérhetőnek leírt ág soha nem futhatott le;
  - egy feladat megoldása nem azt a táblázatot adta, amelyre hivatkozott.

  A tananyagot ezért futtatással és forrásokkal is ellenőrizni kell.
- Az alapoktól az első valódi feladatokig túl nagy volt a lépés. A feladatok ezért
  fokozatosan nehezednek.

## Funkcionális területek

| Modul | Mire terjed ki |
| --- | --- |
| M01 | Tartalomkezelő és interaktív tankönyv: tananyagok, fejezetek, előfeltételek, szójegyzék (magyar és angol), jegyzetek, kiemelések, keresés, változatok, Word-, PDF- és diaexport |
| M02 | Programozási alapok és kódlabor: valódi Python-futtatás, léptetés előre és vissza, változók és hívási verem, magyar hibamagyarázatok, automatikusan ellenőrzött feladatok, fokozatos segítség, Parsons-feladatok |
| M03 | Ábrák: végrehajtás, memória, HTTP, adatbázisok, hálózat, tokenizálás, ügynökök döntései |
| M04 | Ügynöklabor: valódi kódrészletek, egy kérés teljes útja, döntési előzmények, megállások jóslathoz, „mi lenne, ha” összevetések |
| M05 | AI-labor: mintavételezés, kontextus, KV-gyorsítótár, kvantálás, hardver, RAG. A mérés és a szimuláció külön kezelve. |
| M06 | Üzemeltetési és platformlabor: Linux, hálózat, Docker, CI/CD, Kubernetes, IaC, felhő, AI-átjáró, FinOps |
| M07 | Hibaelhárítási helyzetek, a feltevések követésével és fokozatos érveléssel |
| M08 | AI által írt kód átnézése |
| M09 | Értékelés és haladás. Külön követi, mi az, amit a tanuló elolvasott, megértett és bizonyított, és azt is, mennyi segítséggel. Az elmélet és a gyakorlat értékelése külön történik. A megértést a v0.3-tól részenként méri ([ADR 0011](../adr/0011-adaptive-learning.md)). |
| M10 | Szakmai kommunikáció (magyar és angol): technikai interjú, STAR-történetek, rendszertervezés, portfólióexport |
| M11 | A tananyag ellenőrzése és minőségbiztosítása |
| M12 | Felület és használhatóság |
| M13 | Verziókezelés, CI/CD és projektdokumentáció |
| M14 | A StackLab mint második esettanulmány: kódhivatkozások, valódi problémák és döntések naplója, hibák visszajátszása, külön gyakorlómásolat, fejlesztési feladatok ([ADR 0007](../adr/0007-tanoda-as-case-study.md)) |
| M15 | Alkalmazkodó tanulás klasszikus algoritmusokkal: hiányzó előfeltételek, visszatérő hibák, másik magyarázat, célzott feladatok, időzített ismétlés, személyes tanulási út és kompetenciatérkép ([ADR 0011](../adr/0011-adaptive-learning.md)) |

## Korlátok

- **Források.** Az esettanulmány-projekt forráskódja és mérési adatai csak olvashatók, a
  felhasználói adataihoz nem nyúlunk. AI-modell nem indul el.
- **Futás közben nincs AI.** A StackLabnak nem kell AI-modell, modellletöltés, tanítás,
  külső AI-szolgáltatás vagy GPU, és egy hétköznapi gépen internet nélkül is fut
  ([ADR 0010](../adr/0010-general-purpose-and-ai-free.md)).
- **Anonimitás.** Munkáltató, álláshirdetés, a privát projekt neve vagy más személyes
  körülmény nem szerepel a kódban, a dokumentációban, a tananyagban, a felületeken, az
  exportokban és a Git-előzményben. A projekt szakmai eredete és célja elmondható
  ([ADR 0039](../adr/0039-the-projects-own-story-is-public.md)).
- **Mérési adat** csak másolatból használható.
- **Hálózat.** A szerver a `127.0.0.1` címen figyel. Az egyszeri telepítés után a
  szokásos tanulás internet nélkül működik.
- **A tulajdonos döntései.** Fizetős szolgáltatásról vagy felhőerőforrásról, a repó
  láthatóságáról és a licencről a tulajdonos külön dönt.
- **Mi kerülhet a repóba.** Csak megosztható anyag. Nem kerülhet bele:
  - személyes adat, hitelesítő adat és helyi beállítás;
  - jegyzet, gyakorlási előzmény és személyes adatbázis;
  - nyers modellhívás;
  - privát forráskód.
- **Előzmények.** A Git-előzmény a munka valódi menetét tükrözi.
- **Mikor kész valami.** Egy modul akkor kész, ha elejétől a végéig működik, tesztek
  tartoznak hozzá, és az ellenőrzése le van írva.
- **Docker.** Használható, de minden alapvető tanulási funkció nélküle is működik.

## Mi legyen egy fejezetben

Minden egység teljesen megírt, önmagában is megálló fejezet. Az 1. fejezet Word-változata
kiindulópont, nem a végeredmény. Minden témához tartozik:

- tankönyvi mélységű elmélet az alapoktól;
- az előfeltételek, ott tanítva, ahol szükség van rájuk;
- a szakkifejezések magyarul és angolul, közérthetően megmagyarázva;
- ábrák és folyamatábrák, ahol segítenek, interaktív animációval;
- fokozatosan nehezedő, futtatható példák, soronkénti magyarázattal;
- önállóan megoldandó programozási és hibakeresési feladatok;
- valódi rendszergazdai és vállalati példák;
- az ügynökprojekt és a StackLab saját megoldásainak elemzése;
- más megoldások, előnyeikkel és hátrányaikkal;
- gyakori hibák és félreértések;
- önellenőrző kérdések, gyakorló- és vizsgafeladatok, részletes megoldással;
- korábbi fejezetekre épülő projektek.

A szakmai állításokat hivatalos dokumentációval, szabvánnyal, megbízható szakirodalommal
vagy megismételhető kísérlettel vetjük össze. A futtatható példákat ténylegesen
lefuttatjuk.

A hosszt az szabja meg, mire van szüksége egy kezdőnek ahhoz, hogy értse és alkalmazza a
témát. Oldalszámkorlát egyik irányban sincs.

A tananyagnak AI-asszisztens nélkül is megtanulhatónak kell lennie. A végén a tanuló
hasonló rendszereket tud tervezni, építeni, tesztelni, üzemeltetni és bővíteni.

Az [1. fejezetszabvány](../authoring/chapter-standard.md) ezekből a követelményekből
ellenőrzéseket készít ([ADR 0009](../adr/0009-chapter-standard.md)).

## Ami az átnézés közben került hozzá

- A repó láthatóságát bejelentkezett API-kérés ellenőrzi. A 404 nem bizonyíték, és ha az
  eredmény bizonytalan, a feltöltés elmarad.
- A fejlesztési folyamatnak fizetős GitHub-funkciók nélkül is működnie kell.
- Az „ellenőrzött” állapothoz legalább egy AI-tól független bizonyíték kell. Két egyező
  AI-válasz nem elég.
- Egy nyilvántartás az első naptól minden tervezett fejezetet felsorol. A v1.0 feltétele a
  teljes, ellenőrzött tananyag.
- A tanulás a v0.3-mal kezdődik, a fejlesztés közben is folytatódik.
- Egy mérföldkő csak azokat a funkciókat kéri számon, amelyek addigra megvannak.
- A StackLab az ügynökprojekt mellett második esettanulmányként önmagát is tanítja. A
  példák az egyes témákhoz kapcsolódnak. A valódi problémákból, sikertelen
  próbálkozásokból és javításokból hibakeresési feladatok lesznek. Kísérletezéshez külön
  másolat készíthető, a tanuláshoz használt példány közben működik tovább.
- Új csomagok: számítástechnikai alapok (F), webes felület (W), biztonság és
  megbízhatóság (S), záróprojektek (X).
- Interaktív ábrák, animációk és szimulációk mindenhol, ahol segítik a megértést. A
  program részei, ezért internet nélkül is működnek.
- Az állításokat a tartalom minden változásakor újra ellenőrizzük, nem csak
  megírásukkor.
- Internet nélkül is olvasható, szabadon felhasználható források, fokozatosan elhagyott
  segítségű kidolgozott példák, és a kérdések elemzése
  ([ADR 0011](../adr/0011-adaptive-learning.md)).
