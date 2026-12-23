# A tananyag

Ebben a mappában van minden, amit a tanuló olvas, és semmi nem a StackLab programkódja:
a motor ezeket a fájlokat olvassa be, ellenőrzi, és futtatja a bennük lévő példákat
([döntés](../docs/adr/0003-content-as-data.md)).

| | |
| --- | --- |
| [`registry.yaml`](registry.yaml) | minden tervezett fejezet: sorrend, előfeltételek, szakasz, mérföldkő |
| [`syllabus.yaml`](syllabus.yaml) | melyik fejezet tanítja a Python melyik elemét. Egy példa csak azt használhatja, ami előtte volt |
| [`competencies.yaml`](competencies.yaml) | a készségek, amelyekhez a fejezetek tartoznak |
| [`packs/`](packs) | a kész fejezetek |
| [`templates/`](templates) | egy új fejezet kiindulópontja |

## Csomagok

Egy fejezet azonosítója a csomag betűje és egy szám: a `P3` a *Programozási alapok*
harmadik tervezett fejezete. Az azonosító azt mondja meg, hová tartozik a fejezet, nem
azt, mikor kerül sorra. A tanulás sorrendje a nyilvántartásban van, címekkel együtt pedig
a [tananyag állapota](../docs/project/curriculum-status.md) oldalon.

| Csomag | Téma | | Csomag | Téma |
| --- | --- | --- | --- | --- |
| `P` | Programozási alapok | | `O` | Üzemeltetés és platform |
| `F` | Számítástechnikai alapok | | `L` | Üzemeltetési gyakorlatok |
| `D` | Fejlesztői gyakorlat | | `W` | Webes frontend |
| `E` | Mérnöki gyakorlat | | `S` | Biztonság és megbízhatóság |
| `R` | Idegen kód olvasása | | `K` | Szakaszprojektek |
| `M` | Első modell | | `N` | Önálló próbák |
| `A` | AI-alapok | | `X` | Záróprojektek |
| `G` | MiniAgent | | `I` | Szakmai kommunikáció és karrier |
| `T` | A StackLab mint esettanulmány | | | |

Egy csomagnak az első kész fejezetétől van itt mappája.

## Egy fejezet mappája

Például a [`packs/P/P3`](packs/P/P3):

| | |
| --- | --- |
| `chapter.md` | a szöveg, a példák, a feladatok, a segítségek és a megoldások |
| `claims.yaml` | a kiemelt állítások és a forrásaik: cím, szó szerinti idézet, az ellenőrzés dátuma |
| `checks/` | ami a feladatokat elbírálja. A `_wrong_` és `_ok_` fájlok ismert hibás és szokatlan, de jó megoldások, ezeken próbáljuk ki az ellenőrzőket |
| `projects/` | a fejezetről fejezetre növekvő program |
| `data/`, `start/` | egy példához vagy feladathoz tartozó fájlok |
| `qa/` | a `stacklab qa run` által írt eredmények, soha nem kézzel |
| `REVIEW.md` | generált lap: mit ellenőrzött a gép, és mit kell még embernek elolvasnia |

A fejezetek mellett egy csomagban van a `glossary.yaml` (szójegyzék), a `situations/`
(helyzetek, amelyeket egyik fejezet sem mutat meg) és a `challenges/` (feladatok,
amelyekhez több fejezet kell).

A szabályok a [tartalomformátumban](../docs/authoring/content-format.md) és a
[fejezetszabványban](../docs/authoring/chapter-standard.md) vannak.
