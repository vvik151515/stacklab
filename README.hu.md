# Tanoda

[English version](README.md)

A Tanoda helyi tanulási környezet programozáshoz, AI-hoz és platformmérnöki munkához. A leckék Markdown és YAML formátumú tartalomcsomagok, futtatható feladatokkal. A leckék minden szakmai állításához bizonyíték tartozik: hivatalos forrás, tesztfuttatás vagy mérés.

Az első kurzus egy valódi AI-agent projektet használ esettanulmánynak. A motor nem függ a kurzustól: egy új kurzus egy új tartalomcsomag.

## Állapot

Korai fejlesztés, a cél a **v0.1** (alapok). A mérföldkövek a [roadmapben](docs/roadmap.md) vannak.

Ami ma működik:

- `tanoda registry`: ellenőrzi a tananyag-nyilvántartást (78 tervezett fejezet), kiszámolja a fejezetenkénti készültséget, és vizsgálja a mérföldkő-kapukat.
- `tanoda privacy-scan` és `tanoda repo-check`: ezek az őrök tartják távol a privát anyagot a repótól, és csak akkor engedik a pusht, ha a GitHub-repó bizonyíthatóan privát.
- `tanoda content`: a fejezeteket JSON AST-vé alakítja, és a [tartalomformátum](docs/content-format.md) szerint ellenőrzi. A kódhivatkozások elavultnak jelölődnek, ha a hivatkozott kód megváltozik.
- `tanoda no-stub`: hibát jelez, ha a motor kódjában helyőrző maradt.
- Git hookok és egy helyi minőségi kapu. A GitHub Actions ki van kapcsolva ([ADR 0008](docs/adr/0008-local-gate-only.md)), ezért minden ellenőrzés helyben fut.

A webes felület, a kódlabor és a tananyag a v0.2–v0.3-ban jön. A generált [tananyag-állapot](docs/curriculum/STATUS.md) fejezetenként mutatja a készültséget.

## Követelmények

- Windows 10/11 PowerShell-lel (a CLI és a tesztek Linuxon és macOS-en is futnak)
- Python 3.12
- [uv](https://docs.astral.sh/uv/)
- Git

## Telepítés

```powershell
git clone https://github.com/vvik151515/python_training.git
cd python_training
uv sync
scripts\install-hooks.ps1
```

Az `install-hooks.ps1` csak ebben a repóban állítja be a `core.hooksPath`-t.

## Használat

```console
> uv run tanoda registry check
registry: OK - 78 chapters, 23 dimensions (feature level v0.1)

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

- **Az én dolgom:** én határozom meg a követelményeket és a terjedelmet, én hagyom jóvá az architektúrát és minden rögzített döntést, és én nézem át és tesztelem az eredményt.
- **Az AI szerepe:** a megvalósítás nagy részét egy AI kódolóasszisztens írja, az én irányításommal.
- **Ezért semmi sem számít ellenőrzöttnek attól, hogy jól néz ki, vagy hogy az asszisztens egyetért önmagával:**
  - a tananyag állításaihoz független bizonyíték kell ([ADR 0006](docs/adr/0006-evidence-model.md));
  - a kódra ugyanazok a tesztek és ugyanaz a minőségi kapu vonatkozik, mint bármely más változásra.
- **Ennek a szabálynak az oka:** az első fejezet több hibáját a saját átnézésem találta meg.
- **A kézzel írt munkám:** a saját PR-jeim `hand-written` címkét kapnak.

## Licenc

Licencet még nem választottunk. Minden jog fenntartva.
