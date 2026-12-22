# Parancsok

A `tanoda` parancs a repó mappájából indul (`uv run tanoda ...`). Bármelyik
más mappából a `scripts\tanoda.ps1 ...` indítóval. A kimenetek ennek a
repónak a futtatásaiból valók; a tanulási út első szakasza (P1–P4) van
benne. Ha egy privát csomag is be van kötve a helyi konfigurációval, a
fejezetszámok eggyel nagyobbak.

## Tanulóalkalmazás

```console
> uv run tanoda serve --open
Tanoda: http://127.0.0.1:8765/  (stop with Ctrl+C)
```

Csak a `127.0.0.1` címen figyel, és minden API-hívás egy indításonként új
tokent kér. A repó gyökerében lévő `Tanoda.cmd` a `tanoda learn` parancsot
indítja: a stabil példányt, ha telepítve van, különben ezt a példányt.

## Stabil csatorna és gyakorlómásolatok

A tanuláshoz használt példány kiadott verzióról fut, a fejlesztői repó
mellett. A gyakorlómásolat a repó klónja kísérletezéshez. Mindkettő a
tanulói adatok helyén van, és egyikből sem lehet pusholni. A kimenetek egy
próbamappából valók (`<userdata>`); a v0.3.0 kiadás előtt a stabil
csatorna még nem telepíthető:

```console
> uv run tanoda stable status
stable: installed none, newest release none (<userdata>\stable\repo)

> uv run tanoda stable update
stable: no release with the stable channel yet (it needs v0.3.0 or later)

> uv run tanoda lab create gyakorlas --at v0.2.0
lab: created gyakorlas at v0.2.0 (a10d2ef4548b) in <userdata>\labs\gyakorlas\repo
     run it:  uv run --project <userdata>\labs\gyakorlas\repo tanoda serve --port 8790

> uv run tanoda lab list
gyakorlas            a10d2ef4548b  0 changed file(s)  <userdata>\labs\gyakorlas\repo
lab: 1 practice copy

> uv run tanoda lab reset gyakorlas
lab: gyakorlas is back at a10d2ef4548b

> uv run tanoda lab remove gyakorlas
lab remove: this deletes the copy and its data; repeat with --yes to confirm

> uv run tanoda lab remove gyakorlas --yes
lab: removed <userdata>\labs\gyakorlas
```

A `lab diff <név>` mindent mutat, ami a kiindulás óta változott, az új
fájlokat is. A stabil példány sosem lép vissza régebbi kiadásra, és nem
szerkeszthető: ha helyi változás van benne, a frissítés megáll.

## Tanulói adatok mentése

A haladás, a mentett kód és a saját értékelések a repón kívül, a tanulói
adatbázisban vannak. Az alkalmazás indításkor naponta egyszer magától ment;
az áttekintő oldal „Adataid” részében kézzel is lehet menteni és
visszaállítani. Parancssorból (a kimenet egy próbaadatbázisból való):

```console
> uv run tanoda backup create
backup: wrote <userdata>\backups\tanoda-2026-12-22T02-01-37Z-manual.sqlite ({'events': 1, 'code': 1, 'feedback': 1})

> uv run tanoda backup list
tanoda-2026-12-22T02-01-37Z-manual.sqlite      36864 B  {'events': 1, 'code': 1, 'feedback': 1}
backup: 1 backup(s) in <userdata>\backups

> uv run tanoda backup restore tanoda-2026-12-22T02-01-37Z-manual.sqlite
```

Visszaállítás előtt a mostani állapotról is mentés készül
(`...-before-restore.sqlite`), így a visszaállítás is visszavonható. A
legutóbbi 20 mentés marad meg; a visszaállítás előtti mentések mind.

## Tananyag-nyilvántartás

A nyilvántartás (`content/registry.yaml`) a tervezett fejezeteket, a
tanulási sorrendet és a fejezetenként mért készültségi szempontokat
(dimenziókat) írja le.

```console
> uv run tanoda registry check
registry: OK - 103 chapters in 14 stages, 22 dimensions (feature level v0.2)
```

A mérföldkő-kapu azt nézi, hogy a mérföldkőhöz tartozó fejezetek minden
szükséges szempontja kész-e. Egy szempontot csak akkor kér, ha a funkciója
addigra elkészül; a „feature not implemented yet” sorok ezért a v0.3
kiadásakor tűnnek el, amikor a motor funkciószintje v0.3 lesz. A nem
blokkoló szempontokat (független szakmai felülvizsgálat) nyitottként
listázza, de nem vár rájuk.

```console
> uv run tanoda registry gate --milestone v0.3 --limit 4
gate v0.3: FAIL (12 missing)
  - P1/ladder: feature not implemented yet (needs v0.3)
  - P1/exercises: feature not implemented yet (needs v0.3)
  - P1/quiz_exam: feature not implemented yet (needs v0.3)
  - P2/ladder: feature not implemented yet (needs v0.3)
  … and 8 more
```

Az állapotoldal ([docs/curriculum/STATUS.md](curriculum/STATUS.md))
generált fájl:

```console
> uv run tanoda registry report --check
registry: report is up to date
```

## Fejezetek ellenőrzése

A tartalomformátum és a fejezetszabvány ellenőrzése:

```console
> uv run tanoda content check P1 P2 P3 P4
content: 4 chapter(s) checked, 0 error(s), 0 warning(s)
```

A QA-futtatás elkülönítve lefuttatja a fejezet példáit, összeveti a
kimenetüket a fejezetben leírttal, ellenőrzi a bizonyítékokat, és a
feladatok ellenőrzését a mintamegoldással és az ismert hibás megoldásokkal
is kipróbálja (rövidítve):

```console
> uv run tanoda qa run P4
qa P4: content_hash d1944290c92c
  examples: 11/11 passed
  alternatives: done
  …
  source_verification: done
  theory: done
qa P4: OK
```

Az ellenőrzési lap (`REVIEW.md`) a négyféle ellenőrzést külön mutatja
([ADR 0014](adr/0014-four-kinds-of-verification.md)):

```console
> uv run tanoda review sheet --check P1 P2 P3 P4
review: 4 sheet(s) checked, all current

> uv run tanoda review status P1 P4
P1: independent in_progress
P4: independent in_progress
```

Független szakmai felülvizsgálatot csak az rögzíthet, aki ért a témához, és
nem írta a fejezetet:

```console
> uv run tanoda review record P4 --kind independent --by external-expert --verdict approved --notes "..."
```

Kódhivatkozás rögzítése (a hash miatt elavultnak jelölődik, ha a hivatkozott
kód változik):

```console
> uv run tanoda content ref --path engine/tanoda/registry.py --symbol _find_cycle
path=engine/tanoda/registry.py lines=276-302 sha256=f9715237dba5ddd208c95fe748c2622d5ab3cb01ce2bc4bc2bc2a93f75f1a287
```

## Adatvédelmi őrök

```console
> uv run tanoda privacy-scan
privacy-scan (tracked files; 16 rules, 7 local): 0 finding(s), 0 suppressed

> uv run tanoda repo-check
repo-check facts: {"http_status": 200, "full_name": "<tulajdonos>/<repó>", …, "private": true, "visibility": "private", "id": <id>}
repo-check: OK - repository verified private
```

A `privacy-scan --staged` a commitra váró változást, a `--history` a teljes
előzményt vizsgálja. A `repo-check` a saját Git-hitelesítéssel kérdezi le a
GitHubot, és a repó azonosítóját is ellenőrzi.

```console
> uv run tanoda no-stub
no-stub (engine/tanoda): 0 finding(s)
```

## A teljes kapu

```powershell
scripts\check.ps1
```

Sorban lefuttatja a ruffot, a mypy-t (strict), a pytestet, az adatvédelmi
szkennert, a nyilvántartás és a tartalom ellenőrzését, az ellenőrzési lapok
frissességét, a `no-stub`-ot és a webes típusellenőrzést. A pre-push hook
minden push előtt ezt futtatja.
