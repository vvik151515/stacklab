# Kódséta: mi történik az Ellenőrzés gomb megnyomása után

[English](code-tour.en.md)

Ez az oldal egyetlen kattintást követ végig a programon, a böngészőtől a tárolt
eredményig. Közben minden fontos részt egyszer érint. Érdemes a fájlokat is
megnyitni mellé.

A feladat a 3. fejezet `gy-port` feladata: a program bekér egy portszámot, és
kiírja a kategóriáját. A határokat az RFC 6335 adja meg: 0–1023 rendszerport,
1024–49151 regisztrált port, 49152–65535 dinamikus port. A tanuló ezt írta, és
megnyomja az *Ellenőrzés* gombot:

```text
port_sz = input("Port: ").strip()
if not port_sz.isdecimal():
    kategoria = "érvénytelen"
elif int(port_sz) < 1023:
    kategoria = "rendszerport"
elif int(port_sz) < 49151:
    kategoria = "regisztrált port"
…
```

A 443-ra, a 8080-ra és az 50000-re jól működik. Mégis hibás: `<` áll ott, ahol
`<=` kellene, ezért az 1023 és a 49151 a következő kategóriába kerül.

## 1. A feladat szöveg

**[`parse.py`, `parse_chapter`](../../engine/stacklab/core/parse.py)**

A feladat nincs benne a programban. Néhány sor a
[`content/packs/P/P3/chapter.md`](../../content/packs/P/P3/chapter.md) fájlban:

```text
:::exercise id=gy-port objective="o2 o5" kind=program ladder=transfer check=gy_port
**Portszám besorolása.** Egy tűzfalszabály-ellenőrző a megadott portszámot …
:::
```

A `parse_chapter` az egész fájlból egy csomópontokból álló fát készít. Ezt a fát
rajzolja ki az oldal, ezt írja Wordbe az exportáló, és ebben keres a kereső. Az
`objective=` megmondja, mit mér a feladat, a `check=` pedig azt, melyik fájl
bírálja el a megoldást.

**Miért így.** A tananyagnak a program módosítása nélkül is olvashatónak és
javíthatónak kell lennie, egy új tananyaghoz pedig ne kelljen új kód
([ADR 0003](../adr/0003-content-as-data.md)). Az ára egy saját formátum, amelynek
az értelmezőjét és az ellenőrzőjét karban kell tartani.

## 2. Az oldal elküldi a kódot

**[`api.ts`, `call`](../../web/src/api.ts)**

Az oldal minden kérése egyetlen függvényen megy át. Ez két fejlécet tesz hozzá: a
munkamenet tokenjét, és azt, melyik tanulónak dolgozik az oldal.

A szerver nem jegyzi meg, ki a tanuló. Minden oldal maga mondja meg, ezért két
böngészőlap egyszerre két tanulót is kiszolgálhat.

## 3. Az őr az ajtóban

**[`guard.py`, `refusal`](../../engine/stacklab/server/guard.py)**

Ez a szerver bármilyen programot lefuttat, amit kap. Ez a dolga, és ez a projekt
legnagyobb kockázata is: egy másik lapon megnyitott weboldal is küldhetne neki
programot. Ezért minden kérés előtt két kérdés áll:

```python
    if request.headers.get("host") not in hosts:
        return "unexpected Host header"
```

- **Erre a címre érkezett a kérés?** Egy támadó a saját domainnevét is
  ráirányíthatja a `127.0.0.1` címre (DNS rebinding). A böngésző ekkor ezt a
  szervert éri el, a `Host` fejlécben viszont a támadó neve marad.
- **Benne van a token?** A szerver minden induláskor újat készít, és beleírja az
  oldalba, amelyet kiküld. Egy másik webhely tud ugyan kérést küldeni, de ezt az
  oldalt nem tudja elolvasni. Az összehasonlítást a `secrets.compare_digest`
  végzi, amely ugyanannyi ideig tart, bárhol van az első eltérés.

## 4. Az útvonal

**[`practice.py`, `check`](../../engine/stacklab/server/routes/practice.py)**

```python
@router.post("/api/check/{cid}/{exercise}")
def check(ctx: Ctx, me: Me, cid: str, exercise: str, body: CodeIn) -> dict[str, Any]:
```

A függvény fejléce felsorolja, mivel dolgozik. A `Ctx` a tananyag, a `Me` a
fejlécben megnevezett tanuló adatbázisa, a `CodeIn` a kérés törzse, korlátozott
hosszal. Mindhármat a FastAPI állítja elő, mielőtt a függvény elindulna, és ha
valamelyik nem áll elő, elutasítja a kérést. A leírásuk a
[`context.py`, `Context`](../../engine/stacklab/server/context.py) fájlban van.

Maga a függvény rövid: megkeresi az ellenőrzőt, lefuttatja, feljegyzi az
eredményt, válaszol. A v0.4.3-ig mind a 75 végpont egyetlen, 700 soros
függvényben volt. A témák szerinti szétbontást az API leírásának
összehasonlítása igazolta: előtte és utána betűre ugyanaz.

## 5. Külön folyamat

**[`sandbox.py`, `run_files`](../../engine/stacklab/lab/sandbox.py)** és
**[`checks.py`, `run_checks`](../../engine/stacklab/lab/checks.py)**

A tanuló kódja soha nem fut a szerveren belül. Egy végtelen ciklus vagy egy
`sys.exit()` magával vinné a szervert is. A `run_files` készít egy üres,
ideiglenes mappát, beleteszi a fájlokat, és új Pythont indít:

```python
                [sys.executable, "-I", "-X", "utf8", entry, *args],
```

A `-I` elszigetelt futást jelent: az új folyamat nem látja a motort, a felhasználó
telepített csomagjait és az aktuális mappát. Időkorlátot is kap, és ha letelik,
a szerver leállítja.

A mappába négyféle fájl kerül: a tanuló `solution.py` fájlja, a feladat
[`checks.py`](../../content/packs/P/P3/checks/gy_port.py) ellenőrzője, egy kis
program, amely az egyiket a másikon lefuttatja, és ha a feladathoz tartozik,
az adatfájlok. Az ellenőrző minden tartomány határát kipróbálja, és a tanuló azt a
szöveget olvassa, amelyet ez a fájl ír:

```text
✓ 443: rendszerport
✗ a tartományhatárok: 0, 1023, 1024, 49151, 49152, 65535, 65536
    a 1023 portra 'rendszerport' kellene, de 'regisztrált port' lett
✓ nem szám (https, -1, üres): érvénytelen, és nincs hibaüzenet
```

Megnevezi a bemenetet és az eltérést. Azt nem mondja meg, hogy „írj `<=` jelet”.

**Mitől nem véd.** A kód a tanuló jogaival fut, tehát akár a fájljait is
törölhetné. Ez addig elfogadható, amíg mindenki a saját kódját futtatja a saját
gépén. Egy közös szerveren minden futáshoz konténer kellene.

## 6. Mennyit ér az eredmény

**[`store.py`, `add_event`](../../engine/stacklab/storage/store.py)** és
**[`assess.py`, `bkt`](../../engine/stacklab/learning/assess.py)**

Az útvonal egyetlen sort ír a tanuló `events` táblájába: melyik feladat, sikerült-e,
melyik ellenőrzés bukott el. Magáról a tudásról semmi mást nem tárol.

A becslést akkor számolja ki az eseményekből, amikor egy oldal kéri. A módszer
neve Bayes-féle tudáskövetés (Bayesian Knowledge Tracing): egy valószínűség arra,
hogy a tanuló tudja az adott dolgot, és ezt minden válasz elmozdítja.

```python
        if correct:
            post = p * (1 - P_SLIP) / (p * (1 - P_SLIP) + (1 - p) * guess)
```

A kiinduló érték 0,2. Egy jó program után 0,845, épp az elsajátítotthoz szükséges
0,85 alatt. Egy négy válaszlehetőséges kérdésre adott jó válasz után csak 0,553,
mert négyből egy tipp is eltalálja.

**Miért nem nyelvi modell.** A számot meg kell tudni magyarázni annak, akiről szól;
holnap is ugyanannak kell kijönnie; és internet nélkül is működnie kell
([ADR 0011](../adr/0011-adaptive-learning.md)).

**Mit nem tud megmondani.** A paraméterek a szakirodalomból valók, nem ennek a
tananyagnak a méréseiből. Ezért a becslés magában soha nem elég: egy cél akkor
számít elsajátítottnak, ha a tanuló olyan feladatot is megoldott hozzá, amelyet
egyik fejezet sem mutatott meg.

## 7. Ki ellenőrzi az ellenőrzőt?

**[`mutants.py`, `variants`](../../engine/stacklab/qa/mutants.py)**

Az az ellenőrző is azt írja ki, hogy „sikerült”, amelyik mindent elfogad. Mielőtt
egy fejezet ellenőrzöttnek számít, a rendszer szándékosan elrontja a
mintamegoldásait, egyszerre egy helyen, és az ellenőrzőnek ezt észre kell vennie.
Ennél a feladatnál:

| A változtatás | Észrevette |
| --- | --- |
| `not port_sz.isdecimal()` → `port_sz.isdecimal()` | igen |
| `int(port_sz) <= 1023` → `int(port_sz) < 1023` | igen |
| `int(port_sz) <= 49151` → `int(port_sz) < 49151` | igen |
| `int(port_sz) <= 65535` → `int(port_sz) < 65535` | igen |
| `kategoria` → `-kategoria` | igen |
| `input("Port: ").strip()` → `input("Port: ")` | nem |

Az utolsó megengedett: ezt a sort a feladat adja meg, és a szóközökről nem mond
semmit. Az ilyen kivételt az indokával együtt le kell írni a
[`mutants.yaml`](../../content/packs/P/P3/checks/mutants.yaml) fájlba, és az
ellenőrzés akkor is elbukik, ha egy kivételre már nincs szükség.

A második sor pontosan az a hiba, amelyet a tanuló fent elkövetett.

## Ha többet szeretnél látni

| Kérdés | Hol nézd meg |
| --- | --- |
| Honnan tudja a lépésenkénti nézet, mi történt egy soron belül? | [`_tracer.py`, `Watcher`](../../engine/stacklab/lab/_tracer.py): futás előtt egy hívást tesz a sor részei köré |
| Honnan tudható, hogy egy példa csak tanított elemet használ? | [`constructs.py`, `used`](../../engine/stacklab/core/constructs.py): a szintaxisfát olvassa |
| Elérhető minden tanulási cél hibázás után is? | [`measurable.py`, `problems`](../../engine/stacklab/qa/measurable.py): két kitalált tanuló végigmegy a fejezeten |
| Mi akadályozza meg, hogy a részek összenőjenek? | [`test_architecture.py`, `MUST_NOT_USE`](../../tests/test_architecture.py) |
| Mi romlott el útközben? | [az esetek](../cases/README.md) |
