# ADR 0006: A tananyag ellenőrzésének bizonyítékai

[English](0006-evidence-model.en.md) (eredeti)

- Állapot: elfogadva
- Dátum: 2026-12-21

## Helyzet

Ha ugyanaz az AI-folyamat írja a magyarázatot, a mintamegoldást, a várt kimenetet és a
teszteket, akkor egyetlen téves feltevés mindegyikbe bekerülhet, és minden zöld lesz. Az 1.
fejezet első kiadásában pontosan ez történt. A feladat megoldása és a szöveg egyezett
egymással, a valódi mérési táblázattal viszont nem, pedig azt kellett volna visszaadniuk. Egy
második AI egyetértése ezen nem segít: a hibáik összefügghetnek.

## Döntés

1. **A bizonyítékok fajtái.** Minden állításnál és várt eredménynél fel van jegyezve, milyen
   bizonyíték áll mögötte:

   | Fajta | Független az AI-tól? | Mit bizonyíthat |
   | --- | --- | --- |
   | `external-doc` (hivatalos dokumentáció, szabvány, RFC, tanulmány) | igen | leírt működés, szakmai tények |
   | `external-data` (a folyamaton kívül keletkezett adat: a projekt saját naplói, mérései, tesztjei) | igen | mért tények, várt eredmények |
   | `hand` (a tanuló saját, kézi ellenőrzése) | igen | kisebb várt eredmények, egy leírás helyessége |
   | `run` (tényleges futtatás, feljegyzett környezettel) | igen, de **csak** arról, mit tesz a kód | „ez a részlet X-et ír ki” |
   | `code` (a valódi projekt forrásának elolvasása, ellenőrző összeggel) | igen | „a projekt X-et tesz” |
   | `reference-run` (az AI által írt mintamegoldás futtatása) | nem | – |
   | `blind-run` (független AI-megoldás, csak a lezárt leírásból) | nem | csak kiegészítő ellenőrzés |
   | átnézés AI-jal | nem | hibát talál, helyességet soha nem bizonyít |

2. **Az „igazolt” állapothoz legalább egy, az AI-tól független bizonyíték kell, amely magáról
   az állításról szól.** Két AI egyetértése soha nem elég. Az AI saját megoldásának futtatása
   csak azt bizonyítja, mit tesz az a megoldás, azt nem, hogy helyes.

3. **Csak AI-tól származó bizonyíték.** Az ilyen elem állapota **„AI-n belül igazolt”**.
   Gyakorlásra használható, látható jelöléssel. Nem kerülhet vizsgába és tudáspróbába, és nem
   számít bizonyított készségnek a haladásban (M09).

4. **További védelem** az összefüggő hibák ellen (részletesen a tervben, M11):
   - a leírás készül el először, és ellenőrző összeg zárja le;
   - második megvalósítás, amely nem látta az elsőt;
   - a tesztek próbája elrontott megoldásokkal;
   - az ismerten rossz megoldásoknak el kell bukniuk;
   - a másképp megírt jó megoldásoknak át kell menniük;
   - a leírásból levezetett tulajdonságalapú és metamorf tesztek;
   - kanári-készlet: szándékosan elrontott állítások, kimenetek és tesztek, amelyeket minden
     ellenőrzésnek meg kell fognia.

## Ami még szóba jött

- **Több AI szavaz.** Elégséges bizonyítékként elvetve, mert a hibáik összefüggnek. Hibák
  keresésére megmarad.
- **A tanuló mindent kézzel ellenőriz.** Fő módszerként elvetve: nem bírja a mennyiséget, és a
  tanuló még csak most tanulja a témát. Ott használjuk, ahol nincs külső támpont, és a
  bizonytalannak jelölt pontokon.

## Következmények

- Néhány feladat csak gyakorlásra való marad, amíg nincs hozzá független támpont. A
  nyilvántartás ezt nyíltan mutatja.
- A tanuló kézi ellenőrzése egyben jóslási feladat is.
