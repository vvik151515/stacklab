# Parancsok

A `stacklab` parancs a repó mappájából indul (`uv run stacklab ...`). Bármelyik
más mappából a `scripts\stacklab.ps1 ...` indítóval. A kimenetek ennek a
repónak a futtatásaiból valók. Akinél a helyi konfiguráció privát csomagot is
beköt, ott a fejezetszámok nagyobbak.

## Tanulóalkalmazás

```console
> uv run stacklab serve --open
StackLab: http://127.0.0.1:8765/  (leállítás: Ctrl+C)
```

Csak a `127.0.0.1` címen figyel, és minden API-hívás egy indításonként új
tokent kér. A repó gyökerében lévő `StackLab.cmd` a `stacklab learn` parancsot
indítja: a stabil példányt, ha telepítve van, különben ezt a példányt. Ha a
repóban újabb kiadási címke van, előbb frissíti a stabil példányt. Ha a webes
felület még nincs meg, vagy régebbi a forrásánál, előbb elkészíti (ehhez Node.js
kell). Ha az alkalmazás már fut, csak megnyitja a böngészőben.

## Stabil csatorna és gyakorlómásolatok

A tanuláshoz használt példány kiadott verzióról fut, a fejlesztői repó
mellett. A gyakorlómásolat a repó klónja kísérletezéshez. Mindkettő a
tanulói adatok helyén van, és egyikből sem lehet pusholni. A kimenetek egy
próbamappából valók (`<userdata>`):

```console
> uv run stacklab stable status
stable: telepítve: nincs, legújabb kiadás: v0.4.3 (<userdata>\stable\repo)

> uv run stacklab stable update
stable: v0.4.3, itt: <userdata>\stable\repo

> uv run stacklab lab create gyakorlas --at v0.2.0
lab: elkészült: gyakorlas, innen: v0.2.0 (0a6f106cefd4), itt: <userdata>\labs\gyakorlas\repo
     indítás:  uv run --project <userdata>\labs\gyakorlas\repo tanoda serve --port 8790

> uv run stacklab lab list
gyakorlas            0a6f106cefd4  0 módosított fájl  <userdata>\labs\gyakorlas\repo
lab: 1 gyakorlómásolat

> uv run stacklab lab reset gyakorlas
lab: gyakorlas visszaállítva erre: 0a6f106cefd4

> uv run stacklab lab remove gyakorlas
lab remove: ez törli a másolatot és az adatait; ha biztos vagy benne, ismételd meg a --yes kapcsolóval

> uv run stacklab lab remove gyakorlas --yes
lab: törölve: <userdata>\labs\gyakorlas
```

A `lab diff <név>` mindent mutat, ami a kiindulás óta változott, az új
fájlokat is. A stabil példány sosem lép vissza régebbi kiadásra, és nem
szerkeszthető: ha helyi változás van benne, a frissítés megáll.

## Tanulói profilok és mentések

A haladás, a mentett kód és a saját értékelések a repón kívül vannak,
tanulónként külön mappában. Mindez az alkalmazás profiloldalán is
elérhető. Parancssorból (a kimenet próbaprofilokból való):

```console
> uv run stacklab profile list
d847d96fc115  Anna                     1 fejezet, utoljára használva: 2026-12-23T22:13:42Z
profile: 1 profil, itt: <userdata>\profiles

> uv run stacklab profile export anna.stacklab
profile: elkészült: anna.stacklab (1477 B)

> uv run stacklab profile import anna.stacklab
profile: beolvasva, a neve Anna (2) (0abed313f986): 1 esemény, 1 mentett kód, 0 jegyzet, 0 visszajelzés
```

Az `import` mindig új profilt készít, meglévőt nem ír felül. Mentésfájlt
(`.sqlite`) is elfogad.

Az alkalmazás naponta egyszer, a profil megnyitásakor magától ment. Ha több
profil van, a `backup` parancsnak meg kell adni, melyikről van szó:

```console
> uv run stacklab backup create
backup: több profil is van; nevezd meg az egyiket a --profile kapcsolóval (lista: `stacklab profile list`)

> uv run stacklab backup create --profile Anna
backup: elkészült: <userdata>\profiles\d847d96fc115\backups\stacklab-2026-12-23T22-13-45Z-manual.sqlite (1 esemény, 1 mentett kód, 0 visszajelzés)

> uv run stacklab backup list --profile Anna
stacklab-2026-12-23T22-13-45Z-manual.sqlite      45056 B  1 esemény, 1 mentett kód, 0 visszajelzés
backup: 1 mentés, itt: <userdata>\profiles\d847d96fc115\backups

> uv run stacklab backup restore stacklab-2026-12-23T22-13-45Z-manual.sqlite --profile Anna
backup: visszaállítva: stacklab-2026-12-23T22-13-45Z-manual.sqlite (1 esemény, 1 mentett kód, 0 visszajelzés)
        az előző állapot mentése: stacklab-2026-12-23T22-13-46Z-before-restore.sqlite
```

Visszaállítás és újrakezdés előtt a mostani állapotról is mentés készül
(`...-before-restore.sqlite`, `...-before-reset.sqlite`), így mindkettő
visszavonható. A legutóbbi 20 mentés marad meg; a visszaállítás előtti
mentések mind.

## Offline Python-dokumentáció

A profiloldal gombja és ez a parancs ugyanazt végzi. A `download` kb. 50 MB-ot
tölt le a docs.python.org oldalról; a többihez nem kell internet.

```console
> uv run stacklab docs status
docs: nincs letöltve

> uv run stacklab docs download
docs: letöltés: https://docs.python.org/3.12/archives/python-3.12-docs-html.zip
docs: Python 3.12.16, 10 MB, <userdata>\shelf\python-3.12.zip

> uv run stacklab docs remove
docs: nincs letöltve
```

## Tananyag-nyilvántartás

A nyilvántartás (`content/registry.yaml`) a tervezett fejezeteket, a
tanulási sorrendet és a fejezetenként mért készültségi szempontokat
(dimenziókat) írja le.

```console
> uv run stacklab registry check
registry: OK - 186 chapters in 19 stages, 22 dimensions (feature level v0.4)
```

A mérföldkő-kapu azt nézi, hogy a mérföldkőhöz tartozó fejezetek minden
szükséges szempontja kész-e. A „feature not implemented yet” sor azt jelzi,
hogy maga a funkció sincs még kész, csak egy későbbi kiadásban lesz. A nem
blokkoló szempontokat (független szakmai felülvizsgálat) nyitottként
listázza, de nem vár rájuk.

```console
> uv run stacklab registry gate --milestone v0.4
gate v0.4: PASS
  open, not blocking: 19 (e.g. P1/independent_review: in_progress)
```

Az [állapotoldal](../project/curriculum-status.md) generált fájl:

```console
> uv run stacklab registry report --check
registry: report is up to date
```

## Fejezetek ellenőrzése

A tartalomformátum és a fejezetszabvány ellenőrzése:

```console
> uv run stacklab content check
content: 23 chapter(s) checked, 0 error(s), 0 warning(s)
```

A QA-futtatás elkülönítve lefuttatja a fejezet példáit, összeveti a
kimenetüket a fejezetben leírttal, ellenőrzi a bizonyítékokat, és a
feladatok ellenőrzését a mintamegoldással és az ismert hibás megoldásokkal
is kipróbálja (rövidítve):

```console
> uv run stacklab qa run P4
qa P4: content_hash 8abd0fc1998e
  examples: 17/17 passed
  alternatives: done
  …
  source_verification: done
  theory: done
qa P4: OK
```

Az idézetek összevetése az élő oldalakkal. Ehhez internet kell, ezért sem a
kapu, sem a QA nem futtatja; az eredmény a dátummal együtt a fejezet
`qa/sources.json` fájljába kerül:

```console
> uv run stacklab sources check P1 P2 P3 P4
P1: 18 of 18 excerpt(s) confirmed on the live page
P2: 19 of 19 excerpt(s) confirmed on the live page
P3: 23 of 23 excerpt(s) confirmed on the live page
P4: 11 of 11 excerpt(s) confirmed on the live page
sources: OK
```

Az ellenőrzési lap (`REVIEW.md`) a négyféle ellenőrzést külön mutatja
([ADR 0014](../adr/0014-four-kinds-of-verification.md)):

```console
> uv run stacklab review sheet --check P1 P2 P3 P4
review: 4 sheet(s) checked, all current

> uv run stacklab review status P1 P4
P1: independent in_progress
P4: independent in_progress
```

Független szakmai felülvizsgálatot csak az rögzíthet, aki ért a témához, és
nem írta a fejezetet:

```console
> uv run stacklab review record P4 --kind independent --by external-expert --verdict approved --notes "..."
```

Kódhivatkozás rögzítése (a hash miatt elavultnak jelölődik, ha a hivatkozott
kód változik):

```console
> uv run stacklab content ref --path engine/stacklab/registry.py --symbol _find_cycle
path=engine/stacklab/registry.py lines=410-436 sha256=f9715237dba5ddd208c95fe748c2622d5ab3cb01ce2bc4bc2bc2a93f75f1a287
```

## Új helyzetek és összetett feladatok ellenőrzése

A fejezeteken kívüli gyakorlati feladatokat több sorsolt változatban
futtatja: a mintamegoldás lefut-e, csak tanított elemet használ-e, és minden
ismert hibát kiszűrnek-e az esetek:

```console
> uv run stacklab situations check
situations: 187 checked with 4 variant(s) each, 0 problem(s)
challenges: 8 checked with 4 variant(s) each, 0 problem(s)
```

## Adatvédelmi őrök

```console
> uv run stacklab privacy-scan
privacy-scan (tracked files; 15 rules, 7 local): 0 finding(s), 0 suppressed

> uv run stacklab repo-check
repo-check facts: {"http_status": 200, "full_name": "<tulajdonos>/<repó>", …, "private": false, "visibility": "public", "id": <id>}
repo-check: OK - repository verified public
```

A `privacy-scan --staged` a commitra váró változást, a `--history` a teljes
előzményt vizsgálja. A `repo-check` a saját Git-hitelesítéssel kérdezi le a
GitHubot, és a repó azonosítóját és feljegyzett láthatóságát is ellenőrzi.

```console
> uv run stacklab no-stub
no-stub (<repó>/engine/stacklab): 0 finding(s)
```

## A teljes kapu

```powershell
scripts\check.ps1
```

Egymás mellett lefuttatja a ruffot, a mypy-t (strict), a pytestet, az
adatvédelmi szkennert, a nyilvántartás, a tartalom és az új helyzetek
ellenőrzését, az ellenőrzési lapok frissességét és a `no-stub`-ot, a webes
részen pedig a típusellenőrzést, a Biome-ot és a teszteket. A pre-push hook
minden push előtt ezt futtatja.

## Csomag egy kiadáshoz

Egyetlen zip fájlba teszi a legutóbbi commit fájljait és a kész webes felületet,
hogy a tanuláshoz ne kelljen se Git, se Node.js. Ha nem commitolt változás van,
vagy a felület régebbi a forrásánál, megáll:

```console
> uv run stacklab package
package: <repó>\dist\StackLab-0.4.3.zip (10.3 MB)
```
