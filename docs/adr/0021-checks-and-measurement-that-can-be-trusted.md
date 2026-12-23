# ADR 0021: Megbízható ellenőrzők és mérés

[English](0021-checks-and-measurement-that-can-be-trusted.en.md) (eredeti)

- Állapot: elfogadva
- Dátum: 2026-12-22

## Helyzet

A P1–P7 fejezet átnézése olyan hibákat talált, amelyeket minden addigi ellenőrzés átengedett.
Az újbóli előállításuk megmutatta, hogy nem egyedi elírások, hanem hibafajták:

- **Túl engedékeny ellenőrzők.** Ha a mintamegoldások minden összehasonlítását megváltoztattuk
  (`>=` helyett `>`), 69 változtatásból 31-et egyetlen ellenőrzés sem vett észre. Aki a
  határértéknél hibázott, azt látta, hogy „minden ellenőrzés sikeres”.
- **Túl szigorú ellenőrzők.** Néhány a `200000` szöveget cserélte ki a tanuló programjában,
  ezért a `200_000` alakkal írt jó programot rossznak mondta.
- **Vizsgafeladat ellenőrzés nélkül.** Minden fejezet legnehezebb feladatát csak szemmel
  lehetett összevetni a megoldással.
- **Kérdések, amelyek elárulják magukat.** 100 kérdésből 76-nál a második válasz volt a jó. A
  sorrend csak az időzített ismétlésnél változott.
- **Emlékezettől növekvő becslés.** Az utóteszt olyan kérdéseket ismétel, amelyek magyarázatát
  a tanuló épp most olvasta, mégis tudásnak számított.

## Döntés

1. **Megváltoztatott összehasonlítások.** A `stacklab qa run` a mintamegoldás minden `<`,
   `<=`, `>` és `>=` jelét megváltoztatja, egyszerre egyet, és elvárja, hogy valamelyik
   ellenőrzés elbukjon. Az a változtatás, amely nem számít, indoklással a
   `checks/mutants.yaml` fájlba kerül. Hiba az is, ha egy ilyen bejegyzésre már nincs szükség.
2. **Másképp megírt jó programok.** A `checks/<check>_ok_*.py` programoknak át kell menniük. Az
   ellenőrző a `run_with` függvénnyel ad más kiinduló adatot, amely az értékadás teljes jobb
   oldalát cseréli, a program szövegét soha.
3. **Minden vizsgafeladathoz tartozik ellenőrzés**, kivéve azokat, amelyekre szavakkal kell
   válaszolni (`kind=design` vagy `kind=analysis`).
4. **A válaszok sorrendje mindenhol véletlenszerű:** olvasás közben, a tesztekben és az
   ismétlésnél. A feljegyzett sorszám az eredeti, így a korábbi válaszok jelentése nem változik.
5. **Az utóteszt csak a haladást mutatja.** Az előteszttel vetjük össze, és a becslésbe már nem
   számít bele.
6. **Az új helyzet dönt.** Az a cél, amelyhez tartoznak új helyzetek (ADR 0017), csak akkor
   számít elsajátítottnak, ha a tanuló legalább egyet elsőre megoldott. Addig az olvasó kiírja,
   hogy ez hiányzik.
7. **`isdecimal`, nem `isdigit`.** A `"²".isdigit()` igaz, az `int("²")` pedig hibát ad. A
   tanterv csak az `isdecimal` függvényt tanítja, ezért a későbbi fejezetekben az elemellenőrző
   elutasítja a másikat.

A szabályok a [fejezetszabvány](../authoring/chapter-standard.md) és az ellenőrzés részei, ezért
minden későbbi fejezetre érvényesek.

## Ami még szóba jött

- **Kész mutációs tesztelő** (mutmut, cosmic-ray). Az összehasonlításoknál sokkal többet
  változtat. Pytest-csomagként várná az ellenőrzőket, és sok olyan változtatást sorolna fel,
  amely nem számít. A fejezetek először a határértékeket tanítják, és az átnézés is ott talált
  hibát, ezért egyelőre csak az összehasonlítások változnak.
- **A válaszok kézi átrendezése** a mostani kérdéseket megjavítaná, a következőket nem.
- **Külön kérdéssor az utóteszthez** többet mérne, de kétszer annyi, azonos nehézségű kérdés
  kellene hozzá. Az új helyzetek már mérik, használható-e a tudás más környezetben.

## Következmények

- Egy fejezet ellenőrzése néhány másodperccel tovább tart.
- A becslés csökken ott, ahol az utótesztből származott. Válasz nem vész el: a becslés az
  eltárolt eseményekből készül.
- Az ellenőrzők továbbra sem bizonyítják, hogy a szöveg igaz. Egy rossz mondathoz, például ha
  „szorzunk” áll „osztunk” helyett, olvasó kell (ADR 0014).
