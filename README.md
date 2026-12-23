<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="docs/img/stacklab-sotet.svg">
    <img src="docs/img/stacklab-vilagos.svg" alt="" width="84">
  </picture>
</p>

<h1 align="center">StackLab</h1>

<p align="center">
  Interaktív programozótananyag az első Python-soroktól az összetett rendszerek megértéséig.<br>
  A saját gépeden fut, a példáit, a feladatait és a forrásait pedig automatikusan ellenőrzi.
</p>

<p align="center">
  <a href="README.en.md">English</a> ·
  <a href="#a-projekt-története">A projekt története</a> ·
  <a href="#hogyan-marad-megbízható">Hogyan működik</a> ·
  <a href="#kipróbálás">Kipróbálás</a> ·
  <a href="docs/README.md">Dokumentáció</a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/demo-dark.gif">
  <img src="docs/img/demo-light.gif" alt="Rövid felvétel. Egy példa soronként fut le: a kód mellett látszik, melyik feltétel lett igaz, a folyamatábra pedig a bejárt utat mutatja. Utána egy hibás megoldás ellenőrzése, javítása és a sikeres ellenőrzés következik.">
</picture>

*A 3. fejezetből: egy példa soronként, majd egy feladat, amelynek a megoldása a tartományok határán hibázik.*

## A projekt története

A StackLab ötlete egy saját, helyben futó, moduláris AI-ügynök fejlesztése közben született. Ahogy az a projekt egyre összetettebb lett, egyre fontosabbá vált számomra, hogy mélyebben értsem a mögötte álló technológiákat, a szoftverarchitektúrát és a fejlesztési döntéseket.

Rendszergazdai tapasztalatomra építve olyan interaktív tanulási környezetet szerettem volna létrehozni, amely a programozás alapjaitól indul, és valódi informatikai problémákon át vezet el az összetett rendszerek megértéséig. A feladatok ezért portszámokról, naplófájlokról, mentésekről és betelő lemezekről szólnak, és ezért készül közben egy szervermonitor, amely fejezetről fejezetre többet tud.

A fejlesztés során maga a StackLab is esettanulmánnyá vált. A működése, az architektúrája, a hibái és a fejlesztési döntései a tananyagban is megjelennek.

Hosszú távú célom, hogy mindkét rendszert önállóan tartsam karban és fejlesszem tovább, és hogy szakmailag meg tudjam ítélni az AI által készített megoldásokat.

## Mit tud

**Megmutatja, mi történik a programban.** Minden példa átírható, futtatható és soronként léptethető. Látszik, melyik feltétel lett igaz, mit számolt ki a Python egy soron belül, és melyik ág maradt ki.

**Megmondja, mi a hiba.** Az ellenőrzés más bemenetekkel is kipróbálja a megoldást, és megnevezi, melyiknél mi romlott el.

<table>
  <tr>
    <td width="50%"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/understanding-dark.png"><img src="docs/img/understanding-light.png" alt="Egy tanulási cél állapota: megértés 77, ismert feladat 85 százalék, új helyzet még nincs, alatta az, ami az elsajátításhoz hiányzik"></picture></td>
    <td width="50%"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/img/clocks-dark.png"><img src="docs/img/clocks-light.png" alt="Három város órája az őszi óraátállítás éjszakáján: valójában egy órával több telt el, mint amennyit a falióra mutat"></picture></td>
  </tr>
  <tr>
    <td><b>Méri a megértést.</b> Tanulási célonként külön becsli az elméletet, az ismert feladatokat és az új helyzeteket, és megmondja, mi hiányzik még.</td>
    <td><b>Kipróbálható ábrák.</b> Itt az őszi óraátállítás éjszakája: a falióra egy órával kevesebbet mutat, mint amennyi eltelt.</td>
  </tr>
</table>

- **Visszahozza, amit elfelejtenél.** Időzített ismétlés, és a saját hibáid gyűjteménye.
- **Tervezni is tanít.** A nagyobb feladatoknál előbb a próbaesetek és a lépések készülnek el, és csak utána a kód.

Az összes funkció képekkel: [Funkciók](docs/guide/features.md)

## Hogyan marad megbízható

Egy tananyag úgy is elromolhat, hogy senki nem veszi észre: elavul egy kimenet, vagy egy feladat elfogadja a hibás megoldást is. A StackLab ezért a fejezeteket is teszteli, nem csak a kódot.

| Kérdés | Hogyan derül ki | Kód |
| --- | --- | --- |
| Tényleg ezt írja ki a program? | Minden példa lefut, és a kimenetnek egyeznie kell a leírttal. | [`qa/runner.py`](engine/stacklab/qa/runner.py) |
| Csak már tanított elemet használ? | A kód szintaxisfáját összeveti a tantervvel. | [`core/constructs.py`](engine/stacklab/core/constructs.py) |
| Észreveszi a feladat a rossz megoldást? | Szándékosan elrontja a mintamegoldást, és elvárja, hogy az ellenőrzés elbukjon rajta. | [`qa/mutants.py`](engine/stacklab/qa/mutants.py) |
| Igaz, amit állít? | A kiemelt állításokhoz forrás tartozik, az idézetet az élő oldalon is megkeresi. | [`qa/sources.py`](engine/stacklab/qa/sources.py) |
| Elérhető minden tanulási cél? | Két kitalált tanuló végigjátssza a fejezetet: az egyik mindent tud, a másik elsőre mindent elront. | [`qa/measurable.py`](engine/stacklab/qa/measurable.py) |

## Felépítés

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/architecture-hu-dark.svg">
  <img src="docs/img/architecture-hu-light.svg" alt="A fejezetek szövegfájlok; a motor ellenőrzi őket, a helyi szerver kiszolgálja a böngészőt, külön folyamatban futtatja a tanuló kódját, és a repón kívül tárolja a haladását">
</picture>

Python 3.12, FastAPI és SQLite a háttérben, React és TypeScript a böngészőben.

- **A tananyag adat.** A fejezetek Markdown- és YAML-fájlok; a motor beolvassa, ellenőrzi és futtatja őket ([döntés](docs/adr/0003-content-as-data.md)).
- **Futás közben nincs AI.** A megértést klasszikus, megmagyarázható módszer becsli, modell nélkül ([döntés](docs/adr/0010-general-purpose-and-ai-free.md)).
- **Csak a saját gépen.** A szerver a `127.0.0.1` címen figyel, és más weboldal nem érheti el a kódfuttatót ([architektúra](docs/engineering/architecture.md)).

## Hogyan készül

A StackLab AI-támogatott fejlesztéssel készül. A koncepciót, a követelményeket, a prioritásokat és a fejlesztés irányát én határozom meg. A programkód, a tananyag és a dokumentáció jelentős részét, a commitüzenetekkel együtt, AI-kódolóasszisztens készíti. A kód és a commitok nyelve a szakmai szokás szerint angol, a tananyag és a dokumentáció elsősorban magyar.

Az elkészült részeket tanulóként próbálom ki, és a következő követelmények gyakran ebből születnek. Néhány példa, amely ma a rendszer része:

- a program ne igényeljen futás közben AI-t ([döntés](docs/adr/0010-general-purpose-and-ai-free.md));
- a megértést részenként mérje, külön az elméletet és a gyakorlatot ([döntés](docs/adr/0011-adaptive-learning.md));
- a lépésenkénti nézet azt mutassa, mit tett egy sor, ne az előtte lévő állapotot ([eset](docs/cases/the-value-from-before-the-line.md));
- a repó láthatóságát csak pozitív bizonyíték igazolja ([eset](docs/cases/a-404-is-not-proof.md)).

A változtatásokat automatizált tesztek kísérik, a tananyag állításait a program a forrásaikkal is összeveti. Minden hibajavításhoz teszt tartozik, a tanulságosabbakról pedig [külön leírás](docs/cases/README.md) készül.

## Állapot

Az első 23 fejezet kész: Python-alapok, adatábrázolás, fejlesztői munkahely, tesztelés, hibakeresés, fájlok, kivételek, adatformátumok. Ez 439 lefuttatott példa és 462 ellenőrzött feladat. A teljes tanulási út 186 fejezet; a folytatás az [ütemtervben](docs/project/roadmap.md) van.

A tananyag és a felület magyar nyelvű. Az [állapotoldal](docs/project/curriculum-status.md) felsorolja a fejezeteket, és azt is, hogy bennük mi van már ellenőrizve és mi nincs.

## Kipróbálás

Windows 10 vagy 11, [uv](https://docs.astral.sh/uv/), Git, és az első indításhoz Node.js 24 kell hozzá.

```powershell
git clone https://github.com/vvik151515/stacklab.git
cd stacklab
.\StackLab.cmd
```

Az első indítás letölti a csomagokat, elkészíti a webes felületet, és megnyitja a böngészőben. Utána internet nélkül is működik. Részletek: [Telepítés és adatok](docs/guide/installation.md).

## Merre tovább

| Ha ez érdekel | Itt kezdd |
| --- | --- |
| hogyan működik a kód | [Kódséta: egy kattintás útja a programban](docs/engineering/code-tour.md) |
| miért így készült | [Döntések](docs/adr/README.md) |
| milyen hibák voltak, és mi lett belőlük | [Esetek](docs/cases/README.md) |
| hogyan készül egy fejezet | [Fejezetszabvány](docs/authoring/chapter-standard.md) |

## Licenc

A licencről még nincs döntés. Addig minden jog fenntartva. A felhasznált betűtípusok és csomagok
[külön jegyzékben](NOTICE.md) vannak.
