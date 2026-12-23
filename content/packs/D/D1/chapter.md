---
id: D1
title: "Saját szerkesztő, terminál és projektmappa"
title_en: "Your own editor, terminal and project folder"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Megmondod, melyik mappában dolgozik a terminál, és hová mutat egy relatív útvonal, a `..` lépésekkel együtt.", competency: developer-tools}
  - {id: o2, text: "Programot indítasz a terminálból, és a hibaüzenetből eldöntöd, hogy a parancs, az útvonal vagy maga a program hibás.", competency: developer-tools}
  - {id: o3, text: "Projektmappát alakítasz ki, amelyben a program, a leírás és a régi anyag a helyén van, és más is el tudja indítani a programot.", competency: developer-tools, own_work: true}
  - {id: o4, text: "Kideríted, melyik telepített program indul el egy parancsra, és megmagyarázod, miért éppen az.", competency: developer-tools}
terms: [terminál, parancs, parancssor, mappa, aktuális mappa, útvonal, teljes útvonal, relatív útvonal, keresési útvonal, szerkesztő, kiterjesztés, projektmappa]
exempt: {}
---

# Saját szerkesztő, terminál és projektmappa

Eddig minden programod a StackLabban élt: ott írtad, ott futott, és ha bezártad az ablakot, ott is maradt. Egy valódi program viszont **fájl** egy mappában. Megírod egy szerkesztőben, elindítod egy terminálból, és el tudod küldeni másnak.

Ebben a fejezetben kilépsz a StackLabból. A végére lesz egy saját projektmappád, benne működő programmal és leírással, és tudni fogod, mit jelent, amikor a gép azt válaszolja: *No such file or directory*. Ez az üzenet a kezdők egyik leggyakoribb akadálya, pedig majdnem mindig ugyanaz az egyszerű oka.

A fejezet olvasása közben nyisd meg a saját terminálodat is, és gépeld be a parancsokat. A példák a Windows PowerShellben készültek. Ahol a kimenetben `…` áll, ott nálad más szöveg jelenik meg: dátum, a saját mappád neve vagy egy hosszabb rész, amely most nem érdekes.

:::prereq chapter=F1
A [8. fejezetből](chapter:F1) ezekre lesz szükség:

- A fájlok a **háttértáron** vannak, és kikapcsolás után is megmaradnak. A memória tartalma nem.
- A futó program neve **folyamat**. Minden indításkor új folyamat jön létre, amely a fájlból olvassa be a programot.
:::

:::prereq chapter=P7
A [7. fejezetből](chapter:P7) és az előzőekből: lista, `split`, `join`, `append`, `pop`, halmaz és a tagság vizsgálata (`in`). A mappák útját ezekkel fogjuk modellezni.
:::

:::prereq chapter=F3
A [10. fejezetből](chapter:F3): a szöveg bájtokká alakítva kerül a fájlba, és ha más kódolással olvassák vissza, elromlanak az ékezetek.
:::

## Mi kell hozzá?

Három eszköz, mindhárom ingyenes: egy [[terminál]], a Python és egy [[szerkesztő]].

| Eszköz | Mire való? | Hol van? |
| --- | --- | --- |
| Terminál | parancsokat gépelsz be, és elolvasod a választ | a Windows része: Start menü, „Terminál” vagy „PowerShell” |
| Python | futtatja a programodat | a python.org oldalról telepíthető |
| Szerkesztő | megírod és elmented a programot | például Visual Studio Code |

Az első kettőt ellenőrizd a terminálban. Nyisd meg, írd be a `python --version` parancsot, és nyomj Entert.

A példákban a parancs előtt egy `>` jel áll. Ezt **ne** gépeld be: a terminál írja ki, amikor várja a parancsot. A tiéd hosszabb lesz: előtte áll a `PS` és egy mappa neve, például `PS …\tanulas>`. Ez a mappanév lesz a fejezet főszereplője.

```terminal id=t1 level=1
> python --version
Python 3.12.…
> python -c "print(2 + 3)"
5
```

:::explain for=t1
- L1: A `python` a program neve, a `--version` egy **kapcsoló**: azt kéri, hogy csak a verziószámát írja ki. A kötőjelek a kapcsoló jelölései.
- L3: A `-c` után idézőjelben egy rövid program áll. Fájl nélkül, azonnal lefut. Kipróbálásra jó, munkára nem.
:::

Ha a `python` szóra azt a választ kapod, hogy *is not recognized*, vagy megnyílik a Microsoft Store, akkor a Python nincs telepítve, vagy a terminál nem találja. Telepítéskor jelöld be az **Add python.exe to PATH** lehetőséget, és utána nyiss **új** terminálablakot. Hogy mi az a PATH, arról a fejezet vége szól.

:::concept id=fo-terminal title="Terminál"
**Milyen problémát old meg?** Egy ablakos programban csak azt teheted meg, amire gombot készítettek. A saját programodhoz nincs gomb. Kell egy hely, ahol bármelyik programot elindíthatod, átadhatsz neki adatokat, és elolvashatod, mit írt ki.

**Hogyan működik?** Begépelsz egy sort: ez a [[parancs]]. Az első szó egy program neve, a többi a neki szóló adat. A terminálban futó **parancsértelmező** (itt a PowerShell) megkeresi a programot, elindítja, és amikor végzett, újra megjelenik a `>` jel. Azt a sort, ahová gépelsz, [[parancssor|parancssornak]] hívják.

**Mire használjuk?** Programok indítására, fájlok rendezésére, később verziókezelésre, tesztek futtatására, távoli gépek kezelésére. A parancs leírható és elküldhető: „futtasd ezt” sokkal pontosabb, mint „kattints a harmadik menüre”.

**Mire figyelj?** A parancs azonnal végrehajtódik, és a törlésnél nincs mindig visszaút. Olyan parancsot, amelyet nem értesz, ne illessz be egy weboldalról.
:::

:::exercise id=pb-szavak objective=o2 kind=design ladder=try check=pb_szavak
**Melyik szó mi?** Egy leírásban ez a sor áll: `> python pakolas.py --proba`. Döntsd el a négy részről, micsoda: `"program"`, `"adat"`, `"kapcsoló"` vagy `"nem gépelem be"`.
:::

```python starter=pb-szavak
jel = "?"          # >
elso_szo = "?"     # python
masodik = "?"      # pakolas.py
harmadik = "?"     # --proba
```

```python solves=pb-szavak
jel = "nem gépelem be"
elso_szo = "program"
masodik = "adat"
harmadik = "kapcsoló"
```

:::hint for=pb-szavak level=1
A sor elején álló jelet a terminál írja ki. A parancs első szava mindig ugyanazt a szerepet tölti be.
:::

:::solution for=pb-szavak
A `>` a terminálé, azt nem gépeled be. Az első szó a **program**: a `python` indul el. A `pakolas.py` neki szóló adat, a `--proba` pedig kapcsoló, amely a működését állítja.

Meglepő lehet, hogy a `pakolas.py` itt nem program, hanem adat. A Windows szempontjából a `python` fut, és ő olvassa be a te fájlodat.
:::

## Hol vagyok?

A fájlok a lemezen **mappákba** vannak rendezve, és egy [[mappa]] további mappákat is tartalmazhat. A terminál mindig **benne áll** az egyikben. Ez az [[aktuális mappa]]. Minden, amit fájlnévként beírsz, innen számít. A `pwd` parancs kiírja, hol állsz, az `mkdir` új mappát készít, a `cd` pedig átlép egy másikba:

```terminal id=t2 level=1
> pwd
Path
----
…\tanulas
> mkdir tura
…
> cd tura
> pwd
Path
----
…\tanulas\tura
> dir -Name
> mkdir regi
…
> dir -Name
regi
```

:::explain for=t2
- L1: *Print working directory*: írd ki a munkamappát. Nálad az elején más mappák állnak.
- L5: *Make directory*: új mappa, itt helyben. Válaszul egy kis táblázatot kapsz a mappa adatairól.
- L7: *Change directory*: belépünk. Nincs válasz: a parancssorban ez azt jelenti, hogy sikerült.
- L8: Az útvonal eggyel hosszabb lett, tehát tényleg beléptünk.
- L12: A mappa tartalma, csak nevekkel. Most még üres, ezért semmi sem jelenik meg.
- L13-15: Még egy mappa készül, ezúttal már a `tura` mappán belül, ezért ugyanaz a `dir` parancs most már kiír valamit.
:::

Egy fájl vagy mappa helyét megadó szöveg neve [[útvonal]]. Kétféle van:

- A [[teljes útvonal]] a meghajtó betűjelével kezdődik (`C:`), és a gyökértől sorolja a mappákat. Bárhol állsz, ugyanazt jelenti.
- A [[relatív útvonal]] onnan indul, ahol **éppen állsz**. A `regi` most a `tura` mappán belüli `regi`. Ha máshol állnál, ugyanez a szó mást jelentene, vagy semmit.

Két különleges név segít: a `.` az aktuális mappa, a `..` pedig a **szülő**, vagyis eggyel kijjebb.

:::figure id=f-fa src=fa.svg alt="Mappák fája. A tanulas mappában két mappa van, a tura és a zene. A tura mappában a regi mappa és a pakolas.py fájl. A terminál a regi mappában áll. Egy folytonos nyíl a regi mappából a szülőjébe, a tura mappába visz: ez egy két pontból álló lépés. Egy szaggatott nyíl két ilyen lépéssel a tanulas mappába ér, onnan pedig a zene mappába."
Ha a `regi` mappában állsz, a `..` a `tura`, a `..\..\zene` pedig a `zene` mappa. Ugyanez az útvonal a `tura` mappából már mást jelentene.
:::

```terminal id=t3 level=1 after=t2
> cd regi
> cd ..\..
> pwd
Path
----
…\tanulas
> cd tura\regi
> cd ..\zene
cd : Cannot find path '…\tanulas\tura\zene' because …
…
```

:::explain for=t3
- L1-3: Előbb egy szintet lefelé, aztán a két `..` kettőt vissza felfelé: a `regi`-ből a `tura`-ba, onnan a `tanulas`-ba. A `pwd` igazolja, hogy visszaértünk az induló mappába.
- L7: Egyszerre kettőt lefelé. A mappák neve közé fordított perjel kerül.
- L8: A `regi` szülője a `tura`, és abban nincs `zene`. Az üzenetben ott a **teljes** útvonal, ahol a gép keresett: ebből látszik, hol gondolkodtunk máshogy.
:::

:::viz id=v-mappak kind=terminal
```json
{"title": "Járd be te is", "cwd": "tanulas/tura/regi", "dirs": ["tanulas", "tanulas/tura", "tanulas/tura/regi", "tanulas/zene"], "files": {"tanulas/tura/pakolas.py": "3 dolog a listán"}, "goals": [{"text": "Lépj ki a tura mappába.", "cwd": "tanulas/tura"}, {"text": "Írasd ki, mi van benne: dir -Name", "says": "pakolas.py"}, {"text": "Menj vissza a regi mappába.", "cwd": "tanulas/tura/regi"}, {"text": "Innen egyetlen paranccsal juss a zene mappába.", "cwd": "tanulas/zene"}, {"text": "Készíts itt egy album nevű mappát.", "has": "tanulas/zene/album"}, {"text": "Lépj be a pakolas.py mappájába, megint egyetlen paranccsal.", "cwd": "tanulas/tura"}]}
```
Ez csak egy ábra: bátran elronthatsz benne bármit. A bal oldalon látod, hol állsz. Ha az útvonal több lépésből áll, a parancs alatt megjelenik, melyik résznél hová jutott a gép. Írj be szándékosan egy rossz utat is, és nézd meg, melyik lépésnél tértél el tőle.
:::

:::concept id=fo-mappa title="Aktuális mappa és relatív útvonal"
**Milyen problémát old meg?** Ha minden fájlt teljes útvonallal kellene megadni, a parancsok hosszúak volnának, és egy másik gépen egyik sem működne, mert ott máshol van a mappa.

**Hogyan működik?** Minden futó program, így a terminál is, nyilvántart egy aktuális mappát. A relatív útvonalat a rendszer ehhez illeszti hozzá. A `..` ilyenkor nem egy mappa neve, hanem egy lépés: vedd el az út utolsó részét. Amit a terminálból indítasz, az **megörökli** a terminál aktuális mappáját.

**Mire használjuk?** Projekten belül mindig relatív útvonalat adunk meg, hogy a projekt áthelyezhető legyen. Teljes útvonal oda való, ahol nem tudod, honnan indul a parancs: ütemezett feladatba, parancsikonba.

**Mire figyelj?** Az aktuális mappa **nem** az a mappa, ahol a programfájl van. A kettő csak akkor egyezik, ha odaléptél. Bizonytalan esetben ne találgass: `pwd`.
:::

:::exercise id=pb-hova objective=o1 kind=predict ladder=try check=pb_hova
**Hol kötsz ki?** A fenti mappafán (`tanulas`, benne `tura` és `zene`, a `tura` mappában `regi`) sorban ezeket a parancsokat adod ki. A `tura` mappában állsz. Írd be, melyik mappában leszel mindegyik **után**; elég a mappa neve.
:::

```python starter=pb-hova
# cd regi
elso = "?"

# cd ..\..\zene
masodik = "?"

# cd ..
harmadik = "?"

# cd .
negyedik = "?"
```

```python solves=pb-hova
elso = "regi"
masodik = "zene"
harmadik = "tanulas"
negyedik = "tanulas"
```

:::hint for=pb-hova level=1
Minden parancs onnan indul, ahová az előző vitt. Rajzold le a fát, és tedd rá az ujjad.
:::

:::solution for=pb-hova
`regi`, `zene`, `tanulas`, `tanulas`.

A második parancs a `regi` mappából indul: ki a `tura`, ki a `tanulas` mappába, be a `zene` mappába. A `cd .` helyben hagy, mert a `.` az a mappa, ahol éppen állsz.
:::

:::claim id=c-relativ
A PowerShell az elemeket a jelenlegi munkahelyhez viszonyítva is azonosítja; a relatív útvonalban a `.` a jelenlegi hely, a `..` a szülője.
:::

Ugyanezt a gondolkodást pár sor Pythonnal is leírhatjuk. A program egy listában tartja a mappákat, és a `..` hatására elveszi az utolsót:

```python id=ex1 level=1
hely = "tanulas/tura/regi".split("/")
print(hely)
hely.pop()
print("/".join(hely))
hely.pop()
hely.append("zene")
print("/".join(hely))
```

```output for=ex1
['tanulas', 'tura', 'regi']
tanulas/tura
tanulas/zene
```

:::explain for=ex1
- L1-2: Egy hely nem más, mint egymásba ágyazott mappák nevei, kívülről befelé, ezért lista lesz belőle. Itt `/` választja el a neveket, mert ez Python-szövegben kényelmesebb. A Windows a legtöbb helyen a `/` jelet is elfogadja a `\` helyett.
- L3-4: A `..` lépés a listában annyi, hogy az utolsó név kikerül. A kiírás mutatja, hogy egy szinttel kijjebb vagyunk.
- L5-7: Még egy `..`, aztán egy lépés befelé, a `zene` mappába. Együtt a két `pop` és az `append` pontosan azt teszi, amit a terminálban a `cd ../../zene`.
:::

:::exercise id=pb-ut objective="o1" kind=debug ladder=try check=pb_ut
**A pont, ami nem mappa.** A `hova` függvény megmondja, hová visz egy relatív útvonal. A `..` lépést jól kezeli, de a `.` jelet mappanévnek nézi, ezért a `./regi` útvonalra `tanulas/tura/./regi` lesz az eredmény. Javítsd ki.
:::

```python starter=pb-ut
def hova(itt, ut):
    mappak = itt.split("/")
    for resz in ut.split("/"):
        if resz == "..":
            mappak.pop()
        else:
            mappak.append(resz)
    return "/".join(mappak)


print(hova("tanulas/tura", "../zene"))
print(hova("tanulas/tura", "./regi"))
```

```python solves=pb-ut
def hova(itt, ut):
    mappak = itt.split("/")
    for resz in ut.split("/"):
        if resz == "..":
            mappak.pop()
        elif resz != ".":
            mappak.append(resz)
    return "/".join(mappak)


print(hova("tanulas/tura", "../zene"))
print(hova("tanulas/tura", "./regi"))
```

:::hint for=pb-ut level=1
A `.` azt jelenti: maradj ott, ahol vagy. Milyen feltétellel lehet elérni, hogy ilyenkor semmi ne történjen?
:::

:::solution for=pb-ut
Az `else` helyére `elif resz != ".":` kerül. A `.` esetén egyik ág sem fut le, így a hely nem változik.

A `.` elsőre fölöslegesnek tűnik. A PowerShellben viszont fontos: ha az aktuális mappában lévő programot közvetlenül a nevével indítanád, csak `.\` kezdettel fogadja el.
:::

## Az első saját programfájl

Nyisd meg a szerkesztőt, és abban **a mappát** (Fájl, Mappa megnyitása), ne egyetlen fájlt. Így látod a projekt összes fájlját, és a szerkesztő beépített terminálja is a jó helyről indul. Hozz létre egy új fájlt `pakolas.py` néven a `tura` mappában, és írd bele ezt:

```python id=ex2 level=1
csomag = ["sátor", "hálózsák", "lámpa"]
print(f"{len(csomag)} dolog a listán:")
for targy in csomag:
    print("-", targy)
```

```output for=ex2
3 dolog a listán:
- sátor
- hálózsák
- lámpa
```

:::explain for=ex2
- L1: A lista a [6. fejezetből](chapter:P6).
- L2: A darabszámot a program számolja.
- L3-4: Minden tárgy külön sorba kerül.
:::

Mentsd el (Ctrl+S), majd indítsd el a terminálból:

```terminal id=t4 level=2 files="tura/pakolas.py=ex2"
> cd tura
> python pakolas.py
3 dolog a listán:
- sátor
- hálózsák
- lámpa
> cd ..
> python pakolas.py
…: can't open file '…\\tanulas\\pakolas.py': [Errno 2] No such file or directory
> python tura\pakolas.py
3 dolog a listán:
- sátor
- hálózsák
- lámpa
```

:::explain for=t4
- L1-2: Belépünk a program mappájába, és a `python` programnak átadjuk a fájl nevét. A Python beolvassa a fájlt, és felülről lefelé végrehajtja, ahogy eddig a StackLab tette.
- L7-8: Kilépünk a mappából, és ugyanaz a parancs most hibát ad. A fájl megvan, csak nem **itt**. Az üzenet pontosan megmondja, hol kereste a Python: a `tanulas` mappában.
- L10: Relatív útvonallal innen is elindul.
:::

Olvasd el még egyszer a hibasort, mert ezt sokszor látod majd. Három része van: **ki** panaszkodik (a Python), **mit** nem tudott megnyitni (teljes útvonallal), és **miért** (*No such file or directory*: nincs ilyen fájl vagy mappa). A kettőzött `\\` csak jelölés: a Python így írja ki a fordított perjelet egy szövegben.

:::claim id=c-script
Ha a Python-értelmező egy fájl nevét kapja argumentumként, a fájlban lévő programot olvassa be és hajtja végre.
:::

:::concept id=fo-mentes title="Az elmentett fájl fut"
**Milyen problémát old meg?** Gyakori rejtély: kijavítottad a hibát, a program mégis ugyanazt a hibát adja. Ahhoz, hogy ezt megértsd, tudni kell, honnan olvassa a Python a programot.

**Hogyan működik?** Amit a szerkesztőben gépelsz, az először csak a szerkesztő **memóriájában** van. A Ctrl+S írja ki a fájlba. A `python pakolas.py` új folyamatot indít, amely a **fájlt** olvassa be. A szerkesztő ablakáról nem tud semmit.

**Miről ismered fel?** Ugyanazt a hibát kapod, az üzenetben ugyanazzal a régi kódsorral, pedig már kijavítottad. Vagy a program úgy viselkedik, mintha az utolsó változtatásod meg sem történt volna.

**Mire figyelj?** Az automatikus mentés kényelmes, de a félkész változatot is kiírja. És ha a javításod „nem hat”, két kérdéssel kezdd: elmentettem? Ezt a fájlt futtatom, vagy egy másik példányt egy másik mappában?
:::

:::exercise id=pb-mentes objective=o2 kind=predict ladder=try check=pb_mentes
**Melyik változat fut?** A `szo.py` egyetlen sora `print("egy")`, és el van mentve. Sorban ezek történnek. Mit ír ki a program a három futtatáskor?
:::

```python starter=pb-mentes
# Átírod a szót kettőre, de nem mentesz. Futtatás: python szo.py
elso = "?"

# Ctrl+S. Futtatás: python szo.py
masodik = "?"

# copy szo.py masolat.py, aztán a szo.py-ban háromra írod a szót, és mentesz.
# Futtatás: python masolat.py
harmadik = "?"
```

```python solves=pb-mentes
elso = "egy"
masodik = "kettő"
harmadik = "kettő"
```

:::hint for=pb-mentes level=1
Minden futtatásnál azt kérdezd: mi van ebben a pillanatban a **lemezen**, abban a fájlban, amelyiknek a nevét beírtad?
:::

:::solution for=pb-mentes
`egy`, `kettő`, `kettő`.

Az elsőnél a változás még csak a szerkesztő memóriájában van. A harmadiknál jó helyre mentettél, de nem azt a fájlt futtattad: a másolat a másolás pillanatát őrzi.
:::

## Kinek a hibája?

Ha egy parancs nem működik, három helyen lehet a baj, és mindhárom más üzenetet ad. A következő terminálban mind a három benne van. A magyarázat előtt olvasd el csak az üzeneteket, és próbáld megmondani mindegyikről: a terminál írta vagy a Python? És eljutott-e a gép a te programodig?

```python id=ex3 level=2 expect=error
print("Jó utat!"
```

```output for=ex3
SyntaxError: '(' was never closed
```

:::explain for=ex3
- L1: Szándékosan hiányzik a záró zárójel. Mentsük el ezt `hibas.py` néven.
:::

```terminal id=t5 level=2 files="tura/hibas.py=ex3"
> pyton tura\hibas.py
pyton : The term 'pyton' is not recognized as the name of a cmdlet, function, script file, or operable program. …
…
> python hibas.py
…: can't open file '…\\tanulas\\hibas.py': [Errno 2] No such file or directory
> python tura\hibas.py
  File "…\tanulas\tura\hibas.py", line 1
    print("Jó utat!"
         ^
SyntaxError: '(' was never closed
```

:::explain for=t5
- L1: Elgépelt **parancs**. Itt a PowerShell válaszol, mert `pyton` nevű programot nem talált. A Python el sem indult.
- L4: A parancs jó, az **útvonal** rossz. Itt már a Python válaszol, de a programodból egyetlen sort sem olvasott.
- L6: A parancs és az útvonal is jó, a **program** hibás. Az üzenetben ott a fájl neve és a sor száma.
:::

| Amit látsz | Ki írta? | Hol a baj? | Mit tegyél? |
| --- | --- | --- | --- |
| `is not recognized` | a terminál | a parancs neve | nézd meg a betűket; telepítve van a program? |
| `can't open file … No such file` | a Python | a fájl neve vagy a hely | `pwd`, majd `dir -Name` |
| `File "…", line 1` és a hiba neve | a Python | a program szövege | nyisd meg a megadott sort |
| semmi hiba, de rossz eredmény | senki | a program logikája | erről szól a [17. fejezet](chapter:E1a) |

Mindhárom üzenetet ki is próbálhatod:

:::viz id=v-kibeszel kind=terminal
```json
{"title": "Ki válaszol?", "cwd": "munka", "dirs": ["munka", "munka/bolt"], "files": {"munka/bolt/arak.py": "Összesen: 1940 Ft", "munka/bolt/regi.py": "  File \"…\\munka\\bolt\\regi.py\", line 3\n    print(\"Összesen:\", penz\n         ^\nSyntaxError: '(' was never closed"}, "goals": [{"text": "Érd el, hogy a terminál ne ismerje a parancsot.", "says": "not recognized"}, {"text": "Érd el, hogy a Python ne találja a fájlt.", "says": "can't open file"}, {"text": "Indíts el egy hibás szövegű programot.", "who": "code"}, {"text": "Futtasd le hibátlanul az arak.py programot.", "who": "program"}]}
```
Négyféle választ kell kicsalnod, sorrendben. Minden válasz alatt ott áll, kitől jött. Hibaüzenetet szándékosan előidézni jó gyakorlás: élesben már ismerős lesz.
:::

A második sorban a `dir -Name` gyakran meglepetést hoz. A Windows Fájlkezelője alapból **elrejti** az ismert [[kiterjesztés|kiterjesztéseket]]. Ha a Jegyzettömbbel mentesz, a fájl neve könnyen `pakolas.py.txt` lesz, a Fájlkezelő pedig `pakolas.py` néven mutatja. A terminál a valódi nevet írja ki.

:::exercise id=pb-hiba objective="o2" kind=program ladder=try check=pb_hiba
**Ki panaszkodik?** Egy ügyfélszolgálat a beküldött hibaüzeneteket szeretné szétválogatni. Írd meg a `hol_a_baj(uzenet)` függvényt, amely az üzenet szövegéből ezt adja: `"parancs"`, ha benne van az `is not recognized`; `"útvonal"`, ha benne van a `No such file or directory`; minden más esetben `"program"`.
:::

```python starter=pb-hiba
def hol_a_baj(uzenet):
    return "program"


print(hol_a_baj("pyton : The term 'pyton' is not recognized as the name of a cmdlet"))
print(hol_a_baj("SyntaxError: '(' was never closed"))
```

```python solves=pb-hiba
def hol_a_baj(uzenet):
    if "is not recognized" in uzenet:
        return "parancs"
    if "No such file or directory" in uzenet:
        return "útvonal"
    return "program"


print(hol_a_baj("pyton : The term 'pyton' is not recognized as the name of a cmdlet"))
print(hol_a_baj("SyntaxError: '(' was never closed"))
```

:::hint for=pb-hiba level=1
Két szövegkeresés az `in` művelettel, mindkettő után `return`. Ami egyikre sem illik, az marad a végére.
:::

:::solution for=pb-hiba
Két `if`, mindkettő saját `return`-nel, a végén az alapeset.

A `No such file or directory` később a saját programodból is jöhet, ha az nyit meg egy nem létező fájlt. Olyankor az üzenet elején ott a sorszám, tehát a döntéshez azt is meg kell nézni. Ezt a [20. fejezettől](chapter:P8) látod majd.
:::

### A kódolás itt is visszajön

A fájlban nincsenek betűk, csak bájtok. Mentéskor a szerkesztő csinál a betűkből bájtokat, és amikor a Python elindítja a programot, vagy a terminál kiírja a fájlt, akkor lesz belőlük újra betű. Hogy melyik kódolással készültek, az **nincs odaírva** a fájlba. Amíg a két oldal ugyanarra gondol, nem veszel észre semmit. Futtasd le ezt, és nézd meg, mi történik, ha nem:

```python id=exkod level=2
szo = "sátor"
mai = szo.encode("utf-8")
regi = szo.encode("cp1250")
print(mai, len(mai))
print(regi, len(regi))
print(mai.decode("cp1250"))
```

```output for=exkod
b's\xc3\xa1tor' 6
b's\xe1tor' 5
sĂˇtor
```

:::explain for=exkod
- L2-3: Ugyanaz a szó kétféle kódolással. Az `á` a UTF-8 szerint két bájt, a régi, egybájtos táblázatban egyetlen egy: `e1`.
- L4-5: Ami ASCII, azt a Python betűként írja ki, a többi bájt tizenhatos számként látszik. A `t`, az `o` és az `r` mindkét sorban ugyanaz.
- L6: A mai bájtokat a régi táblázattal olvassuk vissza. Hibaüzenet nincs, csak az `á` helyén áll két idegen jel.
:::

Ebből a két bájtsorból két különböző baj lesz a gépeden.

**Az első baj.** Elindítasz egy programot, amelyet valaki egy régi szerkesztővel írt, és ezt a választ kapod:

```text
SyntaxError: Non-UTF-8 code starting with '\xe1' in file csomag.py on line 1, …
```

Nézd meg újra a futtatás első két sorát. Melyikhez hasonló van ebben a fájlban? Melyik betűnél akadt el a Python?

A másodikhoz: az `e1` a régi táblázat `á` betűje. A Python UTF-8 kódolást vár, és aszerint az `e1` után egészen más bájtnak kellene jönnie. Itt a **fájl** készült másképp, mint ahogy a Python várja, tehát a fájlt kell átmenteni. A VS Code alsó sávjában, jobb oldalt ott áll a kódolás neve. Ha rákattintasz, a fájlt más kódolással **nyithatod meg újra**, vagy más kódolással **mentheted el**. Előbb a régi kódolással nyisd meg, és ha jók az ékezetek, akkor mentsd el UTF-8 kódolással. Az új fájlokat a VS Code magától UTF-8-ban menti.

:::claim id=c-utf8
A Python a forrásfájlokat alapértelmezés szerint UTF-8 kódolásúnak tekinti.
:::

:::claim id=c-atment
A VS Code állapotsorában látszik a fájl kódolása, és onnan más kódolással újra megnyitható vagy elmenthető.
:::

**A második baj** a fordítottja. A saját, hibátlan programodat íratod ki a terminálban, és rossz ékezetek jelennek meg. Mielőtt a második parancsot elolvasod, tippelj: elromlott a fájl?

```terminal id=t6 level=2 files="pakolas.py=ex2"
> type pakolas.py
csomag = ["sĂˇtor", "hĂˇlĂłzsĂˇk", "lĂˇmpa"]
…
> type pakolas.py -Encoding UTF8
csomag = ["sátor", "hálózsák", "lámpa"]
print(f"{len(csomag)} dolog a listán:")
for targy in csomag:
    print("-", targy)
```

:::explain for=t6
- L1: A `type` kiírja egy fájl tartalmát. A Windows PowerShell a régi táblázattal olvasott, ezért az UTF-8 két bájtból álló betűi két külön jelként jelentek meg. A **fájl jó**, a megjelenítés rossz.
- L4: Ha megmondjuk a kódolást, helyes. Az újabb, külön telepíthető PowerShell 7 ezt magától így csinálja.
:::

Az elsőnél a fájlhoz kellett nyúlni, a másodiknál éppen hogy nem: aki ilyenkor a fájlt kezdi „javítani”, az rontja el. Rossz ékezeteknél ezért az első kérdés mindig ez: **a fájlban rossz, vagy csak ott, ahol nézem?** A leggyorsabb próba egy másik program. Ha a szerkesztőben jó, a terminálban rossz, a fájllal nincs baj.

:::exercise id=pb-ekezet objective=o2 kind=design ladder=try check=pb_ekezet recalls="F3.o3"
**Öt levél, öt `hálózsák`.** Mind az öten rossz ékezetekre panaszkodnak, ugyanannál a szónál. Döntsd el, mi a teendő a fájljukkal:

- `"a fájl jó"`: a fájlhoz nem kell nyúlni;
- `"átmenteni"`: a szó megvan a fájlban, csak a régi kódolással kell megnyitni, és UTF-8 kódolással elmenteni;
- `"újra beírni"`: az ékezetes betűk a fájlból is elvesztek.
:::

```python starter=pb-ekezet
# Anna: a szerkesztőben jó, a terminálban a type után hĂˇlĂłzsĂˇk látszik.
anna = "?"

# Bence: a Python ezt írja: Non-UTF-8 code starting with '\xe1'.
bence = "?"

# Csilla: minden program h?l?zs?k szöveget mutat. A fájlban csak ez a szó van, és 8 bájt.
csilla = "?"

# Dani: a szerkesztőben h�l�zs�k látszik. Még nem mentett semmit.
dani = "?"

# Emese: ő is ezt látta, de beírt alá egy új sort, és elmentette a fájlt.
emese = "?"
```

```python solves=pb-ekezet
anna = "a fájl jó"
bence = "átmenteni"
csilla = "újra beírni"
dani = "átmenteni"
emese = "újra beírni"
```

:::hint for=pb-ekezet level=1
Ne azt kérdezd, mi látszik, hanem azt, mi van a **lemezen**. Megvan ott még a három ékezetes betű eredeti bájtja?
:::

:::hint for=pb-ekezet level=2
Hogy melyik rossz ékezet miből lett, azt a [10. fejezet](chapter:F3) táblázata foglalja össze. Vigyázz: az a táblázat a már beolvasott szövegről szól, te most a fájlról döntesz. Mikor kerül vissza a képernyőn látható szöveg a lemezre?
:::

:::solution for=pb-ekezet
Anna fájlja ép, csak a terminál olvassa rosszul. Bencénél a régi bájtok vannak a fájlban, ezért átmenthető. Csillánál az `á` és az `ó` helyén is ugyanaz a kérdőjel áll. Nyolc betűhöz nyolc bájt tartozik, tehát ez nem a képernyő hibája: a kérdőjelek a fájlban vannak, és belőlük már nem derül ki, melyik betű volt ott.

Dani és Emese pontosan ugyanazt látta, a teendő mégis más. A `�` jelet a szerkesztő csak a **képernyőre** tette, mert a bájtot nem tudta értelmezni. Dani lemezén az eredeti bájt még ott van. Emese viszont mentett, és a szerkesztő azt írta a fájlba, amit mutatott. Jegyezd meg: ha a `�` jelet látod, **ne ments**, hanem nyisd meg újra a fájlt a régi kódolással.
:::

## A projektmappa

Néhány hét múlva húsz programod lesz. Ha mind egyetlen mappában van `proba.py`, `proba2.py`, `uj.py` és `uj_jo.py` néven, senki nem találja meg, melyik az igazi, te sem. A megoldás: **egy projekt, egy mappa**.

```terminal id=t7 level=2 start=tura
> dir -Name
regi
pakolas.py
README.md
> dir -Name regi
pakolas_elso.py
> type README.md
# Pakolas
Kiirja, mit kell bepakolni egy turara.
Inditas: python pakolas.py
```

:::explain for=t7
- L1: Három dolog van a projekt mappájában. A lista elején a mappák állnak, utánuk a fájlok.
- L5: A korábbi változat külön mappába került, hogy ne keveredjen az élővel. Ezt a szerepet hamarosan a verziókezelés veszi át.
- L7: A README a projekt névjegye. Itt ékezet nélkül írtuk, hogy a `type` is jól mutassa.
:::

:::concept id=fo-projekt title="Projektmappa"
**Milyen problémát old meg?** Egy program ritkán egyetlen fájl: tartozik hozzá leírás, adat, teszt, régi változat. Ha ezek szétszóródnak, a program csak a te gépeden és csak a te fejedben működik.

**Hogyan működik?** Minden összetartozó dolog egy mappába kerül. A [[projektmappa|projektmappának]] beszédes neve van, a program ebből a mappából indul, a hivatkozások relatívak. A `README.md` három kérdésre felel: mit csinál, hogyan kell indítani, mire van hozzá szükség.

**Mire használjuk?** Innentől mindenre. A szerkesztő mappát nyit meg, a Git mappát követ, a tesztek mappát vizsgálnak. Ha a mappát átmásolod egy másik gépre, a projektnek ott is működnie kell.

**Mire figyelj?** Mappa- és fájlnévben kerüld a szóközt és az ékezetet: a parancssorban a szóköz két külön adatot jelent, ezért idézőjel kell köré. Projektet ne tegyél felhőbe szinkronizált mappába, mert a szinkronizáló félkész állapotot is elvihet. És ne adj a programodnak olyan nevet, mint a `random.py`: a Python akkor a tiédet találja meg az igazi helyett.
:::

:::exercise id=pb-nevek objective=o3 kind=program ladder=try check=pb_nevek
**Jó lesz fájlnévnek?** Írj `gond(nev)` függvényt, amely egy Python-fájl nevéről megmondja, van-e vele baj. Sorban ezeket nézze, és az elsőt adja vissza, amelyik illik rá: `"szóköz"`, ha van benne szóköz; `"ékezet"`, ha van benne nem ASCII-karakter; `"foglalt"`, ha a Python egyik beépített moduljának a neve (a listát megadtuk); különben `"rendben"`.
:::

```python starter=pb-nevek
FOGLALT = {"random.py", "math.py", "statistics.py"}


def gond(nev):
    return "rendben"


for nev in ("heti menü.py", "etkezés.py", "random.py", "etkezes.py"):
    print(nev, "->", gond(nev))
```

```python solves=pb-nevek
FOGLALT = {"random.py", "math.py", "statistics.py"}


def gond(nev):
    if " " in nev:
        return "szóköz"
    for karakter in nev:
        if ord(karakter) >= 128:
            return "ékezet"
    if nev in FOGLALT:
        return "foglalt"
    return "rendben"


for nev in ("heti menü.py", "etkezés.py", "random.py", "etkezes.py"):
    print(nev, "->", gond(nev))
```

:::hint for=pb-nevek level=1
Három kérdés egymás után, mindegyik saját `return`-nel. Az ASCII határát a [10. fejezetben](chapter:F3) már használtad: a kódpont kisebb-e 128-nál.
:::

:::solution for=pb-nevek
A sorrend a feladat része: a `heti menü.py` névben szóköz és ékezet is van, és az elsőt kell jelezni.

A ciklusban csak akkor van `return`, ha **találtunk** ékezetet. Ha az `else` ágba `return "rendben"` kerülne, a függvény már az első betű után befejezné a vizsgálatot.
:::

Lássuk az utolsó figyelmeztetést egy programmal. Amikor azt írod, `import random`, a Python sorban végignéz néhány mappát, és az **első** találatot használja. Az első hely a te programod mappája:

```python id=ex4 level=3
def elso_talalat(mappak, fajl):
    """Az első mappa, amelyben van ilyen fájl; ha egyikben sincs, None."""
    for mappa, fajlok in mappak:
        if fajl in fajlok:
            return mappa
    return None

sajat = {"dobokocka.py"}
sorrend = [
    ("a programod mappája", sajat),
    ("a Python saját moduljai", {"random.py", "math.py", "statistics.py"}),
]
print(elso_talalat(sorrend, "random.py"))
sajat.add("random.py")
print(elso_talalat(sorrend, "random.py"))
print(elso_talalat(sorrend, "kocka.py"))
```

```output for=ex4
a Python saját moduljai
a programod mappája
None
```

:::explain for=ex4
- L1-2: A függvény mappák sorozatát kapja, és azt mondja meg, melyikben van meg **először** a keresett fájl. A sorrend számít, ezért lista kell, nem halmaz.
- L3-5: Minden elem egy pár: a mappa neve és a benne lévő fájlok. Ha a fájl itt megvan, a `return` azonnal véget vet a keresésnek, a későbbi mappákat meg sem nézzük.
- L6: Ide csak akkor jutunk, ha a ciklus végigment, és egyik mappában sem volt ilyen fájl.
- L8-12: Két hely, a keresés sorrendjében: előbb a programod mappája, utána a Python sajátjai.
- L13: Rendes eset: a `random.py` csak a Python saját moduljai között van meg.
- L14: Valaki `random.py` néven menti el a gyakorlóprogramját. A `sajat` ugyanaz a halmaz, amely a listában is van, ezért a változás ott is látszik.
- L15: Mostantól az `import random` a rossz fájlt találja meg, mert az előbb kerül sorra, és a `random.randint` „eltűnik”.
- L16: Ilyen fájl sehol nincs, ezért `None` jön vissza. A valódi `import` ilyenkor ad `ModuleNotFoundError` hibát.
:::

## Melyik program indul el?

Honnan tudja a terminál, hol van a `python`? Nem adtál meg útvonalat, csak egy nevet. Ugyanaz történik, mint az előbbi példában: a rendszer egy mappalistán megy végig, és az első találatot indítja. Ennek a listának a neve `PATH`, magyarul [[keresési útvonal]].

```terminal id=t8 level=3
> (Get-Command python).Source
…python.exe
> where.exe python
…python.exe
…
```

:::explain for=t8
- L1: Melyik fájl indul el a `python` szóra? A válasz egy teljes útvonal.
- L3: Az összes `python.exe` a keresési útvonalon, a keresés sorrendjében. Ha nálad több sor jelenik meg, több Python van a gépen, és mindig a **felső** indul.
:::

:::concept id=fo-path title="Keresési útvonal (PATH)"
**Milyen problémát old meg?** Teljes útvonal nélkül is szeretnénk programot indítani: `python`, és nem a hosszú hely, ahová települt.

**Hogyan működik?** A `PATH` egy mappalista. Ha a parancsban nincs útvonal, a rendszer sorban végignézi a lista mappáit, és az első egyező nevű programot indítja. A telepítők azért ajánlják fel, hogy „hozzáadják a PATH-hoz”, hogy a program a neve alapján elérhető legyen.

**Miről ismered fel?** Telepítettél valamit, mégis a régi változat indul, vagy a terminál azt mondja, nincs ilyen parancs. A „nálam működik, nálad nem” esetén is ez az egyik első kérdés: a `python --version` és a `Get-Command` pár másodperc alatt megmondja, ugyanaz a program indul-e el.

**Mire figyelj?** A lista a terminál **indulásakor** rögzül, ezért telepítés után új ablakot kell nyitni. A Windows 10-ben és 11-ben van egy `python.exe` nevű helyettesítő is, amely a Store-t nyitja meg; ha ez áll elöl, a telepített Python nem indul el. A PowerShell az aktuális mappában lévő programot szándékosan nem indítja el puszta névre, csak `.\nev` alakban.
:::

:::claim id=c-path
A `PATH` környezeti változó azoknak a mappáknak a listája, amelyekben az operációs rendszer a futtatható fájlokat keresi.
:::

:::claim id=c-pontper
Az aktuális mappában lévő futtatható fájl indításához a PowerShellben a teljes útvonalat vagy a `.\` kezdetű relatív útvonalat kell megadni.
:::

:::exercise id=pb-elso objective=o4 kind=predict ladder=try check=pb_elso
**Melyik mappából indul?** A keresési útvonal három mappája, sorrendben: `rendszer` (benne `tar.exe`), `python39` (benne `python.exe`), `python312` (benne `python.exe` és `pythonw.exe`). Írd be a mappa nevét, vagy azt, hogy `"sehonnan"`.
:::

```python starter=pb-elso
# python
elso = "?"

# pythonw
masodik = "?"

# pyton
harmadik = "?"

# Valaki a python312 mappát a lista elejére teszi. A már nyitva lévő terminálban: python
negyedik = "?"
```

```python solves=pb-elso
elso = "python39"
masodik = "python312"
harmadik = "sehonnan"
negyedik = "python39"
```

:::hint for=pb-elso level=1
A keresés az első találatnál megáll. A negyedikhez olvasd el újra, mikor kapja meg a terminál a listát.
:::

:::solution for=pb-elso
`python39`, `python312`, `sehonnan`, `python39`.

Az első kettő mutatja, hogy nem mappa nyer, hanem mindig az adott **név** első találata. A negyedik a tanulságos: a változtatás jó, de a nyitott terminál a régi listával dolgozik. Új ablakban már a 3.12 indulna.
:::

## A gyakorlatban

:::practice id=pr-utemezo kind=sysadmin
**A program, amely éjjel nem találja magát.** Egy üzemeltető programot ír, amely a mentések listáját ellenőrzi. Kézzel indítva hibátlan. Beállítja a Windows feladatütemezőjében, hogy éjjel kettőkor fusson, és reggel ezt látja: *can't open file 'ellenor.py'*. A program nem változott, csak az aktuális mappa: az ütemező nem a projekt mappájából indít, hanem egy rendszermappából. Két jó megoldás van: teljes útvonal a parancsban, vagy az ütemező „Kezdés helye” mezőjében a projekt mappája. A tanulság általános: ha valami kézzel működik, automatikusan nem, az elsők között nézd meg, **honnan** indul.
:::

:::practice id=pr-stacklab kind=enterprise
**A StackLab saját hibája.** Ennek a programnak az első leírásában ez állt: „futtasd az `uv run …` parancsot”. A leírás kipróbált és helyes volt, a repó mappájából indítva. Az első ember, aki követni próbálta, a meghajtó gyökerében állt, és ezt kapta: *program not found*. A leírásból az hiányzott, **melyik mappából** kell futtatni. A javítás kétrészes lett: egy indítófájl, amely bárhonnan megtalálja a saját mappáját, és egy teszt, amely szándékosan egy idegen mappából indítja el.
:::

### Melyiket mikor?

:::alternatives id=alt-inditas
| Hogyan futtatod? | Előny | Hátrány | Mikor válaszd |
| --- | --- | --- | --- |
| Terminálból: `python pakolas.py` | látod a parancsot, a helyet és minden üzenetet; leírható | meg kell szokni | alapeset; így indítja majd a teszt és az ütemező is |
| A szerkesztő Futtatás gombjával | gyors, egy kattintás | elrejti, mit és honnan indít; a hely nem mindig a program mappája | írás közbeni kipróbálás |
| Dupla kattintással | nem kell semmit gépelni | az ablak a végén azonnal bezárul, a hibaüzenet elvész | kész, ablakos programnál |
| `python -c "…"` | nem kell fájl | egy sornál hosszabb programra olvashatatlan | egyetlen kifejezés kipróbálása |
:::

:::misconception id=m-hely
**Tévhit:** A program mindig abban a mappában dolgozik, ahol a fájlja van. **Valójában:** abban, ahonnan elindították. **Miért fontos:** amint a programod fájlokat nyit meg, a rossz mappában keresi őket, vagy rossz helyre ír.
:::

:::misconception id=m-eltunt
**Tévhit:** A *No such file or directory* azt jelenti, hogy a fájl elveszett vagy megsérült. **Valójában:** azt, hogy **azon a helyen, azon a néven** nincs. **Miért fontos:** ilyenkor nem újra kell írni a programot, hanem összevetni az üzenetben lévő útvonalat a valódi hellyel.
:::

:::misconception id=m-csend
**Tévhit:** Ha egy parancs nem ír ki semmit, nem működött. **Valójában:** a legtöbb parancs csak akkor szól, ha baj van, vagy ha kérdeztél valamit. **Miért fontos:** a csendet ellenőrizd (`pwd`, `dir -Name`), és ne futtasd le ugyanazt még egyszer; törlésnél vagy áthelyezésnél a második futás már kárt okozhat.
:::

## Feladatok

:::worked id=mo-indul
**A feladat** Egy tanfolyamon a résztvevők beküldik, melyik mappában álltak, milyen parancsot írtak be, és hol van valójában a fájljuk. Írjunk függvényt, amely megmondja, elindult-e a program, és ha nem, mit kellett volna beírni.

**Terv** (1) A beírt útvonalból és az aktuális mappából kiszámoljuk, hol kereste a Python a fájlt. (2) Ha ez megegyezik a valódi hellyel, elindult. (3) Ha nem, kell a helyes relatív útvonal. Ehhez megszámoljuk, hány mappa közös a két út elején. A nem közös részből minden szint egy `..` lépés felfelé, utána jönnek a cél mappái.

**Megvalósítás** A közös részt egy ciklus számolja, amely az első eltérésnél megáll. A `..` lépések száma: az aktuális mappa hossza mínusz a közös rész.

```python id=ex5 level=3
def hova(itt, ut):
    """Az útvonal célja, az aktuális mappából nézve."""
    mappak = itt.split("/")
    for resz in ut.split("/"):
        if resz == "..":
            mappak.pop()
        elif resz != ".":
            mappak.append(resz)
    return "/".join(mappak)

def relativ(itt, cel):
    """A legrövidebb relatív útvonal az aktuális mappából a célhoz."""
    innen = itt.split("/")
    oda = cel.split("/")
    kozos = 0
    for egyik, masik in zip(innen, oda[:-1]):
        if egyik != masik:
            break
        kozos += 1
    felfele = [".."] * (len(innen) - kozos)
    lefele = oda[kozos:]
    return "/".join(felfele + lefele)

def valasz(itt, ut, fajl):
    if hova(itt, ut) == fajl:
        return "elindult"
    return f"itt kereste: {hova(itt, ut)}; helyesen: python {relativ(itt, fajl)}"

fajl = "tanulas/tura/pakolas.py"
print(valasz("tanulas/tura", "pakolas.py", fajl))
print(valasz("tanulas", "pakolas.py", fajl))
print(valasz("tanulas/zene/regi", "../pakolas.py", fajl))
```

```output for=ex5
elindult
itt kereste: tanulas/pakolas.py; helyesen: python tura/pakolas.py
itt kereste: tanulas/zene/pakolas.py; helyesen: python ../../tura/pakolas.py
```

**Ellenőrzés** Mindhárom választ végig lehet követni az ábrán. A legtöbbet a harmadik ér, mert ott felfelé és lefelé is kell lépni. Még egy próba: a `relativ` eredményét visszaadjuk a `hova` függvénynek, és meg kell kapnunk a célt. Két függvény, amely egymás fordítottja, kölcsönösen ellenőrzi egymást.
:::

:::explain for=ex5
- L1-9: A `hova` függvény a rövid próbából: megmondja, melyik helyre mutat egy relatív útvonal.
- L11-14: Most a fordított feladat jön: adott a cél, és az utat keressük hozzá. Ehhez mindkét helyet mappák listájára bontjuk.
- L16: Párhuzamosan haladunk a két listán. A cél utolsó eleme a fájl neve, az nem mappa, ezért marad ki.
- L17-19: Az első eltérésnél megállunk. Addig minden egyező mappa eggyel növeli a közös részt.
- L20: Annyi `..` kell, ahány szinttel feljebb van az utolsó közös mappa.
- L21-22: Onnan lefelé a cél maradék része következik, és a kettő együtt az út.
- L24-26: Ha a program ott kereste a fájlt, ahol az valóban van, a résztvevőnek nincs teendője.
- L27: Különben két dolgot érdemes megtudnia: hol keresett, és mit kellett volna beírnia.
- L29-32: A fájl valódi helye, majd három résztvevő: az egyik jó mappában állt, a másik eggyel kijjebb, a harmadik egészen máshol.
:::

:::exercise id=gy-projekt objective="o3" kind=program ladder=guided check=gy_projekt place=folder
**A saját projektmappád.** Készítsd el a túrás projektet a saját gépeden.

1. Nyiss terminált, és lépj abba a mappába, ahol a projektjeidet tartani fogod. Ha még nincs ilyen, hozz létre egyet, például `tanulas` néven.
2. `mkdir tura`, majd `cd tura`, és `pwd`: jegyezd fel, mit írt ki. Ezt kell majd ide bemásolnod.
3. Nyisd meg a `tura` mappát a szerkesztőben, és hozd létre benne a `pakolas.py` fájlt az [5. példa](example:ex2) kódjával.
4. Futtasd a terminálból. Ha hibát kapsz, a fejezet táblázatával döntsd el, melyik rész a hibás.
5. Bővítsd a programot: a lista végére kerüljön még legalább egy tárgy, amelyet te választasz.
6. Hozz létre egy `README.md` fájlt. Legyen benne egy cím (`#` jellel), egy mondat arról, mit csinál a program, és külön sorban az indítás: `python pakolas.py`.
7. Hozz létre egy `regi` mappát, és tedd bele a program első változatát `pakolas_elso.py` néven.
:::

:::hint for=gy-projekt level=1
Minden lépés után nézd meg, mi változott: `dir -Name`. Ha a `pakolas.py` ott van, de a neve `pakolas.py.txt`, a szerkesztő hozzátett egy kiterjesztést; nevezd át: `ren pakolas.py.txt pakolas.py`.
:::

:::hint for=gy-projekt level=2
Az első változat: `copy pakolas.py regi\pakolas_elso.py`, **mielőtt** bővíted a listát. A README lehet ilyen: első sor `# Túra`, aztán egy mondat, végül `Indítás: python pakolas.py`. Az ellenőrzéshez a `pwd` által kiírt útvonal kell.
:::

:::solution for=gy-projekt
A kész mappa felépítése:

- `pakolas.py`: legalább négy tárgy;
- `README.md`: cím, egy mondat, az indítás parancsa;
- `regi\pakolas_elso.py`: a három tárgyas első változat.

Tipikus hibák. A `regi` mappa a `tura` **mellé** került, mert a `mkdir` előtt nem a `tura` mappában álltál. A README a programról szól, de az indítás parancsa hiányzik belőle. A lista bővült, de a fájl nincs elmentve, ezért a terminálban még három tárgy jelenik meg.
:::

:::exercise id=gy-nemindul objective="o2 o3" kind=debug ladder=independent check=gy_nemindul place=folder start=kassza
**A kapott projekt nem indul.** Valaki elküldte a büfé kasszaprogramját azzal, hogy „nálam működik”. A leírás szerint a projekt mappájából kell indítani, a `python kassza.py` paranccsal. Nálad nem indul el.

Hozd létre a kiinduló mappát, lépj bele a terminálban, és kövesd a leírást. Minden próbálkozás után olvasd el az üzenetet, és döntsd el, ki panaszkodik. **Három** hiba van egymás mögött: az egyik elhárítása után jelenik meg a következő. A végén a leírás szó szerint követve működjön, és a program ezt írja ki: `Összesen: 1940 Ft`. Az árakat ne módosítsd.
:::

:::hint for=gy-nemindul level=1
Az első üzenet szerint nincs `kassza.py`. Hol van, és mi a **teljes** neve? A `dir -Name` a gyökérben és az almappában is segít. Ha elindult, de más hibát ad, olvasd el az üzenet utolsó sorát.
:::

:::hint for=gy-nemindul level=2
A fájl a `program fajlok` mappában van, `kassza.py.txt` néven. A szóköz miatt idézőjel kell: `move "program fajlok\kassza.py.txt" kassza.py`. A második hiba a `Non-UTF-8 code`: nyisd meg a fájlt a szerkesztőben, és mentsd el UTF-8 kódolással. (A VS Code alsó sávjában kattints a kódolás nevére: előbb *Reopen with Encoding*, Central European; aztán *Save with Encoding*, UTF-8.) A harmadik hibánál az üzenet megadja a sort.
:::

:::solution for=gy-nemindul
A három hiba, sorrendben:

1. **Útvonal és név.** A fájl egy almappában volt, `.txt` végződéssel. Az üzenet: *No such file or directory*. A leírást is át lehetne írni, de a jó megoldás a fájl helyretétele: a leírás egyszerű, és a program neve legyen az, ami.
2. **Kódolás.** Az üzenet: *Non-UTF-8 code starting with '\xd6'*. A `D6` az `Ö` a Windows-1250 kódolásban; a program a régi kódolással lett elmentve. Átmentés után az ékezetek is helyesek.
3. **A program hibája.** Az üzenet: *NameError: name 'penz' is not defined*, a sor számával. A ciklus az `osszeg` változót tölti, a kiírás viszont `penz` néven keresi.

Figyeld meg, hogy a harmadik hibát addig **nem láthattad**, amíg az első kettő fennállt. Ezért kell egyszerre egy dolgot javítani, és utána újra futtatni.
:::

:::exercise id=gy-diagnozis objective=o2 kind=design ladder=independent check=gy_diagnozis
**Mivel kezded?** Öt ismerősöd kér segítséget. Mindegyiknél egyetlen kérést küldhetsz vissza először, azt, amelyik a leggyorsabban eldönti, merre keress tovább. Válassz ezek közül: `"pwd"`, `"dir -Name"`, `"mentsd el"`, `"python --version"`, `"olvasd el a jelzett sort"`.
:::

```python starter=gy-diagnozis
# „can't open file '…\\tanulas\\leltar.py'. Pedig én a leltar mappában vagyok!”
anna = "?"

# „can't open file '…\\leltar\\leltar.py'. És tényleg ott állok, a pwd is ezt írja.”
bence = "?"

# „NameError: name 'darab' is not defined, és azt írja, line 12.”
csilla = "?"

# „Kijavítottam a 12. sort, de az üzenetben még a régi sor látszik.”
dani = "?"

# „Ugyanazt a fájlt futtatjuk. A kollégámnál megy, nálam SyntaxError egy olyan sorra, ami nála jó.”
emese = "?"
```

```python solves=gy-diagnozis
anna = "pwd"
bence = "dir -Name"
csilla = "olvasd el a jelzett sort"
dani = "mentsd el"
emese = "python --version"
```

:::hint for=gy-diagnozis level=1
Nézd meg, mit tud már az üzenet: elindult a Python? Megtalálta a fájlt? Olvasta a programot? Az első „nem” előtt kell keresni.
:::

:::hint for=gy-diagnozis level=2
Annánál az üzenetben lévő mappa nem az, amelyikre számít. Bencénél a mappa jó, tehát a fájl **neve** lehet más. Emesénél a fájl azonos, így a másik résztvevőben, a Pythonban kell keresni a különbséget.
:::

:::solution for=gy-diagnozis
**Anna** nem ott áll, ahol gondolja: az üzenet a `tanulas` mappát mutatja. A `pwd` ezt azonnal eldönti.

**Bence** jó helyen áll, de ilyen nevű fájl nincs ott. A `dir -Name` megmutatja a valódi nevet, például `leltar.py.txt`.

**Csilla** programja elindult, tehát a parancs és az útvonal jó. Az üzenet megadja a sort.

**Dani** üzenete a fájlból idéz. Ha ott a régi sor van, a javítás nem került a lemezre.

**Emese** esetében a programszöveg ugyanaz, az eredmény más: régebbi Python nem ismer minden újabb nyelvi elemet.

Egy kérdés akkor jó, ha a válasza **kizár** valamit. A „telepítsd újra” semmit sem zár ki, csak időt visz el.
:::

:::exercise id=gy-melyik objective="o4" kind=program ladder=transfer check=gy_melyik
**Melyik indul el?** Egy informatikai osztály gépein több programból is két változat van fent. A gépekről összegyűjtötték a keresési útvonalat: mappák listája a keresés sorrendjében, mindegyikhez a benne lévő fájlok halmaza.

Írj két függvényt:

- `indul(utvonal, parancs)`: melyik fájl indul el. A visszatérési érték `"mappa/fájl"` alakú, vagy `None`. Ha a parancsban nincs pont, a mappán belül előbb a `parancs.exe`, aztán a `parancs.cmd` jön szóba; ha van benne pont, pontosan az a fájl. Egy korábbi mappa `.cmd` fájlja megelőzi egy későbbi mappa `.exe` fájlját. A kis- és nagybetű a parancsban nem számít; a fájlnevek mind kisbetűsek.
- `rejtve(utvonal, parancs)`: azoknak a **további** találatoknak a listája, amelyek ugyanilyen néven vannak, de sosem indulnak el, mert valami megelőzi őket. A keresés sorrendjében, ugyanilyen `"mappa/fájl"` alakban.
:::

```python starter=gy-melyik
UTVONAL = [
    ("rendszer", {"where.exe", "tar.exe"}),
    ("python312", {"python.exe", "pythonw.exe"}),
    ("eszkozok", {"code.cmd", "python.cmd"}),
    ("python39", {"python.exe"}),
]


def indul(utvonal, parancs):
    return None


def rejtve(utvonal, parancs):
    return []


print(indul(UTVONAL, "python"))
print(rejtve(UTVONAL, "python"))
print(indul(UTVONAL, "Code"))
```

```python solves=gy-melyik
UTVONAL = [
    ("rendszer", {"where.exe", "tar.exe"}),
    ("python312", {"python.exe", "pythonw.exe"}),
    ("eszkozok", {"code.cmd", "python.cmd"}),
    ("python39", {"python.exe"}),
]


def talalatok(utvonal, parancs):
    """Minden illeszkedő fájl, a keresés sorrendjében."""
    parancs = parancs.lower()
    nevek = [parancs] if "." in parancs else [f"{parancs}.exe", f"{parancs}.cmd"]
    return [f"{mappa}/{nev}" for mappa, fajlok in utvonal for nev in nevek if nev in fajlok]


def indul(utvonal, parancs):
    mind = talalatok(utvonal, parancs)
    return mind[0] if mind else None


def rejtve(utvonal, parancs):
    return talalatok(utvonal, parancs)[1:]


print(indul(UTVONAL, "python"))
print(rejtve(UTVONAL, "python"))
print(indul(UTVONAL, "Code"))
```

:::hint for=gy-melyik level=1
A két függvény ugyanabból a listából dolgozik: az összes találatból, a keresés sorrendjében. Az első indul el, a többi rejtve marad. Írj ehhez egy közös segédfüggvényt.
:::

:::hint for=gy-melyik level=2
A külső ciklus a mappákon megy végig, a belső a szóba jövő neveken (`.exe`, `.cmd`), mert a mappa sorrendje az erősebb. A neveket előre egy listába teszed: pont esetén egyetlen elem, különben kettő.
:::

```python solves=gy-melyik alt="a két függvény külön, ciklusokkal"
UTVONAL = [
    ("rendszer", {"where.exe", "tar.exe"}),
    ("python312", {"python.exe", "pythonw.exe"}),
    ("eszkozok", {"code.cmd", "python.cmd"}),
    ("python39", {"python.exe"}),
]


def nevek(parancs):
    parancs = parancs.lower()
    if "." in parancs:
        return [parancs]
    return [parancs + ".exe", parancs + ".cmd"]


def indul(utvonal, parancs):
    for mappa, fajlok in utvonal:
        for nev in nevek(parancs):
            if nev in fajlok:
                return mappa + "/" + nev
    return None


def rejtve(utvonal, parancs):
    tovabbiak = []
    elso = indul(utvonal, parancs)
    for mappa, fajlok in utvonal:
        for nev in nevek(parancs):
            hely = mappa + "/" + nev
            if nev in fajlok and hely != elso:
                tovabbiak.append(hely)
    return tovabbiak


print(indul(UTVONAL, "python"))
print(rejtve(UTVONAL, "python"))
print(indul(UTVONAL, "Code"))
```

:::solution for=gy-melyik
A `talalatok` adja a teljes listát; az `indul` az első eleme, a `rejtve` a maradék. Így a két válasz biztosan nem mond ellent egymásnak.

**A két megoldás.** A második külön keres a két kérdésre. Az `indul` így rögtön megáll az első találatnál, viszont a dupla ciklus kétszer szerepel, és ha a szabály változik, mindkettőt át kell írni. Az elsőben egyetlen hely van, ahol a sorrend eldől.

Tipikus hiba, ha a két ciklus fordítva van egymásban: akkor minden mappa `.exe` fájlja megelőz minden `.cmd` fájlt, és a sorrend máshogy alakul, mint a valóságban.

A való életben a `rejtve` eredménye magyarázza meg, miért fut „a régi” verzió telepítés után is: az új program fent van, csak nem ő áll elöl. *(egyszerűsítés)* A Windows a kiterjesztések listáját is beállításból veszi (`PATHEXT`), és kettőnél több van benne.
:::

:::exercise id=gy-pontper objective=o4 kind=modify follows=gy-melyik ladder=transfer check=gy_pontper
**És ami itt van a mappában?** Az osztály új kérést küld: a program számoljon az **aktuális mappával** is, úgy, ahogy a PowerShell. Alakítsd át a kész programot:

- Az `indul(utvonal, parancs, itt)` harmadik adata az aktuális mappa fájljainak halmaza. Ha a parancs `./` jellel kezdődik, csak ebben a halmazban keressen, ugyanazokkal a végződésszabályokkal; az eredmény ilyenkor `"itt/<fájl>"` vagy `None`. Ha a parancs nem így kezdődik, az aktuális mappát **ne** vegye figyelembe.
- Az új `tanacs(utvonal, parancs, itt)` akkor segít, ha a puszta névre semmi sem indul el, de a fájl itt van a mappában: ilyenkor a helyes parancsot adja vissza, `"./"` és a beírt parancs. Minden más esetben `None`.
:::

```python starter=gy-pontper
UTVONAL = [
    ("rendszer", {"where.exe", "tar.exe"}),
    ("python312", {"python.exe", "pythonw.exe"}),
]


def talalatok(utvonal, parancs):
    """Minden illeszkedő fájl, a keresés sorrendjében."""
    parancs = parancs.lower()
    nevek = [parancs] if "." in parancs else [f"{parancs}.exe", f"{parancs}.cmd"]
    return [f"{mappa}/{nev}" for mappa, fajlok in utvonal for nev in nevek if nev in fajlok]


def indul(utvonal, parancs):
    mind = talalatok(utvonal, parancs)
    return mind[0] if mind else None


print(indul(UTVONAL, "tar"))
print(indul(UTVONAL, "mentes"))
```

```python solves=gy-pontper
UTVONAL = [
    ("rendszer", {"where.exe", "tar.exe"}),
    ("python312", {"python.exe", "pythonw.exe"}),
]


def talalatok(utvonal, parancs):
    """Minden illeszkedő fájl, a keresés sorrendjében."""
    parancs = parancs.lower()
    nevek = [parancs] if "." in parancs else [f"{parancs}.exe", f"{parancs}.cmd"]
    return [f"{mappa}/{nev}" for mappa, fajlok in utvonal for nev in nevek if nev in fajlok]


def indul(utvonal, parancs, itt):
    """Az induló fájl; az aktuális mappa csak ./ kezdetnél számít."""
    if parancs.startswith("./"):
        mind = talalatok([("itt", itt)], parancs[2:])
    else:
        mind = talalatok(utvonal, parancs)
    return mind[0] if mind else None


def tanacs(utvonal, parancs, itt):
    """A helyes parancs, ha a fájl csak az aktuális mappában van meg."""
    if parancs.startswith("./") or indul(utvonal, parancs, itt):
        return None
    if indul(utvonal, "./" + parancs, itt):
        return "./" + parancs
    return None


print(indul(UTVONAL, "tar", {"mentes.cmd"}))
print(indul(UTVONAL, "mentes", {"mentes.cmd"}))
print(tanacs(UTVONAL, "mentes", {"mentes.cmd"}))
```

:::hint for=gy-pontper level=1
Az aktuális mappa is csak egy mappa: ha egyelemű keresési útvonalnak tekinted, a meglévő `talalatok` változatlanul használható rá.
:::

:::hint for=gy-pontper level=2
A `./` két karakter, ezt vágd le a keresés előtt, különben a benne lévő pont miatt a program teljes fájlnévnek hiszi. A `tanacs` két kérdés az `indul` függvényhez: elindul-e így, és elindulna-e `./` jellel.
:::

:::solution for=gy-pontper
A `talalatok` egyetlen sora sem változott. Az új követelmény csak azt dönti el, **melyik mappalistát** kapja: az igazit vagy az egyelemű `[("itt", itt)]` listát.

A leggyakoribb hiba a pont: a `./mentes` szövegben van pont, ezért a levágás nélkül a program `./mentes` nevű fájlt keresne.

Miért ilyen szigorú a PowerShell? Ha az aktuális mappa magától számítana, valaki egy megosztott mappába tehetne egy `tar.exe` nevű programot, és aki ott állva a `tar` parancsot írja be, azt indítaná el. A `./` azt mondja ki: tudom, hogy ezt innen akarom.
:::

## Ellenőrző kérdések

:::check id=k-ketpont objective=o1
A terminál a `munka\2027\marcius` mappában áll. Hová visz a `cd ..\aprilis`?

- [ ] A `munka\aprilis` mappába
  Ehhez két `..` kellene.
- [x] A `munka\2027\aprilis` mappába
  Egy lépés kifelé a `2027` mappába, onnan be az `aprilis` mappába.
- [ ] A `munka\2027\marcius\aprilis` mappába
  Ez a `cd aprilis` volna, a `..` nélkül.
:::

:::solution for=k-ketpont
A `munka\2027\aprilis` mappába.

A `..` az út utolsó részét veszi el, itt a `marcius` nevet. Ami utána áll, az onnan folytatódik.
:::

:::check id=k-teljes objective=o1
Egy leírásban ez áll: `cd projektek\bolt`. Nálad *Cannot find path* a válasz, pedig a mappa létezik. Mi a legvalószínűbb ok?

- [x] Máshol állsz, mint a leírás írója.
  A `projektek\bolt` relatív: csak abból a mappából jó, amelyikben a `projektek` van.
- [ ] A mappa neve nem tartalmazhat fordított perjelet.
  A `\` itt két mappa nevét választja el, ez szabályos.
- [ ] A `cd` egyszerre csak egy mappányit tud lépni.
  Többet is tud, a fejezetben a `cd tura\regi` működött.
:::

:::solution for=k-teljes
Más az aktuális mappa.

Az üzenetben ott a teljes útvonal, ahol a gép keresett. Ebből és a `pwd` eredményéből kiderül, hány lépéssel vagy odébb.
:::

:::check id=k-uzenet objective=o2
Ezt látod: `can't open file '…\\munka\\szamla.py': [Errno 2] No such file or directory`. Mit tudsz biztosan?

- [ ] A Python nincs jól telepítve.
  Éppen a Python írta ki ezt, tehát elindult.
- [ ] A `szamla.py` első sorában hiba van.
  A fájlból egyetlen sort sem olvasott be.
- [x] A Python elindult, és a `munka` mappában nem talált `szamla.py` nevű fájlt.
  Hogy máshol megvan-e, azt az üzenet nem mondja meg.
:::

:::solution for=k-uzenet
A Python elindult, de ott nem volt ilyen fájl.

A következő lépés: `dir -Name` a `munka` mappában. Vagy máshol van a fájl, vagy más a neve, például `szamla.py.txt`.
:::

:::check id=k-regi objective=o2
Kijavítottál egy hibát, a terminálban mégis ugyanaz a hiba jelenik meg, **ugyanazzal** a régi kódsorral az üzenetben. Mit nézel meg először?

- [ ] Újratelepítem a Pythont.
  A Python azt futtatja, amit a fájlban talál; nem ő a hibás.
- [x] Elmentettem-e a fájlt, és ugyanazt a fájlt futtatom-e.
  Az üzenetben lévő régi sor azt mutatja, hogy a lemezen még a régi szöveg van, vagy egy másik példány fut.
- [ ] Újraindítom a gépet.
  A lemezen lévő fájl ettől nem változik.
:::

:::solution for=k-regi
A mentést és az útvonalat.

A hibaüzenet a **fájlból** idézi a sort. Ha a régi sort idézi, a javításod nincs abban a fájlban, amelyik fut.
:::

:::check id=k-readme objective=o3
Melyik README segíti leginkább azt, aki most látja először a projektet?

- [ ] „Ez egy nagyon hasznos program, sok munkám van benne.”
  Nem derül ki belőle, mit csinál, és hogyan indul.
- [x] „Kiszámolja a heti étkezések árát. Indítás a projekt mappájából: `python etkezes.py`”
  Megmondja, mire való, honnan és mivel kell indítani.
- [ ] „Indítás: dupla kattintás az asztalomon lévő ikonra.”
  Más gépen nincs ilyen ikon.
:::

:::solution for=k-readme
A második.

A jó leírás a hiányzó tudást pótolja: mit csinál, honnan indul, mi kell hozzá. A StackLab saját hibája is az volt, hogy a „honnan” kimaradt.
:::

:::check id=k-athelyez objective=o3
Egy projektet át akarsz adni egy kollégának. Melyik jel mutatja, hogy nála is működni fog?

- [ ] A programban a saját géped teljes útvonalai szerepelnek.
  Ezek az ő gépén nem léteznek.
- [ ] A program több, egymástól távoli mappából szedi össze a fájljait.
  Ha csak az egyik mappát kapja meg, hiányozni fog valami.
- [x] Ha a mappát átmásolod máshová, és onnan indítod, minden működik.
  Ez azt bizonyítja, hogy a projekt egyben van, és a hivatkozásai relatívak.
:::

:::solution for=k-athelyez
Az átmásolt mappa próbája.

Ez egyszerű és erős ellenőrzés: egy perc alatt kiderül, ha valami csak véletlenül, a saját gépeden működik.
:::

:::check id=k-elso objective=o4
A `where.exe python` két sort ír ki: előbb egy 3.9-es, alatta egy 3.12-es Python mappáját. Melyik indul el a `python` parancsra?

- [x] A 3.9-es
  A keresés az első találatnál megáll.
- [ ] A 3.12-es, mert az újabb
  A verziószám nem számít, csak a sorrend.
- [ ] Mindig az, amelyiket utoljára telepítettem
  A telepítés ideje önmagában nem dönt; az számít, hová került a mappa a listában.
:::

:::solution for=k-elso
A felső, vagyis a 3.9-es.

A `python --version` ezt azonnal igazolja. A megoldás a lista sorrendjének módosítása, vagy a kívánt Python indítása teljes útvonallal.
:::

:::check id=k-ujablak objective=o4
Telepítetted a Pythont, bejelölted az *Add python.exe to PATH* lehetőséget, a nyitva hagyott terminál mégis azt írja: *is not recognized*. Miért?

- [ ] A telepítés biztosan sikertelen volt.
  Lehet, de előbb az egyszerűbb okot zárd ki.
- [x] A nyitott terminál még a régi listát használja.
  A program az induláskor kapja meg a keresési útvonalat; új ablak kell.
- [ ] A PowerShell nem tud Pythont indítani.
  A fejezetben végig ezt tette.
:::

:::solution for=k-ujablak
Új ablakot kell nyitni.

Minden folyamat az indulásakor kapja meg a környezetét. A későbbi változásokról a már futó terminál nem értesül.
:::

:::check id=k-valaszt-ut objective="o1 o3" kind=choose
Egy jelentésprogram a saját mappájában lévő `adat.csv` fájlt olvassa majd. A projektet több kolléga is letölti, mindenki máshová. Hogyan hivatkozz a fájlra?

- [ ] A saját géped teljes útvonalával, mert az mindig egyértelmű
  A te gépeden igen. Másnál ez a mappa nem létezik.
- [x] Relatív útvonallal, a projekt mappájából nézve
  Így mindegy, hová másolják a projektet, amíg a mappája egyben van.
- [ ] Sehogy; mindenki írja át a programban a saját útvonalára
  Ettől annyi különböző változat lenne, ahány kolléga.
:::

:::solution for=k-valaszt-ut
Relatív útvonallal.

Teljes útvonal oda való, ahol nem tudod, honnan indul a parancs, például az ütemezett feladat beállításába. Az a beállítás viszont a gépé, nem a projekté.
:::

:::check id=k-valaszt-inditas objective=o2 kind=choose
Egy program minden nap lefut nálad kézzel indítva, és most egy kolléga is szeretné használni. Ha hibát kap, neked kell segítened. Mit írj a leírásba?

- [ ] Kattints duplán a fájlra
  Hiba esetén az ablak azonnal bezárul, és nem tudja elküldeni az üzenetet.
- [ ] Nyisd meg a szerkesztőben, és nyomd meg a Futtatás gombot
  Szerkesztő sem biztos, hogy van nála, és nem látszik, honnan indult a program.
- [x] Lépj a projekt mappájába a terminálban, és írd be: `python jelentes.py`
  Leírható, megismételhető, és az üzenet ott marad a képernyőn.
:::

:::solution for=k-valaszt-inditas
Terminálból, a mappával együtt megadva.

A saját gyors kipróbálásodhoz a szerkesztő gombja is jó. Amit másnak írsz le, ott a hely és a parancs is kell.
:::

## Vizsgafeladat

:::exam id=v-indit objective="o1 o2" check=v_indit
**Szimulált terminál.** Írj egy `terminal(fajlok, itt, sorok)` függvényt, amely egymás után végrehajt néhány parancsot, és visszaadja a válaszok listáját.

- A `fajlok` a létező fájlok halmaza, `"munka/bolt/ar.py"` alakban. Egy mappa akkor létezik, ha van olyan fájl, amely benne vagy valamelyik almappájában van.
- Az `itt` a kezdő mappa. A `sorok` a begépelt parancsok, például `["cd ..", "python bolt/ar.py"]`.
- `pwd`: a válasz az aktuális mappa.
- `cd <út>`: ha a cél létező mappa, átlép, és **nem ad választ**. Ha nem, a válasz `nincs ilyen mappa: <a teljes cél>`, és ott marad, ahol volt.
- `python <út>`: a válasz `fut: <a fájl teljes helye>`, vagy `nincs ilyen fájl: <ahol kereste>`.
- Bármely más első szó: `ismeretlen parancs: <szó>`.

Az út mindig relatív, `/` választja el a részeit, és lehet benne `.` és `..`. Feltételezheted, hogy a `..` sosem lép ki a legfelső mappából.

Szövegben válaszolj: miért írja ki a válasz a teljes helyet, és nem azt, amit begépeltek?
:::

:::solution for=v-indit
Egy segédfüggvény számolja ki, hová mutat az út. A terminál állapota egyetlen változó: az aktuális mappa.

```python id=ex6 level=3
def hova(itt, ut):
    """Az útvonal célja, az aktuális mappából nézve."""
    mappak = itt.split("/")
    for resz in ut.split("/"):
        if resz == "..":
            mappak.pop()
        elif resz != ".":
            mappak.append(resz)
    return "/".join(mappak)

def van_mappa(fajlok, mappa):
    """Van olyan fájl, amely ebben a mappában vagy beljebb van?"""
    for fajl in fajlok:
        if fajl.startswith(mappa + "/"):
            return True
    return False

def terminal(fajlok, itt, sorok):
    """A parancsok válaszai, sorban."""
    valaszok = []
    for sor in sorok:
        szavak = sor.split()
        parancs = szavak[0]
        cel = hova(itt, szavak[-1])
        if parancs == "pwd":
            valaszok.append(itt)
        elif parancs == "cd" and van_mappa(fajlok, cel):
            itt = cel
        elif parancs == "cd":
            valaszok.append(f"nincs ilyen mappa: {cel}")
        elif parancs == "python" and cel in fajlok:
            valaszok.append(f"fut: {cel}")
        elif parancs == "python":
            valaszok.append(f"nincs ilyen fájl: {cel}")
        else:
            valaszok.append(f"ismeretlen parancs: {parancs}")
    return valaszok

FAJLOK = {"munka/bolt/ar.py", "munka/bolt/regi/ar.py", "munka/leiras.md"}
PARANCSOK = ["python ar.py", "cd bolt", "python ar.py", "cd ../polc", "pwd", "pyton ar.py"]
for valasz in terminal(FAJLOK, "munka", PARANCSOK):
    print(valasz)
```

```output for=ex6
nincs ilyen fájl: munka/ar.py
fut: munka/bolt/ar.py
nincs ilyen mappa: munka/polc
munka/bolt
ismeretlen parancs: pyton
```

**A szöveges kérdés.** Aki begépelte, tudja, mit gépelt be; azt nem tudja, **hogyan értelmezte** a gép. A teljes hely megmutatja a különbséget a gondolt és a valódi mappa között, ezért abból azonnal látszik a hiba.

**Értékelés.** A megoldás jó, ha a sikertelen `cd` után a hely nem változik, a `cd` a mappára, a `python` a fájlra kérdez, és a mappanév vizsgálatánál a `/` is ott van: nélküle a `munka/bo` is mappának látszana. A szöveges válasz akkor teljes, ha kimondja, hogy a relatív út jelentése a helytől függ.
:::

:::explain for=ex6
- L1-9: A `hova` függvény változatlanul.
- L11-16: Egy mappa akkor létezik, ha valamelyik fájl útja ezzel és egy `/` jellel kezdődik. A perjel nélkül a `munka/bo` is mappának látszana.
- L18-20: Az `itt` paraméter a kezdő mappa, de menet közben változni fog, ahogy a terminálban is. A válaszokat listába gyűjtjük.
- L21-24: Minden sornál az első szó a parancs, az utolsó az útvonal, és rögtön kiszámoljuk, hová mutat. A `pwd` parancsnak nincs útvonala, ott a `cel` értelmetlen, de nem is használjuk.
- L25-28: A `pwd` kiírja a helyet. A `cd` csak létező mappába léphet; siker esetén csak az `itt` változik, válasz nincs.
- L29-30: Ide akkor jutunk, ha a parancs `cd`, de a mappa nem létezik. Ilyenkor az `itt` marad, ami volt.
- L31-34: A `python` akkor indít el valamit, ha a kiszámolt helyen van fájl. Ha nincs, a mi üzenetünk ugyanazt mondja, amit a valódi Python: hol kereste.
- L35-36: Minden más parancs ismeretlen, például az elgépelt is.
- L40-42: Hat parancs egymás után, de csak öt sor jelenik meg, mert a sikeres `cd` nem ad választ.
:::

## A saját programod

:::project id=pj-muhely objective="o3" builds_on="P7" check=pj_muhely place=folder
**A műhelyed.** Költöztesd ki a StackLabból két eddigi programodat a saját gépedre: a rendszerfigyelő legutóbbi változatát, és még egyet, amelyet a legszívesebben továbbfejlesztenél (például az eszköznyilvántartót vagy a nyelvi modellt).

Követelmények a közös mappára, amelyet a végén megadsz:

- mindkét program **külön projektmappában** van a közös mappán belül;
- a mappák és a Python-fájlok nevében nincs szóköz és ékezet, és egyik program neve sem egyezik meg a Python egy beépített moduljáéval (például `random.py`);
- mindkét projektmappában van `README.md`, címmel, legalább egy mondattal és a `python …` kezdetű indítóparanccsal, amely a projekt mappájából működik;
- mindkét program elindul: nincs benne szintaktikai hiba, és UTF-8 kódolású.

**Amit te döntesz el:** a neveket, a felosztást és a leírás szövegét. Tervezd meg azt is, hogyan győződsz meg róla, hogy a leírásod egy idegennek is elég.
:::

:::hint for=pj-muhely level=1
A StackLabban a projekt szerkesztőjéből másold ki a kódot, és illeszd be egy új fájlba a saját szerkesztődben. Előbb az egyiket vidd végig: mappa, program, futtatás, README. Csak utána kezdd a másodikat.
:::

:::hint for=pj-muhely level=2
Egy lehetséges felépítés: `muhely\figyelo\figyelo.py`, `muhely\figyelo\README.md`, és ugyanez `muhely\modell` néven. Az ellenőrzéshez a `muhely` mappa útvonala kell. A leírást úgy próbáld ki, hogy új terminált nyitsz, és csak azt teszed, ami benne áll.
:::

:::solution for=pj-muhely
Nincs egyetlen jó megoldás. A fontos döntések:

- **Külön mappák.** Két program két projekt: külön leírás, és hamarosan külön előzmény a Gitben.
- **Beszédes nevek.** A `figyelo.py` egy év múlva is mond valamit, a `program2.py` nem.
- **Kipróbált leírás.** A README parancsát másold be a terminálba, ne fejből írd.

Ezzel a mappával dolgozol tovább: a [15. fejezetben](chapter:O7a) verziókezelésbe kerül, a [16. fejezetben](chapter:D2) teszteket kap, a [19. fejezetben](chapter:K4) pedig új követelményeket.
:::

:::summary
- A terminálban parancsot gépelsz: az első szó egy program neve, a többi a neki szóló adat.
- A terminál mindig egy mappában áll. A relatív útvonal innen indul; a `.` az aktuális mappa, a `..` a szülője. Ha bizonytalan vagy: `pwd` és `dir -Name`.
- A Python az **elmentett fájlt** futtatja, abból a mappából, ahol a terminál áll.
- A hibaüzenetnél előbb azt nézd meg, ki írta: a terminál (a parancs neve), a Python a program előtt (az útvonal), vagy a program közben (a kód).
- Egy projekt, egy mappa: beszédes nevek, relatív hivatkozások, README az indítás parancsával.
- A parancs neve alapján a `PATH` mappáin az első találat indul el.
- Következik a [13. fejezet](chapter:F7): hogyan tanulsz meg használni valamit, amit még senki nem tanított meg neked.
:::
