---
id: O7a
title: "Git I: saját előzmények a gépen"
title_en: "Git I: a history of your own on your machine"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Megmondod, hol tart egy változás (munkamappa, előkészítő terület, commit), és mi kerül a következő commitba.", competency: git-github}
  - {id: o2, text: "Egy projektből áttekinthető commitokat készítesz: egy commit egy gondolat, érthető üzenettel, fölösleges és bizalmas fájlok nélkül.", competency: git-github, own_work: true}
  - {id: o3, text: "Két állapotot összehasonlítasz, és az előzményekből megkeresed, melyik commit hozott egy változást.", competency: git-github}
  - {id: o4, text: "Kiválasztod a helyzethez illő visszaállítást, és előre megmondod, mi vész el végleg.", competency: git-github}
terms: [verziókezelés, repó, commit, munkamappa, előkészítő terület, különbség, commitüzenet, commitazonosító, HEAD, .gitignore, visszaállítás, visszavonó commit]
exempt: {}
---

# Git I: saját előzmények a gépen

Biztosan láttál már ilyen mappát: `dolgozat.docx`, `dolgozat_uj.docx`, `dolgozat_vegleges.docx`, `dolgozat_vegleges2_JO.docx`. Mindenki így kezdi, mert a cél jó: szeretnénk visszatérni egy korábbi állapothoz. A módszer viszont egy hét után használhatatlan. Melyik a jobb? Mi változott a kettő között? És miért?

A Git ezekre a kérdésekre felel. Egyetlen mappád marad, benne egyetlen `pakolas.py`, és a háttérben ott van **minden korábbi állapot**, dátummal és indoklással. A fejezet végére a saját projektjeid is így fognak élni. Internet vagy GitHub nem kell hozzá: ez a rész teljes egészében a saját gépeden történik.

:::prereq chapter=D1
A [12. fejezetből](chapter:D1): a terminál aktuális mappája, `cd`, `dir -Name`, és az, hogy a szerkesztőben átírt szöveg csak mentés után van a fájlban. A `tura` projekt is onnan ismerős.

A korábbi fejezetekből szótárakra és listákra lesz szükség: a Git működését egy rövid Python-modellel nézzük meg belülről.
:::

## Beállítás egyszer

Minden mentett állapot mellé odakerül, **ki** készítette, és **mikor**. Ha egyedül dolgozol, ez fölöslegesnek tűnik. Az előzmény viszont évekig megmarad, és egyszer más is olvasni fogja. Aki egy sort nem ért, a név alapján tudja, kitől kérdezheti meg. Ha pedig többen dolgoztok ugyanazon, ebből látszik, ki tud a legtöbbet egy változásról.

A Git ezt komolyan veszi: ha kihagyod a beállítást, az első mentésnél rendszerint megáll. Olvasd el, mit ír, ahogy a [14. fejezetben](chapter:I5a) tanultad. Mi a baj, és mit kér?

```text
Author identity unknown

*** Please tell me who you are.

Run

  git config --global user.email "you@example.com"
  git config --global user.name "Your Name"

to set your account's default identity.
Omit --global to set the identity only in this repository.
```

Nem rontottál el semmit. Az *identity* itt annyi: kinek a nevében dolgozol. A Git két adatot kér, és a két parancsot is megadja hozzá. Az utolsó mondat, az *omit* szóval, később még fontos lesz.

Előzd meg ezt az üzenetet. Nézd meg, hogy a Git telepítve van-e, és add meg a két adatot, a sajátjaiddal:

```terminal id=t1 level=1
> git --version
git version 2.…
> git config --global user.name "Minta Anna"
> git config --global user.email "anna@example.com"
> git config --global init.defaultBranch main
> git config user.name
Minta Anna
```

:::explain for=t1
- L1: Ha *not recognized* a válasz, telepítsd a git-scm.com oldalról, és nyiss új terminált.
- L3: A saját nevedet írd. A `--global` jelentése: ezen a gépen minden projektedre érvényes.
- L4: Az e-mail-címed. Olyat adj meg, amelyet nem bánsz, ha mások is látnak.
- L5: Az új projektek fő ágának neve legyen `main`. Az ágakról később lesz szó.
- L6: Érték nélkül a beállítás **kiolvasása**.
:::

A név és a cím **minden** mentett állapotba, angol szóval commitba bekerül, és utólag nem módosítható egyszerűen. Ha egyszer nyilvánossá teszed a projektet, a cím is látszani fog. A GitHub ezért ad egy helyettesítő, úgynevezett *noreply* címet. Ha később oda is feltöltöd a munkádat, azt érdemes beállítani.

:::claim id=c-nev
Minden Git-commit tartalmazza a beállított nevet és e-mail-címet, és ezek a kész commitban már nem változnak.
:::

## Az első commit

Van egy mappád, benne két fájl: `pakolas.py` és `README.md`. Lépj bele, és kérdezd meg a Gitet, mit lát:

```terminal id=t2 level=1 start=tura_uj
> git status
fatal: not a git repository (or any of the parent directories): .git
> git init
Initialized empty Git repository in …
> git status
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	README.md
	pakolas.py

nothing added to commit but untracked files present (use "git add" to track)
```

:::explain for=t2
- L1: Még nincs itt repó. Az üzenet azt is elárulja, hogy a Git a szülőmappákban is keresett.
- L3: Létrejön a `.git` nevű rejtett mappa. Ebben lesz minden előzmény. Ne nyúlj hozzá kézzel.
- L5: *Untracked files*: nem követett fájlok. A Git látja őket, de még nem figyeli a változásaikat. Az utolsó sor meg is mondja, mi a következő lépés.
:::

:::concept id=fo-repo title="Repó és commit"
**Milyen problémát old meg?** Másolatokkal megőrizhető egy régi állapot, de a mappa megtelik, és semmi nem mondja meg, melyik másolat miért készült.

**Hogyan működik?** A [[repó]] egy mappa, amelyben ott a `.git`. A [[commit]] egy pillanatkép: a projekt minden követett fájljának állapota egy adott pillanatban, mellette a szerző, az idő, egy üzenet és az **előző** commit azonosítója. Így a commitok láncot alkotnak. Ezt az egész módszert [[verziókezelés|verziókezelésnek]] hívják.

**Miről ismered fel?** Másolatot készítenél egy fájlból, mielőtt belenyúlsz. Ez a jel: repó kell neki. Onnantól bátran kísérletezhetsz, mert ha elrontottad, egy parancs visszahozza az utolsó jó állapotot.

**Mire figyelj?** A Git nem ment el semmit magától. Csak azt őrzi, amit te commitoltál. És a `.git` a **projekt** mappájában legyen: ha véletlenül a szülőmappában futtatod a `git init` parancsot, minden projekted egyetlen közös előzménybe kerül.
:::

:::claim id=c-pillanatkep
A Git az adatokra egy kis fájlrendszer pillanatképeinek sorozataként tekint.
:::

A mentés két lépés. Előbb kiválasztod, mi kerüljön a képre, aztán elkészíted a képet:

```terminal id=t3 level=1 after=t2
> git add pakolas.py
> git status
On branch main

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
	new file:   pakolas.py

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	README.md
> git commit -m "Kiírja a csomaglistát"
[main (root-commit) c783dc6] Kiírja a csomaglistát
 1 file changed, 3 insertions(+)
 create mode 100644 pakolas.py
> git status
On branch main
Untracked files:
  (use "git add <file>..." to include in what will be committed)
	README.md

nothing added to commit but untracked files present (use "git add" to track)
```

:::explain for=t3
- L1: Kiválasztottuk az egyik fájlt.
- L2: Két csoport lett. *Changes to be committed*: ez kerül a következő commitba. A README továbbra is követetlen.
- L14: Elkészült a kép. A `-m` után az üzenet áll. A szögletes zárójelben az ág neve és a commit rövid azonosítója, nálad más betűkkel.
- L18: A program már nincs a listán: ami a lemezen van, megegyezik az utolsó committal. A README még vár.
:::

Ha a `-m` kimarad, a Git megnyit egy szövegszerkesztőt, hogy ott írd meg az üzenetet. Ez gyakran a Vim, amelyből a kezdők nem találnak ki: gépeld be, hogy `:q!`, és nyomj Entert. Később megadhatod a saját szerkesztődet: `git config --global core.editor "code --wait"`.

:::concept id=fo-teruletek title="Munkamappa, előkészítő terület, commit"
**Milyen problémát old meg?** Egy délután alatt két dolgot csináltál: kijavítottál egy hibát, és közben átírtad a leírást. Ha minden egyetlen commitba kerül, később nem lehet az egyiket a másik nélkül visszavonni, sőt megérteni sem. Válogatni kell.

**Hogyan működik?** Három hely van. A [[munkamappa]] az, amit a lemezen látsz és szerkesztesz. Az [[előkészítő terület]] (*staging area*) azt tartalmazza, ami a **következő** commitba kerül; ide a `git add` másol. A harmadik a commitok sora; ide a `git commit` ment, mégpedig az előkészített tartalmat.

**Miről ismered fel?** A `git status` két csoportba sorolja a változásaidat, vagy csak egy részüket akarod most rögzíteni. Két külön gondolatból így két külön commit lesz, akkor is, ha egyszerre dolgoztál rajtuk.

**Mire figyelj?** Az `add` a fájl **pillanatnyi tartalmát** másolja, nem a nevét jegyzi fel. Ha utána még módosítasz rajta, az új rész nem kerül a commitba, amíg újra nem adod hozzá.
:::

:::figure id=f-teruletek src=teruletek.svg alt="Három egymás melletti doboz: munkamappa, előkészítő terület, commitok. Balról jobbra a git add a munkamappából az előkészítő területre, a git commit onnan a commitokhoz visz. Jobbról balra a git restore --staged a commitból az előkészítő területre, a git restore az előkészítő területről a munkamappába másol vissza. A munkamappa dobozán figyelmeztetés: amit a git restore itt felülír, az elvész."
Jobbra menteni, balra visszahozni. A szaggatott nyíl veszélyes: felülírja, amit a munkamappában még nem mentettél.
:::

A figyelmeztetést egy rövid modell teszi láthatóvá. Három hely, három változó:

```python id=ex1 level=1
munka = {"pakolas.py": "3 tárgy"}
elokeszitett = {}
commitok = []

def add(fajl):
    elokeszitett[fajl] = munka[fajl]

def commit(uzenet):
    commitok.append((uzenet, dict(elokeszitett)))

add("pakolas.py")
munka["pakolas.py"] = "4 tárgy"
commit("Csomaglista")
print("commitban:", commitok[-1][1]["pakolas.py"])
print("a lemezen:", munka["pakolas.py"])
```

```output for=ex1
commitban: 3 tárgy
a lemezen: 4 tárgy
```

:::explain for=ex1
- L1-3: A Git három helyének modellje: a munkamappa (fájlnév és tartalom), az előkészítő terület és a commitok sora. Az utóbbi kettő még üres.
- L5-6: Az `add` a mostani **tartalmat** másolja.
- L8-9: A `commit` nem a munkamappát nézi, hanem az előkészített tartalomról készít másolatot. A `dict(…)` új szótár, így a kép később sem változik.
- L11-13: Kiválasztjuk a fájlt, **utána** még átírjuk, és csak ezután készül a commit. A sorrend a lényeg.
- L14-15: A képen a régi tartalom van, a lemezen az új. A `git status` ilyenkor ugyanazt a fájlt **mindkét** csoportban kiírja.
:::

:::claim id=c-add
A Git a fájlt pontosan abban az állapotban készíti elő, amilyen a `git add` futtatásakor volt.
:::

:::viz id=v-harom kind=gitboard
```json
{"title": "Kövesd a szöveget a három helyen", "work": {"README.md": "A csomaglista leírása", "pakolas.py": "3 tárgy"}, "goals": [{"text": "Rögzítsd egy commitban csak a pakolas.py fájlt.", "commits": 1, "status": "?? README.md"}, {"text": "Írd át a pakolas.py szövegét 4 tárgyra, készítsd elő, aztán írd át 5 tárgyra. Kérdezd le az állapotát: git status --short", "ran": "git status", "status": "MM pakolas.py\n?? README.md"}, {"text": "Készíts commitot most. Előbb mondd ki, 4 vagy 5 tárgy lesz benne.", "commits": 2, "status": " M pakolas.py\n?? README.md"}, {"text": "Kerüljön commitba minden, ami még hátravan.", "status": ""}]}
```
A fájlok tartalma itt egyetlen sor, és a bal oldali mezőben átírhatod: ez felel meg a szerkesztésnek és a mentésnek. Minden parancs után nézd meg, melyik oszlopban jelent meg a szöveg. A második lépésnél ugyanaz a fájl három helyen három különböző tartalommal áll.
:::

:::exercise id=pb-melyik objective=o1 kind=predict ladder=try check=pb_melyik
**Mi van a képen?** A mappában egy `level.txt` fájl van, a tartalma `Szia`. Sorban ezek történnek:

1. `git add level.txt`
2. átírod a szöveget erre: `Szia Panni`, és mentesz
3. `git commit -m "Köszönés"`
4. átírod erre: `Kedves Panni`, és mentesz
5. `git add level.txt`
:::

```python starter=pb-melyik
# Mi áll a fájlban a "Köszönés" commitban?
commitban = "?"

# Mi áll az 5. lépés után az előkészítő területen?
elokeszitve = "?"

# Hány commitban szerepel a "Szia Panni" szöveg?
hanyban = "?"
```

```python solves=pb-melyik
commitban = "Szia"
elokeszitve = "Kedves Panni"
hanyban = 0
```

:::hint for=pb-melyik level=1
Három oszlopot rajzolj, és minden lépésnél írd át azt az egyet, amelyiket a lépés érinti. A mentés csak a munkamappát változtatja.
:::

:::solution for=pb-melyik
Az 1. lépés a `Szia` szöveget másolta át, a commit ezt rögzítette. A `Szia Panni` csak a munkamappában létezett, és a 4. lépés felülírta: **egyetlen** commitban sincs benne, tehát elveszett.

Ha ezt a változatot is meg akartad őrizni, a 2. lépés után kellett volna egy újabb `add` és `commit`.
:::

:::exercise id=pb-kimarad objective="o1" kind=program ladder=try check=pb_kimarad
**Mi marad ki?** Írj egy `kimarad(munka, elokeszitett)` függvényt. Mindkettő szótár: fájlnév → tartalom. Adja vissza ábécérendben azoknak a fájloknak a listáját, amelyeknek a **mostani** tartalma nem kerülne bele a következő commitba: vagy nincsenek előkészítve, vagy azóta megváltoztak.
:::

```python starter=pb-kimarad
def kimarad(munka, elokeszitett):
    return []


print(kimarad({"a.py": "új", "b.py": "x", "c.py": "y"}, {"a.py": "régi", "b.py": "x"}))
```

```python solves=pb-kimarad
def kimarad(munka, elokeszitett):
    fajlok = []
    for nev, szoveg in munka.items():
        if elokeszitett.get(nev) != szoveg:
            fajlok.append(nev)
    return sorted(fajlok)


print(kimarad({"a.py": "új", "b.py": "x", "c.py": "y"}, {"a.py": "régi", "b.py": "x"}))
```

:::hint for=pb-kimarad level=1
A két eset egyetlen feltétellel leírható: az előkészített tartalom nem egyezik a mostanival. Mit ad a `get`, ha nincs ilyen kulcs?
:::

:::solution for=pb-kimarad
A `get` hiányzó kulcsnál `None` értéket ad, ez pedig egyetlen szöveggel sem egyenlő. Így a „nincs ott” és a „régi van ott” esetet ugyanaz az összehasonlítás kezeli. Egy sorban: `sorted(nev for nev, szoveg in munka.items() if elokeszitett.get(nev) != szoveg)`.

A valódi `git status` ugyanezt teszi: a két terület tartalmát veti össze.
:::

### Kinek a neve kerül bele?

A `--global` a gép összes projektjére szól. Előfordul, hogy egy projekthez más cím kell: a munkahelyihez a munkahelyi, egy nyilvánoshoz a helyettesítő. Erre való a hibaüzenet utolsó mondata: *Omit --global to set the identity only in this repository.* Ha a `--global` elmarad, a beállítás csak abban a repóban él, amelyikben állsz:

```terminal id=t10 level=1 after=t3
> git log --format="%h %ae"
c783dc6 anna@example.com
> git config user.email "anna-tura@example.com"
> git add README.md
> git commit -m "Leírja az indítást"
…
> git log --format="%h %ae"
… anna-tura@example.com
c783dc6 anna@example.com
```

:::explain for=t10
- L1: A `git log` a kész commitokat sorolja fel, a legújabbal kezdve. Most csak két adatot kérünk belőle: a rövid azonosítót (`%h`) és a szerző címét (`%ae`).
- L3: Nincs benne `--global`, tehát csak ezt az egy projektet érinti.
- L4-5: Második commit, a README fájllal.
- L7: Az új commitban már az új cím áll, a régiben maradt a régi.
:::

Két szabály olvasható le róla. **A közelebbi nyer:** ha a repónak van saját beállítása, az számít, ha nincs, akkor a gépé. És **a beállítás a következő commitokra hat**, a készekre nem. Ezért érdemes egy új projektben még az első commit előtt megkérdezni: `git config user.email`.

:::exercise id=pb-szerzo objective=o1 kind=predict ladder=try check=pb_szerzo
**Melyik cím kerül bele?** A gépen eddig egyetlen cím volt beállítva, `--global` kapcsolóval: `anna@example.com`. Sorban ezek történnek:

1. a `kviz` projektben készül egy commit;
2. az `uszoda` projektben lefut a `git config user.email "uszoda@example.com"`, és készül egy commit;
3. lefut a `git config --global user.email "uj@example.com"`;
4. mindkét projektben készül még egy commit.

Írd be a cím `@` előtti részét: `"anna"`, `"uszoda"` vagy `"uj"`.
:::

```python starter=pb-szerzo
uszoda_elso = "?"
uszoda_masodik = "?"
kviz_masodik = "?"

# A kviz első commitja, ha a legvégén nézed meg.
kviz_elso = "?"
```

```python solves=pb-szerzo
uszoda_elso = "uszoda"
uszoda_masodik = "uszoda"
kviz_masodik = "uj"
kviz_elso = "anna"
```

:::hint for=pb-szerzo level=1
Mindegyiknél két kérdést tegyél fel. Van-e ennek a projektnek saját címe? És ha a gépé számít, mi volt az **a commit pillanatában**?
:::

:::solution for=pb-szerzo
Az `uszoda` projektnek saját címe van, ezért a 3. lépés rá nem hat. A `kviz` a gép beállítását követi: az első commitja idején az még `anna` volt, a másodiknál már `uj`.

A `kviz` első commitjában az `anna` marad, akkor is, ha ma nézed meg. Ha rossz címmel indultál, a javítás csak a továbbiakra szól; ezért jobb az elején ellenőrizni, mint húsz commit után.
:::

## Mi változott?

Felvettél egy új tárgyat a listára, elmentetted, de még nem commitoltad. Mielőtt bármit rögzítesz, **nézd meg**, mit változtattál:

```terminal id=t4 level=2 start=tura_valtozott
> git status --short
 M pakolas.py
> git diff
diff --git a/pakolas.py b/pakolas.py
index 76478d2..44e841e 100644
--- a/pakolas.py
+++ b/pakolas.py
@@ -1,3 +1,3 @@
-csomag = ["sátor", "hálózsák", "lámpa"]
+csomag = ["sátor", "hálózsák", "lámpa", "térkép"]
 for targy in csomag:
     print("-", targy)
```

:::explain for=t4
- L1: Rövid állapot: `M` = módosított (*modified*). A betű előtti szóköz azt jelzi, hogy még nincs előkészítve.
- L3: A különbség soronként: a `-` kezdetű sor az előző, a `+` kezdetű a mostani változat. A jel nélküli sorok nem változtak, csak a helyet mutatják.
:::

A rövid állapot két oszlopból áll, és a helyük számít. Az első az **előkészítő területről** szól, a második a **munkamappáról**:

| Jelzés | Mit jelent? | Bekerül a következő commitba? |
| --- | --- | --- |
| `·M` | megváltozott a lemezen | nem |
| `M·` | megváltozott, és elő van készítve | igen |
| `MM` | elő van készítve, és azóta újra megváltozott | csak az előkészített változat |
| `A·` | új fájl, előkészítve | igen |
| `??` | új fájl, a Git még nem követi | nem |

A `·` itt a szóköz helyét mutatja. A parancs kimenetében tényleg szóköz áll ott, ezért kell odafigyelni, hogy a betű melyik oszlopban van.

Ezt a kimenetet elsőre nehéz olvasni, pedig csak négy dolgot kell megnézni rajta:

- a `---` és a `+++` sor: melyik fájl régi és új változatáról van szó;
- `@@ -1,3 +1,3 @@`: hol vagyunk; az 1. sortól 3 sor, mindkét változatban;
- **`-`** kezdetű sor: a régiben volt, az újban nincs;
- **`+`** kezdetű sor: az újban van. A jel nélküli sorok változatlanok, csak eligazításul állnak ott.

A Git tehát egy **átírt** sort két sornak lát: egy törlésnek és egy hozzáadásnak.

:::concept id=fo-diff title="Különbség olvasása"
**Milyen problémát old meg?** Ha száz sorban három változott, nem akarod mind a százat elolvasni. És a saját munkádat is másképp látod, ha csak a változás van előtted.

**Hogyan működik?** A [[különbség]] (*diff*) két állapotot hasonlít össze soronként. Hogy melyik kettőt, azt te mondod meg: `git diff` a munkamappát az előkészített állapottal; `git diff --staged` az előkészítettet az utolsó committal; `git diff A B` két tetszőleges commitot.

**Miről ismered fel?** Commit előtt állsz, vagy valami tegnap óta másképp működik. Ilyenkor derül ki az ottfelejtett próbakiírás, a véletlenül törölt sor vagy a beírt jelszó. Később ugyanezt fogod nézni mások munkájánál is.

**Mire figyelj?** Az `add` után a `git diff` **üres**, és ez sokakat megijeszt. Nem veszett el semmi: az előkészített és a mostani állapot egyforma. Ilyenkor a `git diff --staged` kell. A nem követett új fájlok pedig egyáltalán nem látszanak a `diff` kimenetében, csak a `status` mutatja őket.
:::

```terminal id=t5 level=2 after=t4
> git add pakolas.py
> git diff
> git diff --staged --stat
 pakolas.py | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
> git commit -m "Térkép a listára"
[main 1e5f9da] Térkép a listára
 1 file changed, 1 insertion(+), 1 deletion(-)
> git log --oneline
1e5f9da Térkép a listára
beb0247 Kiírja a csomaglistát
```

:::explain for=t5
- L1-2: Előkészítettük a változást, ezért a `git diff` most üres: a munkamappa és az előkészített állapot megegyezik.
- L3: Az előkészített rész összefoglalva. A `--stat` fájlonként egy sort ír.
- L6: A változás bekerült az előzményekbe, saját üzenettel.
- L9: Az előzmények, a legfrissebb elöl. Soronként egy azonosító és egy üzenet.
:::

:::exercise id=pb-allapot objective="o1 o3" kind=predict ladder=try check=pb_allapot
**Olvasd le a két oszlopot.** A `git status --short` ezt írja (a `·` egy szóköz):

> `MM·etlap.py`
> `·M·README.md`
> `A··arak.py`
> `??·jegyzet.txt`
:::

```python starter=pb-allapot
# Most git commit következik. Hány fájl változása kerül bele, legalább részben?
commitban = "?"

# Melyik fájl jelenik meg a git diff és a git diff --staged kimenetében is?
mindketto = "?"

# Melyik fájl nem látszik egyik diffben sem?
egyik_sem = "?"
```

```python solves=pb-allapot
commitban = 2
mindketto = "etlap.py"
egyik_sem = "jegyzet.txt"
```

:::hint for=pb-allapot level=1
Az első oszlop az előkészített terület: ott hány fájlnál van betű? A `git diff` a második, a `git diff --staged` az első oszlopról szól.
:::

:::solution for=pb-allapot
Az első oszlopban az `etlap.py` és az `arak.py` kap jelet, ez a **kettő** kerül a commitba. Az `etlap.py` mindkét oszlopban szerepel, ezért mindkét különbségben látszik, de **más** tartalommal: egyszer az előkészített, egyszer az azóta írt rész.

A `jegyzet.txt` nem követett. A Git nem tudja mihez hasonlítani, ezért csak a `status` említi. Emiatt marad ki sok első commitból az új fájl.
:::

Ha a lista hosszú, a Git lapozóban mutatja: a szóköz lapoz, a `q` kilép. Windowson egy ilyen figyelmeztetést is láthatsz: *LF will be replaced by CRLF*. Ez a sorvégek jelöléséről szól, nem hiba.

:::exercise id=pb-diff objective="o3" kind=program ladder=try check=pb_diff
**Mennyi az annyi?** Írj egy `szamol(diff)` függvényt, amely egy `git diff` kimenetéből egy párt ad: hány sor került be, és hány tűnt el. A két fejlécsor (`--- a/…` és `+++ b/…`) nem számít. A `diff` egyetlen szöveg, sortörésekkel.
:::

```python starter=pb-diff
DIFF = """--- a/etlap.py
+++ b/etlap.py
@@ -1,3 +1,4 @@
 print("Étlap")
-print("leves", 890)
+print("leves", 950)
+print("saláta", 1200)
 print("tea", 450)"""


def szamol(diff):
    return 0, 0


print(szamol(DIFF))
```

```python solves=pb-diff
DIFF = """--- a/etlap.py
+++ b/etlap.py
@@ -1,3 +1,4 @@
 print("Étlap")
-print("leves", 890)
+print("leves", 950)
+print("saláta", 1200)
 print("tea", 450)"""


def szamol(diff):
    be, ki = 0, 0
    for sor in diff.split("\n"):
        if sor.startswith("--- ") or sor.startswith("+++ "):
            continue
        if sor.startswith("+"):
            be += 1
        elif sor.startswith("-"):
            ki += 1
    return be, ki


print(szamol(DIFF))
```

:::hint for=pb-diff level=1
Előbb hagyd ki a fejlécsorokat, és csak utána számolj. Mi különbözteti meg a `+++ b/` sort egy hozzáadott sortól?
:::

:::solution for=pb-diff
A fejléceket átugorjuk, minden más sornál az első karakter dönt. A sorrend számít: a `+++ b/etlap.py` is `+` jellel kezdődik, ezért a fejléc vizsgálata áll elöl.

*(egyszerűsítés)* Ha egy fájlban olyan sort törölsz, amely maga is `-- ` jelekkel kezdődik, az a különbségben `--- ` lesz, és ez a program fejlécnek nézi. Ritka eset, de jól mutatja, miért jobb a kész eszközt kérdezni: `git diff --numstat`.
:::

## Jó commit, jó üzenet

Egy fél évvel ezelőtti hibát keresel, és ezt látod az előzményekben: `módosítás`, `asd`, `javítás`, `jó`, `most tényleg jó`. Ezzel nem lehet mit kezdeni. Most egy másik projekt:

```terminal id=t6 level=2 start=tura_tortenet
> git log --oneline
ff18f6e Esőkabát a listára
173f4f4 Leírja, hogyan bővíthető a lista
aad8885 Kiírja, hány dolog van a listán
86ba592 Térkép a listára
eb1eaf4 Leírja az indítást
c783dc6 Kiírja a csomaglistát
> git show --stat HEAD~2
commit aad88852770f852428cba87389aab4a7580ecb97
Author: Minta Anna <anna@example.com>
Date:   Mon Mar 1 12:00:00 2027 +0100

    Kiírja, hány dolog van a listán

 pakolas.py | 1 +
 1 file changed, 1 insertion(+)
> git diff HEAD~2 HEAD -- README.md
diff --git a/README.md b/README.md
index f884ada..9cbd1bd 100644
--- a/README.md
+++ b/README.md
@@ -3,3 +3,5 @@
 Kiírja, mit kell bepakolni.

 Indítás: python pakolas.py
+
+Új tárgy: írd a csomag lista végére.
```

:::explain for=t6
- L1: Hat commit, mindegyik egy mondat. Ebből már elmesélhető, hogyan készült a program.
- L8: A `git show` egyetlen commitot mutat. A `HEAD~2` jelentése: az utolsó előttinél is eggyel korábbi.
- L17: Két állapot különbsége, egyetlen fájlra szűkítve. A `--` után a fájl neve áll. A README az utóbbi két commit alatt egy üres sorral és egy mondattal bővült.
:::

:::concept id=fo-azonosito title="Azonosító és HEAD"
**Milyen problémát old meg?** Meg kell tudni nevezni egy régi állapotot. A sorszám nem jó: két gépen készült két előzményben is lenne „a 12-es”.

**Hogyan működik?** A [[commitazonosító]] hosszú hexadecimális szám, a szokásos repókban 40 jegyű. A Git a commit **tartalmából** számolja ki: a fájlokból, a szerzőből, az időből, az üzenetből és az előző commit azonosítójából. Ha bármelyik egyetlen betűben más volna, az azonosító is más lenne. Az első hét jegy általában elég a megnevezéséhez. A [[HEAD]] mindig azt a commitot jelöli, amelyikre a munkád épül, rendszerint az utolsót. A `HEAD~1` az eggyel korábbi, a `HEAD~2` a kettővel.

**Miről ismered fel?** A `git log` sorainak elején, vagy egy parancsban, amely régi állapotot kér: `git show`, `git diff`, `git restore --source=…`. Mindegyiknek meg kell mondani, melyik állapotról beszélsz.

**Mire figyelj?** Mivel az azonosító a teljes múlttól függ, egy régi commit nem írható át észrevétlenül: minden utána következő azonosítója megváltozna. Ez védelem, és egyben ok arra, hogy a rögzített múltat **ne** próbáld átírni.
:::

:::claim id=c-azonosito
A Git mindent ellenőrző összeggel azonosít: egy hexadecimális számmal, amelyet a tartalomból számol. Ez a szokásos (SHA-1) repókban 40, az újabb SHA-256 formátumúakban 64 jegyű.
:::

:::concept id=fo-jo-commit title="Egy commit, egy gondolat"
**Milyen problémát old meg?** Az előzmény akkor ér valamit, ha keresni lehet benne, és egy-egy lépése külön visszavonható.

**Hogyan működik?** Egy commitba az kerül, ami **együtt** értelmes: egy hibajavítás a tesztjével, vagy egy új funkció. A [[commitüzenet]] első sora röviden megmondja, mit tesz a változás. Próba: „ez a commit …” után jól hangzik-e? *Ez a commit kiírja, hány dolog van a listán.* Ha *és* kellene a mondatba, valószínűleg két commit. Ha az ok nem nyilvánvaló, egy üres sor után az is odakerül: a **mit** a különbségből látszik, a **miért** sehonnan.

**Miről ismered fel?** Azon gondolkodsz, mit írj az üzenetbe, és csak egy hosszú felsorolás jut eszedbe. Ez a jel arra, hogy valójában több commit van előtted.

**Mire figyelj?** A `git add .` mindent előkészít, ami a mappában van. Kényelmes, de előtte mindig `git status`. A fájlok megnevezése lassabb, viszont tudod, mi kerül be.
:::

:::exercise id=pb-csoport objective=o2 kind=design ladder=try check=pb_csoport
**Öt változás, hány commit?** Egy kvízprogramon dolgoztál. A `git diff` öt helyen mutat változást. Mindegyikhez írd be, hová való: `"pontozás"` (a pontszámítás javítása), `"kérdések"` (új kérdéssor) vagy `"kimarad"` (nem kell commitba).
:::

```python starter=pb-csoport
# kviz.py: a hibás válasz mostantól nem von le pontot
a = "?"

# kerdesek.txt: tíz új földrajzkérdés
b = "?"

# kviz.py: print("ITT VAGYOK", pont)
c = "?"

# teszt_pontok.txt: két minta, amely a javított pontszámítást ellenőrzi
d = "?"

# README.md: „A kérdések között már földrajz is van.”
e = "?"
```

```python solves=pb-csoport
a = "pontozás"
b = "kérdések"
c = "kimarad"
d = "pontozás"
e = "kérdések"
```

:::hint for=pb-csoport level=1
Képzeld el, hogy az egyik gondolatot holnap vissza kell vonni. Mi az, aminek vele együtt kell eltűnnie?
:::

:::solution for=pb-csoport
A javítás és a mintái együtt értelmesek, ahogy az új kérdések és a róluk szóló mondat is. Nem a **fájl** dönt, hanem a gondolat: a README mondata a kérdésekhez tartozik.

A próbakiírás egyik commitba sem való, töröld, mielőtt előkészíted a fájlt. A `kviz.py` két változása közül ez a rejtettebb: aki `git diff` nélkül commitol, beleteszi.
:::

### Ami nem való a repóba

A program naplót ír, a Python gyorsítótárat készít, te pedig egy `jelszo.txt` fájlban tartod a jelszót. Egyiknek sincs helye a közös előzményben. A `.gitignore` nevű fájlban felsorolhatod, mit ne vegyen észre a Git:

```terminal id=t7 level=2 start=tura_szemet
> git status --short
?? .gitignore
> type .gitignore
*.log
__pycache__/
jelszo.txt
> git status --short --ignored
?? .gitignore
!! __pycache__/
!! futas.log
!! jelszo.txt
```

:::explain for=t7
- L1: `??` = nem követett. Csak a `.gitignore` maga látszik, pedig más új fájlok is vannak.
- L3: Soronként egy minta. A `*` bármilyen betűsor; a perjellel záruló név egy egész mappa.
- L7: A kihagyottak is, `!!` jellel.
:::

:::concept id=fo-gitignore title=".gitignore és a bizalmas adatok"
**Milyen problémát old meg?** Ami gépről gépre más, vagy bármikor újra előállítható, az csak zajt okoz. Ami bizalmas, az kárt.

**Hogyan működik?** A [[.gitignore]] a projekt gyökerében lévő szövegfájl. Ami illik valamelyik mintájára, azt a `status` nem mutatja, és a `git add .` kihagyja. Magát a `.gitignore` fájlt commitolni kell, mert a projekt része.

**Miről ismered fel?** A `git status` olyan fájlt kínál, amelyet nem te írtál, vagy olyat, amelyet senkinek sem mutatnál meg. Napló (`*.log`), gyorsítótár (`__pycache__/`), virtuális környezet (`.venv/`), helyi beállítás, jelszó: ezek mintáját az első commit **előtt** érdemes felvenni.

**Mire figyelj?** Csak a még nem követett fájlokra hat. Ha a `jelszo.txt` egyszer bekerült egy commitba, a `.gitignore` már nem segít, és a törlése sem: a régi commitban örökre benne marad. Ilyenkor a jelszót **le kell cserélni**.
:::

:::claim id=c-gitignore
A `.gitignore` a már követett fájlokra nincs hatással.
:::

:::exercise id=pb-minta objective="o2" kind=program ladder=try check=pb_minta
**Kihagyja vagy nem?** Írj egy `kihagyja(ut, mintak)` függvényt, amely egyszerűsített szabályokkal eldönti, hogy a Git kihagyna-e egy fájlt. Az `ut` relatív, `/` jelekkel (`"naplok/ma.log"`). Háromféle minta van:

- `*.log`: a fájl neve erre a végződésre végződik, bármelyik mappában;
- `naplok/`: a fájl a projekt gyökerében lévő `naplok` mappában van;
- `jelszo.txt`: a fájl **neve** pontosan ez, bármelyik mappában.
:::

```python starter=pb-minta
def kihagyja(ut, mintak):
    return False


MINTAK = ["*.log", "naplok/", "jelszo.txt"]
for ut in ["ma.log", "naplok/ma.txt", "titkok/jelszo.txt", "pakolas.py"]:
    print(ut, kihagyja(ut, MINTAK))
```

```python solves=pb-minta
def kihagyja(ut, mintak):
    nev = ut.split("/")[-1]
    for minta in mintak:
        if minta.startswith("*") and nev.endswith(minta[1:]):
            return True
        if minta.endswith("/") and ut.startswith(minta):
            return True
        if nev == minta:
            return True
    return False


MINTAK = ["*.log", "naplok/", "jelszo.txt"]
for ut in ["ma.log", "naplok/ma.txt", "titkok/jelszo.txt", "pakolas.py"]:
    print(ut, kihagyja(ut, MINTAK))
```

:::hint for=pb-minta level=1
A fájl neve az út utolsó része. A csillagos mintából a csillag utáni rész a végződés, a perjelre végződő minta pedig az út eleje.
:::

:::solution for=pb-minta
A három fajta minta három feltétel. A perjelet benne hagyjuk az összehasonlításban: így a `naplok/` nem illik a `naplok_regi/a.txt` fájlra.

*(egyszerűsítés)* A valódi szabályok ennél többet tudnak: a `naplok/` minta bármelyik mélységben lévő `naplok` mappára illik, és a `!` jellel kivételt is lehet tenni. Ha nem érted, miért marad ki egy fájl, kérdezd meg: `git check-ignore -v fajl`.
:::

## Vissza egy korábbi állapothoz

„Vissza akarom vonni” négy különböző dolgot jelenthet. A jó parancs attól függ, **meddig jutott** a változás:

| Hol a hiba? | Parancs | Mi történik? | Elvész valami? |
| --- | --- | --- | --- |
| a munkamappában, még nincs előkészítve | `git restore fajl` | a fájl az előkészített állapotra áll vissza | **igen**, a nem mentett módosítás végleg |
| tévedésből előkészítve | `git restore --staged fajl` | kikerül az előkészítettek közül | nem, a lemezen minden marad |
| egy régi változat kell | `git restore --source=HEAD~2 fajl` | a fájl régi tartalma a munkamappába kerül | a mostani, ha nem volt commitolva |
| egy kész commit volt hibás | `git revert <azonosító>` | új commit, amely az ellenkezőjét teszi | nem |

```terminal id=t8 level=3 start=tura_rontott
> git status --short
M  README.md
 M pakolas.py
> git restore --staged README.md
> git status --short
 M README.md
 M pakolas.py
> git restore pakolas.py
> git status --short
 M README.md
```

:::explain for=t8
- L1: Két módosított fájl. A README az első oszlopban kap `M` jelet: elő van készítve. A program a másodikban: csak a lemezen változott.
- L4-5: A README-t kivesszük az előkészítettek közül. A módosítás megvan, csak átkerült a második oszlopba.
- L8-9: A programot visszaállítjuk. **Kérdés és figyelmeztetés nélkül** felülírja, ami a lemezen volt, ezért a program eltűnt a listáról: megegyezik az utolsó committal.
:::

:::claim id=c-restore
A `git restore <fájl>` veszélyes parancs: a fájl helyi módosításai elvesznek.
:::

Ha a hibás változás már commit, ne az előzményt írd át, hanem tegyél hozzá egy **újat**, amely visszavonja:

```terminal id=t9 level=3 start=tura_tortenet
> git revert --no-edit HEAD~1
[main 17906b4] Revert "Leírja, hogyan bővíthető a lista"
 Date: Mon Mar 1 09:00:00 2027 +0100
 1 file changed, 2 deletions(-)
> git log --oneline -3
17906b4 Revert "Leírja, hogyan bővíthető a lista"
ff18f6e Esőkabát a listára
173f4f4 Leírja, hogyan bővíthető a lista
> git show --format=%s HEAD
Revert "Leírja, hogyan bővíthető a lista"

diff --git a/README.md b/README.md
index 9cbd1bd..f884ada 100644
--- a/README.md
+++ b/README.md
@@ -3,5 +3,3 @@
 Kiírja, mit kell bepakolni.

 Indítás: python pakolas.py
-
-Új tárgy: írd a csomag lista végére.
```

:::explain for=t9
- L1: Az utolsó előtti commit ellenkezője. A `--no-edit` miatt nem nyílik meg szerkesztő, az üzenet a szokásos lesz.
- L5: Három legutóbbi. A visszavont commit is ott van: az előzmény az igazat mondja, a tévedést is.
- L9: A különbség az eredeti commit fordítottja: ami ott `+` volt, itt `-`.
:::

:::concept id=fo-vissza title="Visszaállítás és visszavonó commit"
**Milyen problémát old meg?** Mindenki ront el fájlokat. A kérdés az, hogy ez fél perc vagy fél nap.

**Hogyan működik?** A [[visszaállítás]] (`git restore`) fájlokat másol vissza egy korábbi állapotból. A [[visszavonó commit]] (`git revert`) nem töröl semmit: kiszámolja egy régi commit fordítottját, és új commitként rögzíti. A közben készült többi munka megmarad.

**Miről ismered fel?** „Bárcsak ott tartanék, ahol egy órája.” Ha a hibás munka még nem commit, vagy egyetlen fájl régi változata kell: `restore`. Ha a hibás lépés már az előzmények része, főleg ha mások is látták: `revert`.

**Mire figyelj?** Egyetlen szabályt jegyezz meg: **ami egyszer commit volt, az szinte mindig visszahozható; ami nem, az nem.** Kockázatos lépés előtt ezért commitolj. A neten talált `git reset --hard` minden nem mentett módosítást eldob; ne futtasd, amíg nem tudod pontosan, mit tesz.
:::

:::claim id=c-commitolt
Amit egyszer commitoltak, az a Gitben szinte mindig visszanyerhető.
:::

:::viz id=v-vissza kind=gitboard
```json
{"title": "Próbáld ki, mi vész el", "work": {"README.md": "Étlap készítése", "arak.py": "tea 450, kávé 900"}, "index": {"README.md": "Étlap készítése", "arak.py": "tea 450"}, "commits": [{"id": "3c1a9e0", "message": "Kiírja a tea árát", "files": {"arak.py": "tea 380"}}, {"id": "b27d410", "message": "Drágább tea", "files": {"arak.py": "tea 450"}}, {"id": "91fe6c2", "message": "Leírás az étlaphoz", "files": {"README.md": "Étlap készítése", "arak.py": "tea 450"}}], "goals": [{"text": "A kávét tévedésből írtad be. Állítsd vissza az arak.py fájlt, és olvasd el, mit ír az ábra.", "lost": true}, {"text": "A tea mégsem drágult. Vond vissza azt az egy commitot úgy, hogy a leírás megmaradjon.", "commits": 4, "work": {"arak.py": "tea 380", "README.md": "Étlap készítése"}}, {"text": "Meggondoltad magad: hozd vissza a drágább teát a munkamappába egy régi commitból (--source).", "work": {"arak.py": "tea 450"}, "status": " M arak.py"}]}
```
Az első lépésnél a `kávé 900` sehol nem volt rögzítve. A másodiknál semmi sem vész el, pedig ott is egy régi állapot tér vissza. A különbség csak annyi, hogy commit volt-e.
:::

:::exercise id=pb-vissza objective=o4 kind=design ladder=try check=pb_vissza
**Melyik parancs?** Négy helyzet, négy lehetőség: `"restore"`, `"restore --staged"`, `"restore --source"`, `"revert"`.
:::

```python starter=pb-vissza
# A git add . a jelszo.txt fájlt is előkészítette. A fájl kell, a commitba nem való.
a = "?"

# Tegnapelőtt bekerült egy hibás számítás. Azóta öt jó commit készült, a csapat is megkapta.
b = "?"

# Az utolsó commit óta összevissza írtad át az urlap.py fájlt. Semmi sem kell belőle.
c = "?"

# A README.md egy hónappal ezelőtti változata jobb volt. Csak ez az egy fájl kell onnan.
d = "?"
```

```python solves=pb-vissza
a = "restore --staged"
b = "revert"
c = "restore"
d = "restore --source"
```

:::hint for=pb-vissza level=1
Két kérdés dönt: meddig jutott a változás (lemez, előkészítve, commit), és egy fájlról vagy egy egész commitról van szó?
:::

:::solution for=pb-vissza
Az `a` esetben csak az előkészítést vonod vissza, a fájl a lemezen marad. A `b` már az előzmények része, és mások is látták: új, visszavonó commit kell. A `c` a sima `restore`, és ez az egyetlen a négy közül, amely után a mostani szöveg sehol nem marad meg; győződj meg róla, hogy tényleg nem kell. A `d` egy fájl régi tartalmát hozza a munkamappába, amelyet aztán új commitként rögzíthetsz.

Ha bizonytalan vagy, előbb commitolj. Onnantól bármelyik tévedés visszafordítható.
:::

## A gyakorlatban

:::practice id=pr-zip kind=enterprise
**Egy fájl, amely nem oda való.** A StackLab repójába egyszer bekerült egy `adr.zip` nevű másolat, amelyet valaki csak a saját használatára készített. Az ok hétköznapi volt: a commit előtt `git add -A` futott, és az mindent előkészített, ami a mappában volt. A javítás három részből állt: a fájl kikerült a követésből (a lemezről nem), a `*.zip` bekerült a `.gitignore` fájlba, és a fejlesztés azóta **név szerint** készíti elő a fájlokat. A régi commitban a másolat ma is ott van. Szerencsére nem volt benne semmi bizalmas.
:::

:::practice id=pr-beallitas kind=sysadmin
**Ki írta át, és mikor?** Egy üzemeltető a szerverek beállításfájljait Gitben tartja. Hétfőn leáll a levelezés. A `git log --oneline -- postfix.conf` két sort ad, a második pénteki: „Nagyobb melléklet engedélyezése”. A `git show` megmutatja a két átírt sort, a `git revert` visszaállítja őket. Öt perc, és a hétvége egyéb módosításai érintetlenek. Mentésből visszatöltve az egész fájl a csütörtöki állapotra ugrott volna, a szombati biztonsági javítás nélkül.
:::

### Melyiket mikor?

:::alternatives id=alt-megorzes
| Megoldás | Előny | Hátrány | Mikor válaszd |
| --- | --- | --- | --- |
| Git | minden állapot, összehasonlítás, indoklás; válogatható | meg kell tanulni; nagy bináris fájlokhoz nem való | program, beállítás, szöveges anyag |
| Másolt mappák | nem kell hozzá semmi | nem derül ki, mi változott és miért | egyszeri, eldobható próba |
| Felhőbe szinkronizált mappa | automatikus, több gépen is megvan | a hibát is azonnal szinkronizálja; nem mondja meg, miért változott | dokumentumok, fényképek |
| Biztonsági mentés | gépleállás és törlés ellen véd | ritka állapotok, nehéz egy sort visszakeresni | **mindig**, a Git mellett is |
:::

:::misconception id=m-mentes
**Tévhit:** A Git biztonsági mentés. **Valójában:** az előzmény ugyanabban a mappában, ugyanazon a lemezen van. **Miért fontos:** ha a lemez tönkremegy, a `.git` is vele vész. Mentéshez másik lemez vagy másik gép kell; a GitHub szerepéről a [45. fejezet](chapter:O7b) szól.
:::

:::misconception id=m-kesz
**Tévhit:** Csak a kész, hibátlan munkát szabad commitolni. **Valójában:** a commit munkaeszköz; a kis, működő lépések a legjobbak. **Miért fontos:** aki a tökéletesre vár, napokig dolgozik védelem nélkül, és a végén egyetlen áttekinthetetlen commitja lesz.
:::

:::misconception id=m-torles
**Tévhit:** Ha törlöm a fájlt, és commitolom a törlést, eltűnt. **Valójában:** a korábbi commitokban benne marad, és bárki előveheti. **Miért fontos:** egy véletlenül rögzített jelszót törölni nem elég, azonnal ki kell cserélni.
:::

## Feladatok

:::worked id=mo-mikor
**A feladat** A büfé programja ma rossz végösszeget ír ki, két hete még jó volt. Azóta sok commit készült. Melyik rontotta el?

**Terv** (1) Meg kell tudni állapítani egy állapotról, hogy jó-e: most az, hogy a kávé ára 450. (2) A commitok időrendben állnak, tehát végignézzük őket, és az **első** rosszat keressük, amelyik előtt még jó volt. (3) Az eredmény nem elég, ha csak egy sorszám: az üzenet segít megérteni, mi volt a szándék. (4) Mennyi munka ez száz commitnál? A sorrend miatt felezni is lehet: ha a középső jó, a hiba a második felében van.

**Megvalósítás** A valódi repóban a `git log` és a `git show` adja az adatokat; itt egy rövidített előzménnyel dolgozunk. A második függvény felez, és megszámolja a próbákat:

```python id=ex2 level=3
ELOZMENY = [
    ("a1f", "Kiírja az étlapot", {"kávé": 450, "tea": 380}),
    ("b72", "Limonádé az étlapra", {"kávé": 450, "tea": 380, "limonádé": 790}),
    ("c09", "Olcsóbb tea", {"kávé": 450, "tea": 350, "limonádé": 790}),
    ("d5e", "Ábécérend az étlapon", {"kávé": 540, "limonádé": 790, "tea": 350}),
    ("e13", "Süti az étlapra", {"kávé": 540, "limonádé": 790, "süti": 690, "tea": 350}),
]

def jo(arak):
    return arak["kávé"] == 450

def elso_rossz(elozmeny):
    """(azonosító, üzenet, próbák száma); feltétel: az első jó, az utolsó rossz."""
    jo_hely, rossz_hely, probak = 0, len(elozmeny) - 1, 0
    while rossz_hely - jo_hely > 1:
        kozep = (jo_hely + rossz_hely) // 2
        probak += 1
        if jo(elozmeny[kozep][2]):
            jo_hely = kozep
        else:
            rossz_hely = kozep
    return elozmeny[rossz_hely][0], elozmeny[rossz_hely][1], probak

print(elso_rossz(ELOZMENY))
hosszu = [ELOZMENY[0]] * 700 + [ELOZMENY[4]] * 324
print(len(hosszu), "commit,", elso_rossz(hosszu)[2], "próba")
```

```output for=ex2
('d5e', 'Ábécérend az étlapon', 2)
1024 commit, 10 próba
```

**Ellenőrzés** A `d5e` üzenete szerint csak a sorrend változott volna. A különbségből látszik, hogy közben a 450-ből 540 lett: két felcserélt számjegy. Ezt az üzenet nem árulta el, csak a tartalom. 1024 commitnál tíz próba elég, mert minden próba megfelezi a maradékot. A Git ugyanezt `git bisect` néven tudja; később használni fogjuk.
:::

:::explain for=ex2
- L1-7: Öt commit: azonosító, üzenet, és a projekt akkori tartalma.
- L9-10: Külön függvény dönti el, jó-e egy állapot; most a kávé ára a mérce. Más hibához csak ezt kell cserélni.
- L12-13: A keresésnek van egy feltétele: az első állapot jó, az utolsó rossz. Ha már az első is rossz, nincs mit keresni.
- L14: Két hely: az egyikről tudjuk, hogy jó, a másikról, hogy rossz.
- L15-17: Amíg van köztük ismeretlen, a középsőt nézzük. A `probak` csak azt számolja, hányszor kellett.
- L18-19: Ha a középső jó, a hiba később keletkezett.
- L20-21: Ha rossz, a hiba itt van, vagy korábban.
- L22: A két hely már szomszédos, ezért a `rossz_hely` az első rossz commit.
- L24: Öt commitnál két próba elég.
- L25-26: Egy mesterséges, hosszú előzmény: ezernél is több commit, és mégis csak tíz próba.
:::

:::trace id=kt-felez for=ex2 watch="jo_hely, rossz_hely, kozep" line=17 first="0 | 4 | 2"
Kövesd az első, ötcommitos keresést. Mit ér a három változó, amikor a `probak` nő? Az utolsó sorból már ki tudod olvasni, melyik commit az első rossz.
:::

:::exercise id=gy-elso objective="o1 o2" kind=program ladder=guided check=gy_elso place=folder start=tura_uj
**A tura projekt előzményei.** Tedd Git alá a [12. fejezet](chapter:D1) `tura` projektjét. Ha már nincs meg, hozz létre egy kiinduló mappát a gombbal.

1. Lépj a mappába, és futtasd: `git init`. Ellenőrizd a `dir -Force -Name` paranccsal, hogy ott a `.git`.
2. `git status`. Mielőtt továbblépsz, mondd ki, mi fog történni, ha most `git add README.md`, majd `git status` következik.
3. Első commit: a program és a README együtt.
4. Készíts `.gitignore` fájlt, benne a `*.log` és a `__pycache__/` sorral. Ez legyen a második commit.
5. Tegyél a `pakolas.py` listájára egy új tárgyat. Futtasd, aztán `git diff`: csak azt látod, amit akartál?
6. Harmadik commit, csak a programmal. Utána `git log --oneline` és `git status`: a végén tiszta legyen a mappa.
:::

:::hint for=gy-elso level=1
A `.gitignore` neve ponttal kezdődik, és nincs kiterjesztése. A szerkesztőben hozd létre, és utána `dir -Name` mutatja, jó lett-e a név.
:::

:::hint for=gy-elso level=2
Egy commit két parancs: `git add pakolas.py README.md`, aztán `git commit -m "Kiírja a csomaglistát"`. Ha elírtad az üzenetet, hagyd így; a következőnél figyelj rá. Az ellenőrzéshez a `tura` mappa útvonala kell, azé, amelyikben a `.git` van.
:::

:::solution for=gy-elso
A `git log --oneline` három sort mutat, például: *Kiírja a csomaglistát*, *Napló és gyorsítótár kihagyása*, *Kulacs a listára*. A `git status` utolsó sora: *nothing to commit, working tree clean*.

Tipikus hibák. A `git init` a szülőmappában futott, és a repó egy szinttel feljebb jött létre. A program módosítása mentés nélkül maradt, ezért a `git diff` üres. Az `add` után még egy betű változott, és a `status` ugyanazt a fájlt kétszer írja ki.
:::

:::exercise id=gy-szetvalogat objective="o1 o2" kind=program ladder=independent check=gy_szetvalogat place=folder start=etterem_kupac
**Szétválogatás.** Egy étterem étlapkészítő programján valaki egész délután dolgozott, és egyetlen commitot sem készített. A mappában most minden össze van keverve: egy kijavított ár, egy átírt leírás, egy napló és egy jelszó.

Készíts belőle rendes előzményt:

- a program javítása és a leírás módosítása **külön** commitba kerüljön;
- a `*.log` fájlok és a `jelszo.txt` egyetlen commitba se kerüljön be, de a lemezen maradjanak meg;
- ezt a projekt maga gondoskodja: a következő fejlesztőnél se fordulhasson elő;
- a végén a `git status` tiszta legyen, és az üzenetekből derüljön ki, mi történt.
:::

:::hint for=gy-szetvalogat level=1
Kezdd azzal, hogy megnézed, mi változott: `git status`, `git diff`. Melyik fájl melyik gondolathoz tartozik? A `git add .` most nem jó ötlet.
:::

:::hint for=gy-szetvalogat level=2
Három commit lesz: `.gitignore` a két mintával; a program; a leírás. Mindegyiknél `git add <fájl>`, ellenőrzés `git status` paranccsal, aztán commit.
:::

:::solution for=gy-szetvalogat
Egy jó sorrend: előbb a `.gitignore`, mert onnantól a napló és a jelszó véletlenül sem kerülhet be. Utána `etlap.py`, például *Javítja a gulyás árát*, végül a `README.md`, például *Leírja, hogyan kell új ételt felvenni*.

A `jelszo.txt` a lemezen marad, a Git nem látja. Ha valaki előbb commitolta volna, és csak utána veszi fel a `.gitignore` fájlba, a jelszó az előzményekben maradna.
:::

:::exercise id=gy-terv objective="o2 o4" kind=design ladder=independent check=gy_terv
**Iskolaújság Gitben.** Négy szerkesztő ír közös mappába: cikkek (`.txt`), fényképek, egy tördelőprogram, amely elkészíti a `kesz/` mappát, és egy `belepes.txt` a nyomda jelszavával. Mielőtt bárki `git init` parancsot ad ki, döntsétek el a szabályokat. A felsorolt lehetőségek egyikét írd be.
:::

```python starter=gy-terv
# Mi legyen a legelső commitban?  "minden fájl" / ".gitignore és a program" / "a kész újság"
elso = "?"

# A kesz/ mappa, amelyet a program bármikor újra elkészít:  "követjük" / "kihagyjuk"
kesz = "?"

# belepes.txt:  "követjük" / "kihagyjuk"
jelszo = "?"

# Mi legyen egy commit?  "egy nap munkája" / "egy cikk vagy egy javítás" / "egy teljes lapszám"
egyseg = "?"

# A tördelőprogramot nagyon átírnátok. Mi legyen előtte?  "commit" / "git restore" / "másolat a mappáról"
elotte = "?"
```

```python solves=gy-terv
elso = ".gitignore és a program"
kesz = "kihagyjuk"
jelszo = "kihagyjuk"
egyseg = "egy cikk vagy egy javítás"
elotte = "commit"
```

:::hint for=gy-terv level=1
Mindegyiknél képzeld el a bajt: mi történik, ha egy hónap múlva egyetlen dolgot kell visszavonni, vagy ha a mappát megkapja valaki kívülről?
:::

:::hint for=gy-terv level=2
A `.gitignore` csak a még nem követett fájlokra hat. Mi következik ebből a sorrendre?
:::

:::solution for=gy-terv
A `.gitignore` az első commitban van, különben a jelszó már bekerülhetett volna. A `kesz/` a forrásokból bármikor előáll, a követése csak zajt adna minden commithoz.

Egy nap munkája túl vegyes, egy teljes lapszám túl nagy: egyiket sem lehetne egy hibás cikk miatt visszavonni. A cikk vagy a javítás az a méret, amelyről egy mondatot lehet írni.

A nagy átírás előtti commit a legolcsóbb biztosíték. A másolat is megőrizné az állapotot, de az összehasonlítást és az indoklást elveszítenéd vele; a `restore` pedig nem előtte, hanem utána kell, ha rosszul sikerült.
:::

:::exercise id=gy-visszavon objective="o3 o4" kind=debug ladder=independent check=gy_visszavon place=folder start=etterem_hiba
**A hiba, amely a múltban van.** Az étterem programja szerint egy gulyás és egy limonádé **3280** forint. A tulajdonos szerint 2980, és két hete még jó volt. A projekt előzményei megvannak.

Találd meg, melyik commit rontotta el, és vond vissza úgy, hogy

- a többi, azóta készült változás megmaradjon;
- az előzményekből semmi ne tűnjön el, a hibás commit sem;
- a végén a `git status` tiszta legyen.
:::

:::hint for=gy-visszavon level=1
A `git log --oneline` üzenetei közül egyik sem mondja, hogy árat módosít. Keresd a program történetét a tartalma alapján: `git log -p etlap.py` minden commithoz a különbséget is kiírja.
:::

:::hint for=gy-visszavon level=2
Ha megvan a hibás commit azonosítója: `git revert --no-edit <azonosító>`. Utána futtasd a programot, és nézd meg a `git log --oneline` első sorát.
:::

:::solution for=gy-visszavon
A bűnös a *Szebb behúzás* című commit: a szóközök rendezése közben a szervizdíj 200-ról 500-ra változott. Az üzenet nem hazudott szándékosan, a szerzője sem vette észre. Egy commit előtti `git diff` megmutatta volna.

A `git revert` új commitot készít, amely visszaállítja a díjat; az utána készült saláta és a leírás megmarad. A program kézi kijavítása és egy új commit is jó megoldás. A `git reset --hard` viszont az összes későbbi munkát is eldobta volna.
:::

:::exercise id=gy-forro objective="o3" kind=program ladder=transfer check=gy_forro recalls="P7.o3 P6.o4"
**Hol gyűlnek a hibák?** Egy régi tapasztalat: az a fájl, amelyik a legtöbbször változik, több hibát is rejt. Ezt az előzményekből ki lehet számolni. A `git log --name-only --format="commit %s"` kimenete így néz ki:

```
commit Olcsóbb tea

etlap.py
commit Limonádé az étlapra

etlap.py
README.md
```

Írj egy `forro(naplo, legalabb)` függvényt, amely `(fájl, darab)` párok listáját adja: hány commitban változott a fájl. Csak azok kerüljenek bele, amelyek legalább `legalabb` commitban szerepeltek; a legtöbbször változó elöl, azonos darabszámnál ábécérendben. Azok a commitok, amelyeknek az üzenete `Revert` szóval kezdődik, ne számítsanak.
:::

```python starter=gy-forro
NAPLO = """commit Olcsóbb tea

etlap.py
commit Revert "Olcsóbb tea"

etlap.py
commit Limonádé az étlapra

etlap.py
README.md"""


def forro(naplo, legalabb):
    return []


print(forro(NAPLO, 1))
```

```python solves=gy-forro
NAPLO = """commit Olcsóbb tea

etlap.py
commit Revert "Olcsóbb tea"

etlap.py
commit Limonádé az étlapra

etlap.py
README.md"""


def forro(naplo, legalabb):
    darab = {}
    szamit = False
    for sor in naplo.split("\n"):
        if sor.startswith("commit "):
            szamit = not sor.startswith("commit Revert ")
        elif sor and szamit:
            darab[sor] = darab.get(sor, 0) + 1
    parok = [(fajl, db) for fajl, db in darab.items() if db >= legalabb]
    return sorted(parok, key=lambda par: (-par[1], par[0]))


print(forro(NAPLO, 1))
```

```python solves=gy-forro alt="előbb commitokra bont, aztán számol"
NAPLO = """commit Olcsóbb tea

etlap.py
commit Revert "Olcsóbb tea"

etlap.py
commit Limonádé az étlapra

etlap.py
README.md"""


def commitok(naplo):
    lista = []
    for sor in naplo.split("\n"):
        if sor.startswith("commit "):
            lista.append((sor[len("commit ") :], []))
        elif sor:
            lista[-1][1].append(sor)
    return lista


def forro(naplo, legalabb):
    darab = {}
    for uzenet, fajlok in commitok(naplo):
        if not uzenet.startswith("Revert "):
            for fajl in fajlok:
                darab[fajl] = darab.get(fajl, 0) + 1
    parok = [(fajl, db) for fajl, db in darab.items() if db >= legalabb]
    return sorted(parok, key=lambda par: (-par[1], par[0]))


print(forro(NAPLO, 1))
```

:::hint for=gy-forro level=1
Háromféle sor van: commit kezdete, üres sor, fájlnév. Egy változóban jegyezd meg, hogy a legutóbb látott commit számít-e.
:::

:::hint for=gy-forro level=2
Fájlonként számolni kell, ahogy a [7. fejezetben](chapter:P7), a végén szűrni, és két szempont szerint rendezni, ahogy a [6. fejezetben](chapter:P6): `key=lambda par: (-par[1], par[0])`.
:::

:::solution for=gy-forro
A `szamit` változó addig marad érvényben, amíg új commit nem kezdődik. Így a visszavonás **minden** fájlja kimarad.

A másik megoldás előbb rendes adatot készít a szövegből: üzenet és fájllista párokat. Hosszabb, viszont a számolás már nem foglalkozik a napló alakjával, és ha új kérdés jön (ki, mikor, hány commitban), a `commitok` függvényt változtatás nélkül használhatod.

A valódi projektekben ezt az elemzést valóban használják, például annak eldöntésére, melyik részhez kell először több teszt. A gyakori változás önmagában nem hiba: egy szövegfájl, amelyet naponta bővítenek, szintén elöl áll. Az eredmény kérdés, nem ítélet.
:::

:::exercise id=gy-friss objective=o3 kind=modify follows=gy-forro ladder=transfer check=gy_friss
**És mostanában?** A csapat kipróbálta a programot, és két kérése van:

- A régi előzmény félrevezet. A harmadik, elhagyható adat az `utolso`: ha megadják, csak az utolsó ennyi **számító** commitot vegye figyelembe. A napló elején van a legfrissebb.
- A leírások úgyis gyakran változnak. A `.md` végű fájlok soha ne kerüljenek az eredménybe.

Az eddigi hívások (`forro(naplo, 1)`) továbbra is működjenek. Gondold végig: a visszavonó commit beleszámít az `utolso` darabba?
:::

```python starter=gy-friss
NAPLO = """commit Olcsóbb tea

etlap.py
commit Revert "Olcsóbb tea"

etlap.py
commit Limonádé az étlapra

etlap.py
README.md"""


def forro(naplo, legalabb):
    darab = {}
    szamit = False
    for sor in naplo.split("\n"):
        if sor.startswith("commit "):
            szamit = not sor.startswith("commit Revert ")
        elif sor and szamit:
            darab[sor] = darab.get(sor, 0) + 1
    parok = [(fajl, db) for fajl, db in darab.items() if db >= legalabb]
    return sorted(parok, key=lambda par: (-par[1], par[0]))


print(forro(NAPLO, 1))
```

```python solves=gy-friss
NAPLO = """commit Olcsóbb tea

etlap.py
commit Revert "Olcsóbb tea"

etlap.py
commit Limonádé az étlapra

etlap.py
README.md"""


def forro(naplo, legalabb, utolso=None):
    darab = {}
    szamit = False
    eddig = 0
    for sor in naplo.split("\n"):
        if sor.startswith("commit "):
            szamit = not sor.startswith("commit Revert ")
            if szamit:
                eddig += 1
            if utolso is not None and eddig > utolso:
                break
        elif sor and szamit and not sor.endswith(".md"):
            darab[sor] = darab.get(sor, 0) + 1
    parok = [(fajl, db) for fajl, db in darab.items() if db >= legalabb]
    return sorted(parok, key=lambda par: (-par[1], par[0]))


print(forro(NAPLO, 1))
print(forro(NAPLO, 1, 1))
```

:::hint for=gy-friss level=1
Számold meg, hány számító commit kezdődött el eddig. Mikor hagyhatod abba az egész bejárást?
:::

:::hint for=gy-friss level=2
Az alapérték `None` legyen, ne 0: a „nincs korlát” és a „nulla commit” két különböző dolog.
:::

:::solution for=gy-friss
A korlát a **számító** commitokra vonatkozik, ezért a számláló csak akkor nő, ha a commit nem visszavonás. Amint eggyel több lenne a megengedettnél, a `break` véget vet a bejárásnak; mivel a napló elején vannak a frissek, a maradék úgyis régebbi.

Tipikus hibák: a visszavonás is fogyasztja a keretet, ezért kevesebb igazi commit marad; az `if utolso and …` feltétel a `0` értéket korlát nélkülinek veszi; és a szűrés a `legalabb` vizsgálata után, az eredményen történik, ami itt még jó, de egy „hány fájl változott” kérdésnél már nem volna az.

Ha a másik, `commitok` függvényes megoldásból indulsz, a korlát egyetlen szelet: a számító commitok listájából az első `utolso` elem.
:::

## Ellenőrző kérdések

:::check id=k-elokeszit objective=o1
Előkészítetted a `bolt.py` fájlt, aztán még egy sort kijavítottál benne, és elmentetted. Most `git commit` következik. Mi kerül a commitba?

- [ ] A legfrissebb, javított változat
  Az a munkamappában van; a commit az előkészített tartalomból készül.
- [x] Az `add` pillanatában érvényes változat
  Az `add` a tartalmat másolta, nem a nevet jegyezte fel.
- [ ] Semmi, a Git hibát jelez
  Nem jelez hibát; a `status` mindkét csoportban kiírja a fájlt.
:::

:::solution for=k-elokeszit
Az előkészített, régebbi változat.

Megoldás: újabb `git add bolt.py` a commit előtt. A `git status` ezért hasznos szokás közvetlenül a commit előtt is.
:::

:::check id=k-status objective=o1
A `git status --short` ezt írja: `M  a.py`, ` M b.py`, `?? c.py`. Melyik fájl változása kerül a következő commitba?

- [x] Csak az `a.py`
  Az első oszlop az előkészített terület, a második a munkamappa.
- [ ] Az `a.py` és a `b.py`
  A `b.py` a második oszlopban kapott `M` jelet: nincs előkészítve.
- [ ] Mind a három
  A `c.py` még nem is követett.
:::

:::solution for=k-status
Csak az `a.py`.

A `b.py` és a `c.py` a `git add` után kerülne sorra.
:::

:::check id=k-uzenet objective=o2
Melyik a legjobb commitüzenet ahhoz a változáshoz, amely a nullával való osztást kerüli el üres listánál?

- [ ] `javítás`
  Mit javít, hol?
- [ ] `Átírtam a 14. sort, if került bele`
  A különbségből ez látszik. Az nem, hogy miért.
- [x] `Üres listára 0 az átlag, nem hiba`
  Megmondja, miben viselkedik másképp a program.
:::

:::solution for=k-uzenet
A harmadik.

Egy év múlva a hibajelenségre fogsz keresni, nem a sor számára.
:::

:::check id=k-jelszo objective=o2
Tegnap commitoltad a `kulcs.txt` fájlt, benne egy jelszóval, és a repót már más is megkapta. Mi a teendő?

- [ ] Beírom a `.gitignore` fájlba.
  A már követett fájlra nem hat, és a régi commit megmarad.
- [ ] Törlöm a fájlt, és commitolom a törlést.
  A tegnapi commitban továbbra is olvasható.
- [x] Lecserélem a jelszót, és utána veszem ki a fájlt a repóból.
  A kikerült jelszót ismertnek kell tekinteni; a csere az egyetlen biztos megoldás.
:::

:::solution for=k-jelszo
Jelszócsere, azonnal.

Utána jöhet a fájl eltávolítása a követésből és a `.gitignore`, hogy többé ne forduljon elő.
:::

:::check id=k-ures objective=o3
Módosítottál egy fájlt, `git add`, aztán `git diff`, és a kimenet üres. Mi történt?

- [ ] A módosítás elveszett.
  Megvan, csak előkészítve.
- [ ] Elfelejtetted menteni a fájlt.
  Ez is adhat üres kimenetet, de akkor a `status` sem jelezne változást.
- [x] A `git diff` a munkamappát az előkészített állapottal veti össze, és a kettő most egyforma.
  A `git diff --staged` mutatja, mi kerül a commitba.
:::

:::solution for=k-ures
Rossz két állapotot hasonlítottál össze.

A `diff` mindig két állapot különbsége. Ha üres, kérdezd meg: melyik kettőé?
:::

:::check id=k-felezes objective=o3
Egy hiba valahol az utóbbi 200 commitban keletkezett, és minden állapotról egy perc alatt eldönthető, jó-e. Körülbelül hány próba kell, ha felezel?

- [ ] 200
  Ennyi akkor kellene, ha egyenként haladsz, és a végén van a hiba.
- [ ] 100
  Egyetlen felezés után ennyi **marad**, nem ennyi próba kell.
- [x] 8
  Minden próba felezi a maradékot: 200, 100, 50, 25, 13, 7, 4, 2, 1.
:::

:::solution for=k-felezes
Nyolc.

Ehhez az kell, hogy a commitok kicsik legyenek. Ha a megtalált commit ezer sort módosít, a keresés csak most kezdődik.
:::

:::check id=k-restore objective=o4
Két órája dolgozol a `terv.py` fájlon, még semmit nem commitoltál, és elő sem készítettél. Mit tesz a `git restore terv.py`?

- [ ] Kiveszi az előkészítettek közül, a munkád megmarad.
  Ez a `git restore --staged terv.py` volna.
- [x] Visszaállítja az utolsó mentett állapotra, a két óra munkája elvész.
  Kérdés nélkül felülírja a fájlt.
- [ ] Új commitot készít a régi tartalommal.
  A `restore` nem készít commitot.
:::

:::solution for=k-restore
Elvész a két óra munkája.

Ami nem volt commit vagy előkészítve, azt a Git nem tudja visszahozni. Kockázatos parancs előtt commitolj.
:::

:::check id=k-revert objective=o4
Öt committal ezelőtt került be egy hiba. Azóta négy jó commit készült, és a repót más is használja. Melyik a megfelelő?

- [ ] Visszaállítom az öt committal korábbi állapotot, és onnan folytatom.
  A négy jó változás is eltűnne.
- [ ] Törlöm a hibás commitot az előzményekből.
  Az utána következők azonosítója is megváltozna, és a másoknál lévő előzmény eltérne.
- [x] `git revert` a hibás commitra.
  Új commit, amely csak azt az egy változást vonja vissza.
:::

:::solution for=k-revert
`git revert`.

A hiba és a javítása is látszik az előzményekben. Ez nem szégyen, hanem információ.
:::

:::check id=k-valaszt-mentes objective="o4 o2" kind=choose
Egy ismeretlen parancsot szeretnél kipróbálni a projektedben, és nem tudod, mit tesz a fájlokkal. A mappában kétórányi, még nem rögzített munka van. Mi legyen előbb?

- [ ] Semmi, legfeljebb utána `git restore`
  A `restore` az utolsó rögzített állapotot hozza vissza: a kétórányi munka nélkül.
- [x] Egy commit, akkor is, ha a munka még félkész
  Onnantól minden visszahozható. Az üzenet lehet őszinte: „Félkész: új keresőmező”.
- [ ] Egy `git add .`, commit nélkül
  Több a semminél, de a következő `add` felülírja, és nem látszik az előzményekben.
:::

:::solution for=k-valaszt-mentes
Commit előbb.

Később megtanulod, hogyan lehet a félkész lépéseket egy másik ágon tartani vagy összevonni. A biztonság addig is fontosabb, mint a szép előzmény.
:::

:::check id=k-valaszt-kereses objective=o3 kind=choose
A program három napja még jó végösszeget adott, most rosszat. Azóta 60 commit készült, és egy állapotot két perc kipróbálni. Hogyan keresed meg a hibát?

- [ ] Elolvasom mind a 60 commit különbségét
  Lehet, hogy átsiklasz rajta: a hibás sor ártalmatlannak látszhat.
- [ ] Elölről haladva mindegyik állapotot kipróbálom
  Biztosan megtalálod, de akár két órába is telhet.
- [x] Felezek: a középsőt próbálom ki, és azzal a felével folytatom, amelyben a hiba keletkezett
  Hat próba, tizenkét perc. A megtalált commit különbségét már érdemes figyelmesen elolvasni.
:::

:::solution for=k-valaszt-kereses
Felezés.

Két dolog kell hozzá: tudni, hogy az eleje jó, a vége rossz, és egy gyors, egyértelmű próba. Ha a hiba néha jön, néha nem, a felezés félrevezet.
:::

## Vizsgafeladat

:::exam id=v-git objective="o1 o4" check=v_git
**Szimulált Git.** Írj egy `futtat(lepesek)` függvényt, amely végrehajt egy sor lépést egy kezdetben üres projekten. Egy lépés egy tuple:

- `("ír", fájl, szöveg)`: a fájl új tartalma a munkamappában;
- `("add", fájl)`: előkészíti a fájl mostani tartalmát;
- `("commit", üzenet)`: rögzíti az előkészített állapotot; ha az megegyezik az utolsó committal, nem történik semmi;
- `("restore", fájl)`: a munkamappában a fájl az **előkészített** tartalmat kapja;
- `("restore --staged", fájl)`: az előkészített tartalom az utolsó commit szerinti lesz; ha ott nem volt ilyen fájl, kikerül az előkészítettek közül.

A visszatérési érték egy hármas: a munkamappa szótára, az utolsó commit szótára (`{}`, ha nem volt commit), és az elkészült commitok üzeneteinek listája. Feltételezheted, hogy a `restore` csak előkészített vagy commitolt fájlra vonatkozik.

Szövegben válaszolj: melyik lépés semmisíthet meg olyan szöveget, amely utána sehol nincs meg?
:::

:::solution for=v-git
Három szótár, és minden lépés egy másolás valamelyik kettő között. Az előkészített állapot commit után is megmarad: megegyezik az utolsó committal.

```python id=ex3 level=3
def futtat(lepesek):
    """(munkamappa, utolsó commit, üzenetek) a lépések után."""
    munka, elokeszitett, utolso, uzenetek = {}, {}, {}, []
    for lepes in lepesek:
        parancs, mi = lepes[0], lepes[1]
        if parancs == "ír":
            munka[mi] = lepes[2]
        elif parancs == "add":
            elokeszitett[mi] = munka[mi]
        elif parancs == "commit" and elokeszitett != utolso:
            utolso = dict(elokeszitett)
            uzenetek.append(mi)
        elif parancs == "restore":
            munka[mi] = elokeszitett[mi]
        elif parancs == "restore --staged" and mi in utolso:
            elokeszitett[mi] = utolso[mi]
        elif parancs == "restore --staged":
            elokeszitett.pop(mi, None)
    return munka, utolso, uzenetek

lepesek = [
    ("ír", "a.py", "1"), ("add", "a.py"), ("commit", "Első"),
    ("ír", "a.py", "2"), ("add", "a.py"), ("ír", "a.py", "3"),
    ("commit", "Második"), ("commit", "Üres"), ("restore", "a.py"),
]
print(futtat(lepesek[:7]))
print(futtat(lepesek))
```

```output for=ex3
({'a.py': '3'}, {'a.py': '2'}, ['Első', 'Második'])
({'a.py': '2'}, {'a.py': '2'}, ['Első', 'Második'])
```

**A szöveges kérdés.** A `restore` a veszélyes: felülírja a munkamappát, és ami csak ott volt, az eltűnik. A példában a `"3"` ezért veszett el. Az `ír` ugyanilyen: a szerkesztőben felülírt szöveg is csak akkor hozható vissza, ha előtte commit vagy `add` készült. A `restore --staged` a munkamappát nem érinti, bár az előkészített változat elveszhet, ha azóta a fájlt is átírtad.

**Értékelés.** A megoldás jó, ha a második commit a `"2"` szöveget tartalmazza, az üres commit nem kerül a listába, a `restore` az előkészített állapotból dolgozik (nem az utolsó commitból), és egy sosem commitolt fájl a `restore --staged` után kikerül az előkészítettek közül. A szöveges válasz akkor teljes, ha kimondja, hogy a munkamappa tartalma védtelen.
:::

:::explain for=ex3
- L1-2: Lépések listája érkezik, és a végállapotot kérjük.
- L3: A három terület és az üzenetek, eleinte mind üres.
- L4-5: Minden lépés a nevével kezdődik, utána az áll, mire vonatkozik.
- L6-7: Szerkesztés és mentés: csak a munkamappa változik.
- L8-9: Előkészítés: a mostani tartalom másolata.
- L10-12: Commit csak akkor készül, ha van mit rögzíteni. Másolatot teszünk el, hogy a későbbi `add` ne írja át a régi commitot, és az üzenet is a listába kerül.
- L13-14: Visszaállítás: az előkészített tartalom felülírja a munkamappát.
- L15-16: Az előkészítés visszavonása: ha a fájl szerepelt már commitban, az ottani tartalom kerül vissza az előkészítő területre.
- L17-18: Új fájlnál egyszerűen kikerül. A `None` miatt akkor sincs hiba, ha nem volt ott.
- L19: A három kért érték.
- L21-25: Kilenc lépés: két valódi commit, egy üres, egy visszaállítás.
- L26: A `restore` előtt: a lemezen `"3"`, a commitban `"2"`.
- L27: A `restore` után a `"3"` sehol nincs meg.
:::

## A saját programod

:::project id=pj-elozmenyek objective="o2" builds_on="D1" check=pj_elozmenyek place=folder
**Előzmények a műhelyben.** A [12. fejezetben](chapter:D1) két programodat költöztetted ki a saját gépedre. Mostantól mindkettőnek legyen saját előzménye, és **minden** további munkád így készüljön.

Követelmények a közös mappára (például `muhely`), amelyet a végén megadsz:

- mindkét projektmappa **külön** repó; a közös mappa maga nem az;
- mindkettőben legalább három commit van, és legalább az egyik a **programot** módosítja az első commit után;
- a README is követett, és van `.gitignore`;
- az üzenetek legalább két szóból állnak, és nincs köztük két egyforma;
- a munkamappák tiszták.

**Amit te döntesz el:** mi legyen a következő apró fejlesztés a két programban, és hogyan bontod commitokra. Ha nincs ötleted: egy érthetőbb kiírás, egy új ellenőrzött érték, vagy egy hiba, amely régóta zavar.
:::

:::hint for=pj-elozmenyek level=1
Az első commitba az kerüljön, ami már kész és működik. A `.gitignore` ne maradjon ki, még ha most csak egyetlen sora van is.
:::

:::hint for=pj-elozmenyek level=2
Ha véletlenül a közös mappában futtattad a `git init` parancsot, nézd meg a `dir -Force -Name` paranccsal, hogy ott van-e a `.git`. Ha igen, és még nem készült benne értékes commit, a `.git` mappát törölheted; a programjaid fájljaihoz ez nem nyúl.
:::

:::solution for=pj-elozmenyek
Nincs egyetlen jó megoldás. Egy lehetséges előzmény a figyelőhöz: *Figyeli a szerverek állapotát*, *Kihagyja a gyorsítótárat*, *Kiírja a leghosszabb kiesést*.

Kérdések, amelyekkel ellenőrizheted magad. Egy hónap múlva csak a `git log --oneline` alapján el tudnád mesélni, mi történt? Ha az utolsó fejlesztés mégsem kell, egyetlen paranccsal vissza tudod vonni? Ha mindkettőre igen a válasz, jó az előzményed.
:::

:::summary
- A repó egy mappa a `.git` előzményekkel; a commit egy pillanatkép üzenettel és az előző azonosítójával.
- Három hely: munkamappa, előkészítő terület, commitok. A `git add` a mostani tartalmat másolja.
- Commit előtt: `git status` és `git diff`. Egy commit egy gondolat; az üzenet azt mondja meg, mi változott és miért.
- Ami bizalmas vagy újra előállítható, az a `.gitignore` fájlba való, még az első commit előtt.
- `git restore`: nem mentett módosítást dob el. `git revert`: egy kész commitot von vissza egy újabbal.
- Ami commit volt, az visszahozható; ami nem, az nem.
- Következik a [16. fejezet](chapter:D2): saját tesztek, amelyek szólnak, ha valami elromlott.
:::
