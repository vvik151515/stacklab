# Tanoda

[English version](README.md)

A Tanoda helyi tanulási környezet programozáshoz, AI-hoz és platformmérnöki munkához. A leckék Markdown és YAML formátumú tartalomcsomagok, futtatható feladatokkal. A leckék minden szakmai állításához bizonyíték tartozik: hivatalos forrás, tesztfuttatás vagy mérés.

A Tanoda általános célú oktatórendszer: offline, átlagos számítógépen fut, és nem kell hozzá AI-modell. Az első kurzus egy valódi AI-agent projektet használ esettanulmánynak. A motor nem függ a kurzustól: egy új kurzus egy új tartalomcsomag.

## Állapot

Korai fejlesztés. A **v0.2.0** (első függőleges szelet) kiadva; a tanulási út első szakasza (P1–P4) megírva és gépileg ellenőrizve, a munka a **v0.3** funkcióin folyik. A mérföldkövek a [roadmapben](docs/roadmap.md) vannak.

Ami ma működik:

- `tanoda registry`: ellenőrzi a tananyag-nyilvántartást (103 tervezett fejezet), kiszámolja a fejezetenkénti készültséget, és vizsgálja a mérföldkő-kapukat.
- `tanoda privacy-scan` és `tanoda repo-check`: ezek az őrök tartják távol a privát anyagot a repótól, és csak akkor engedik a pusht, ha a GitHub-repó bizonyíthatóan privát.
- `tanoda content`: a fejezeteket JSON AST-vé alakítja, és a [tartalomformátum](docs/content-format.md) szerint ellenőrzi. A kódhivatkozások elavultnak jelölődnek, ha a hivatkozott kód megváltozik.
- `tanoda qa run <fejezet>`: elkülönítve lefuttatja a fejezet példáit, ellenőrzi a várt kimenetüket és az állítások bizonyítékait, és dimenziónként rögzíti az eredményt.
- `tanoda serve`: a helyi tanulóalkalmazás a `127.0.0.1` címen: olvasó, kódlabor futtatással, lépésenkénti nyomkövetéssel és ellenőrzött feladatokkal, munkafelület, Word-export.
- `tanoda review`: a fejezetenkénti ellenőrzési lap (`REVIEW.md`), amely a gépi és az emberi ellenőrzést külön mutatja.
- `tanoda no-stub`: hibát jelez, ha a motor kódjában helyőrző maradt.
- Git hookok és egy helyi minőségi kapu. A GitHub Actions ki van kapcsolva ([ADR 0008](docs/adr/0008-local-gate-only.md)), ezért minden ellenőrzés helyben fut.

A generált [tananyag-állapot](docs/curriculum/STATUS.md) fejezetenként mutatja a készültséget.

## Követelmények

- Windows 10/11 PowerShell-lel (a CLI és a tesztek Linuxon és macOS-en is futnak)
- Python 3.12
- [uv](https://docs.astral.sh/uv/)
- Git

## Telepítés

```powershell
git clone <repository-url> tanoda
cd tanoda
uv sync
scripts\install-hooks.ps1
```

Az `install-hooks.ps1` csak ebben a repóban állítja be a `core.hooksPath`-t.

## Tanulás

A tanulóalkalmazás indítása: kattints duplán a repó gyökerében lévő `Tanoda.cmd` fájlra. Megnyílik a böngészőben a `127.0.0.1` címen; leállítani a parancsablak bezárásával vagy Ctrl+C-vel lehet.

Parancssorból bármelyik mappából: `scripts\tanoda.ps1 serve --open`. A `uv run tanoda ...` csak a repó mappájából működik; máshol ezt a hibát adja: `error: Failed to spawn: tanoda`.

## Használat

```console
> uv run tanoda registry check
registry: OK - 103 chapters in 14 stages, 23 dimensions (feature level v0.1)

> uv run tanoda registry gate --milestone v0.3 --limit 3
gate v0.3: FAIL (60 missing)
  - P1/theory: feature not implemented yet (needs v0.2)
  …

> uv run tanoda privacy-scan
privacy-scan (tracked files; 14 rules, 5 local): 0 finding(s), 0 suppressed
```

- **Kapu:** egy mérföldkő csak azokat a dimenziókat követeli meg, amelyek funkciója addigra elkészül.
- **`tanoda registry report`:** újragenerálja az állapotoldalt.
- **`tanoda privacy-scan`:** a `--staged` és a `--history` kapcsolóval a stage-elt változásokat, illetve a teljes előzményt vizsgálja.
- **`tanoda repo-check`:** a saját Git-hitelesítéssel ellenőrzi, hogy a repó privát.
- **`tanoda status`:** kiírja az ágat, az utolsó commitot, a következő lépést és a tananyag összesítését.

## Fejlesztés

```powershell
scripts\check.ps1
```

**Mit futtat:** ruff, mypy (strict), pytest, a privacy-scan, a nyilvántartás és a tartalom ellenőrzése, valamint a no-stub kapu.

**Hol fut még:** a pre-push hook minden push előtt lefuttatja, és emellett átvizsgálja az előzményt, valamint ellenőrzi a repó láthatóságát.

**Részletek** (munkafolyamat, commit-konvenció, definition of done): [docs/development.md](docs/development.md).

## Dokumentáció

- [Követelmények](docs/requirements.md)
- [Architektúra](docs/architecture.md)
- [Roadmap](docs/roadmap.md)
- [Döntési jegyzőkönyvek (ADR)](docs/adr/)
- [Változásnapló](CHANGELOG.md)

## Hogyan készül a projekt

- **A karbantartó dolga:** meghatározza a követelményeket és a terjedelmet, jóváhagyja az architektúrát és minden rögzített döntést, átnézi és teszteli az eredményt.
- **Az AI szerepe:** a megvalósítás nagy részét és a tananyag első változatát egy AI kódolóasszisztens írja. A Tanoda futásához viszont soha nem kell AI-modell ([ADR 0010](docs/adr/0010-general-purpose-and-ai-free.md)).
- **Ezért semmi sem számít ellenőrzöttnek attól, hogy jól néz ki, vagy hogy az asszisztens egyetért önmagával:**
  - a tananyag állításaihoz független bizonyíték kell ([ADR 0006](docs/adr/0006-evidence-model.md));
  - a kódra ugyanazok a tesztek és ugyanaz a minőségi kapu vonatkozik, mint bármely más változásra.
- **Kézzel írt munka:** a kézzel írt PR-ek `hand-written` címkét kapnak.

## Licenc

Licencet még nem választottunk. Minden jog fenntartva.
