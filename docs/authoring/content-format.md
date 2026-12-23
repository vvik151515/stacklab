# Tartalomformátum

Ez a megállapodás a tartalomcsomagok és a motor között
([ADR 0003](../adr/0003-content-as-data.md)):

- a `stacklab.core.parse` a fejezetből JSON-ként is leírható fát (AST) készít;
- a `stacklab content check` ezt a fát az alábbi szabályok szerint ellenőrzi;
- a helyi kapu ugyanezt az ellenőrzést futtatja.

## Elrendezés

```
<a csomag gyökere>/
├── glossary.yaml            a [[kifejezés]] alakban használt szavak (nem kötelező)
└── <FEJEZET>/               a mappa neve a nyilvántartásbeli azonosító, pl. P1
    ├── chapter.md
    ├── claims.yaml          kötelező, ha a fejezetben van :::claim
    ├── qa/status.json       a QA írja, soha nem kézzel
    └── …                    képek, adatok, a feladatok fájljai
```

- **Nyilvános csomagok:** `content/packs/<CSOMAG>/`.
- **Privát csomagok:** a repón kívül, a `config.local.toml` fájlban felsorolva
  ([ADR 0004](../adr/0004-privacy-zones.md)).
- **Nyilvántartás:** a csomag betűjével kezdődő mappának szerepelnie kell a
  nyilvántartásban.

## `chapter.md`

**Fejléc**, YAML formában:

```yaml
---
id: P1                       # egyezzen a mappa nevével
title: Értékek, típusok, operátorok
title_en: Values, types, operators
---
```

**Törzs:** CommonMark és táblázatok, az alábbi bővítésekkel. Nyers HTML nem lehet benne: az
olvasó a fát rajzolja ki, soha nem HTML-t.

### Szójegyzék-hivatkozások

```
[[változó]]
[[változó|változók]]
```

Mindkét alak a csomag `glossary.yaml` fájljában lévő `változó` kifejezésre mutat:

```yaml
terms:
  változó: {hu: változó, en: variable}
```

Ha a csomagnak nincs szójegyzéke, az ellenőrző egyszer jelzi, hogy a kifejezéseket nem
tudta megnézni.

### Más fejezetek

Egy fejezetet a tanulási útban elfoglalt sorszáma nevez meg, a hivatkozásban pedig az
azonosítója áll:

```markdown
A kivételeket a [13. fejezet](chapter:P9) tanítja.
```

A `stacklab content check` összeveti a számot a tanulási úttal, és hivatkozás nélkül nem
fogad el fejezetszámot. Az olvasó megnyitja a fejezetet, ha már elkészült; egy tervezett
fejezet sima szöveg marad.

Ugyanannak a fejezetnek egy példáját vagy feladatát is a száma nevezi meg, soha nem az
azonosítója. A `content check` a számot az olvasás sorrendjével veti össze, és a
Word-export is ezt írja ki:

```
Nézd meg újra a [4. példát](example:ex4), aztán oldd meg a [2. feladatot](task:gy-port).
```

### Direktívák

```
:::név kulcs=érték kulcs="szóközös érték"
Markdown-törzs
:::
```

| Direktíva | Kötelező | Mit ellenőriz a `content check` | Mi tartozik még hozzá |
| --- | --- | --- | --- |
| `claim` | `id` | az `id` szerepel a `claims.yaml` fájlban | a bizonyítékai |
| `exercise` | `id` | egyedi `id` | a feladat fájljai és az ellenőrzője |
| `prediction` | `id` | egyedi `id` | a válasz rögzítése |
| `viz` | `id` | egyedi `id` | az ábra fajtája és adatai |
| `walkthrough` | `id` | egyedi `id` | a lépések adatai |
| `scenario` | `id` | egyedi `id` | tervezett (M07) |
| `case` | `id`, például `C001` | a feljegyzés létezik a `content/packs/T/cases/` mappában | |
| `code-ref` | `path`, `symbol` vagy `lines`, `sha256` | a fájl és a célja létezik, a hash egyezik | más repók (`repo=`) |

A [fejezetszabvány](chapter-standard.md) ezeket a direktívákat teszi hozzá:

- `prereq`, `figure`, `explain`, `hint`, `solution`;
- `practice`, `alternatives`, `misconception`;
- `check`, `exam`, `project`, `summary`.

Az `explain`, a `hint` és a `solution` az `id=` helyett `for=` mezőt kap.

Hibának számít az ismeretlen direktívanév, a nem `kulcs=érték` alakú mező és a lezáró `:::`
nélküli blokk. Egy azonosító egy fejezeten belül csak egyszer szerepelhet.

### Kódhivatkozások

A `code-ref` valódi kódhoz köt egy szövegrészt. Ha az a kód megváltozik, a fejezet elavult
jelzést kap.

```
:::code-ref path=engine/stacklab/registry.py symbol=_find_cycle sha256=<hash>
Körkeresés három színnel.
:::
```

- A `symbol` egy Python-függvény, -osztály vagy -értékadás. A metódusok neve pontozott
  (`Class.method`). A dekorátorok is a kijelölt részhez tartoznak.
- A `lines=10-24` bármilyen szövegfájlnál használható.
- A hash a kijelölt sorok SHA-256 értéke, LF sorvégekkel. Ez a parancs írja ki:

  ```
  uv run stacklab content ref --path engine/stacklab/registry.py --symbol _find_cycle
  ```

- A hiányzó hash hiba, és a hibaüzenet kiírja a jelenlegit. A nem egyező hash `stale`
  (elavult) figyelmeztetés.

### Kódblokkok

````
```python
print(2 ** 100)
```

```python runnable=false
for item in ...:
```
````

- A Python-blokkoknak le kell fordulniuk, kivéve a `runnable=false` és az `expect=error`
  jelölésűeket.
- Az `expect=error` olyan példát jelöl, amelynek hibával kell leállnia, például egy
  hibaüzenet bemutatásához. Szintaktikai hiba is lehet, például hiányzó behúzás. A QA a hiba
  sorát veti össze az `output` blokkal.
- Az `output` blokk egy példa várt kimenete:

  ````
  ```python id=ex2 level=1
  print(2**100)
  ```

  ```output for=ex2
  1267650600228229401496703205376
  ```
  ````

  Hétköznapi példánál a szabványos kimenettel vetjük össze. `expect=error` mellett a
  hibakimenet utolsó sorával, vagyis a kivétellel. A sorvégi szóközök, valamint az elején és
  a végén álló üres sorok nem számítanak.
- A `stdin` blokk egy példa billentyűzetes bemenete, soronként egy válasszal. A QA ezt adja a
  program `input()` hívásainak; az olvasó szerkeszthető mezőben mutatja. A begépelt szöveg nem
  íródik ki, ezért a várt kimenetben csak a kérdések szerepelnek:

  ````
  ```stdin for=ex3
  web01
  ```
  ````
- A `stacklab qa run <fejezet>` minden futtatható blokkot új, elkülönített értelmezőben
  (`python -I`) futtat, üres ideiglenes mappában, szűkített környezettel és időkorláttal.

### Fájlok a program mellett

A `file` blokk egy fájl abban a mappában, ahol a program elindul
([ADR 0035](../adr/0035-files-next-to-the-program.md)):

````
```file name=belepes.log for="ex1 gy-hibas"
08:02 anna sikeres
```

```file name=jelentes.txt after=ex5
anna: 1
```
````

- A `for=` azokat a példákat és feladatokat sorolja fel, amelyek ott találják a fájlt. Az
  olvasó mellettük mutatja, és a tanuló át is írhatja. Az ellenőrző az eredetit használja.
- Az `after=` a tartalom a példa lefutása után. A `qa run` összeveti.
- A `name` relatív útvonal, előre dőlő perjelekkel és kiterjesztéssel; `.py` fájl nem lehet.
- Az `encoding=cp1250` és a `newline=crlf` azt dönti el, milyen bájtok kerülnek a fájlba.
  Alapesetben UTF-8 és LF, és a fájl sorvéggel zárul.
- Egy ellenőrzőben a `with_files({"belepes.log": "…"}, stdin)` olyan mappában futtatja a
  programot, amelyben pontosan ezek a fájlok vannak, és azt adja vissza, amit a program kiír,
  valamint a mappa utána lévő állapotát. A szöveg a sorvégeivel együtt jön vissza; érték
  bájtsorozat is lehet. Az `ends_with(…)` ugyanezt teszi egy olyan programmal, amely
  leállíthatja magát, és a `SystemExit` szövegét is visszaadja (üres, ha a program a végéig
  futott). A többi segédfüggvényben az ilyen leállás hibának számít.

### Változtatható értékek, folyamatábrák és tervek

Egy példán a `vary=` azokat az értékeket nevezi meg, amelyeket az olvasó helyben átállíthat
([ADR 0032](../adr/0032-show-what-really-happens.md)):

````
```python id=ex3 level=2 vary="szazalek:60:100:0.5, nev:web01|db01"
nev = "web01"
szazalek = 85.0
```
````

- Egy szám alakja `név:min:max` vagy `név:min:max:lépés`, egy szövegé `név:első|második`, egy
  logikai értéké `név:False|True`.
- A programnak a névnek külön sorban, egyszerű értéket kell adnia.
- A QA minden szöveggel lefuttatja a példát, egy tartománynak pedig a két szélével és a
  közepével. A futás nem állhat le hibával, és a kimenetnek függnie kell az értéktől.

Minden olyan Python-példán, megoldáson és felvett futáson, amely dönt vagy ismétel, van egy
**Folyamatábra** gomb (legfeljebb 45 sorig). A `flow=open` kezdettől mutatja az ábrát.

A lépésenkénti nézetben a listát, tuple-t, szótárt vagy halmazt használó programnak
**Memória** gombja is van: balra a nevek, jobbra az objektumok, és minden névtől nyíl vezet
az objektumához. A `memory=open` kezdettől mutatja. Ott érdemes használni, ahol az a kérdés,
melyik név melyik objektumot jelenti.

A `plan` blokk egy magyarul leírt algoritmus. Az olvasó a folyamatábrája mellett mutatja:

````
```plan
kérd be a foglaltságot
ha legalább 90:
    írd ki: KRITIKUS
különben ha legalább 80:
    írd ki: FIGYELEM
különben:
    írd ki: OK
minden névre:
    írd ki a nevet
```
````

- A `ha …:`, a `különben ha …:` és a `különben:` döntést nyit; a `minden`, `amíg` vagy
  `ismételd` szóval kezdődő sor ciklust. Ami hozzájuk tartozik, beljebb áll.
- A terveket és a programokat a `web/src/flow.ts` ugyanazokkal a szabályokkal olvassa.

### Adatfájlok

Egy fejezethez kis adatfájlok tartozhatnak a `data/` mappában (`.json`, `.jsonl`, `.csv`,
`.txt`, `.log`). A példa vagy a feladat megnevezi, melyiket olvassa:

````
```python id=ex-d52 level=3 data=data/d52_answers.jsonl
with open("data/d52_answers.jsonl", encoding="utf-8") as f: ...
```
````

A futtató a megnevezett fájlokat ugyanazon a relatív útvonalon bemásolja abba az üres
mappába, ahol a kód fut. Több fájlt vessző választ el. A `data/` mappán kívüli útvonal hiba.
Az átmásolt mérési adatok forrása és SHA-256 értéke a `data/README.txt` fájlban áll, a hash-t
pedig egy `external-data` állítás rögzíti.

### Automatikusan ellenőrzött feladatok

````
:::exercise id=gy-parse kind=program check=gy_parse data=data/x.jsonl
A feladat szövege.
:::

```python starter=gy-parse
# innen indul a szerkesztő
```

```python solves=gy-parse
# a mintamegoldás; a „Megoldás megnézése” gomb után látszik
```
````

- A `checks/<ellenőrző>.py` fájlban `check_*(solution, stdout)` függvények vannak. A docstring
  a tanulónak megjelenő cím, az `assert` üzenete a visszajelzés, ezért megmondja, mit vártunk
  és miért. A `solution` a tanuló modulként betöltött kódja, az `stdout` az, amit a betöltése
  kiírt.
- Az ellenőrzőfájl megadhat bemenetet: `STDIN = "500\n365\n"`. A tanuló programja a betöltésekor
  ezt olvassa az `input()` hívásokkal.
- A `checks/<ellenőrző>_wrong_*.py` fájlok ismert hibás megoldások, tipikus hibánként egy. A
  `stacklab qa run` megköveteli, hogy a mintamegoldás minden ellenőrzésen átmenjen, minden
  hibás megoldás pedig legalább egyen elbukjon.
- A `checks/<ellenőrző>_ok_*.py` fájlok másképp megírt jó megoldások. Mindegyiknek át kell
  mennie.
- A `checks/mutants.yaml` a mintamegoldás olyan változtatásait sorolja fel, amelyek nem
  számítanak, mindegyiket `program`, `change` és `why` mezővel. A QA minden észrevétlen
  változtatásnál kiírja, mi kerüljön a `change` mezőbe. A `change` helyett a `part: main` (vagy
  egy függvény neve) egy egész részt fogad el, amelyet a feladat nem kér.
- Egy ellenőrzőben a `run_program(stdin)` más bemenettel újra lefuttatja a tanuló programját, és
  visszaadja, mit írt ki. A `run_with({"mp": 120})` név szerint, a `run_with(data={200000: 180})`
  a régi érték szerint cserél le egy kiinduló értéket; mindkettő a változókat és a kimenetet adja
  vissza.
- A kiírt jelentéshez: a `numbers(text)` a benne lévő számokat adja vissza előjellel, a
  `rounds_to(shown, exact)` a kiírt tizedesjegyek szerint veti össze a számot a pontos értékkel, a
  `shows(text, value, what, units, about, other)` pedig a mértékegységet és a feliratot is kéri,
  bárhol álljanak. A `typed_in(value)` megmondja, benne van-e maga a szám a programban; a
  megjegyzések nem számítanak.
- A `predicted(name, want, why)` azt ellenőrzi, amit a tanuló a program futtatása előtt írt egy
  változóba; a `why` a szabályra mutat. A `decides(out, want, options, given)` a lehetséges
  üzenetek közül pontosan egyet kér.
- Ha egy ellenőrzés szöveget ad vissza, az sikeres, és a tanuló látja a szöveget. Arra való, amit
  egy program meg tud mutatni, de megítélni nem.
- Egy vizsgafeladat mintamegoldása a `solution for=` blokk első Python-blokkja. Feladatnál
  helyette `solves=` blokk is lehet.
- Az API a feladat azonosítóját kapja (`/api/check/U1/gy-parse`); az ellenőrzőfájlt a szerver a
  `check=` mezőből keresi meg.
- A `starter` és a `solves` blokk a feladat kódja: példaként nem futnak, és nem kell hozzájuk
  `id` vagy `level`.
- A kiinduló kódnak magától le kell állnia. A `kind=debug endless=true` a kivétel: ott a
  tanulónak kell rájönnie, miért nem áll meg soha.
- A `kind=modify` egy működő program, amelyre új igény érkezik
  ([ADR 0031](../adr/0031-from-following-to-planning.md)). Kell hozzá `starter`, amely hiba
  nélkül fut, de még nem felel meg.
- A `wording=own` azt jelenti, hogy a feladat a kettőspont utáni szavakat a tanulóra bízza („írd
  le a saját szavaiddal, miért hibás a sor”). A tanuló saját próbaeseteiben ilyenkor a képernyő
  egy sorát csak a kettőspontig vetjük össze.
- A `follows=<id>` egy korábbi ellenőrzött feladatot nevez meg. A szerkesztő a tanuló arra adott
  saját megoldásából indul, vagy a mintából, ha azt nézte meg. A QA megköveteli, hogy a korábbi
  mintamegoldás itt ne legyen elég.
- A `recalls="P7.o5"` korábbi fejezetek olyan céljait nevezi meg, amelyekre a feladathoz vagy a
  vizsgafeladathoz szükség van ([ADR 0038](../adr/0038-introduced-is-not-learned.md)). A szöveg
  nem hivatkozhat arra a fejezetre, egy segítségnek viszont hivatkoznia kell rá. Az olvasó
  először csak annyit mond, hogy korábbi tudásra van szükség. Hogy melyikre, az a megoldással
  együtt jelenik meg: a feladat megoldása vagy három próbálkozás után.
- A `solves=<id> alt="Ciklus nélkül"` blokk egy második jó megoldás, saját névvel. A QA úgy
  futtatja, mint egy `_ok_` fájlt; az olvasó a minta alatt mutatja, a megoldás szövege pedig
  összeveti a kettőt.

### Terminálos munkamenetek

A `terminal` blokk azt mutatja, amit a tanuló a Windows PowerShellben lát
([ADR 0029](../adr/0029-work-in-the-learners-own-folder.md)):

````
```terminal id=t2 level=1 files="lakat.py=ex3" after=t1
> python lakat.py
A lakat nyitva
> git commit -m "Első változat"
[main (root-commit) …] Első változat
…
```
````

- A `> ` jellel kezdődő sor parancs, az alatta lévő sorok a kimenete. A QA begépeli a
  parancsokat, és összeveti a kimenetet.
- A `…` egy soron belül bármire illik, magában állva pedig akárhány sorra.
- A `files` előbb a megadott néven elmenti a példákat. A `start=<név>` a `start/<név>.py` fájlt
  futtatja. Az `after` előbb egy korábbi blokk parancsait gépeli be.
- A munkamenet egy `tanulas` nevű üres mappában indul. A kimenetben az útvonal `…\tanulas`
  alakban áll, mert az eleje minden gépen más.
- Példának számít: kell hozzá `id` és `level`, a parancsokat tartalmazó sorokhoz pedig egy
  `explain` blokk.

### Feladatok a tanuló saját mappájában

A `place=folder` egy `exercise`, `exam` vagy `project` elemen azt jelenti, hogy a tanuló a saját
szerkesztőjében és termináljában dolgozik, majd megadja a mappát. Az ellenőrzés egy másolaton
fut.

- A `checks/<ellenőrző>.py` fájlban `check_*(folder)` függvények vannak. A `folder` olvas
  (`read`), felsorol (`files`), programot futtat (`run`) és `git` parancsot hív; a `need_repo`
  azt kéri, hogy maga a mappa legyen repó. A metódusai az `engine/stacklab/lab/_folder.py`
  fájlban vannak.
- A minták szkriptek, amelyek a `folder.write`, a `folder.replace` és a `folder.commit` hívással
  töltik fel a mappát: a `<ellenőrző>_ref.py` a mintamegoldás, a `<ellenőrző>_wrong_*.py` és a
  `<ellenőrző>_ok_*.py` a többi.
- A `start=<név>` a `start/<név>.py` fájlra mutat, amely felépíti a feladat kiinduló mappáját. A
  tanuló az oldalon kérheti; a minták is innen indulnak.

### Kérdések, jóslások, ábrák és végigvezetések

- `check`: a válaszok listában állnak; `[x]` jelöli a jót, `[ ]` a rosszat. Egy tétel első sora a
  válasz, a többi a magyarázata. Több `[x]` esetén több jó válasz van. A részletes gondolatmenetet
  egy `solution for=` blokk adja.
- `prediction id= for=<példa>`: a tanuló leírja, mit ír ki a példa, aztán lefuttatja. A `lines=N`
  csak az első N sort veti össze.
- `walkthrough id= kind=request title=`: a lépések számozott listában állnak. Minden tétel
  félkövér címmel kezdődik, és a címben lévő `✗` a hibás ágat jelöli. A `kind=trace for=<példa>`
  helyette egy valódi futást vesz fel.
- `viz id= kind=<fajta>`: a paraméterek egy ```` ```json ```` blokkban állnak a direktíván belül, a
  törzs többi része a felirat. Az adatokat a szerveren a `stacklab.viz` számolja ki, így ugyanazt a
  kódot tesztek is futtatják.

A `viz` fajtái: `sampling`, `tokenizer`, `jsonscan`, `bits`, `encoding`, `nextword`, `terminal`,
`signature`, `grammar`, `numberline`, `parts`, `gitboard`, `caselab`, `probe`, `review`,
`commits`, `filecursor`, `excclimb`, `clocks`, `jsonpath`. Amelyiknek saját paraméterei vannak:

- **`bits`**: egy sor kapcsoló. `width` (4, 8 vagy 16), `value`, `show` (a `sum`, `hex`, `signed`,
  `count` közül bármelyik), `targets` (`{"text": …, "value": …}`, kézzel beállítandó számok), és
  `mask` az `op` mezővel egy második sorhoz és az eredményhez.
- **`encoding`**: karakterekre, kódpontokra és bájtokra bont egy szöveget. `samples`
  (`{"label": …, "text": …}`), `write`, `read` (ugyanazokat a bájtokat egy másik kódlap olvassa),
  `bits`, `names`.
- **`nextword`**: a tanuló azokkal a szavakkal folytat egy mondatot, amelyeket egy számlált modell
  megenged. `sentences`, `context` (hány szót néz vissza) és `choose` (ezt a számot a tanuló
  állítja be).
- **`terminal`**: egy utánzott PowerShell. `cwd`, `dirs`, `files` (útvonal, és amit a benne lévő
  program kiír) és `goals` (`text`, a feltétel pedig `cwd`, `has`, `says` vagy `who`).
- **`signature`**: megmutatja, egy begépelt hívás melyik értéke melyik paraméterhez kerül.
  `samples` (`{"header": …, "call": …}`) és `goals` (`text`, mellette `got` a várt értékekkel vagy
  `says` a probléma egy szavával).
- **`grammar`**: ABNF-szabályokhoz mér egy szöveget. `rules` (lista, az utolsó a cél) és `samples`.
- **`numberline`**: a tanuló bejelöli azokat a számokat, amelyeket egy mondat megenged. `first`,
  `last`, `items` (`{"text": …, "test": "3 <= n < 8", "why": …}`).
- **`parts`**: a tanuló szerepet ad egy mondat minden megjelölt részének. `roles` és `items`
  (`{"parts": [["text", "role"], ["text"]], "why": …}`); a szerep nélküli rész csak látszik.
- **`gitboard`**: a Git három helyének modellje, fájlonként egy szöveggel. `work`, `index`,
  `commits` (`{"id": …, "message": …, "files": …}`) és `goals`, amelyeket egymás után kell elérni
  (`text`, a feltétel pedig `status`, `commits`, `lost`, `work` vagy `ran`).
- **`caselab`**: hibás programokat rejt a tanuló saját próbaesetei mögé. A `rule` és a `broken`
  minden `steps` mezője (`why` indokkal) azt sorolja fel, hol kezdődik egy csoport, és onnantól mi
  a válasz (`[[0, "free"], [6, "paid"]]`); a bemenetet a `first`, a `last` és a `unit` írja le.
- **`probe`**: az `items` minden eleme egy hibás számítás. `input`, a várt eredmény (`want`) és a
  `steps` (`does`, `code`, ahol az `x` az előző lépés értéke, `value`); a hibás lépésnek is van
  `want` mezője, a tételnek pedig javított kódja (`fixed`). A tesztek minden `code` mezőt
  lefuttatnak, és összevetik az értékeket.
- **`review`**: egy kapott függvényt a kérése mellé tesz. Az `items` mezői: `request`, `code` (sorok
  listája) és `needs` (`text`, a kérdést eldöntő `lines`, amely üres, ha nincs ilyen, `holds`, és egy
  `call` azzal, amit adott (`got`), és amit a kérés vár (`want`)). A tesztek itt is lefuttatják a
  hívásokat.
- **`filecursor`**: egy szövegfájl az olvasás helyével, a memóriában várakozó szöveggel és a
  lemezzel. `name`, `text`, `write` (az írás gomb által hozzáfűzött sor) és `goals` (`text`, a `met`
  értéke `nothing`, `emptied`, `added` vagy `waiting`). A tesztek ugyanezeket a parancsokat egy valódi
  fájlon is kiadják.
- **`excclimb`**: egy rögzített, háromszintű program. Az olvasó beállítja, mi romoljon el, és melyik
  szinten milyen `except` sor álljon, aztán látja, mely sorok futottak le, hol keletkezett a kivétel,
  és hol állt meg. `goals` (`text`, a `met` értéke `row`, `file`, `hidden` vagy `honest`). A tesztek
  minden összeállítható programot lefuttatnak.
- **`clocks`**: egyetlen pillanatot visz végig több hely óráin. `places` (`name`, `zone`), `days`
  (`label`, `start` UTC szerint), `every` (két lépés közötti percek), `count` és `goals` (`text`, a
  `met` értéke `again`, `dates`, `closer` vagy `differs`). Az értékek a Python `zoneinfo` moduljából
  jönnek; a tesztek minden célt elérnek.
- **`jsonpath`**: egymásba ágyazott adatot mutat (`value`, a neve `name`) JSON-szövegként. Az olvasó
  kiválaszt egy értéket vagy begépeli a hozzá vezető utat, és minden lépésnél látja, milyen fajta
  érték van ott, vagy hol állna meg a Python. `goals` (`text`, a `met` értéke `deep`, `none`, `missing`
  vagy `type`). A tesztek minden lépést összevetnek a Pythonnal.
- **`commits`**: az olvasó egy munkát rak össze hat, rögzített azonosítójú darabból. A `pieces` elemei:
  `net`, `shape`, `featureTest`, `feature`, `fixTest`, `fix`; mindegyiknek van `kind`, `title` és
  `text` mezője, a teszteknek `cases` is. A `code` a program sorait sorolja fel azzal, mely darabok
  kellenek hozzájuk (`if: "shape&!feature"`). A tesztek a program minden állapotát lefuttatják, és a
  Gittel mondatják meg, mikor ütközik egy visszavonás.

### Privát csomag

Egy privát csomag a repón kívül van. A mappáját a `config.local.toml` nevezi meg, benne pedig a
fejezetek mappái, a `glossary.yaml` és egy `registry.yaml` áll
([ADR 0028](../adr/0028-learning-path-of-small-steps.md)):

```yaml
schema: 1
pack: {id: U, hu: "Esettanulmány", en: "Case study", visibility: private, case_study: true}
chapters:
  - {id: U1, after: P11, target: v0.5, hu: "…", en: "…", prerequisites: [P11], competencies: [python], twins: [G1]}
route: {own-features: [U1]}        # nem kötelező: egy állomáshoz adott célok
introduces: {U1: [meth:choices]}   # nem kötelező: mint a content/syllabus.yaml fájlban
```

Az `after` a tanulási úton elfoglalt helyet adja meg. A fejezetnek nincs sorszáma, ezért a rá
mutató hivatkozás a címét használja, és nyilvános fejezet nem hivatkozhat rá.

### Fogalmak, kidolgozott példák, gyakorlósor és növekvő programok (2. szabvány)

Egy **fogalom** (`concept`) egy új gondolatot magyaráz meg öt megnevezett részben. A `covers` a
tanterv azon elemeit sorolja fel, amelyeket megmagyaráz:

```markdown
:::concept id=fo-for covers="for bi:range"
**Milyen problémát old meg?** Miért létezik: a probléma nélküle.

**Hogyan működik?** A működése egy kis példán.

**Mire használjuk?** Valódi felhasználások.

**Miről ismered fel?** Egy feladat szövegében mi utal rá, és miben különbözik a
mellette lévő eszköztől.

**Mire figyelj?** Korlátok és gyakori hibák.
:::
```

Egy **kidolgozott példa** (`worked`) a feladattól a programig vezető gondolkodást mutatja meg, **A
feladat**, **Terv**, **Megvalósítás** és **Ellenőrzés** részekkel. Bármelyik rész után állhat
kódblokk.

Minden **feladat** (`exercise`) kap egy fokot: `ladder=try`, `ladder=guided`, `ladder=independent`
vagy `ladder=transfer`.

Egy `kind=choose` jelölésű **kérdés** (`check`) az eszköz megnevezése nélkül ír le egy igényt, és azt
kérdezi, melyik illik rá. A rossz válaszok olyan eszközök, amelyek majdnem jók.

Egy **projekt** (`project`) megnevezi azt a növekvő programot, amelyhez tartozik:
`:::project id=pj1 thread=monitor builds_on="P3"`. A program fejezet végi változata a
`projects/monitor.py` fájlban van. A projekt szerkesztője a tanuló legutóbbi saját változatából indul,
vagy az előző fejezet `projects/monitor.py` fájljából.

A projekt szövege azt mondja meg, mit tudjon a program, nem azt, hogyan legyen felosztva (ADR 0018);
egy lehetséges terv a `:::hint` és a `:::solution` blokkjába kerül. A `check=<fájl>` kötelező. Az
ellenőrzőben a `run_program("web01\n500\n")` a tanuló teljes programját futtatja le ezzel a
billentyűzetes bemenettel, és visszaadja, mit írt ki. A QA azt várja, hogy az ellenőrzés a
`projects/<thread>.py` fájlon sikeres legyen, az előző fejezet változatán pedig ne.

### Helyőrzők

A `TODO`, a `TBD`, a `FIXME` és a „lorem ipsum” a folyó szövegben hiba. Egy fejezetben legalább egy
cím és valamennyi szöveg kell.

## `claims.yaml`

```yaml
claims:
  - id: c-int
    text: Python integers have arbitrary precision.
    evidence: []             # a bizonyítékok fajtái: ADR 0006
```

Minden `:::claim` elemhez kell itt egy bejegyzés. Ha egy bejegyzést egyetlen `:::claim` sem használ,
az figyelmeztetés.

## `situations/<név>.py`

Egy új helyzet ([ADR 0017](../adr/0017-new-situations.md)): a fejezeteken kívüli gyakorlati feladat,
véletlenmagból kisorsolt adatokkal. A fájl a csomag mappájában van, a fejezetek mappái mellett, és
ugyanolyan elkülönített folyamatban fut, mint egy példa.

| Név | Jelentés |
| --- | --- |
| `TITLE`, `TASK`, `WHY` | cím, a feladat szövege és a megoldás magyarázata (Markdown, magyarul) |
| `CHAPTER` | melyik fejezet után nyílik meg |
| `OBJECTIVES` | teljes azonosítók, `"P3.o2 P2.o4"`; legalább egy a saját fejezetéből |
| `KIND` | `program` (alapeset), `debug` vagy `read`; ha egy célhoz `read` helyzet tartozik, a fejezet fejlécében `writes: true` vagy `writes: false` kell hozzá ([ADR 0036](../adr/0036-reading-is-not-writing.md)) |
| `STARTER` | a kód, amelyből a tanuló indul; hiányozhat |
| `DESCRIBED` | még nem tanított elemek, `"meth:center"`; a feladat a leírásukat `>` blokkban idézi, mert épp ennek az elolvasása a feladat |
| `SOLUTION` | a mintaprogram; a kimenete a várt kimenet |
| `MISTAKES` | legalább két (magyarázat, hibás program) pár |
| `make(rng)` | a kisorsolt értékek; a szövegekben és a programokban a `$név` áll a helyükön |
| `cases(rng, values)` | legalább négy eset; a tanuló az elsőt látja |

Egy eset egy szótár, ezekkel a kulcsokkal:

- `stdin`: az `input()` hívásoknak szánt sorok;
- `values`: új értékek a program kiinduló változóinak;
- `call`: egy kifejezés, például `"average(3, 4)"`; ilyenkor csak az értékét vetjük össze, azt nem,
  amit a program kiír;
- `raises` (a `call` mellett): annak a kivételnek a neve, amelyet a függvénynek ott dobnia kell,
  például `"ValueError"`; a belőle származó is jó;
- `files`: a mappában lévő fájlok neve és szövege, `encodings` pedig azoknak, amelyek nem UTF-8
  kódolásúak.

A program által írt, módosított vagy törölt fájlokat is összevetjük, és a `SystemExit` szövegét is, ha a
program leállítja magát.

Egy `read` feladatban a tanuló azt írja le, mit ír ki egy program
([ADR 0024](../adr/0024-every-objective-can-be-reached.md)). A `SOLUTION` a bemutatott program, a
`MISTAKES` minden programja egy tipikus rossz választ ír ki, a `cases` pedig a `[{}]` értéket adja
vissza. A kisorsolt értékeknek meg kell változtatniuk a kimenetet, hogy egy későbbi változatra ne
lehessen emlékezetből felelni.

A `stacklab situations check` minden helyzetet több véletlenmaggal is lefuttat.

## `challenges/<név>.py`

Egy összetett feladat ([ADR 0025](../adr/0025-problems-that-do-not-name-their-method.md)): olyan
probléma, amelyhez több fejezet kell. A formátuma egy helyzeté, ezekkel az eltérésekkel:

- az `OBJECTIVES` legalább három fejezetből való; a `CHAPTER` közülük az utolsó;
- nincs `STARTER` és `KIND` mezője, és minden eset egy `stdin`;
- a `MISTAKES` legalább három programot tartalmaz;
- a `HELP` három szöveg listája: egy kérdés, a részek, az eszközök;
- a `TITLE` és a `TASK` nem nevez meg eszközt vagy függvényt;
- a `WHY` szövegében benne van, hogy „Miről ismerhető fel” az ilyen feladat.

## A fa (AST)

Minden csomópont mezői:

- `type`;
- ha van: `attrs`, `text`, `children`;
- blokkoknál `line`, az 1-től számolt forrássor.

| Csomópont | Fajta | Mezők |
| --- | --- | --- |
| `document` | blokk | |
| `heading` | blokk | `level` |
| `paragraph` | blokk | |
| `bullet_list`, `ordered_list` | blokk | `start` |
| `list_item` | blokk | |
| `blockquote` | blokk | |
| `code` | blokk | `lang`, `params`, `text` |
| `table`, `table_head`, `table_body`, `table_row` | blokk | |
| `table_cell` | blokk | `header`, `align` |
| `thematic_break` | blokk | |
| `directive` | blokk | `name`, `params`, `unclosed`, `error` |
| `text` | soron belüli | |
| `strong`, `emphasis` | soron belüli | |
| `inline_code` | soron belüli | |
| `link` | soron belüli | `href` |
| `image` | soron belüli | `src` |
| `term` | soron belüli | `term`; a felirat a `text` mezőben van |
| `softbreak`, `hardbreak` | soron belüli | |
| `raw_html` | | azért marad meg, hogy az ellenőrző jelezni tudja |

Egy fejezet fáját ez a parancs írja ki:

```
uv run stacklab content ast P1
```

## Két működő program

A `:::compare id= of="ex1 ex2" names="Témánként egy ciklus | Egy szótár"` a fejezet két példáját teszi
egymás mellé. Mindkettőnek működnie kell, és ugyanazt kell kiírnia. A lista előtti szöveg a feladat, a
listában vannak az ítéletek, az utána álló szöveg pedig akkor jelenik meg, amikor a tanuló minden
sorban döntött:

```
:::compare id=ke-hivasok of="ex1 ex2" names="Témánként egy ciklus | Egy szótár"
Válassz mind az öt sorban.

- **Átlátható** egyforma: miért …
- **Karbantartható** B: miért …
- **Megbízható** B: miért …

Mikor volna mégis a másik a jobb?
:::
```

A szempontok, ebben a sorrendben: *átlátható, karbantartható, bővíthető, hatékony, megbízható*;
legalább három kell. Az ítélet `A`, `B` vagy `egyforma`, utána kettőspont és az indok. A tanuló előbb
választ, és csak utána látja az ítéletet és az indokot. Ebből nem lesz pontszám, és nem is tároljuk
([ADR 0037](../adr/0037-judging-a-program-that-works.md)). Az indok olyasmit nevez meg, ami
megszámolható vagy kipróbálható: hány sort kell átírni, melyik bemenetnél romlik el, hányszor olvassa
végig a fájlt.

## Nyomtáblák

A `:::trace id= for=<példa> watch="i, osszeg" line=3 first="1 | 1"` a megfigyelt nevek értékét kéri a
tanulótól, minden alkalommal, amikor az a sor lefutott. A jó értékek valódi futásból jönnek; a `first=`
(nem kötelező) az első sort adja meg. A `qa run` 2–12 sort vár, és minden névhez értéket.
