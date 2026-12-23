# Architektúra

[English](architecture.en.md)

A StackLab egyetlen program egyetlen gépen: egy Python-motor, egy helyi webszerver és
egy oldal a böngészőben. A tananyag nem része a programnak. Adat, amelyet a motor
beolvas, ellenőriz és futtat.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="../img/architecture-hu-dark.svg">
  <img src="../img/architecture-hu-light.svg" alt="A fejezetek szövegfájlok; a motor ellenőrzi őket; a helyi szerver kiszolgálja a böngészőt, külön folyamatban futtatja a tanuló kódját, a haladást pedig a repón kívül tárolja">
</picture>

Ez az oldal a részeket és a köztük lévő szabályokat írja le. Működés közben a
[kódsétán](code-tour.md) látod őket, egyetlen kattintást követve.

## Mi hol van

```
<egy mappa>/
├── stacklab/               a repó: motor, webes rész, nyilvános tananyag, dokumentáció, tesztek
├── private/                privát tananyagcsomagok, fejlesztési jegyzetek
├── userdata/               tanulónként egy mappa, mentések, a stabil példány
└── config.local.toml       a fenti két mappa helye
```

Csak az első van Gitben. A privát csomagokat és a tanulói adatokat a helyük
választja el, nem egy kivétellista: a betöltő visszautasít minden beállított
útvonalat, amely a repóba mutat ([ADR 0004](../adr/0004-privacy-zones.md)).

## A motor

Az `engine/stacklab/` feladatok szerint tagolódik. A jobb oldali oszlop szabály, nem
leírás: a [`tests/test_architecture.py`](../../tests/test_architecture.py) minden
importot elolvas, és elbukik, ha egy csomag olyat használ, amely őrá épül.

| Csomag | Mit csinál | Miről nem tudhat |
| --- | --- | --- |
| `core` | fává alakítja a fejezetet, és ellenőrzi a formátum és a fejezetszabvány szerint | tanulók, tárolás, szerver |
| `lab` | külön folyamatban futtat, léptet és ellenőriz egy programot | tanulók, tárolás, szerver |
| `viz` | kiszámolja az interaktív ábrák adatait | minden más |
| `learning` | megbecsüli, mit tud a tanuló, ismétlést és új helyzetet választ | tárolás, szerver |
| `storage` | profilok, adatbázis, mentések, a program példányai | becslés, szerver |
| `export` | Word-dokumentumot ír a fejezetből | becslés, tárolás, szerver |
| `qa` | ellenőrzi a tananyagot: példák, feladatok, források, célok | parancssor |
| `server` | az API és az oldal, a `127.0.0.1` címen | parancssor |
| `cli` | a `stacklab` parancs | – |
| `privacy`, `gh` | az őrök commit és feltöltés előtt | |

A `learning` eseményeket kap, és számokat ad vissza. Nem tudja, honnan jönnek az
események, ezért minden szám, amelyet a tanuló lát, egy tesztben is újraszámolható
egy eseménylistából.

A tanuló folyamatában futó programok (`lab/_harness.py`, `_tracer.py`, `_folder.py`,
`_situation.py`) semmit nem importálnak a motorból: az a folyamat nem látja.

## A szövegfájltól az oldalig

1. Egy fejezet egy mappa: benne a `chapter.md`, az állításainak forrásai és a
   feladatok ellenőrzői ([tartalomformátum](../authoring/content-format.md)).
2. A `core/parse.py` a Markdownból és a direktívákból fát készít, amely JSON-ként is
   leírható. Hibánál soha nem áll meg, csak feljegyzi, mit látott.
3. A `core/validate.py` és a `core/standard.py` megítéli a fát: jó-e a formátum, és
   megvan-e a fejezetben minden, amit a
   [fejezetszabvány](../authoring/chapter-standard.md) kér.
4. Az oldal, a Word-export és a kereső ugyanabból a fából készül. Egy teszt
   szövegenként összeveti vele a Word-fájlt.

A motorban nincs tananyag. Egy másik tananyag egy másik mappa
([ADR 0003](../adr/0003-content-as-data.md)).

## A tanuló kódjának futtatása

Minden futás új `python -I` folyamat egy üres, ideiglenes mappában, szűkített
környezettel, időkorláttal és a kimenet korlátjával (`lab/sandbox.py`). Erre három
dolog épül:

- **ellenőrzés**: a tanuló programja a feladat saját ellenőrzőfájlja mellé töltődik
  be, az pedig más bemenetekkel is kipróbálja, és megmondja, mi romlott el;
- **lépésenkénti nézet**: a program egyszer fut le `sys.settrace` alatt, minden lépés
  felvételre kerül, az oldal pedig a felvételt játssza le. A visszalépés azért
  pontos, mert semmi nem fut újra
  ([ADR 0032](../adr/0032-show-what-really-happens.md));
- **munka a tanuló saját mappájában**: az ellenőrzés a mappa másolatán fut
  ([ADR 0029](../adr/0029-work-in-the-learners-own-folder.md)).

Ez elválasztja egymástól a futásokat, és leállítja a végtelen ciklust. Szándékosan
ártó kód ellen nem véd: lásd [Korlátok](#korlátok).

## A szerver

A `server/app.py` négy részt rak össze:

- A `guard.py` dönti el, ki beszélhet a szerverrel. A szerver a tanuló kódját
  futtatja, ezért máshonnan származó weboldal nem érheti el. A `Host` fejlécben a
  helyi címnek kell állnia, és minden API-híváshoz token kell. A token minden
  indításkor új, és csak azon az oldalon szerepel, amelyet ez a szerver küldött ki.
- A `context.py` tartja a végpontok közös részeit. Egy végpont a paramétereiben
  nevezi meg, mire van szüksége: a tananyagra, a tanuló adatbázisára, a tanuló
  mérésére.
- A `routes/` mappában témánként egy fájl van.
- A `serve_page` küldi ki az elkészített oldalt. Az oldal hiányzó részére 404 a
  válasz, így egy frissítés közben nyitva hagyott lap észreveszi, és újratölti magát.

## A tanuló adatai

Minden tanulónak saját mappája van, benne egy SQLite-adatbázissal, egyszerű SQL-lel
írva (`storage/store.py`). A közepe egy eseménynapló: válasz, ellenőrzés, segítség,
megnyitott megoldás. Az eseményekhez csak hozzáírunk; az újrakezdés törli őket, de
előtte mentés készül. A becslések akkor számolódnak ki a naplóból, amikor szükség van
rájuk, ezért egy jobb szabály a régi eseményekre is alkalmazható
([ADR 0011](../adr/0011-adaptive-learning.md)).

Naponta egyszer mentés készül, és minden visszaállítás és újrakezdés előtt is. Egy
profil egyetlen fájlként átvihető egy másik gépre
([ADR 0016](../adr/0016-learner-profiles.md)).

## A tananyag ellenőrzése

A `stacklab qa run <fejezet>` lefuttatja a példákat, összeveti a kimeneteket, jó és rossz
megoldásokkal is kipróbálja az ellenőrzőket, és igazolja a forrásokat. Az eredmény a
fejezet mellé kerül, a `qa/status.json` fájlba, a szöveg hash-ével együtt. Ha a szöveg
változik, a hash már nem egyezik, és az eredmény elavultnak számít. Egy eredmény így
soha nem olvasható úgy, mintha egy másik változatról szólna.

A [nyilvántartás](../../content/registry.yaml) felsorol minden tervezett fejezetet az
előfeltételeivel. A rögzített eredményekkel együtt ebből készül a
[tananyag állapota](../project/curriculum-status.md) és a mérföldkövek ellenőrzése.

## A webes rész

A `web/` React és TypeScript, és csak a felület elkészítéséhez kell: a kész oldal néhány
statikus fájl. Kirajzolja a fejezet fáját, a futtatást, az ellenőrzést és a mérést
viszont a szerverre hagyja.

Minden oldal akkor töltődik be, amikor először megnyitják, és a kódszerkesztő is
([ADR 0040](../adr/0040-quality-tools-for-the-web-part.md)). Néhány ábra a böngészőben
számol; ezek modelljeit Python-tesztek futtatják, és a valódi eszközzel vetik össze
([ADR 0034](../adr/0034-a-figure-made-for-its-topic.md)). A színeket, a betűket és az
elrendezést a [felület szabályai](design-system.md) írják le.

## A program példányai

A tanuló nem abból a példányból tanul, amelyet éppen fejlesztünk. A `StackLab.cmd` a
**stabil példányt** indítja, ha van ilyen: ez egy klón a legújabb kiadás címkéjén. Ha egy
frissítés nem sikerül, a korábbi változat marad a helyén. A **gyakorlómásolat**
(`stacklab lab`) saját tanulói adatokkal rendelkező klón, kísérletezéshez. Egyikből sem
lehet feltölteni ([ADR 0007](../adr/0007-tanoda-as-case-study.md)).

## Korlátok

- **A tanuló kódja a tanuló jogaival fut.** A külön folyamat a balesettől véd, a
  szándéktól nem. Aki a saját kódját a saját gépén futtatja, annak ez vállalható
  kockázat. Több embert kiszolgáló szerverhez konténerek kellenének.
- **A profilnak nincs jelszava.** Két ember haladását elválasztja egymástól, de semmit
  nem rejt el.
- **A becslések nincsenek kalibrálva.** A szakirodalomból vett, rögzített
  paraméterekkel számolnak. Nincs elég tanulótól adat, amelyhez igazítani lehetne őket.
- **Csak Windowson próbáltuk ki.** A motor tiszta Python, a terminálos feladatok viszont
  a Windows PowerShellt használják.
- **A tananyag teljes szövege a memóriában van** a kereséshez. Ez 23 fejezetnél gyors,
  186-tal még nem mértük.
