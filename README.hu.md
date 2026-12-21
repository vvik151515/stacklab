# Tanoda

*[English version](README.md)*

A Tanoda helyi, moduláris oktatási keretrendszer, szakmai referenciaprojektként építve. Három fő vonása:

- **Hitelesített tananyag.** Minden szakmai állítás mellett ellenőrizhető forrás, futtatás vagy mérés áll. Ami bizonyíték nélküli, azt a felület jelöli, és soha nem számonkérhető.
- **Valódi gyakorlás.** Az interaktív kódlaborban valódi Python fut, lépcsőzetes gyakorlósorokkal, lépésenkénti végrehajtással és vizualizációkkal.
- **Mérnöki munkamódszer.** A fejlesztés kis commitokban, tesztekkel, CI-vel és dokumentált döntésekkel halad.

Az első kurzus egy valódi AI-agent projekten keresztül tanítja a programozási, AI- és platformmérnöki alapokat. A motor kurzusfüggetlen: egy új kurzus új tartalomcsomag, nem motormódosítás.

> **Állapot: korai fejlesztés (a v0.1 folyamatban).** Ami lent „tervezett”, az még nem létezik.
> - Az élő állapot: [`docs/dev/STATUS.md`](docs/dev/STATUS.md).
> - A tananyag állapota: [`docs/curriculum/STATUS.md`](docs/curriculum/STATUS.md).

## Elvek

- **Helyi működés.** A szerver csak a `127.0.0.1`-en figyel. Egyszeri telepítés után a tanuláshoz nem kell internet.
- **A tartalom adat.** A fejezetek kiterjesztett Markdown + YAML formátumúak. Ugyanabból a forrásból készül a webes olvasó, a Word, a PDF és a diasor.
- **A hitelesítés önálló modul.** A várt kimeneteket, a mintamegoldásokat és a teszteket is AI-tól független bizonyítékkal ellenőrizzük ([ADR 0006](docs/adr/0006-evidence-model.md)).
- **Adatvédelmi zónák.** A repóban csak megosztható anyag van. A privát tartalomcsomagok és a tanulási adatok a repón kívül vannak, ezt automatikus őrök biztosítják ([ADR 0004](docs/adr/0004-privacy-zones.md)).
- **Őszinte állapot.** Egy modul akkor kész, ha végponttól végpontig működik, tesztelt, és az ellenőrzése dokumentált. Egy felület vagy egy helyőrző nem számít késznek.

## Dokumentáció

| Téma | Hol |
| --- | --- |
| Vízió | [docs/vision.md](docs/vision.md) |
| Eredeti koncepció és teljes megvalósítási terv | [docs/concept/](docs/concept/) |
| Architekturális döntések | [docs/adr/](docs/adr/) |
| Fejlesztési folyamat, Definition of Done | [docs/dev/WORKFLOW.md](docs/dev/WORKFLOW.md) |
| Aktuális állapot és következő lépés | [docs/dev/STATUS.md](docs/dev/STATUS.md) |
| AI-támogatott fejlesztés | [docs/ai-assisted-development.md](docs/ai-assisted-development.md) |
| Változásnapló | [CHANGELOG.md](CHANGELOG.md) |

## Fejlesztői gyorsindítás (Windows, PowerShell)

Szükséges hozzá: Python 3.12, [uv](https://docs.astral.sh/uv/) és Git.

```powershell
uv sync
scripts\install-hooks.ps1
scripts\check.ps1
```

## Licenc

Licencet még nem választottunk. Amíg nincs, minden jog fenntartva.
