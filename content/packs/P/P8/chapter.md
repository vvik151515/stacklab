---
id: P8
title: "Fájlok és szövegfeldolgozás"
title_en: "Files and text processing"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Szövegfájlt a kódolásával együtt nyitsz meg, soronként dolgozod fel, és tudod, hol tart benne az olvasás.", competency: python, writes: true}
  - {id: o2, text: "Egy sorból kiveszed az adatokat, a hibás sort pedig a sorszámával jelzed, és a program fut tovább.", competency: python}
  - {id: o3, text: "Eredményt írsz fájlba, és előre megmondod, mi lesz a fájl korábbi tartalmával.", competency: python, writes: true}
  - {id: o4, text: "Útvonalat állítasz össze, és egy mappa fájljai közül név vagy minta alapján választasz.", competency: python}
  - {id: o5, text: "Kimutatod, ha két fájl között csak a kódolás vagy a sorvége a különbség, és kezeled.", competency: linux-cli}
  - {id: o6, text: "Fájlfeldolgozó programot tervezel és írsz a saját mappádban: külön részben olvas, számol és ír, és az eredeti adathoz nem nyúl.", competency: python, own_work: true}
  - {id: o7, text: "Két működő programot öt szempont szerint vetsz össze, és egy működő programot úgy alakítasz át, hogy az új esetekhez ne kelljen hozzányúlni.", competency: python, writes: true}
terms: [fájlobjektum, olvasási hely, sorvége jel, megnyitási mód, puffer, attribútum, fájlnévminta, ellenőrzőösszeg, kódminőség]
exempt: {}
---

# Fájlok és szövegfeldolgozás

Eddig minden programod mindent elfelejtett, amikor véget ért. Amit begépeltél, a memóriában élt, és a kilépéssel eltűnt. Ha a szervermonitort tegnap is lefuttattad, ma ugyanazt a húsz számot újra be kell írnod.

A **fájl** túléli a programot. Ott van benne a tegnapi eredmény, a több ezer soros napló, a könyvelés exportja, és a programod is írhat olyat, amelyet holnap egy másik program olvas be. Ettől a fejezettől a programjaid valódi adattal dolgoznak, nem begépelttel.

A fájl viszont nem engedelmeskedik neked: lehet benne üres sor, elgépelt szám, idegen kódolás, vagy egyszerűen nincs ott, ahol várod. Ezért a fejezet fele arról szól, mit tegyél, ha az adat nem olyan, amilyennek lennie kellene. A végén a monitor mérési naplóból dolgozik, jelentést ír, és emlékszik a korábbi futásaira.

:::prereq chapter=P7
A [7. fejezetből](chapter:P7): számlálás (`d[k] = d.get(k, 0) + 1`), csoportosítás (`setdefault`), rekordok szótára, és `sorted(d.items(), key=…)`. A [6. fejezetből](chapter:P6) a `split` és a `join`.
:::

:::prereq chapter=F3
A [10. fejezetből](chapter:F3): a fájlban nem betűk, hanem bájtok vannak. A betűkből a **kódolás** csinál bájtot, és csak ugyanazzal a kódolással olvasható vissza. Az `adat.decode("utf-8")` bájtokból szöveget ad.
:::

:::prereq chapter=D1
A [12. fejezetből](chapter:D1): a program mindig egy **aktuális mappában** fut, és a relatív útvonal innen indul, nem onnan, ahol a program fájlja van.
:::

:::prereq chapter=F7
A [13. fejezetből](chapter:F7): a szöveg végéről az `rstrip` vág le karaktereket, és a `partition` az első elválasztónál vág háromfelé.
:::

:::prereq chapter=D2
A [16. fejezetből](chapter:D2): az `assert` leállítja a programot, ha egy állítás nem igaz. Ezzel rögzíted, mit vársz egy függvénytől.
:::

## Fájlból olvasni

A példák mellett most fájlokat is látsz. Ezek abban a mappában vannak, amelyben a program elindul. Írj hozzájuk egy sort, futtasd újra, és nézd meg, mi változik.

```file name=vendegek.txt for="ex1 ex2 ex3 exzart ex5 pb-meghivo"
Anna
Béla
Csilla
```

```python id=ex1 level=1
with open("vendegek.txt", encoding="utf-8") as f:
    for sor in f:
        print(sor)
print("Vége")
```

```output for=ex1
Anna

Béla

Csilla

Vége
```

:::explain for=ex1
- L1: Megnyitja a `vendegek.txt` fájlt, és a megnyitott fájlt az `f` névvel lehet elérni. Az `encoding` mondja meg, melyik kódolással lesz a bájtokból betű.
- L2: A ciklus egyszerre egy sort ad, ahogy egy listából egy elemet.
- L3: Kiírja a sort. Utána egy üres sor is megjelenik, pedig a fájlban nincs ilyen.
- L4: Itt már a `with` blokkján kívül vagyunk, a fájl be van zárva.
:::

Honnan jönnek az üres sorok? Ha valami nem látszik, a `repr` megmutatja ([2. fejezet](chapter:P2)):

```python id=ex2 level=1
with open("vendegek.txt", encoding="utf-8") as f:
    for sor in f:
        nev = sor.rstrip("\n")
        print(repr(sor), "->", repr(nev))
```

```output for=ex2
'Anna\n' -> 'Anna'
'Béla\n' -> 'Béla'
'Csilla\n' -> 'Csilla'
```

:::explain for=ex2
- L1-2: Ugyanaz a megnyitás és ugyanaz a ciklus.
- L3: Az `rstrip("\n")` a szöveg végéről a sorvége jelet vágja le. Az eredeti `sor` nem változik.
- L4: Balra az, amit a fájl adott, jobbra az, ami neked kell.
:::

A fájlban a sorokat egy láthatatlan karakter választja el, a [[sorvége jel]], Pythonban `\n`. A fájl egyetlen hosszú karaktersor: `Anna\nBéla\nCsilla\n`. Olvasáskor ez a jel **a sorhoz tartozik**. Az 1. példában tehát két sortörés volt minden név után: az egyiket a fájl adta, a másikat a `print`.

:::concept id=fo-open covers="bi:open with"
**Milyen problémát old meg?** A lemezen lévő fájl nem a programod része. Az operációs rendszer kezeli, és meg kell kérni, hogy adjon hozzá hozzáférést; ha végeztél, jelezni kell, hogy már nem kell.

**Hogyan működik?** Az `open(név, encoding="utf-8")` egy [[fájlobjektum|fájlobjektumot]] ad vissza. Ez nem a tartalom, hanem egy kapcsolat a fájlhoz, amelytől sorokat kérhetsz. A `with … as f:` nevet ad neki, és a behúzott blokk végén **mindig** bezárja, akkor is, ha a blokkban hiba történt.

**Mire használjuk?** Naplók, exportok, listák, beállítások olvasására: mindenre, amit nem a program futása közben gépelnek be.

**Miről ismered fel?** Az adat már megvan valahol, vagy a program futása után is kell.

**Mire figyelj?** Az `encoding="utf-8"` legyen mindig ott. Nélküle a Python a gép beállítását használja, és ugyanaz a program két gépen mást olvas. A blokk után az `f` már zárt, tőle többet nem kérhetsz; ami kell belőle, azt a blokkban tedd változóba.
:::

:::claim id=c-with
A `with` a blokk végén akkor is bezárja a fájlt, ha közben hiba történt.
:::

:::claim id=c-encoding
Ha az `open` nem kap `encoding` értéket, a Python 3.12 a gép területi beállításától függő kódolást használ.
:::

:::exercise id=pb-meghivo objective=o1 kind=program ladder=try check=pb_meghivo
**Meghívók.** A `vendegek.txt` soronként egy nevet tartalmaz. Írj ki mindenkinek egy sort ebben a formában: `Kedves Anna!` A sorok között ne legyen üres sor, és a felkiáltójel a név után, ugyanabban a sorban álljon.
:::

```python starter=pb-meghivo
with open("vendegek.txt", encoding="utf-8") as f:
    for sor in f:
        print(sor)
```

```python solves=pb-meghivo
with open("vendegek.txt", encoding="utf-8") as f:
    for sor in f:
        nev = sor.rstrip("\n")
        print(f"Kedves {nev}!")
```

:::hint for=pb-meghivo level=1
Ha a felkiáltójel új sorba kerül, a név végén még ott van valami. Nézd meg a [2. példát](example:ex2).
:::

:::solution for=pb-meghivo
A `sor` értéke `"Anna\n"`, ezért az `f"Kedves {sor}!"` a felkiáltójelet a következő sorba tenné.

Előbb le kell vágni a sorvége jelet. A `strip()` is jó, csak többet tesz: a név eleji és végi szóközöket is levágja.
:::

### Mit csinál helyetted a `with`?

A `with` két lépést von össze. Kiírva így néz ki, ugyanazzal a fájllal:

```python id=ex3 level=1
f = open("vendegek.txt", encoding="utf-8")
elso = f.readline()
masodik = f.readline()
f.close()
print(repr(elso), repr(masodik))
print("Zárva:", f.closed)

with open("vendegek.txt", encoding="utf-8") as g:
    elso = g.readline()
print(repr(elso), "Zárva:", g.closed)
```

```output for=ex3
'Anna\n' 'Béla\n'
Zárva: True
'Anna\n' Zárva: True
```

:::explain for=ex3
- L1: Megnyitás `with` nélkül. Innentől neked kell gondoskodni a bezárásról.
- L2-3: A `readline` a következő sort adja, a sorvége jelével együtt. A második hívás onnan folytatja, ahol az első abbahagyta.
- L4: Ettől a sortól a fájl nem olvasható tovább.
- L5-6: A `closed` megmondja, zárva van-e a fájl.
- L8-9: Ugyanez `with` blokkal, itt csak az első sor kell.
- L10: Nem írtunk `close` hívást, a fájl mégis zárva van.
:::

Miért baj, ha a `close` elmarad, vagy egy hiba miatt nem jut el odáig a program? Windowson a nyitott fájlt más program gyakran nem tudja törölni vagy átnevezni, íráskor pedig a szöveg egy része még nem ért a lemezre. A `with` ezt a gondot veszi le rólad, ezért a továbbiakban mindig azt használjuk.

Egy blokkból háromféleképp lehet kijutni, és a különbség éppen ott van, ahol nem számítasz rá:

| Hogyan ér véget a blokk? | A blokk végére írt `close` | A `with` |
| --- | --- | --- |
| lefut az utolsó sora is | bezár | bezár |
| egy függvényben a `return` előbb kilép ([5. fejezet](chapter:P5)) | **kimarad** | bezár |
| egy hiba félbeszakítja | **kimarad** | bezár |

A bezárás után az `f` név még megvan, de olvasni már nem lehet belőle. Ebbe szinte mindenki belefut egyszer, ezért nézd meg előre. Az utolsó két sor a blokk **után** áll. Melyiknél áll meg a program, és miért csak annál?

```python id=exzart level=1 expect=error
with open("vendegek.txt", encoding="utf-8") as f:
    elso = f.readline()
print(repr(elso))
masodik = f.readline()
```

```output for=exzart
ValueError: I/O operation on closed file.
```

:::explain for=exzart
- L1-2: Az első sor bekerül az `elso` változóba, aztán a blokk véget ér, és a fájl bezárul.
- L3: Ez rendben van: az `elso` egy szöveg a memóriában, nincs már köze a fájlhoz.
- L4: Ez viszont a fájltól kérne egy új sort. Az üzenet szó szerint: bemeneti vagy kimeneti művelet **lezárt fájlon**.
:::

Két javítás közül választhatsz. Ha a második sor is kell, a `readline` a blokkon **belülre** való. Ha az adatot később használod, a blokkban tedd változóba, és utána már csak a változóval dolgozz. Ami biztosan nem megoldás: elhagyni a `with` szót, hogy „ne záródjon be”.

## Hol tart az olvasás?

A fájlobjektum megjegyzi, meddig jutottál. Ez az [[olvasási hely]]. Megnyitáskor a fájl elején áll, és minden olvasás előreviszi. Három módon kérhetsz tőle szöveget:

| Kérés | Mit ad? | Hova kerül az olvasási hely? |
| --- | --- | --- |
| `f.readline()` | a következő sort | a következő sor elejére |
| `for sor in f:` | soronként a maradékot | a végére |
| `f.read()` | egyetlen szövegben a teljes maradékot | a végére |

A „maradék” a kulcsszó. Tippeld meg, mit ír ki ez a program, mielőtt futtatod:

```file name=lista.txt for=ex4
tej
kenyér
alma
```

```python id=ex4 level=2
with open("lista.txt", encoding="utf-8") as f:
    print(repr(f.readline()))
    print(repr(f.read()))
    print(repr(f.read()))
    print(repr(f.readline()))
```

```output for=ex4
'tej\n'
'kenyér\nalma\n'
''
''
```

:::explain for=ex4
- L1-2: Az első sort olvassa be, az olvasási hely a `kenyér` elejére kerül.
- L3: A `read` innen a fájl végéig mindent egyben ad, a sorvége jelekkel együtt.
- L4: A hely már a végén áll, nincs több karakter. Nem hibát kapsz, hanem üres szöveget.
- L5: A `readline` is így jelzi, hogy vége. Egy üres sor a fájlban `'\n'` lenne, nem `''`.
:::

Az ábrában te adod ki a parancsokat. A jelölő mutatja az olvasási helyet, a jobb oldali doboz pedig azt a szöveget, amelyet a program már kiírt, de még nem ért a lemezre.

:::viz id=v-fajl kind=filecursor
```json
{"title": "Egy megnyitott fájl", "name": "lista.txt", "text": "tej\nkenyér\n", "write": "alma\n", "goals": [
 {"text": "Kapj üres szöveget egy olyan fájlból, amelyben van valami.", "met": "nothing"},
 {"text": "Töröld a fájl tartalmát úgy, hogy egyetlen betűt sem írsz bele.", "met": "emptied"},
 {"text": "Érd el, hogy a kiírt sor már megvan a programban, de a lemezen még nincs ott.", "met": "waiting"},
 {"text": "Tedd az almát a lista végére úgy, hogy a tej és a kenyér megmarad.", "met": "added"}]}
```
Teljesítsd a négy feladatot. A másodikhoz és a negyedikhez a `"w"` és az `"a"` kell; hogy mit jelentenek, próbáld kitalálni abból, amit látsz. A magyarázat az írásról szóló részben jön.
:::

:::concept id=fo-hely covers="meth:read meth:readline meth:close"
**Milyen problémát old meg?** Egy fájl nagyobb lehet, mint amennyit egyszerre be akarsz olvasni. Az olvasási hely miatt darabokban is kérheted, és nem kell számolnod, hol tartasz.

**Hogyan működik?** Minden olvasás az aktuális helytől ad szöveget, és a hely odébb kerül. A végén az eredmény üres szöveg, `''`. Visszafelé magától soha nem megy.

**Miről ismered fel?** `for`: ha soronként dolgozol, ez a leggyakoribb. `readline`: ha az első sor más, mint a többi, például fejléc. `read`: ha a teljes szöveg kell egyben, és tudod, hogy a fájl kicsi.

**Mire figyelj?** Ha másodszor is végig akarsz menni a fájlon, a második ciklus egyszer sem fut le, és nem kapsz hibát. Nyisd meg újra, vagy olvasd be a sorokat egy listába, és azon menj végig kétszer.
:::

:::exercise id=pb-hol-tart objective=o1 kind=predict ladder=try check=pb_hol_tart
**Hol tart?** A `szamok.txt` három sora: `10`, `20`, `30`. Futtatás nélkül írd be, mi lesz a négy változó értéke.

```python runnable=false
with open("szamok.txt", encoding="utf-8") as f:
    elso = int(f.readline())
    tobbi = 0
    for sor in f:
        tobbi += int(sor)
    maradt = f.read()
    ujra = 0
    for sor in f:
        ujra += 1
```
:::

```python starter=pb-hol-tart
elso = "?"
tobbi = "?"
maradt = "?"
ujra = "?"
```

```python solves=pb-hol-tart
elso = 10
tobbi = 50
maradt = ""
ujra = 0
```

:::hint for=pb-hol-tart level=1
Rajzold le a fájlt egy sorba: `10⏎20⏎30⏎`. Tedd az ujjad az elejére, és minden utasításnál vidd odébb.
:::

:::solution for=pb-hol-tart
Az `elso` után a hely a `20` elején áll, ezért a ciklus csak a 20-at és a 30-at látja.

Utána nincs mit olvasni: a `read` üres szöveget ad, a második ciklus egyszer sem fut le. Az `int("20\n")` azért működik, mert az `int` a szám körüli szóközöket és sorvége jelet figyelmen kívül hagyja.
:::

### Nem kell mindig a végéig menni

A ciklusból a fájl közepén is ki lehet lépni, a `with` akkor is rendben lezárja. Ha csak az a kérdés, mikor történt valami **először**, a találat utáni sorokat fölösleges beolvasni. Megmértük: ötmillió rövid sor végigolvasása egy mai gépen fél másodperc, tehát egyetlen fájlnál alig érzed. Ezer fájlnál már igen, és a szándék is világosabb: megvan, amit kerestünk, készen vagyunk.

:::exercise id=pb-csere objective=o1 kind=program ladder=try check=pb_csere recalls="P4.o5"
**Az első cserekérés.** Egy webshop vevőinek üzenetei az `uzenetek.txt` fájlban vannak, soronként egy, érkezési sorrendben. Írd ki az **első** olyan üzenetet, amelyben szerepel a `csere` szó, a sorszámával együtt: `3. üzenet: csere kell, kicsi a cipő`. Ha egyetlen ilyen üzenet sincs, ez jelenjen meg: `Nincs cserekérés.`
:::

```file name=uzenetek.txt for=pb-csere
mikor érkezik a csomag?
köszönöm, minden rendben
csere kell, kicsi a cipő
hol a számla?
a csere megérkezett, jó
```

```python starter=pb-csere
with open("uzenetek.txt", encoding="utf-8") as f:
    for sor in f:
        print(sor.strip())
```

```python solves=pb-csere
with open("uzenetek.txt", encoding="utf-8") as f:
    for szam, sor in enumerate(f, start=1):
        if "csere" in sor:
            print(f"{szam}. üzenet: {sor.strip()}")
            break
    else:
        print("Nincs cserekérés.")
```

```python solves=pb-csere alt="Egy változó megjegyzi"
talalat = "Nincs cserekérés."
with open("uzenetek.txt", encoding="utf-8") as f:
    for szam, sor in enumerate(f, start=1):
        if "csere" in sor:
            talalat = f"{szam}. üzenet: {sor.strip()}"
            break
print(talalat)
```

:::hint for=pb-csere level=1
Két kérdésre kell választ adnod. Mikor derül ki, hogy **van** ilyen üzenet? És melyik az a pillanat, amikor már biztosan tudod, hogy **nincs**?
:::

:::hint for=pb-csere level=2
Hogy nincs, az csak akkor biztos, ha a ciklus minden soron végigment. A [4. fejezetben](chapter:P4) erre két út is volt: a ciklus saját `else` ága, vagy egy változó, amelyet a ciklus előtt beállítasz, és a találatnál átírsz.
:::

:::solution for=pb-csere
A ciklus `else` ága akkor fut le, ha a ciklust nem állította meg `break`. Pontosan ez a kérdés: végigolvastuk, és nem volt benne. Üres fájlnál is jó, mert ott sem volt `break`. Figyelj a behúzásra: az `else` a `for` alatt áll, nem az `if` alatt.

A második megoldás előre feltételezi, hogy nincs találat, és csak akkor javítja ki, ha mégis van. Ezt többen értik elsőre, mert a ciklus `else` ága ritka. Mindkettő jó.

A leggyakoribb hiba az, hogy a `Nincs cserekérés.` az `if` mellé kerül, `else` ágnak. Akkor minden egyes sornál megjelenik, amelyben nincs benne a szó.
:::

### Amikor a fájl nincs ott

Az eddigi példák vendéglistáját szeretnénk megint kiírni. Futtasd, és olvasd el az üzenetet: melyik nevet kereste a Python, és mi a fájl igazi neve?

```python id=ex5 level=2 expect=error
with open("vendeg.txt", encoding="utf-8") as f:
    for sor in f:
        print(sor.rstrip("\n"))
```

```output for=ex5
FileNotFoundError: [Errno 2] No such file or directory: 'vendeg.txt'
```

:::explain for=ex5
- L1: Ilyen nevű fájl nincs a mappában, a fájl neve `vendegek.txt`. A program itt megáll.
- L2-3: Ide már nem jut el.
:::

A hibaüzenet azt a nevet írja ki, amelyet **te** adtál meg. Kérdezd végig sorban:

1. Jól írtam a nevet? A Fájlkezelő elrejtheti a kiterjesztést, így a `lista.txt` lehet valójában `lista.txt.txt`.
2. Melyik mappában fut a program? A név az **aktuális mappából** indul, nem a program mappájából.
3. Ha almappában van, benne van-e a nevében: `adatok/lista.txt`?

Az útvonalban használj `/` jelet, Windowson is működik. A `\` a Python szövegeiben különleges jelentésű: az `"adatok\nevek.txt"` közepén egy sorvége jel lenne.

:::claim id=c-forward
A Python Windowson is elfogadja a `/` jelet az útvonalak elválasztójaként.
:::

:::exercise id=pb-nincs-meg objective="o1 o4" kind=debug ladder=try check=pb_nincs_meg
**„Pedig ott van a fájl!”** A hőmérsékletek az `adatok` mappában vannak, a program mégis azt mondja, hogy nincs ilyen fájl. Javítsd ki. Ha már fut, nézd meg az eredményt is: négy mérés van, a program hármat számol.
:::

```file name=adatok/homerseklet.txt for=pb-nincs-meg
14
11
9
17
```

```python starter=pb-nincs-meg
with open("homerseklet.txt", encoding="utf-8") as f:
    elso = f.readline()
    darab = 0
    for sor in f:
        darab += 1
print("Mérések száma:", darab)
```

```python solves=pb-nincs-meg
with open("adatok/homerseklet.txt", encoding="utf-8") as f:
    darab = 0
    for sor in f:
        darab += 1
print("Mérések száma:", darab)
```

:::hint for=pb-nincs-meg level=1
Az első hiba a névben van: a program mappájából nézve hol a fájl? A másodiknál gondolj az olvasási helyre: hol áll, amikor a ciklus elkezdődik?
:::

:::solution for=pb-nincs-meg
A relatív út az aktuális mappából indul, ezért a mappa neve is kell: `adatok/homerseklet.txt`.

A `readline` elvitte az első sort, a ciklus már csak a maradékot látta. Fejléc átugrásához pontosan ez a jó módszer; itt viszont nincs fejléc.
:::

## Sorból adat

A fájl minden sora szöveg, a számok is. Az út mindig ugyanaz: sorvége jel le, darabolás, átalakítás.

```file name=bevasarlas.txt for="ex6 ex7"
tej;420
kenyér;890
alma;615
```

```python id=ex6 level=2
osszeg = 0
with open("bevasarlas.txt", encoding="utf-8") as f:
    for sor in f:
        nev, ar = sor.rstrip("\n").split(";")
        osszeg += int(ar)
        print(f"{nev:<10}{ar:>6} Ft")
print(f"{'Összesen':<10}{osszeg:>6} Ft")
```

```output for=ex6
tej          420 Ft
kenyér       890 Ft
alma         615 Ft
Összesen    1925 Ft
```

:::explain for=ex6
- L1: Gyűjtőváltozó, a fájlon kívül, mert a végén is kell.
- L2-3: Megnyitás és bejárás.
- L4: Belülről kifelé: a `sor` végéről lejön a sorvége jel, a `split` a pontosvesszőnél kettévágja, a két darab két nevet kap.
- L5: Az `ar` még szöveg, összeadni számként lehet.
- L6: A kiíráshoz a szöveg is jó.
- L7: A `with` után vagyunk. A fájl zárva, de az `osszeg` megmaradt.
:::

A negyedik sor három műveletet végez. Ha nem világos, írd ki lépésenként, és nézd meg mindegyik után az eredményt:

```python id=ex7 level=2
with open("bevasarlas.txt", encoding="utf-8") as f:
    sor = f.readline()
print(repr(sor))
tiszta = sor.rstrip("\n")
print(repr(tiszta))
reszek = tiszta.split(";")
print(reszek)
nev, ar = reszek
print(repr(nev), repr(ar), int(ar) + 1)
```

```output for=ex7
'tej;420\n'
'tej;420'
['tej', '420']
'tej' '420' 421
```

:::explain for=ex7
- L1-2: Egyetlen sor elég a kipróbáláshoz.
- L3: Amit a fájl adott.
- L4-5: Sorvége jel nélkül.
- L6-7: A pontosvesszőnél vágva két darab lett, egy listában.
- L8-9: A két név már külön használható. Az `ar` idézőjelben látszik, tehát szöveg, amíg az `int` át nem alakítja.
:::

Ezt a módszert érdemes megszokni: új fájlformátumnál előbb **egyetlen sort** szedj szét, `repr` kiírásokkal, és csak akkor írj ciklust, ha az az egy már jó.

### Naplósor: az utolsó mező szabad szöveg

A naplókban szóköz választja el a mezőket, de az üzenetben is van szóköz. A `split(" ")` az üzenetet is szétvágná. A második argumentum megmondja, legfeljebb hány vágás legyen:

```file name=rendszer.log for="ex8 pb-uzenet"
08:01 web01 INFO Elindult a szolgáltatás
08:14 db01 HIBA Megtelt a lemez
08:20 web01 HIBA Nem érhető el az adatbázis
```

```python id=ex8 level=2
with open("rendszer.log", encoding="utf-8") as f:
    sor = f.readline().rstrip("\n")

print(sor.split(" "))
print(sor.split(" ", 3))
ido, gep, szint, uzenet = sor.split(" ", 3)
print(uzenet)
```

```output for=ex8
['08:01', 'web01', 'INFO', 'Elindult', 'a', 'szolgáltatás']
['08:01', 'web01', 'INFO', 'Elindult a szolgáltatás']
Elindult a szolgáltatás
```

:::explain for=ex8
- L1-2: Az első sor, sorvége jel nélkül.
- L4: Minden szóköznél vág: az üzenet szavakra esett.
- L5: Három vágásból négy darab lesz. A negyedikben minden benne van, ami maradt.
- L6-7: A darabok száma most mindig négy, ezért négy névbe kicsomagolható.
:::

Honnan tudod, hogy éppen 3 kell? Számold meg, hány mező áll a szabad szöveg **előtt**: idő, gép, szint. Ennyi vágás kell, és eggyel több darab lesz belőle. Ha a 3 helyére 2 kerülne, a `HIBA` szó az üzenet elejére ragadna; ha 4, az üzenet első szava leválna a többiről.

A szám azt mondja meg, **legfeljebb** hány vágás legyen. Ha a sorban kevesebb szóköz van, a darab is kevesebb: a `"08:31 web02".split(" ", 3)` két darabot ad. Ezt a négy névbe kicsomagolás `ValueError` hibával jelzi (*not enough values to unpack*, túl kevés érték). A naplóban tehát egyetlen félbemaradt sor is leállítja a programot, és ezzel mindjárt foglalkozunk.

:::exercise id=pb-uzenet objective=o2 kind=program ladder=try check=pb_uzenet
**Csak a hibák.** Írd ki a `rendszer.log` `HIBA` szintű sorait ebben a formában: `db01: Megtelt a lemez`. Az a sor, amelynek csak az üzenetében szerepel a `HIBA` szó, nem számít.
:::

```python starter=pb-uzenet
with open("rendszer.log", encoding="utf-8") as f:
    for sor in f:
        print(sor)
```

```python solves=pb-uzenet alt="Kihagyással, continue segítségével"
with open("rendszer.log", encoding="utf-8") as f:
    for sor in f:
        mezok = sor.rstrip("\n").split(" ", 3)
        if mezok[2] != "HIBA":
            continue
        print(mezok[1] + ": " + mezok[3])
```

```python solves=pb-uzenet
with open("rendszer.log", encoding="utf-8") as f:
    for sor in f:
        ido, gep, szint, uzenet = sor.rstrip("\n").split(" ", 3)
        if szint == "HIBA":
            print(f"{gep}: {uzenet}")
```

:::hint for=pb-uzenet level=1
Előbb szedd szét a sort négy névbe, ahogy a [9. példában](example:ex8), és utána már csak egy mezőt kell megnézni. A `"HIBA" in sor` miért nem elég?
:::

:::solution for=pb-uzenet
A `"HIBA" in sor` a `08:30 web02 INFO Elhárult a HIBA` sort is kiírná.

A kérdés egy mezőről szól, ezért a mezőt kell vizsgálni. Ez általában igaz: ha egy sornak szerkezete van, előbb bontsd mezőkre, és csak utána kérdezz.
:::

### A valódi fájlban hibás sor is van

A [7. példa](example:ex6) egyetlen elgépelt sortól leáll. Egy ötezer soros exportban viszont biztosan lesz ilyen, és ötezerből egy rossz sor miatt nem érdemes mindent eldobni. Csendben kihagyni sem jó: akkor senki nem tudja meg, hogy az összeg hiányos. A jó program **feldolgozza, amit lehet, és megmondja, melyik sorral nem boldogult**.

Terv egyetlen sorra:

```plan
minden sorra, a sorszámával együtt:
    ha a sor üres:
        folytasd a következővel
    ha nem két mezőre bomlik, vagy a második nem egész szám:
        jegyezd fel a hibát a sorszámmal
    különben:
        add hozzá az összeghez
írd ki az összeget és a hibákat
```

```file name=kiadasok.txt for=ex9
tej;420

kenyér;nyolcszáz
alma
sajt;1250
```

```python id=ex9 level=2
osszeg = 0
hibak = []
with open("kiadasok.txt", encoding="utf-8") as f:
    for szam, sor in enumerate(f, start=1):
        sor = sor.strip()
        if not sor:
            continue
        reszek = sor.split(";")
        if len(reszek) != 2 or not reszek[1].isdecimal():
            hibak.append(f"{szam}. sor: {sor}")
            continue
        osszeg += int(reszek[1])

print("Összesen:", osszeg, "Ft")
print("Kihagyott sorok:", len(hibak))
print("\n".join(hibak))
```

```output for=ex9
Összesen: 1670 Ft
Kihagyott sorok: 2
3. sor: kenyér;nyolcszáz
4. sor: alma
```

:::explain for=ex9
- L1-2: Két gyűjtő: egy az eredménynek, egy a hibáknak.
- L3-4: Az `enumerate` a sor mellé sorszámot ad, 1-től, ahogy a szerkesztőd is számozza.
- L5-7: Levágja a széleket, és ami így üresen marad, az nem hiba, csak üres sor. A sorszám ettől még nő.
- L8-9: Előbb a darabszám, utána a szám ellenőrzése. A sorrend számít: egyetlen darabnál a `reszek[1]` már hiba lenne.
- L10-11: A hibaüzenetben ott a sorszám és maga a sor, ennyiből meg lehet találni és ki lehet javítani.
- L12: Ide csak ép sor jut el.
- L14-16: Az eredmény mellett az is látszik, mi maradt ki belőle.
:::

:::trace id=kt-kiadas for=ex9 watch="szam, osszeg" line=5 first="1 | 0"
Hol tart a program, amikor egy sort éppen megkapott, de még nem dolgozta fel? Az 5. sor minden körben lefut. Kód futtatása nélkül töltsd ki, mennyi ilyenkor a `szam` és az `osszeg`. Figyeld, melyik körben **nem** változik az összeg, és hogy a sorszám attól még nő-e.
:::

:::concept id=fo-hibas-sor
**Milyen problémát old meg?** A bemenetet nem te írtad, ezért nem lehet minden sorában megbízni. A hibás sor ne állítsa le a programot, de ne is tűnjön el nyomtalanul.

**Hogyan működik?** Minden sornál ugyanaz a három kérdés: üres-e, megvan-e minden mezője, és a mezők olyanok-e, amilyeneknek lenniük kell. Ami elbukik, a sorszámával együtt egy listába kerül, a ciklus pedig `continue` után megy tovább.

A [4. fejezetben](chapter:P4) a rossz választ újra megkérdezted. Itt nincs kit megkérdezni, a fájl írója talán már haza is ment. Ezért kap a hiba listát és sorszámot: valaki később ebből fogja kijavítani.

**Mire használjuk?** Exportok, naplók, kézzel szerkesztett listák beolvasásánál.

**Miről ismered fel?** A fájlt ember írja, vagy olyan program, amelyet nem te felügyelsz.

**Mire figyelj?** Az `isdecimal` a negatív és a tizedes számra hamisat ad. Ha ilyen is jöhet, a vizsgálatnak azt is ismernie kell. Az ellenőrzés és az átalakítás szorosabb párosítását a [21. fejezet](chapter:P9) mutatja meg.
:::

:::exercise id=pb-futas objective=o2 kind=debug ladder=try check=pb_futas
**Edzésnapló.** A program összeadja a heti kilométereket, de a kézzel írt naplón elbukik. Alakítsd át úgy, hogy az üres sorokat átlépje, a hibás sorokat pedig kiírja a sorszámukkal, például: `3. sor hibás: szerda`. A sorszám a fájl sorát jelentse. A végén az összeg sora maradjon olyan, amilyen.
:::

```file name=futas.txt for=pb-futas
hétfő;8

szerda
péntek;tíz
vasárnap;12
```

```python starter=pb-futas
osszes = 0
with open("futas.txt", encoding="utf-8") as f:
    for sor in f:
        nap, km = sor.rstrip("\n").split(";")
        osszes += int(km)
print("Összesen:", osszes, "km")
```

```python solves=pb-futas
osszes = 0
with open("futas.txt", encoding="utf-8") as f:
    for szam, sor in enumerate(f, start=1):
        sor = sor.strip()
        if not sor:
            continue
        reszek = sor.split(";")
        if len(reszek) != 2 or not reszek[1].isdecimal():
            print(f"{szam}. sor hibás: {sor}")
            continue
        osszes += int(reszek[1])
print("Összesen:", osszes, "km")
```

:::hint for=pb-futas level=1
Három dolog hiányzik: a sorszám, az üres sor átlépése és a mezők ellenőrzése. Egyesével tedd bele őket, és mindegyik után futtasd le.
:::

:::solution for=pb-futas
Ha a sorszám 2-t mutat a `szerda` sorra, akkor az üres sorokat nem számoltad: a számlálást a beolvasáshoz kell kötni, nem a jó sorokhoz.

Aki a naplót javítja, a szerkesztője sorszámát keresi.
:::

## Fájlba írni

Az `open` második argumentuma a [[megnyitási mód]]. Eddig nem adtuk meg, ezért olvasásra nyitott. Íráshoz `"w"` kell (*write*):

```python id=ex10 level=2
tetelek = ["tej", "kenyér", "alma"]
with open("lista.txt", "w", encoding="utf-8") as f:
    for tetel in tetelek:
        f.write(tetel + "\n")
print("Kész")
```

```output for=ex10
Kész
```

```file name=lista.txt after=ex10
tej
kenyér
alma
```

:::explain for=ex10
- L1: A kiírandó adat.
- L2: Írásra nyitja a fájlt. Ha nincs ilyen, létrehozza.
- L3-4: Soronként ír. A `write` csak azt írja ki, amit kap, ezért a sorvége jelet neked kell hozzátenni.
- L5: Ez a képernyőre megy, nem a fájlba.
:::

A futás alatt megjelenik, mi lett a fájlból. Vedd ki a `+ "\n"` részt, és futtasd újra: egyetlen sor lesz, `tejkenyéralma`.

Ha a sor több értékből áll, kényelmesebb a már ismert `print`, amelynek megmondható, hova írjon. Ez a sorvége jelet is hozzáteszi:

```python id=ex11 level=2
arak = {"tej": 420, "kenyér": 890}
with open("arak.txt", "w", encoding="utf-8") as f:
    print("Árlista", file=f)
    for nev, ar in arak.items():
        print(f"{nev:<8}{ar:>6} Ft", file=f)
print("Kész")
```

```output for=ex11
Kész
```

```file name=arak.txt after=ex11
Árlista
tej        420 Ft
kenyér     890 Ft
```

:::explain for=ex11
- L1-2: Az adat és a megnyitás.
- L3: A `file=f` miatt a szöveg a fájlba kerül, a képernyőn nem jelenik meg.
- L4-5: Ugyanaz a formázás, mint a képernyőnél.
- L6: `file=` nélkül ismét a képernyő.
:::

Három módja van tehát annak, hogy sorok kerüljenek a fájlba. A harmadikat a [6. fejezet](chapter:P6) `join` műveletéből rakhatod össze:

| Mit írsz? | Ki teszi hozzá a sorvége jelet? | Mikor kényelmes? |
| --- | --- | --- |
| `f.write(szoveg + "\n")` | te, minden sornál | ha kész szöveged van, és minden karakterről te döntesz |
| `print(a, b, file=f)` | a `print` | ha a sor több értékből áll |
| `f.write("\n".join(sorok) + "\n")` | a `join` a sorok **közé**, te a legvégére | ha a sorok már egy listában vannak |

A harmadiknál a záró `+ "\n"` könnyen lemarad. A fájl attól még jónak látszik, de aki holnap a végére ír, annak a szövege az utolsó sorhoz ragad.

### Mi lesz azzal, ami eddig benne volt?

Ez az írás legfontosabb kérdése, mert itt lehet adatot veszíteni. A választ a mód adja meg, már a **megnyitás pillanatában**:

| Mód | Ha a fájl már létezik | Ha még nincs | Mikor kell? |
| --- | --- | --- | --- |
| `"r"` | olvas, a tartalom marad | hiba | olvasáshoz, ez az alapértelmezés |
| `"w"` | **azonnal kiüríti** | létrehozza | jelentéshez, amely mindig újra elkészül |
| `"a"` | a végére ír | létrehozza | naplóhoz, előzményhez |
| `"x"` | hiba, nem nyúl hozzá | létrehozza | ha a meglévőt tilos felülírni |

```file name=naplo.txt for="ex12 pb-naplozo"
hétfő: rendben
```

```python id=ex12 level=2 vary="mod:a|w"
mod = "a"
with open("naplo.txt", mod, encoding="utf-8") as f:
    f.write("kedd: rendben\n")

with open("naplo.txt", encoding="utf-8") as f:
    print(f.read())
```

```output for=ex12
hétfő: rendben
kedd: rendben
```

:::explain for=ex12
- L1: Az `"a"` az *append* rövidítése: hozzáfűzés.
- L2-3: Megnyitás a választott móddal, és egy sor írása.
- L5-6: Visszaolvassuk, mi van most a lemezen.
:::

Állítsd a módot `w`-re, és nézd meg, hova tűnt a hétfő. Aztán futtasd le kétszer egymás után `a` móddal: minden futás tiszta mappából indul, ezért itt nem gyűlik. A saját gépeden a második futás után két `kedd` sor lenne.

:::concept id=fo-iras covers="meth:write"
**Milyen problémát old meg?** Az eredményt a program után is meg kell nézni, el kell küldeni, vagy egy másik programnak kell továbbdolgoznia vele.

**Hogyan működik?** A mód dönti el, honnan indul az írás: `"w"` üres fájlból, `"a"` a meglévő végéről. Listával mondva: az `"a"` olyan, mint az `append`, a `"w"` pedig olyan, mint a `lista = []`, amely után újra kell gyűjteni. A `write` pontosan a kapott szöveget írja ki, és megmondja, hány karakter volt. A szöveg előbb a memóriában gyűlik, egy [[puffer|pufferben]], és nagyobb adagokban kerül a lemezre; a bezárás a maradékot is kiírja.

**Mire használjuk?** `"w"`: jelentés, export. `"a"`: napló, előzmény. `"x"`: mentés, amelyet nem szabad felülírni.

**Miről ismered fel?** Kérdezd meg: ha a programot kétszer futtatom, egy vagy két példány legyen az eredményből? Egy: `"w"`. Kettő: `"a"`.

**Mire figyelj?** A `write` csak szöveget fogad el: az `f.write(42)` hiba, `str(42)` vagy f-string kell. Az `encoding="utf-8"` íráskor is kötelező.
:::

:::claim id=c-w-truncate
A `"w"` mód a megnyitáskor kiüríti a meglévő fájlt, az `"a"` a végére ír, az `"x"` hibát ad, ha a fájl már létezik.
:::

:::exercise id=pb-modok objective=o3 kind=predict ladder=try check=pb_modok
**Mi marad a fájlban?** Az `x.txt` kezdetben nem létezik. A négy blokk egymás után fut le. Írd be mindegyik után, mi van a fájlban. A sorvége jelet is írd: `"a\n"`.

```python runnable=false
with open("x.txt", "a", encoding="utf-8") as f:
    f.write("egy\n")
# 1.
with open("x.txt", "a", encoding="utf-8") as f:
    f.write("kettő\n")
# 2.
with open("x.txt", "w", encoding="utf-8") as f:
    f.write("három\n")
    f.write("négy\n")
# 3.
with open("x.txt", "w", encoding="utf-8") as f:
    pass
# 4.
```
:::

```python starter=pb-modok
elso = "?"
masodik = "?"
harmadik = "?"
negyedik = "?"
```

```python solves=pb-modok
elso = "egy\n"
masodik = "egy\nkettő\n"
harmadik = "három\nnégy\n"
negyedik = ""
```

:::hint for=pb-modok level=1
Minden `open` sornál állj meg, és kérdezd meg: ettől a módtól mi marad a fájlban, mielőtt bármit írnánk? Egy blokkon belül a két `write` egymás után ír.
:::

:::solution for=pb-modok
A harmadik blokkban csak a megnyitás ürít, a második `write` már nem: ugyanabban a megnyitott fájlban a szöveg folytatódik.

A negyedik blokk semmit nem ír, a fájl mégis üres lesz, mert a `"w"` a megnyitáskor töröl.
:::

:::exercise id=pb-naplozo objective=o3 kind=program ladder=try check=pb_naplozo
**Napló egy mondatból.** A program kérdezzen egyet: `Mi történt?`, és a választ írja a `naplo.txt` végére, külön sorba. A korábbi sorok maradjanak meg. Akkor is működjön, ha a fájl még nem létezik. Üres válasznál a fájl ne változzon.
:::

```python starter=pb-naplozo
mondat = input("Mi történt? ")
```

```python solves=pb-naplozo
mondat = input("Mi történt? ").strip()
if mondat:
    with open("naplo.txt", "a", encoding="utf-8") as f:
        f.write(mondat + "\n")
```

:::hint for=pb-naplozo level=1
Ha kétszer futtatod, két sornak kell lennie. Melyik mód tudja ezt, és mi történik nála, ha még nincs fájl?
:::

:::solution for=pb-naplozo
Az `"a"` mód a hiányzó fájlt is létrehozza, ezért nem kell külön vizsgálni.

A feltétel a megnyitás előtt áll: üres válasznál így nem jön létre egy üres `naplo.txt` sem.
:::

### Ne írd azt a fájlt, amelyet éppen olvasol

Egy lista neveit nagybetűssé kell tenni. Kézenfekvőnek látszik ugyanazt a fájlt megnyitni olvasásra és írásra:

```file name=nevek.txt for="ex13 ex14 pb-forint"
anna
béla
```

```python id=ex13 level=2
with open("nevek.txt", encoding="utf-8") as be:
    with open("nevek.txt", "w", encoding="utf-8") as ki:
        for sor in be:
            ki.write(sor.upper())

with open("nevek.txt", encoding="utf-8") as f:
    print(repr(f.read()))
```

```output for=ex13
''
```

:::explain for=ex13
- L1: Olvasásra nyitja. Még egyetlen sort sem olvasott be.
- L2: Írásra is megnyitja, és ezzel **kiüríti**. A nevek itt vesztek el.
- L3-4: Nincs mit olvasni, a ciklus egyszer sem fut le.
- L6-7: Ellenőrzés: a fájl üres.
:::

Nincs hibaüzenet, és az adat végleg elveszett. Két biztonságos út van. Az egyik: előbb olvass be mindent, zárd be, és csak utána írj. A másik, a jobb: **írj másik fájlba**, így az eredeti akkor is megvan, ha a program hibás:

```python id=ex14 level=2
with open("nevek.txt", encoding="utf-8") as be, open("nevek_nagy.txt", "w", encoding="utf-8") as ki:
    for sor in be:
        ki.write(sor.upper())
print("Kész")
```

```output for=ex14
Kész
```

```file name=nevek_nagy.txt after=ex14
ANNA
BÉLA
```

:::explain for=ex14
- L1: Egy `with` két fájlt is kezelhet, vesszővel elválasztva. Az egyikből olvasunk, a másikba írunk.
- L2-3: A `sor` végén ott a sorvége jel, ezért írásnál nem kell hozzátenni.
- L4: Mindkét fájl zárva van.
:::

:::exercise id=pb-forint objective=o3 kind=debug ladder=try check=pb_forint
**Eltűnt az árlista.** A program minden árat tíz százalékkal emelne ugyanabban a fájlban. Lefuttatták, és az `arlista.txt` üres lett. Javítsd ki úgy, hogy az eredeti `arlista.txt` érintetlen maradjon, az új árak pedig az `arlista_uj.txt` fájlba kerüljenek, ugyanolyan formában: `tej;462`.
:::

```file name=arlista.txt for=pb-forint
tej;420
kenyér;890
```

```python starter=pb-forint
with open("arlista.txt", encoding="utf-8") as be, open("arlista.txt", "w", encoding="utf-8") as ki:
    for sor in be:
        nev, ar = sor.rstrip("\n").split(";")
        ki.write(f"{nev};{round(int(ar) * 1.1)}")
```

```python solves=pb-forint
with open("arlista.txt", encoding="utf-8") as be, open("arlista_uj.txt", "w", encoding="utf-8") as ki:
    for sor in be:
        nev, ar = sor.rstrip("\n").split(";")
        ki.write(f"{nev};{round(int(ar) * 1.1)}\n")
```

:::hint for=pb-forint level=1
Az első hibát az előző példa mutatja. Ha azt kijavítottad, nyisd meg az eredményt: hány sora van? Az `rstrip` levágott valamit, amit íráskor pótolni kell.
:::

:::solution for=pb-forint
Két hiba volt, és a második csak az első javítása után látszik.

A hibás futás adatot is törölt, azt a kód javítása nem hozza vissza: ilyenkor mentésből vagy a verziókezelőből kell visszaállítani. Ezért fut az első próba mindig **másolaton**.
:::

## Útvonalak és mappák

Szövegekből is össze lehet rakni egy útvonalat, de kell hozzá a jó elválasztó, és a nevet darabolni is kézzel kellene. Erre való a `pathlib` modul `Path` típusa:

```python id=ex15 level=2 vary="nev:2027-03-01.log|jelentes.txt|mentes.tar.gz"
from pathlib import Path

mappa = Path("naplok")
nev = "2027-03-01.log"
ut = mappa / nev
print("Név:", ut.name)
print("Kiterjesztés:", ut.suffix)
print("Név kiterjesztés nélkül:", ut.stem)
print("Mappa:", ut.parent)
print("Létezik?", ut.exists())
```

```output for=ex15
Név: 2027-03-01.log
Kiterjesztés: .log
Név kiterjesztés nélkül: 2027-03-01
Mappa: naplok
Létezik? False
```

:::explain for=ex15
- L1: A `pathlib` modulból a `Path` típus kell.
- L3-5: A `/` itt nem osztás: két `Path`, vagy egy `Path` és egy szöveg között összeilleszti az utat.
- L6-9: Négy tulajdonság. Zárójel nincs utánuk, mert nem műveletet kérsz, hanem egy meglévő adatot.
- L10: Az `exists()` viszont művelet: megnézi a lemezen. Itt nincs ilyen fájl. A többi sor ettől még működött, mert az útvonal csak egy név.
:::

:::concept id=fo-ut covers="mod:pathlib attribute meth:exists"
**Milyen problémát old meg?** Az útvonal nem akármilyen szöveg: részei vannak. A `Path` ismeri a részeket, és minden operációs rendszeren a jó elválasztót használja.

**Hogyan működik?** `Path("naplok") / "mai.log"` egy új útvonal, az eredeti nem változik, ahogy a `nev.upper()` sem írja át a `nev` szöveget ([2. fejezet](chapter:P2)). A részeit [[attribútum|attribútumokkal]] kérdezed le: ez az objektumhoz tartozó adat, amelyet ponttal, **zárójel nélkül** érsz el (`ut.name`). A metódus művelet, ahhoz zárójel kell (`ut.exists()`). Az `open` a `Path` értéket ugyanúgy elfogadja, mint a szöveget.

**Miről ismered fel?** A fájl neve a program futása közben áll össze, például dátumból vagy egy lista elemeiből.

**Mire figyelj?** Attribútumnál a zárójel hiba (`ut.name()`: `'str' object is not callable`), metódusnál a hiánya nem ad hibát, csak rossz választ: az `if ut.exists:` mindig igaz.
:::

A `with` sok kódot kér, ha csak egy kis szöveget kell beolvasni vagy kiírni. A `Path` ezt egy lépésben tudja, és mappát is létrehoz:

```python id=ex16 level=2
from pathlib import Path

mappa = Path("jelentesek/marcius")
mappa.mkdir(parents=True, exist_ok=True)
fajl = mappa / "osszes.txt"
fajl.write_text("Összesen: 3 gép\n", encoding="utf-8")

szoveg = fajl.read_text(encoding="utf-8")
print(szoveg.splitlines())
```

```output for=ex16
['Összesen: 3 gép']
```

```file name=jelentesek/marcius/osszes.txt after=ex16
Összesen: 3 gép
```

:::explain for=ex16
- L1: Csak a modul.
- L3: Az út két mappából áll, egyik sem létezik még.
- L4: Létrehozza. A `parents=True` a hiányzó szülőt is, az `exist_ok=True` miatt pedig nem hiba, ha már megvan.
- L5-6: Megnyit, kiír, bezár. A régi tartalmat ugyanúgy törli, mint a `"w"`.
- L8: Megnyit, mindent beolvas, bezár.
- L9: A `splitlines` sorokra vágja a szöveget, sorvége jelek nélkül, a végén üres elem nélkül.
:::

:::concept id=fo-egyben covers="meth:read_text meth:write_text meth:splitlines meth:mkdir"
**Milyen problémát old meg?** Kis fájloknál a megnyitás, olvasás, bezárás hármasa több sor, mint maga a feladat.

**Hogyan működik?** A `read_text` a teljes tartalmat adja egy szövegben, a `write_text` a teljes tartalmat lecseréli. A `splitlines` a sorokat adja listában. A `mkdir` mappát hoz létre, mert a `write_text` a hiányzó mappát nem pótolja.

**Mire használjuk?** Rövid beállításfájlhoz, jelentéshez, teszthez.

**Miről ismered fel?** A fájl biztosan elfér a memóriában, és egyben van rá szükség.

**Mire figyelj?** A `write_text` nem fűz hozzá, hanem felülír. A `split("\n")` a `splitlines` helyett egy üres elemet hagy a lista végén, ha a szöveg sorvége jellel zárul.
:::

:::exercise id=pb-utvonal objective=o4 kind=predict ladder=try check=pb_utvonal
**Bontsd részekre.** Futtatás nélkül írd be az értékeket. A `/` jellel kezdd és azzal válaszd el az útvonalakat, ha kell.

```python runnable=false
ut = Path("kepek") / "nyaralas" / "tenger.part.jpg"
nev = ut.name
veg = ut.suffix
alap = ut.stem
mappa = ut.parent.name
masik = (ut.parent / "hegy.jpg").name
```
:::

```python starter=pb-utvonal
nev = "?"
veg = "?"
alap = "?"
mappa = "?"
masik = "?"
```

```python solves=pb-utvonal
nev = "tenger.part.jpg"
veg = ".jpg"
alap = "tenger.part"
mappa = "nyaralas"
masik = "hegy.jpg"
```

:::hint for=pb-utvonal level=1
A kiterjesztés az **utolsó** ponttól kezdődik, és a pont is hozzátartozik. A `parent` a teljes út az utolsó rész nélkül, annak is van `name` része.
:::

:::solution for=pb-utvonal
A `parent` értéke `kepek/nyaralas`, ennek az utolsó része a `nyaralas`.

A `suffix` a ponttal együtt adja a kiterjesztést, ezért az összehasonlítás helyesen `ut.suffix == ".jpg"`.
:::

### Egy mappa fájljai

A napló ritkán egyetlen fájl: naponta új készül. A program nem tudja előre a neveket, ezért megkérdezi a mappát:

```file name=naplok/2027-03-02.log for="ex17 gy-osszefuz"
10:02 HIBA Megtelt a lemez
10:40 INFO Felszabadult 12 GB
```

```file name=naplok/2027-03-01.log for="ex17 gy-osszefuz"
08:01 INFO Elindult
09:30 HIBA Nem válaszol a db01
09:31 HIBA Nem válaszol a db01
```

```file name=naplok/olvassel.txt for="ex17 gy-osszefuz"
Ebben a mappában a napi naplók vannak.
```

```python id=ex17 level=2
from pathlib import Path

mappa = Path("naplok")
print("Minden:", sorted([ut.name for ut in mappa.iterdir()]))

for ut in sorted(mappa.glob("*.log")):
    hibak = 0
    with open(ut, encoding="utf-8") as f:
        for sor in f:
            if sor.split(" ", 2)[1] == "HIBA":
                hibak += 1
    print(f"{ut.stem}: {hibak} hiba")
```

```output for=ex17
Minden: ['2027-03-01.log', '2027-03-02.log', 'olvassel.txt']
2027-03-01: 2 hiba
2027-03-02: 1 hiba
```

:::explain for=ex17
- L1-3: A modul és a mappa.
- L4: Az `iterdir` mindent felsorol, ami a mappában van: fájlt és almappát is.
- L6: A `glob` csak azokat adja, amelyek neve a mintára illik: `*` helyén bármi állhat. Az `olvassel.txt` így kimarad.
- L7: Fájlonként nulláról indul.
- L8-9: Az `open` a `Path` értéket is elfogadja; ebben a mappa neve is benne van.
- L10-11: A második mező dönt.
- L12: A fájl neve kiterjesztés nélkül éppen a dátum.
:::

:::concept id=fo-glob covers="meth:glob meth:iterdir"
**Milyen problémát old meg?** Nem tudod előre, hány fájl van és mi a nevük, vagy holnap új is érkezhet.

**Hogyan működik?** Az `iterdir()` a mappa összes elemét adja, a `glob(minta)` csak a [[fájlnévminta|mintára]] illőket. A `*` akárhány karakter, a `?` pontosan egy. `"2027-03-*.log"`: a március összes naplója. A `"**/*.log"` az almappákba is belenéz.

**Mire használjuk?** Naplók összesítése, exportok feldolgozása, régi fájlok keresése.

**Miről ismered fel?** A feladatban „minden”, „az összes ilyen”, „ahány csak van” szerepel.

**Mire figyelj?** A sorrend nincs garantálva, ezért tedd köré a `sorted` hívást. A `2027-03-01` alakú név ábécérendben egyben időrend is. És ha a minta semmire nem illik, nem hiba jön, hanem nulla kör: ezt érdemes külön jelezni.
:::

:::claim id=c-glob-order
Az `iterdir` tetszőleges sorrendben adja a mappa elemeit.
:::

:::exercise id=pb-letoltesek objective=o4 kind=program ladder=try check=pb_letoltesek recalls="P7.o3"
**Mi gyűlt össze?** A `letoltesek` mappában számold meg, melyik kiterjesztésből hány fájl van, és írd ki kiterjesztés szerint rendezve, soronként így: `.pdf: 2`. A `.PDF` és a `.pdf` ugyanaz.
:::

```file name=letoltesek/szamla.pdf for=pb-letoltesek
(számla)
```

```file name=letoltesek/regi.PDF for=pb-letoltesek
(régi számla)
```

```file name=letoltesek/jegyzet.txt for=pb-letoltesek
bevásárolni
```

```python starter=pb-letoltesek
from pathlib import Path

for ut in Path("letoltesek").iterdir():
    print(ut.name)
```

```python solves=pb-letoltesek
from pathlib import Path

darab = {}
for ut in Path("letoltesek").iterdir():
    veg = ut.suffix.lower()
    darab[veg] = darab.get(veg, 0) + 1
for veg in sorted(darab):
    print(f"{veg}: {darab[veg]}")
```

:::hint for=pb-letoltesek level=1
Ez számlálás, mint a [7. fejezetben](chapter:P7). Mi a kulcs? Az útvonal melyik része adja meg, és mit kell tenni vele, hogy a `.PDF` ne legyen külön kulcs?
:::

:::solution for=pb-letoltesek
A kulcs `ut.suffix.lower()`.

A `collections.Counter` is jó. Ha a kiterjesztést a név utolsó pontja alapján, `split(".")` segítségével keresnéd, a pont nélküli fájlnál külön eset kellene; a `suffix` ott üres szöveget ad.
:::

:::exercise id=pb-atnevez objective=o4 kind=program ladder=try check=pb_atnevez recalls="F7.o2 P6.o4"
**Átnevezési terv.** A telefon `IMG_7.jpg`, `IMG_12.jpg`, `IMG_103.jpg` néven menti a képeket, és a mappában a 103-as áll legelöl, mert a nevek szövegként rendeződnek. A képek új neve `tura_007.jpg`, `tura_012.jpg`, `tura_103.jpg` lesz: a szám mindig három jegyű.

Átnevezni még ne nevezz át semmit. Írd ki a **tervet**, hogy valaki előbb átnézhesse, soronként így: `IMG_7.jpg -> tura_007.jpg`, az új név szerint rendezve. Csak azok a `.jpg` fájlok kellenek, amelyeknek a neve `IMG_` kezdetű.

Nullákkal kiegészíteni és egy szöveg elejét levágni többféleképp lehet. Ha nem jut eszedbe kész művelet, keresd meg a leírásokban, és próbáld ki egy külön sorban.
:::

```file name=kepek/IMG_7.jpg for=pb-atnevez
(kép)
```

```file name=kepek/IMG_12.jpg for=pb-atnevez
(kép)
```

```file name=kepek/IMG_103.jpg for=pb-atnevez
(kép)
```

```file name=kepek/terkep.png for=pb-atnevez
(térkép)
```

```python starter=pb-atnevez
from pathlib import Path

for ut in sorted(Path("kepek").iterdir()):
    print(ut.name)
```

```python solves=pb-atnevez
from pathlib import Path

terv = []
for ut in Path("kepek").glob("IMG_*.jpg"):
    szam = ut.stem.removeprefix("IMG_")
    terv.append((f"tura_{szam.zfill(3)}.jpg", ut.name))
for uj, regi in sorted(terv):
    print(f"{regi} -> {uj}")
```

```python solves=pb-atnevez alt="számmá alakítva"
from pathlib import Path


def sorszam(ut):
    return int(ut.stem.split("_")[1])


for ut in sorted(Path("kepek").glob("IMG_*.jpg"), key=sorszam):
    print(f"{ut.name} -> tura_{sorszam(ut):03}.jpg")
```

:::hint for=pb-atnevez level=1
Bontsd három lépésre: a fájlnév kiterjesztés nélkül, abból a szám, a számból a három jegyű szöveg. Az elsőt az útvonal egyik része adja. A sorrendhez az kell, hogy előbb minden pár elkészüljön: a rendezést a [6. fejezetből](chapter:P6) ismered.
:::

:::hint for=pb-atnevez level=2
A szöveg elejének levágását és a kiegészítést a [13. fejezetben](chapter:F7) a hivatalos leírásukból ismerted meg: `"IMG_7".removeprefix("IMG_")` és `"7".zfill(3)`. Ha számmá alakítod, az f-string is kiegészíti: `f"{7:03}"`.
:::

:::solution for=pb-atnevez
A két megoldás ugyanazt adja. Az első végig szöveggel dolgozik, és a kész neveket rendezi: a nullák miatt az ábécérend és a számok sorrendje egybeesik, éppen ezért kellettek. A második számot készít, és a szám szerint rendez.

A második megáll, ha van egy `IMG_uj.jpg` is, mert abból nem lesz szám. Az első átengedné, és `tura_0uj.jpg` lenne belőle. A képernyőn mindkettő azonnal kiderül. Ha a program rögtön átnevezne, a másodiknál a fájlok fele már az új nevén volna, a másik fele a régin.

Ezért szokás minden olyan programnál, amely fájlokat nevez át, mozgat vagy töröl, előbb csak a tervet kiírni. Az üzemeltetők *dry run* néven keresik, vagyis száraz próbának: a program mindent kiszámol, de semmihez nem nyúl.
:::

## Mi van valójában a fájlban?

A [10. fejezetben](chapter:F3) láttad, mi történik, ha a bájtokat rossz táblázattal olvassák. Fájlnál ez így jelentkezik:

```file name=regi_export.txt for="ex18 ex19 pb-atkodol" encoding=cp1250
Győr;12
Pécs;7
```

Futtasd, és keresd ki az üzenetből ugyanazt, mint akkor: melyik bájtnál akadt el a Python, és hányadik helyen? Melyik betű áll ott a fájl első sorában?

```python id=ex18 level=2 expect=error
with open("regi_export.txt", encoding="utf-8") as f:
    print(f.read())
```

```output for=ex18
UnicodeDecodeError: 'utf-8' codec can't decode byte 0xf5 in position 2: invalid start byte
```

:::explain for=ex18
- L1: A megnyitás még sikerül, mert ekkor a Python egyetlen bájtot sem olvasott.
- L2: Az olvasásnál derül ki, hogy a bájtok nem érvényes UTF-8 kódok. A 2. helyen, nullától számolva, az `f5` bájt áll: ez a `Győr` harmadik betűje, az `ő`.
:::

Ez a jobbik eset: hiba jött, nem krikszkraksz. A fájl egy régi magyar Windows-programból származik, amely a `cp1250` kódolást használja. A bájtokból ezt közvetlenül is látni:

```python id=ex19 level=2
from pathlib import Path

adat = Path("regi_export.txt").read_bytes()
print(adat[:8])
print(adat[:7].decode("cp1250"))

szoveg = Path("regi_export.txt").read_text(encoding="cp1250")
Path("export.txt").write_text(szoveg, encoding="utf-8")
print("Kész")
```

```output for=ex19
b'Gy\xf5r;12\n'
Győr;12
Kész
```

```file name=export.txt after=ex19
Győr;12
Pécs;7
```

:::explain for=ex19
- L1-3: A `read_bytes` nem dekódol: azt adja, ami a lemezen van.
- L4: Az `ő` helyén egyetlen bájt áll, `\xf5`. UTF-8-ban kettő lenne.
- L5: A cp1250 táblázatában a `\xf5` éppen az `ő`.
- L7-8: Beolvasás a **régi** kódolással, kiírás az újjal, másik fájlba. Az eredeti megmarad.
- L9: Ezután minden további program számolhat UTF-8-cal.
:::

A szabály: a határon alakíts át. Beolvasáskor add meg, milyen kódolású a kapott fájl, a programod belül szöveggel dolgozik, és ami kimegy, az mindig UTF-8.

:::exercise id=pb-atkodol objective=o5 kind=program ladder=try check=pb_atkodol
**Városok.** Egy partner `cp1250` kódolással küldi a `regi_export.txt` fájlt, soronként `város;darab`. Írd ki a darabszámok összegét így: `Összesen: 19`, és készíts egy `varosok.txt` fájlt UTF-8 kódolással, benne csak a városok neve, soronként egy. Az eredeti fájl nem változhat.
:::

```python starter=pb-atkodol
osszes = 0
```

```python solves=pb-atkodol
osszes = 0
with open("regi_export.txt", encoding="cp1250") as be, open("varosok.txt", "w", encoding="utf-8") as ki:
    for sor in be:
        varos, darab = sor.rstrip("\n").split(";")
        osszes += int(darab)
        ki.write(varos + "\n")
print("Összesen:", osszes)
```

:::hint for=pb-atkodol level=1
Két fájl, két kódolás: mindegyik `open` a sajátját kapja meg. Mi az, amit mindegyik sornál ki kell írni, és mi az, amit csak a végén?
:::

:::solution for=pb-atkodol
A kódolás a fájl tulajdonsága, nem a programé, ezért minden megnyitásnál külön adod meg.

Ha írásnál is `cp1250` maradna, a program hibátlanul lefutna, és a következő program állna le vele.
:::

### A sorvége, amelyet nem látsz

Két fájl a szerkesztőben betűre ugyanaz, az összehasonlító program mégis azt mondja, hogy különböznek:

```file name=innen.txt for="ex20"
ssh 22
dns 53
```

```file name=onnan.txt for="ex20" newline=crlf
ssh 22
dns 53
```

```python id=ex20 level=2
from pathlib import Path

innen = Path("innen.txt")
onnan = Path("onnan.txt")
print("Szöveg azonos:", innen.read_text(encoding="utf-8") == onnan.read_text(encoding="utf-8"))
print("Bájtok azonosak:", innen.read_bytes() == onnan.read_bytes())
print(innen.read_bytes())
print(onnan.read_bytes())
```

```output for=ex20
Szöveg azonos: True
Bájtok azonosak: False
b'ssh 22\ndns 53\n'
b'ssh 22\r\ndns 53\r\n'
```

:::explain for=ex20
- L1-4: Az útvonalakat változóba tesszük, mert mindkettőt kétszer használjuk.
- L5: Szövegként olvasva nincs különbség.
- L6: A lemezen lévő bájtok viszont eltérnek.
- L7-8: A másodikban minden sor `\r\n` jellel végződik.
:::

A Linux és a macOS egyetlen `\n` bájttal zárja a sort, a Windows kettővel: `\r\n`. A Python szöveges módban **olvasáskor** mindkettőből `\n` jelet csinál, ezért a programjaid eddig észre sem vették. **Íráskor** a `\n` a gép szokása szerint kerül a lemezre: Windowson `\r\n` lesz belőle. Ha mindenhol ugyanazokat a bájtokat akarod, add meg: `open(név, "w", encoding="utf-8", newline="\n")`.

:::claim id=c-newline
Szöveges módban a Python olvasáskor a `\r\n` jelet `\n`-re fordítja, íráskor pedig a `\n` helyére a rendszer szokásos sorvége jelét írja, hacsak a `newline` mást nem mond.
:::

Miért érdekes ez? Mert sok eszköz bájtokat hasonlít össze. Az [[ellenőrzőösszeg]] egyetlen szám, amelyet a fájl összes bájtjából számolnak; ha két fájl száma eltér, a tartalmuk biztosan különbözik. Itt egy egészen egyszerű változat:

```python id=ex21 level=2
def osszeg(adat):
    """Egyszerű ellenőrzőösszeg: a bájtok összege, hely szerint súlyozva."""
    return sum([hely * bajt for hely, bajt in enumerate(adat, start=1)]) % 65521


innen = "ssh 22\ndns 53\n".encode("utf-8")
onnan = innen.replace(b"\n", b"\r\n")
print(osszeg(innen), osszeg(onnan))

egyseges = onnan.replace(b"\r\n", b"\n")
print(osszeg(innen) == osszeg(egyseges))
```

```output for=ex21
6136 6913
True
```

:::explain for=ex21
- L1-3: A `bytes` elemei számok, tehát összeadhatók. A hellyel szorozva a felcserélt betűk is más eredményt adnak. A `% 65521` korlátozza a nagyságát.
- L6-7: Ugyanaz a szöveg, kétféle sorvége jellel.
- L8: Két egészen különböző szám, pedig egyetlen betű sem változott.
- L10-11: Egységes sorvége jellel az eltérés eltűnik.
:::

Ez a hiba a StackLab fejlesztésénél is előfordult. A program egy ellenőrzőösszeggel jegyezte meg, melyik fejezetet nézték már át, és egy napon minden fejezet „megváltozottnak” látszott, pedig senki nem nyúlt hozzájuk. A Git a fájlokat Windowson `\r\n` jelekkel tette ki a munkamappába. A javítás ugyanaz a sor lett, amelyet az előző példa végén látsz: az összeg számítása előtt egységesíteni kell a sorvége jeleket.

:::concept id=fo-bajt covers="meth:read_bytes meth:write_bytes"
**Milyen problémát old meg?** A szöveg, amelyet látsz, már értelmezés eredménye. Ha két program másképp látja ugyanazt a fájlt, a bájtokat kell megnézni.

**Hogyan működik?** A `read_bytes` a lemez tartalmát adja fordítás nélkül, a `write_bytes` pontosan a kapott bájtokat írja ki. Az `open` `"rb"` és `"wb"` módja ugyanez; ezeknél nincs `encoding`, mert nincs mit kódolni.

**Mire használjuk?** Hibakereséshez, másoláshoz, és mindenhez, ami nem szöveg: képhez, tömörített fájlhoz.

**Miről ismered fel?** „Ugyanaz van bennük, mégsem egyeznek”, vagy az első mező nevében megmagyarázhatatlan jel áll.

**Mire figyelj?** Nyomozáskor három nyomot keress a bájtokban: `\r\n` (sorvége), `\xef\xbb\xbf` a legelején (BOM), és 128 fölötti magányos bájt (régi kódolás).
:::

A BOM, a fájl elején álló láthatatlan jel, a [10. fejezetből](chapter:F3) ismerős. Sok táblázatkezelő teszi az exportba, és `encoding="utf-8"` esetén az első mezőhöz tapad:

```file name=tabla.txt for="ex22" encoding=utf-8-sig
nev;kor
Anna;34
```

```python id=ex22 level=2 vary="kodolas:utf-8|utf-8-sig"
kodolas = "utf-8"
with open("tabla.txt", encoding=kodolas) as f:
    fejlec = f.readline().rstrip("\n").split(";")
print(fejlec)
print("Van nev oszlop:", "nev" in fejlec)
```

```output for=ex22
['\ufeffnev', 'kor']
Van nev oszlop: False
```

:::explain for=ex22
- L1-2: Az állítható érték a kódolás neve.
- L3: A fejléc két mezője.
- L4-5: A `\ufeff` a BOM. A mező nem `nev`, hanem `\ufeffnev`, ezért nem található.
:::

Állítsd át `utf-8-sig` értékre: ez a BOM-ot átugorja, ha van, és akkor sem hiba, ha nincs.

:::exercise id=pb-nyomozo objective=o5 kind=predict ladder=try check=pb_nyomozo
**Nyomozó.** Négy fájlpár, amelyekről azt mondják: „ugyanaz van bennük, mégsem egyeznek”. A `read_bytes` eredményéből írd be az eltérés okát: `"sorvége"`, `"kódolás"`, `"BOM"` vagy `"tartalom"`.

| Pár | Egyik | Másik |
| --- | --- | --- |
| `a` | `b'alma\n'` | `b'alma\r\n'` |
| `b` | `b'k\xc3\xb6rte'` | `b'k\xf6rte'` |
| `c` | `b'nev;ar'` | `b'\xef\xbb\xbfnev;ar'` |
| `d` | `b'alma\n'` | `b'alma \n'` |
:::

```python starter=pb-nyomozo
a = "?"
b = "?"
c = "?"
d = "?"
```

```python solves=pb-nyomozo
a = "sorvége"
b = "kódolás"
c = "BOM"
d = "tartalom"
```

:::hint for=pb-nyomozo level=1
Jelöld meg, melyik bájtok vannak csak az egyikben, és keresd meg őket az előző fogalom utolsó mondatában. Ha egyikre sem illik, a két szöveg valóban különbözik.
:::

:::solution for=pb-nyomozo
A `b` párnál az `ö` az egyikben két bájt (UTF-8), a másikban egy (cp1250).

A `d` a kakukktojás: a szó végi szóköz valódi különbség, nem a tárolás módja. Összehasonlításnál ezt a `strip` tünteti el, ha a feladat szerint nem számít.
:::

## Olvas, számol, ír

A program eddig egyben csinált mindent. Amíg húszsoros, ez rendben van. De hogyan próbálod ki, jól kezeli-e a hibás sort? Fájlt kell készíteni hozzá, lefuttatni, megnyitni az eredményt. Ha a számolás külön függvényben van, elég neki egy lista:

```python id=ex23 level=2
def osszesit(sorok):
    """Csapatonként az összes pont, és a hibás sorok a sorszámukkal."""
    pontok = {}
    hibak = []
    for szam, sor in enumerate(sorok, start=1):
        if not sor.strip():
            continue
        csapat, jel, pont = sor.strip().partition(";")
        if not pont.isdecimal():
            hibak.append(f"{szam}. sor: {sor.strip()}")
            continue
        pontok[csapat] = pontok.get(csapat, 0) + int(pont)
    return pontok, hibak


assert osszesit([]) == ({}, [])
assert osszesit(["piros;3\n", "kék;5\n", "piros;4\n"]) == ({"piros": 7, "kék": 5}, [])
assert osszesit(["\n", "zöld\n"]) == ({}, ["2. sor: zöld"])
print("Rendben")
```

```output for=ex23
Rendben
```

:::explain for=ex23
- L1-2: A függvény nem fájlnevet kap, hanem sorokat. Nem tudja, honnan jönnek.
- L3-4: A két eredmény gyűjtője.
- L5-7: Sorszám és üres sor, ahogy eddig.
- L8-11: A `partition` mindig három darabot ad. Ha nincs pontosvessző, a `pont` üres, és az `isdecimal` erre is hamis.
- L12: Számlálás kulcs szerint.
- L13: Két érték, egy tuple-ben.
- L16-19: Három próba, egyetlen fájl nélkül: üres bemenet, rendes eset, hibás sor.
:::

Miért adhatjuk ugyanennek a függvénynek a megnyitott fájlt is? Mert a `for` mindkettőn ugyanúgy megy végig: a lista is sorokat ad, a fájl is.

```file name=meccsek.txt for=ex24
piros;3
kék;5
zöld
piros;4
```

```python id=ex24 level=3
def osszesit(sorok):
    """Csapatonként az összes pont, és a hibás sorok a sorszámukkal."""
    pontok = {}
    hibak = []
    for szam, sor in enumerate(sorok, start=1):
        if not sor.strip():
            continue
        csapat, jel, pont = sor.strip().partition(";")
        if not pont.isdecimal():
            hibak.append(f"{szam}. sor: {sor.strip()}")
            continue
        pontok[csapat] = pontok.get(csapat, 0) + int(pont)
    return pontok, hibak


with open("meccsek.txt", encoding="utf-8") as f:
    pontok, hibak = osszesit(f)

with open("allas.txt", "w", encoding="utf-8") as f:
    for csapat, pont in sorted(pontok.items(), key=lambda par: (-par[1], par[0])):
        print(f"{csapat}: {pont}", file=f)

print(f"{len(pontok)} csapat, {len(hibak)} hibás sor")
print("\n".join(hibak))
```

```output for=ex24
2 csapat, 1 hibás sor
3. sor: zöld
```

```file name=allas.txt after=ex24
piros: 7
kék: 5
```

:::explain for=ex24
- L1-13: Ugyanaz a függvény, egyetlen betű változás nélkül.
- L16-17: **Olvasás.** A megnyitott fájlt adjuk át sorok helyett.
- L19-21: **Írás.** A jelentés külön fájlba megy, a legtöbb ponttal kezdve.
- L23-24: Rövid visszajelzés a képernyőre: mi készült, és mi maradt ki.
:::

:::concept id=fo-harom
**Milyen problémát old meg?** Ahol olvasás, számítás és írás összekeveredik, ott semmit nem lehet külön kipróbálni, és ha holnap máshonnan jön az adat, az egészet át kell írni.

**Hogyan működik?** Három rész: az **olvasás** megnyitja a fájlt, a **feldolgozás** sorokból eredményt számol, az **írás** elkészíti a kimenetet. A középső se nem nyit meg semmit, se nem ír ki semmit. Ugyanaz a különbség ez, amelyet az [5. fejezetben](chapter:P5) láttál a `return` és a `print` között: amit egy függvény visszaad, azzal bármit lehet kezdeni, amit kiír, azzal már semmit.

**Mire használjuk?** Minden olyan programnál, amely egy fájlból másikat készít. Ezek teszik ki az automatizálás nagy részét.

**Miről ismered fel?** Ha egy próbához fájlt kellene gyártanod, a számítás nincs elég messze a fájltól.

**Mire figyelj?** A feldolgozás a `with` blokkon **belül** fusson, ha a megnyitott fájlt kapja, mert utána az már zárva van.
:::

:::exercise id=pb-kulon objective="o1 o2" kind=program ladder=try check=pb_kulon
**Számolni fájl nélkül.** Írd meg a `leghosszabb(sorok)` függvényt: a leghosszabb sort adja vissza a sorvége jel nélkül, egyezésnél az elsőt, sorok nélkül pedig üres szöveget. Ne nyisson meg fájlt, a főprogram már megteszi.
:::

```file name=vers.txt for=pb-kulon
Reggel van,
a kertben harmat csillog,
és csend.
```

```python starter=pb-kulon
def leghosszabb(sorok):
    return ""


with open("vers.txt", encoding="utf-8") as f:
    print(leghosszabb(f))
```

```python solves=pb-kulon
def leghosszabb(sorok):
    eddigi = ""
    for sor in sorok:
        sor = sor.rstrip("\n")
        if len(sor) > len(eddigi):
            eddigi = sor
    return eddigi


with open("vers.txt", encoding="utf-8") as f:
    print(leghosszabb(f))
```

:::hint for=pb-kulon level=1
Az „eddigi legjobb” minta a [6. fejezetből](chapter:P6): kezdj egy üres szöveggel, és cseréld le, ha hosszabbat találsz. Egyezésnél az első marad; ez `>` vagy `>=`?
:::

:::solution for=pb-kulon
A függvény listával is kipróbálható: `leghosszabb(["a\n", "bbb\n"])`.

A sorvége jelet a mérés **előtt** kell levágni, különben az utolsó, sorvége nélküli sor egy karakterrel rövidebbnek számítana a többinél.
:::

## Két program, mindkettő működik

Egy programról eddig egyetlen dolgot kérdeztél: jó-e az eredménye? Ez marad mindig az első kérdés. De két olyan program között is nagy lehet a különbség, amely ugyanazt a jó eredményt adja. Az egyiket holnap két perc alatt átírod, a másikat fél napig bogarászod.

Egy ügyfélszolgálat minden hívást feljegyez: időpont, szóköz, téma. Melyik témából hány hívás volt?

```file name=hivasok.txt for="exketto exszotar"
09:02 számla
09:15 hiba
09:16 számla
10:40 hiba
11:05 számla
```

Az első program témánként egyszer végigmegy a fájlon:

```python id=exketto level=3
hibak = 0
with open("hivasok.txt", encoding="utf-8") as f:
    for sor in f:
        if sor.rstrip("\n").split(" ", 1)[1] == "hiba":
            hibak += 1

szamlak = 0
with open("hivasok.txt", encoding="utf-8") as f:
    for sor in f:
        if sor.rstrip("\n").split(" ", 1)[1] == "számla":
            szamlak += 1

print("hiba:", hibak)
print("számla:", szamlak)
```

```output for=exketto
hiba: 2
számla: 3
```

:::explain for=exketto
- L1-5: Megszámolja a `hiba` témájú sorokat. A `split` egyetlen vágással két darabot ad, az `[1]` a téma.
- L7-11: Újra megnyitja ugyanazt a fájlt, és a másik témát számolja. A két blokk egy szó és egy változónév kivételével azonos.
- L13-14: Témánként egy kiírás.
:::

A második a [7. fejezet](chapter:P7) számláló mintáját használja:

```python id=exszotar level=3
darab = {}
with open("hivasok.txt", encoding="utf-8") as f:
    for sor in f:
        ido, tema = sor.rstrip("\n").split(" ", 1)
        darab[tema] = darab.get(tema, 0) + 1

for tema in sorted(darab):
    print(f"{tema}: {darab[tema]}")
```

```output for=exszotar
hiba: 2
számla: 3
```

:::explain for=exszotar
- L1: Témánként egy szám, a téma neve a kulcs.
- L2-5: Egyszer megy végig a fájlon. Bármilyen téma jön, a saját számlálója nő.
- L7-8: Annyi sort ír ki, ahány téma előfordult.
:::

A két kimenet betűre ugyanaz. Melyiket választanád? A „nekem ez tetszik” nem érv, és az sem, hogy az egyik rövidebb. Öt kérdésre viszont konkrét választ lehet adni:

| Szempont | Angolul | A kérdés | Hogyan döntöd el? |
| --- | --- | --- | --- |
| **Átlátható** | *readable* | Megérti, aki most látja először? | Mondd el hangosan, soronként. Hol akadsz el? |
| **Karbantartható** | *maintainable* | Ha egy szabály változik, hány helyen kell átírni? | Találj ki egy változást, és számold meg a sorokat. |
| **Bővíthető** | *extensible* | Ha új eset jön, kell-e új kód? | Képzelj el egy új témát, gépet vagy fájlt. |
| **Hatékony** | *efficient* | Végez-e fölösleges munkát, és számít-e ez itt? | Számold meg, hányszor olvassa végig az adatot. |
| **Megbízható** | *reliable* | Van-e bemenet, amelyre **csendben** rosszat ad? | Adj neki váratlan adatot, és nézd meg, szól-e. |

Most te döntesz. Mind az öt kérdésre a két programból keress bizonyítékot, ne megérzésből válassz:

:::compare id=ke-hivasok of="exketto exszotar" names="Témánként egy ciklus | Egy szótár"
Válassz mind az öt sorban. A választásod után jelenik meg, mi mire jutottunk, és miért.

- **Átlátható** egyforma: Az első hosszabb, de csupa olyan elemből áll, amelyet a [4. fejezet](chapter:P4) óta ismersz. A második feleakkora, viszont tudni kell hozzá, mit tesz a `get`. Aki már írt számlálást szótárral, ránézésre felismeri.
- **Karbantartható** B: Tegyük fel, hogy holnaptól pontosvessző választja el a mezőket. Az elsőben két sort kell átírni, a másodikban egyet. Ahol két hely van, ott az egyiket el lehet felejteni.
- **Bővíthető** B: Új témához az első még egy ötsoros blokkot és egy új `print` sort kér. A másodikhoz nem kell hozzányúlni.
- **Hatékony** B: Az első annyiszor olvassa végig a fájlt, ahány téma van. Öt sornál ezt senki nem veszi észre, egy húsz gigabájtos naplónál tíz témával viszont nagyjából tízszer annyit kell várni.
- **Megbízható** B: Írj a `hivasok.txt` végére egy `11:20 szállítás` sort, és futtasd le mindkettőt. Az első nem szól semmiről, csak éppen kevesebb hívást mutat, mint ahány volt.

Itt a szótár nyert, de nem mindig ő nyer. Ha **egyetlen** téma érdekelne, az első program egyik fele volna a jobb: egy számláló egyszerűbb, mint egy szótár, és nincs mit bővíteni rajta. A jó megoldás mindig egy adott feladathoz jó.
:::

:::concept id=fo-minoseg
**Milyen problémát old meg?** Egy program ritkán marad olyan, amilyennek megírták: új fájl, új szabály, új kérés jön. A munka nagyobb része nem az írás, hanem a már működő programok megváltoztatása. A [[kódminőség]] azt jelenti, hogy ez mennyire könnyű, és mennyire biztonságos.

**Hogyan működik?** Három lépésben gondolkodj. *Előbb legyen helyes*: egy szép, de hibás program semmit nem ér. *Aztán menj végig az öt kérdésen*, és mindegyikre bizonyítékkal felelj: sorszámmal, darabszámmal vagy egy bemenettel. *A végén mérlegelj*: egy egyszer futó programnál a bővíthetőség mellékes, egy éjszakánként futónál a megbízhatóság a legfontosabb.

**Mire használjuk?** A saját programod átnézésére, két megoldás közül a választásra, és később mások kódjának véleményezésére.

**Miről ismered fel?** Négy jelnél érdemes megállni: ugyanaz a néhány sor többször szerepel; ugyanaz a szám vagy szöveg több helyre van beírva; egy új esethez új `elif` ág kellene; egy név nem mondja meg, mit tárol. Egyik sem hiba, mindegyik kérdés.

**Mire figyelj?** Olyan változásra ne készülj, amelyet senki nem kért: a „mindenre jó” program hosszabb, nehezebb olvasni, és a felét soha nem használja senki. És működő programot csak úgy alakíts át, hogy utána ellenőrzöd: a régi bemenetekre ugyanazt adja ([16. fejezet](chapter:D2)).
:::

:::exercise id=pb-ket-penztar objective=o7 kind=design ladder=try check=pb_ket_penztar
**Két pénztár.** Egy mozi napi bevételét két program is kiszámolja a `jegyek.txt` alapján, amelynek sorai ilyenek: `diák;2400`. Mindkettő jó eredményt ad.

```python runnable=false
# A program
osszeg = 0
with open("jegyek.txt", encoding="utf-8") as f:
    for sor in f:
        tipus, ar = sor.rstrip("\n").split(";")
        if tipus == "teljes":
            osszeg += int(ar)
        elif tipus == "diák":
            osszeg += int(ar) * 0.5
        elif tipus == "nyugdíjas":
            osszeg += int(ar) * 0.5
print("Bevétel:", round(osszeg), "Ft")
```

```python runnable=false
# B program
SZORZO = {"teljes": 1, "diák": 0.5, "nyugdíjas": 0.5}
osszeg = 0
with open("jegyek.txt", encoding="utf-8") as f:
    for sor in f:
        tipus, ar = sor.rstrip("\n").split(";")
        osszeg += int(ar) * SZORZO[tipus]
print("Bevétel:", round(osszeg), "Ft")
```

Felelj a kérdésekre a kódok alapján, futtatás nélkül.
:::

```python starter=pb-ket-penztar
# Bejön a gyerekjegy, 0.3-as szorzóval. Hány ÚJ sor kell az A programba?
uj_sorok_a = "?"

# És a B programba? (Meglévő sort átírni lehet.)
uj_sorok_b = "?"

# A fájlban már van egy "gyerek;1800" sor, de a programokhoz még senki nem nyúlt.
# Melyik program ír ki emiatt csendben rossz bevételt? "A" vagy "B"
csendben_rossz = "?"

# Milyen hibával áll le a másik? Például "ValueError"
masik_hibaja = "?"

# Melyik olvassa végig kevesebbszer a fájlt? "A", "B" vagy "egyforma"
kevesebb_olvasas = "?"
```

```python solves=pb-ket-penztar
uj_sorok_a = 2
uj_sorok_b = 0
csendben_rossz = "A"
masik_hibaja = "KeyError"
kevesebb_olvasas = "egyforma"
```

:::hint for=pb-ket-penztar level=1
Játszd el a `gyerek;1800` sort mindkét programban. Az A-ban melyik ág fut le, ha egyik feltétel sem igaz? A B-ben mit csinál a szögletes zárójel, ha nincs ilyen kulcs ([7. fejezet](chapter:P7))?
:::

:::solution for=pb-ket-penztar
Az A programba egy `elif` sor és alá egy összeadás kell. A B-ben elég az első sort kiegészíteni: a szabály ott **adat**, nem kód.

A harmadik kérdés a legfontosabb. Az A programban nincs `else`, ezért az ismeretlen típus nyom nélkül kimarad, és a bevétel hihető, de rossz szám lesz. A B `KeyError: 'gyerek'` hibával megáll. Ez kellemetlen, mégis ez a jobb: megmondja, mi hiányzik, és senki nem számol tovább rossz összeggel.

Az utolsónál nincs különbség, mindkettő egyszer olvas. Nem minden szempont dönt minden esetben, és ezt is ki kell tudni mondani.
:::

:::exercise id=pb-raktar objective="o7 o2" kind=modify ladder=try check=pb_raktar
**Jön a harmadik raktár.** A program a `keszlet.txt` alapján raktáranként összeadja a darabszámot. Működik, de csak két raktárt ismer, és januárban nyílik a szegedi. Alakítsd át úgy, hogy se ehhez, se egy későbbi raktárhoz ne kelljen hozzányúlni. A raktárak ábécérendben jelenjenek meg, a végén az összes. A mai fájlra a kimenet maradjon pontosan ugyanaz.
:::

```file name=keszlet.txt for=pb-raktar
Pécs;15
Győr;40
Győr;5
```

```python starter=pb-raktar
gyor = 0
pecs = 0
with open("keszlet.txt", encoding="utf-8") as f:
    for sor in f:
        raktar, darab = sor.rstrip("\n").split(";")
        if raktar == "Győr":
            gyor += int(darab)
        elif raktar == "Pécs":
            pecs += int(darab)
print("Győr:", gyor)
print("Pécs:", pecs)
print("Összesen:", gyor + pecs)
```

```python solves=pb-raktar
keszlet = {}
with open("keszlet.txt", encoding="utf-8") as f:
    for sor in f:
        raktar, darab = sor.rstrip("\n").split(";")
        keszlet[raktar] = keszlet.get(raktar, 0) + int(darab)
for raktar in sorted(keszlet):
    print(f"{raktar}: {keszlet[raktar]}")
print("Összesen:", sum(keszlet.values()))
```

:::hint for=pb-raktar level=1
Jegyezd fel a mostani kimenetet, mielőtt bármit átírsz, mert ehhez kell hasonlítani. Aztán nézd meg, hol szerepel egy raktár neve a kódban: ezeknek a helyére egy szótár kulcsa való.
:::

:::solution for=pb-raktar
A raktárak neve eltűnt a kódból, és átkerült oda, ahol a helye van: az adatba. Ezért nem kell hozzányúlni, ha új raktár nyílik.

A régi program az új raktárnál nemcsak hiányos volna, hanem az `Összesen` sora is rossz lenne, és semmi nem jelezné. Az átalakítás után az első próba a **régi** fájl legyen: ha arra betűre ugyanaz jön, a működés megmaradt. Csak utána jön az új raktár.
:::

## A gyakorlatban

:::practice id=pr-naplok kind=sysadmin
**A napló nem fér el a memóriában.** Egy forgalmas webszerver naplója lehet húsz gigabájt. A `read()` és a `readlines()` az egészet a memóriába töltené. A `for sor in f:` viszont mindig csak egy kis darabot tart bent, ezért ugyanaz a program húsz sorra és húszmillióra is működik. Ezért érdemes a soronkénti feldolgozást alapból így írni, akkor is, ha a próbafájl kicsi. A nagy naplókat az üzemeltetők ráadásul naponta új fájlba váltják (*log rotation*), így a dátum a fájl nevébe kerül, a program pedig mintával választja ki, amit olvas.
:::

A következő program a leggyakoribb hibákat keresi meg egy naplóban. Csak azt tartja meg, amire a végén szüksége van: üzenetenként egy számot.

```file name=naplok/web.log for="ex25"
08:01 HIBA Időtúllépés: db01
08:02 INFO Lekérés rendben
08:02 HIBA Időtúllépés: db01
08:05 HIBA Megtelt a lemez
08:09 HIBA Időtúllépés: db01
```

```python id=ex25 level=3
from collections import Counter
from pathlib import Path

darab = Counter()
with open(Path("naplok") / "web.log", encoding="utf-8") as f:
    for sor in f:
        ido, szint, uzenet = sor.rstrip("\n").split(" ", 2)
        if szint == "HIBA":
            darab[uzenet] += 1

for uzenet, db in darab.most_common(2):
    print(f"{db:>3}x {uzenet}")
```

```output for=ex25
  3x Időtúllépés: db01
  1x Megtelt a lemez
```

:::explain for=ex25
- L1-4: A számláló és az út eszközei, és egy üres számláló.
- L5-6: Soronként olvas, a memóriában mindig csak egy sor van.
- L7: Két vágás, három mező; az üzenetben lehet szóköz.
- L8-9: Csak a hibák számítanak. A `Counter` a hiányzó kulcsot nullának veszi.
- L11-12: A két leggyakoribb, a legtöbbel kezdve.
:::

:::practice id=pr-ejszakai kind=enterprise
**Éjszakai adatátvétel.** Egy partner minden éjjel feltölt egy fájlt, reggelre jelentésnek kell készülnie. Három kérdést érdemes előre tisztázni. Mi történik, ha **nem jött** fájl? A tegnapi jelentés ne látsszon mainak. Mi történik, ha **kétszer** fut a program? A jelentés ne duplázódjon, tehát `"w"`, nem `"a"`. És mi történik, ha **rossz sor** van benne? A jelentés elkészül, de megmondja, hány sor maradt ki. Az eredeti fájlhoz soha nem nyúlunk: vita esetén az a bizonyíték.
:::

:::alternatives id=alt-olvasas
| Módszer | Mit ad? | Mikor jó? | Mikor nem? |
| --- | --- | --- | --- |
| `for sor in f:` | soronként, sorvége jellel | naplóhoz, bármekkora fájlhoz | ha előre és hátra is lépkedni kell |
| `f.readline()` | egy sort | fejléchez, mielőtt a ciklus indul | sok sorhoz, mert a végét neked kell figyelni |
| `f.read()` | a maradékot egyben | ha a sorok nem számítanak | nagy fájlhoz |
| `ut.read_text(…)` | az egészet egyben | kis fájlhoz, teszthez | nagy fájlhoz |
| `ut.read_text(…).splitlines()` | a sorok listáját, jel nélkül | ha többször kell végigmenni rajta | nagy fájlhoz |
| `ut.read_bytes()` | a bájtokat | összehasonlításhoz, nem szöveges fájlhoz | ha szöveggel akarsz dolgozni |
:::

:::misconception id=m-hozzafuz
**Tévhit:** Ha a fájl már létezik, a `"w"` a végére ír. **Valójában:** a megnyitás pillanatában kiüríti. **Miért fontos:** a veszteség akkor is megtörténik, ha a program utána hibával leáll, és nincs figyelmeztetés.
:::

:::misconception id=m-program-mappaja
**Tévhit:** A program a saját mappájában keresi a fájlt. **Valójában:** abban a mappában, ahol **elindították**. **Miért fontos:** a szerkesztőből működő program a terminálból vagy ütemezve elindítva `FileNotFoundError` hibát ad, pedig egy betű sem változott.
:::

:::misconception id=m-write-sor
**Tévhit:** A `write` egy sort ír. **Valójában:** azt a szöveget írja, amit kap, sorvége jel nélkül. **Miért fontos:** hibaüzenet nem jön, csak egyetlen hosszú sor lesz a fájlban, és ezt a következő program veszi észre.
:::

:::misconception id=m-rovidebb
**Tévhit:** Két működő program közül a rövidebb a jobb. **Valójában:** a hossz önmagában nem szempont. Egy sorba zsúfolt program rövid, de nehéz olvasni; tizenkétszer lemásolt blokk hosszú, és azért rossz, mert tizenkét helyen kell javítani. **Miért fontos:** ha a rövidségre törekszel, éppen azokat a sorokat hagyod el, amelyek a váratlan adatra figyelnének.
:::

## Feladatok

:::worked id=mo-belepesek
**A feladat** Egy mappában napi belépési naplók vannak. Kérdés: kinek hány **sikertelen** belépése volt összesen, és hány napon? A válasz egy jelentésfájlba kerüljön, a legtöbb hibával kezdve. A naplókban lehet csonka sor.

**Terv** Írás előtt négy kérdés:

1. *Mi jön be?* Több fájl egy mappából: minta kell, nem név. Egy sor: `08:02 anna sikertelen`, tehát három mező.
2. *Mi megy ki?* Emberenként két szám. A kettő közül a hibák száma számlálás, a napok száma viszont **különböző** napok: egy napon öt hiba is csak egy nap. Különbözők gyűjtésére halmaz való.
3. *Mi lehet rossz?* Csonka sor. Kell a fájl neve és a sorszám is, mert több fájl van.
4. *Mit próbálok ki először?* Egyetlen nap feldolgozását, fájl nélkül.

**Megvalósítás** Egy nap feldolgozása legyen külön függvény, amely sorokat kap. A gyűjtőt paraméterként kapja, mert több nap eredménye kerül bele:

```python id=ex26 level=3
from pathlib import Path


def feldolgoz(sorok, nap, gyujto):
    """A nap hibás belépéseit a gyűjtőhöz adja; a rossz sorok sorszámát adja vissza."""
    rosszak = []
    for szam, sor in enumerate(sorok, start=1):
        mezok = sor.split()
        if not mezok:
            continue
        if len(mezok) != 3:
            rosszak.append(szam)
            continue
        ido, nev, kimenetel = mezok
        if kimenetel == "sikertelen":
            adat = gyujto.setdefault(nev, {"hiba": 0, "napok": set()})
            adat["hiba"] += 1
            adat["napok"].add(nap)
    return rosszak


proba = {}
assert feldolgoz(["08:02 anna sikertelen\n", "\n", "08:05 bela\n"], "h", proba) == [3]
assert proba == {"anna": {"hiba": 1, "napok": {"h"}}}

gyujto = {}
for ut in sorted(Path("belepes").glob("*.log")):
    with open(ut, encoding="utf-8") as f:
        rosszak = feldolgoz(f, ut.stem, gyujto)
    if rosszak:
        print(f"{ut.name}: hibás sorok: {rosszak}")

with open("jelentes.txt", "w", encoding="utf-8") as ki:
    for nev, adat in sorted(gyujto.items(), key=lambda par: (-par[1]["hiba"], par[0])):
        print(f"{nev}: {adat['hiba']} hiba, {len(adat['napok'])} napon", file=ki)
print("Kész:", len(gyujto), "ember")
```

```output for=ex26
02.log: hibás sorok: [2]
Kész: 2 ember
```

```file name=jelentes.txt after=ex26
anna: 3 hiba, 2 napon
bela: 1 hiba, 1 napon
```

**Ellenőrzés** Kézzel számolva: Annának az első napon két hibája van, a másodikon egy, tehát három hiba, két napon. Bélának egy. Csilla csak sikeresen lépett be, ezért nem szerepel, és ez így helyes: a kérdés a sikertelenekről szólt. A csonka sor a `02.log` 2. sora, megnyitva valóban az. Végül futtasd le kétszer egymás után a saját gépeden: a jelentésnek ugyanannak kell maradnia.
:::

```file name=belepes/01.log for=ex26
08:02 anna sikertelen
08:03 anna sikertelen
08:03 anna sikeres
08:10 csilla sikeres
```

```file name=belepes/02.log for=ex26
07:55 bela sikertelen
08:0
08:11 anna sikertelen
```

:::explain for=ex26
- L1: A mintához kell.
- L4-6: A függvény sorokat, egy napnevet és a gyűjtőt kapja. Fájlról nem tud.
- L7-8: Sorszám 1-től, és a `split()` argumentum nélkül minden szóköznél vág, a sorvége jelet is eldobja.
- L9-10: Üres sornál üres a lista.
- L11-13: A csonka sor sorszáma megmarad, a sor kimarad.
- L14-15: Most már biztosan három mező van, és csak a sikertelen érdekes.
- L16-18: Új névnél üres rekord jön létre; a szám nő, a nap a halmazba kerül, ismétlődésnél is csak egyszer.
- L19: A hívó dönt, mit kezd a hibákkal.
- L22-24: Próba fájl nélkül: egy jó, egy üres, egy csonka sor.
- L26-29: Naponta egy fájl, mind ugyanabba a gyűjtőbe.
- L30-31: A fájl neve is kell, mert a 2. sor több fájlban is van.
- L33-35: A jelentés egyben, a legtöbb hibával kezdve, egyezésnél név szerint.
- L36: A képernyőn csak annyi jelenik meg, hogy a program végzett.
:::

:::exercise id=gy-kiadasok objective="o2 o3 o6" kind=program ladder=guided check=gy_kiadasok
**Havi kiadások.** A `marcius.txt` soronként egy tételt tartalmaz: dátum, kategória, összeg, pontosvesszővel elválasztva. Készíts belőle kategóriánkénti jelentést. A lépések:

1. Írd meg a `feldolgoz(sorok)` függvényt. Két értéket adjon vissza: egy kategória → összeg szótárt, és a hibás sorok sorszámának listáját. Üres sor nem hiba. Hibás az a sor, amely nem három mezőből áll, vagy az összege nem egész szám.
2. Próbáld ki két-három `assert` sorral, listával, fájl nélkül.
3. Olvasd be a `marcius.txt` fájlt a függvénnyel.
4. Írd a `jelentes.txt` fájlba kategóriánként egy sort, ábécérendben, így: `étel: 5400 Ft`. Az utolsó sor legyen `Összesen: 17400 Ft`.
5. A képernyőre a hibás sorok kerüljenek: `Hibás sorok: [4, 6]`, vagy ha nincs ilyen: `Minden sor rendben`.
:::

```file name=marcius.txt for="gy-kiadasok gy-tobbhonap"
2027-03-01;étel;4200
2027-03-02;utazás;9500

2027-03-03;étel
2027-03-05;étel;1200
2027-03-06;ruha;sok
2027-03-09;mozi;2500
```

```python starter=gy-kiadasok
# 1. Sorokból eredmény.
def feldolgoz(sorok):
    osszegek = {}
    hibasak = []
    return osszegek, hibasak


# 2. Próbák fájl nélkül.


# 3. Beolvasás.


# 4. Jelentés a jelentes.txt fájlba.


# 5. Visszajelzés a képernyőre.
```

```python solves=gy-kiadasok
def feldolgoz(sorok):
    """Kategóriánként az összeg, és a hibás sorok sorszáma."""
    osszegek = {}
    hibasak = []
    for szam, sor in enumerate(sorok, start=1):
        sor = sor.strip()
        if not sor:
            continue
        mezok = sor.split(";")
        if len(mezok) != 3 or not mezok[2].isdecimal():
            hibasak.append(szam)
            continue
        osszegek[mezok[1]] = osszegek.get(mezok[1], 0) + int(mezok[2])
    return osszegek, hibasak


assert feldolgoz([]) == ({}, [])
assert feldolgoz(["d;a;1\n", "\n", "d;a\n", "d;a;2\n"]) == ({"a": 3}, [3])

with open("marcius.txt", encoding="utf-8") as f:
    osszegek, hibasak = feldolgoz(f)

with open("jelentes.txt", "w", encoding="utf-8") as f:
    for kategoria in sorted(osszegek):
        print(f"{kategoria}: {osszegek[kategoria]} Ft", file=f)
    print(f"Összesen: {sum(osszegek.values())} Ft", file=f)

if hibasak:
    print("Hibás sorok:", hibasak)
else:
    print("Minden sor rendben")
```

:::hint for=gy-kiadasok level=1
A függvény a [10. példa](example:ex9) ciklusa, három mezővel és szótárral. A jelentés a [12. példa](example:ex11) mintája: `print(…, file=f)`.
:::

:::hint for=gy-kiadasok level=2
A feltétel: `len(mezok) != 3 or not mezok[2].isdecimal()`. Az összegzés: `osszegek[k] = osszegek.get(k, 0) + int(…)`. A beolvasásnál a megnyitott fájlt add át: `osszegek, hibasak = feldolgoz(f)`, a `with` blokkon belül.
:::

:::solution for=gy-kiadasok
A sorszám az üres sorokat is számolja, ezért a csonka tétel a 4. sor, nem a 3.

Tipikus hibák: a jelentés `"a"` móddal készül, és második futásra megduplázódik; a `with` blokk után hívott `feldolgoz(f)` hibát ad, mert a fájl már zárva van; vagy a hibás sor kimarad, de erről senki nem értesül.
:::

:::exercise id=gy-osszefuz objective="o3 o4" kind=debug ladder=independent check=gy_osszefuz
**Egy fájlba mindent.** A program a `naplok` mappa napi naplóit fűzné össze egy `osszes.log` fájlba, időrendben, minden sor elé odaírva a napot: `2027-03-01 08:01 INFO Elindult`. Három baj van vele: az eredményben csak az egyik nap szerepel, minden sor után üres sor áll, és olyan szöveg is bekerülhet, amely nem napló. Fogalmazd meg mindegyiknél, melyik sor okozza, és csak utána javíts.
:::

```python starter=gy-osszefuz
from pathlib import Path

for ut in Path("naplok").iterdir():
    with open("osszes.log", "w", encoding="utf-8") as ki:
        with open(ut, encoding="utf-8") as be:
            for sor in be:
                print(ut.stem, sor, file=ki)
```

```python solves=gy-osszefuz
from pathlib import Path

with open("osszes.log", "w", encoding="utf-8") as ki:
    for ut in sorted(Path("naplok").glob("*.log")):
        with open(ut, encoding="utf-8") as be:
            for sor in be:
                print(ut.stem, sor.rstrip("\n"), file=ki)
```

:::hint for=gy-osszefuz level=1
Játszd végig két fájllal: mi történik az `osszes.log` tartalmával, amikor a külső ciklus második köre elkezdődik?
:::

:::hint for=gy-osszefuz level=2
A kimenetet egyszer kell megnyitni, a külső ciklus **előtt**. Az üres sorok oka két sorvége jel: az egyiket a `sor` hozza, a másikat a `print` teszi hozzá. A fájlokat a `glob` szűri, a sorrendet a `sorted` adja.
:::

:::solution for=gy-osszefuz
Az `"a"` mód is eltüntetné az első tünetet, de újabb hibát hozna: a program második futásakor minden sor kétszer szerepelne.

A jó kérdés nem az, hogy melyik móddal múlik el a hiba, hanem hogy hányszor kell megnyitni a fájlt.
:::

:::exercise id=gy-ketlista objective="o1 o2 o5" kind=program ladder=transfer check=gy_ketlista recalls="P7.o5"
**Két névsor.** Egy tábor két listát kapott: a `jelentkezett.txt` az irodától, a `befizetett.txt` egy banki programból jön. Mindkettőben soronként egy név van. Írd ki, ki nem fizetett még, és ki fizetett úgy, hogy nincs a jelentkezők között:

```text
Nem fizetett: Béla, Dóra
Nem jelentkezett: Emil
```

A nevek ábécérendben, vesszővel elválasztva; ha nincs ilyen, a kettőspont után `senki` álljon. Az első próbán a program szerint **Anna sem fizetett**, pedig a szerkesztőben mindkét fájlban ott a neve. A két fájl nem ugyanúgy tárolja a szöveget. Derítsd ki, miben térnek el, és olyan programot írj, amely mindkettőt jól olvassa. Üres sorok lehetnek.
:::

```file name=jelentkezett.txt for=gy-ketlista
Anna
Béla
Csaba

Dóra
```

```file name=befizetett.txt for=gy-ketlista encoding=utf-8-sig newline=crlf
Anna 
Csaba
Emil
```

```python starter=gy-ketlista
```

```python solves=gy-ketlista
def nevek(fajl):
    """A fájlban szereplő nevek halmaza, a tárolás módjától függetlenül."""
    talalt = set()
    with open(fajl, encoding="utf-8-sig") as f:
        for sor in f:
            if sor.strip():
                talalt.add(sor.strip())
    return talalt


def felsorolas(halmaz):
    return ", ".join(sorted(halmaz)) or "senki"


jelentkezett = nevek("jelentkezett.txt")
befizetett = nevek("befizetett.txt")
print("Nem fizetett:", felsorolas(jelentkezett.difference(befizetett)))
print("Nem jelentkezett:", felsorolas(befizetett.difference(jelentkezett)))
```

:::hint for=gy-ketlista level=1
Olvasd be mindkettőt `read_bytes` hívással, és írd ki. Mi van a második fájl legelején, a nevek végén és a sorok végén?
:::

:::hint for=gy-ketlista level=2
Három eltérés van: BOM, `\r\n` és egy szóköz az egyik név után. Az elsőt az `utf-8-sig` kezeli, a másodikat a szöveges olvasás, a harmadikat a `strip`. Ezután két állapotot kell összehasonlítani, ahogy a [7. fejezetben](chapter:P7): a válasz két halmaz különbsége.
:::

:::solution for=gy-ketlista
Az `utf-8-sig` BOM nélküli fájlra is jó, ezért mindkettőt ugyanaz a függvény olvassa. Ha a `strip` előtt az `lstrip("\ufeff")` hívással vágnád le a BOM-ot, az is működne, csak a következő olvasónak nehezebb kitalálni, miért van ott.

A nyomozás sorrendje ennél a feladatnál fontosabb, mint a kód: előbb a bájtok, aztán a magyarázat, és csak utána a javítás.
:::

:::exercise id=gy-tobbhonap objective="o3 o4" kind=modify ladder=independent follows=gy-kiadasok check=gy_tobbhonap
**Megváltozott a kérés: az egész év kell.** A havi kiadások egy `kiadasok` mappában gyűlnek, havonta egy fájlban, például `2027-03.txt`. A `feldolgoz` függvényhez ne nyúlj, a főprogramot alakítsd át:

- a `jelentes.txt` az összes hónap **együttes** kategóriánkénti összegét tartalmazza, a korábbi formában;
- a képernyőn minden hónaphoz egy sor jelenjen meg, időrendben: `2027-02: 5000 Ft`, és ha volt hibás sor: `2027-03: 16200 Ft, hibás sorok: [2]`;
- a mappában más fájl is lehet, például `jegyzet.md`; azt hagyd ki.
:::

```file name=kiadasok/2027-02.txt for=gy-tobbhonap
2027-02-10;étel;3000
2027-02-11;mozi;2000
```

```file name=kiadasok/2027-03.txt for=gy-tobbhonap
2027-03-01;étel;4200
2027-03-02;étel
2027-03-04;utazás;12000
```

```file name=kiadasok/jegyzet.md for=gy-tobbhonap
Áprilistól a mozi is a szórakozás része.
```

```python starter=gy-tobbhonap
def feldolgoz(sorok):
    """Kategóriánként az összeg, és a hibás sorok sorszáma."""
    osszegek = {}
    hibasak = []
    for szam, sor in enumerate(sorok, start=1):
        sor = sor.strip()
        if not sor:
            continue
        mezok = sor.split(";")
        if len(mezok) != 3 or not mezok[2].isdecimal():
            hibasak.append(szam)
            continue
        osszegek[mezok[1]] = osszegek.get(mezok[1], 0) + int(mezok[2])
    return osszegek, hibasak


with open("marcius.txt", encoding="utf-8") as f:
    osszegek, hibasak = feldolgoz(f)

with open("jelentes.txt", "w", encoding="utf-8") as f:
    for kategoria in sorted(osszegek):
        print(f"{kategoria}: {osszegek[kategoria]} Ft", file=f)
    print(f"Összesen: {sum(osszegek.values())} Ft", file=f)
```

```python solves=gy-tobbhonap
from pathlib import Path


def feldolgoz(sorok):
    """Kategóriánként az összeg, és a hibás sorok sorszáma."""
    osszegek = {}
    hibasak = []
    for szam, sor in enumerate(sorok, start=1):
        sor = sor.strip()
        if not sor:
            continue
        mezok = sor.split(";")
        if len(mezok) != 3 or not mezok[2].isdecimal():
            hibasak.append(szam)
            continue
        osszegek[mezok[1]] = osszegek.get(mezok[1], 0) + int(mezok[2])
    return osszegek, hibasak


egyutt = {}
for ut in sorted(Path("kiadasok").glob("*.txt")):
    with open(ut, encoding="utf-8") as f:
        osszegek, hibasak = feldolgoz(f)
    for kategoria, osszeg in osszegek.items():
        egyutt[kategoria] = egyutt.get(kategoria, 0) + osszeg
    sor = f"{ut.stem}: {sum(osszegek.values())} Ft"
    if hibasak:
        sor += f", hibás sorok: {hibasak}"
    print(sor)

with open("jelentes.txt", "w", encoding="utf-8") as f:
    for kategoria in sorted(egyutt):
        print(f"{kategoria}: {egyutt[kategoria]} Ft", file=f)
    print(f"Összesen: {sum(egyutt.values())} Ft", file=f)
```

:::hint for=gy-tobbhonap level=1
Mi az, ami havonta egyszer történik, és mi az, ami az egész évre egyszer? Írd fel két oszlopba, mielőtt a ciklust megírod.
:::

:::hint for=gy-tobbhonap level=2
A ciklus a `sorted(Path("kiadasok").glob("*.txt"))` elemein megy végig. Egy hónap szótárát egy második, a ciklus előtt létrehozott szótárhoz kell hozzáadni; az `update` itt nem jó, mert felülírná a korábbi hónapot.
:::

:::solution for=gy-tobbhonap
Azért ment ilyen könnyen, mert a feldolgozás sorokat kap, nem fájlnevet: egy fájlra és tizenkettőre ugyanaz a függvény jó.

Ha a `feldolgoz` maga nyitotta volna meg a `marcius.txt` fájlt, most azt kellene átírni és újra kipróbálni.
:::

:::exercise id=gy-edzes objective="o6 o1 o2 o3 o4" kind=program ladder=independent check=gy_edzes place=folder start=edzes
**Edzésnapló a saját mappádban.** Eddig a StackLab készítette a fájlokat a programod mellé. Most te dolgozol egy valódi mappával. A kiinduló mappa csak adatot tartalmaz: az `adatok` almappában havonta egy fájlt, soronként `nap;sport;perc` alakban.

Készíts mellé egy `osszesito.py` programot, amely `python osszesito.py` paranccsal indul, és:

- az `adatok` mappa **összes** `.txt` fájlját feldolgozza, akárhány van;
- a `jelentes.txt` fájlba sportonként egy sort ír, a legtöbb perccel kezdve, egyezésnél ábécérendben: `futás: 95 perc`;
- a hibás sorokat a képernyőn jelzi, a fájl nevével és a sorszámmal: `2027-03.txt, 3. sor`;
- másodszor is ugyanazt a jelentést adja, és az adatfájlokhoz nem nyúl.

A számolás legyen külön fájlban, `szamolas.py` néven, egyetlen megnyitás nélkül, és tartozzon hozzá egy `teszt_szamolas.py`, amely fájl nélkül próbálja ki, legalább három esettel. Írás előtt rajzold le: mi melyik fájlban lesz, és mi megy át közöttük.
:::

:::hint for=gy-edzes level=1
Kezdd a `szamolas.py` egyetlen függvényével és a tesztjével; ehhez az adatfájlokra sincs szükség. A sorrend: egy hónap sorai → perc sportonként. A több fájl összeadása és az írás csak ezután jön.
:::

:::hint for=gy-edzes level=2
A függvény legyen `osszesit(sorok)`, két visszatérési értékkel: sport → perc szótár és a hibás sorszámok listája. A főprogram importálja: `from szamolas import osszesit`. A mintát, `sorted(Path("adatok").glob("*.txt"))`, és az összeadást a [4. feladatból](task:gy-tobbhonap) ismered.
:::

:::solution for=gy-edzes
Egy lehetséges felosztás: a `szamolas.py` tudja, mi a jó sor; az `osszesito.py` tudja, hol vannak a fájlok és hogyan néz ki a jelentés; a teszt csak az elsőt ismeri. Ha a napló formája változik, egyetlen fájlhoz kell nyúlni.

Nézd át a sajátodat: másold a mappát máshova, és indítsd el ott is. Ha nem működik, valahol a saját géped egyik útvonala van beírva. Végül tedd verziókezelésbe, ahogy a [15. fejezetben](chapter:O7a) tanultad; a `jelentes.txt` a `.gitignore` fájlba való, mert bármikor újra elkészíthető.
:::

## Ellenőrző kérdések

:::check id=k-sorvege objective=o1
A `nevek.txt` két sora `Anna` és `Béla`. Mit ír ki a `for sor in f: print(len(sor))` ciklus?

- [ ] 4 és 4
  A sorvége jel is a sorhoz tartozik.
- [x] 5 és 5
  Négy betű és egy sorvége jel, ha az utolsó sort is ez zárja.
- [ ] 6 és 6
  Windowson a lemezen két bájt a sorvége, de olvasáskor egyetlen `\n` lesz belőle.
:::

:::solution for=k-sorvege
5 és 5.

Ha a fájl utolsó sora után nincs sorvége jel, az utolsó érték 4 lenne. Ezért ne a hosszból vonj le egyet, hanem vágd le a jelet az `rstrip("\n")` hívással: az mindkét esetben jó.
:::

:::check id=k-masodszor objective=o1
Egy `with` blokkon belül két egyforma `for sor in f:` ciklus van egymás után. Mi történik a másodiknál?

- [ ] Hiba jön, mert a fájl zárva van.
  A blokkon belül még nyitva van.
- [ ] Újra végigmegy a fájlon.
  Az olvasási hely nem ugrik vissza magától.
- [x] Egyszer sem fut le.
  Az első ciklus után a hely a fájl végén áll.
:::

:::solution for=k-masodszor
Egyszer sem fut le, és nem jelez hibát.

Ha kétszer kell, nyisd meg újra, vagy tedd a sorokat listába.
:::

:::check id=k-vagas objective=o2
Mit ad a `"10:02 db01 HIBA Megtelt a lemez".split(" ", 2)` harmadik eleme?

- [ ] `"HIBA"`
  Két vágás három darabot ad, és az utolsóban minden maradék benne van.
- [x] `"HIBA Megtelt a lemez"`
  A második vágás után már nem darabol.
- [ ] `"Megtelt a lemez"`
  Ehhez három vágás kellene.
:::

:::solution for=k-vagas
`"HIBA Megtelt a lemez"`.

A második argumentum a **vágások** számát adja meg, nem a darabokét.
:::

:::check id=k-rossz-sor objective=o2 kind=choose
Egy tízezer soros pénzügyi exportban néhány sorból hiányzik az összeg. Melyik program a legjobb?

- [ ] Az első hibás sornál leáll.
  Egy sor miatt a másik 9999 eredménye sincs meg, és a többi hibás sor sem derül ki.
- [ ] A hibás sort 0 Ft-tal számolja.
  Az összeg hibásan alacsony lesz, és senki nem tudja meg.
- [x] Feldolgozza a jókat, és kiírja a kihagyott sorok számát és sorszámát.
  Van eredmény, és az is látszik, mennyire teljes.
:::

:::solution for=k-rossz-sor
A harmadik.

Van helyzet, ahol az első megoldás a helyes: ha hiányos adatból tilos eredményt adni, például utalásnál. A lényeg, hogy ezt te döntsd el, ne véletlenül alakuljon így.
:::

:::check id=k-w objective=o3
A program `"w"` móddal nyitja meg a tegnapi jelentést, majd az első `write` **előtt** hibával leáll. Mi van a fájlban?

- [ ] A tegnapi jelentés, mert semmit nem írtunk bele.
  A kiürítés nem az íráskor történik.
- [x] Semmi.
  A `"w"` már a megnyitáskor kiüríti.
- [ ] A fájl nem létezik.
  Létezik, csak üres.
:::

:::solution for=k-w
Semmi, a fájl nulla bájtos.

Ezért érdemes az eredményt előbb teljesen kiszámolni, és a kimenetet csak utána megnyitni.
:::

:::check id=k-mod objective=o3 kind=choose
Egy ütemezett program óránként lefut, és minden futásról egy sort kell megőrizni. Melyik mód illik hozzá?

- [ ] `"w"`
  Mindig csak az utolsó futás sora maradna meg.
- [x] `"a"`
  A korábbi sorok maradnak, az új a végére kerül.
- [ ] `"x"`
  A második futás hibával állna le, mert a fájl már létezik.
:::

:::solution for=k-mod
Az `"a"`.

A próba ugyanaz, mint mindig: ha kétszer futtatom, egy vagy két nyoma legyen? Itt kettő.
:::

:::check id=k-attributum objective=o4
Az `ut = Path("naplok/mai.log")` nevű fájl **nem** létezik. Mit ír ki az `if ut.exists: print("megvan")`?

- [ ] Semmit, mert a fájl nem létezik.
  Ehhez meg kellene hívni a metódust, zárójellel.
- [x] `megvan`
  Zárójel nélkül maga a metódus az érték, és az mindig igaznak számít.
- [ ] Hibát ad.
  Szabályos kifejezés, ezért nem jár hibával.
:::

:::solution for=k-attributum
`megvan`.

Attribútumhoz nem kell zárójel (`ut.name`), művelethez igen (`ut.exists()`). Az elfelejtett zárójel itt azért alattomos, mert létező fájlnál jó választ ad.
:::

:::check id=k-minta objective=o4
A mappában ezek vannak: `a1.log`, `a12.log`, `b1.log`, `a1.txt`. Mit ad a `glob("a*.log")`?

- [ ] Csak az `a1.log` fájlt.
  A `*` akárhány karaktert jelent, a pontosan egy karakter jele a `?`.
- [x] Az `a1.log` és az `a12.log` fájlt.
  Az `a` és a `.log` között bármi állhat.
- [ ] Mind a négyet.
  A `b1.log` elejére és az `a1.txt` végére nem illik.
:::

:::solution for=k-minta
Az `a1.log` és az `a12.log` fájlt, de nem biztos, hogy ebben a sorrendben.

A sorrendet a `sorted` adja.
:::

:::check id=k-egyforma objective=o5 kind=choose
Két beállításfájlt egy eszköz minden sorban különbözőnek mutat, a szerkesztőben viszont betűre egyformák. Mivel kezdenéd?

- [ ] Újragépelném az egyiket.
  Lehet, hogy elmúlik, de nem tudod meg, miért volt, és holnap újra előjön.
- [x] Megnézném mindkettő első pár bájtját `read_bytes` hívással.
  Ha minden sor eltér, a `\r\n` és a `\n` különbsége a legvalószínűbb, és ez a bájtokban azonnal látszik.
- [ ] Átalakítanám mindkettőt cp1250 kódolásra.
  Bizonyíték nélkül változtatna az adaton, és új hibát hozhat.
:::

:::solution for=k-egyforma
A bájtokkal.

A „minden sorban” kifejezés a nyom: egyetlen elgépelés egy sort érintene. Ami minden sorban ott van, az a sorvége.
:::

:::check id=k-reszek objective=o6 kind=choose
Egy program beolvas egy naplót, megszámolja benne a hibákat, és jelentést ír. Melyik felosztásnál tudod a számolást fájl nélkül kipróbálni?

- [ ] Egy `szamol(fajlnev)` függvény, amely megnyitja a fájlt és visszaadja a darabszámot.
  A próbához fájlt kellene készíteni.
- [x] Egy `szamol(sorok)` függvény; a megnyitás a főprogramban van.
  Próbánál egy lista is elég, éles futásnál a megnyitott fájl.
- [ ] Egy `szamol(sorok)` függvény, amely a jelentést is kiírja egy fájlba.
  A bemenete jó, de az eredményt egy fájlból kellene visszaolvasni.
:::

:::solution for=k-reszek
A második.

A függvény se nem nyit meg, se nem ír ki semmit: sorokat kap, eredményt ad vissza.
:::

:::check id=k-tizenket objective=o7
Minden hónap bevétele külön fájlban van. Egy program tizenkét egyforma blokkal olvassa be és adja össze őket, az eredménye helyes. Melyik a legerősebb érv az átírása mellett?

- [ ] Túl hosszú.
  A hossz csak jel. Egy hosszú programban is lehet minden sor a helyén.
- [ ] A ciklus gyorsabb volna.
  Ugyanazt a tizenkét fájlt olvasná végig, mindegyiket egyszer.
- [x] Ha változik az összeadás szabálya, tizenkét helyen kell átírni, és egy kimaradhat.
  Ez megszámolható, és a kimaradt helyről nem jönne hibaüzenet.
- [ ] A jó programban vannak függvények.
  Egy eszköz hiánya önmagában nem hiba. Azt kell megmondani, mi romlik el nélküle.
:::

:::solution for=k-tizenket
A tizenkét hely.

Egy érv akkor jó, ha meg lehet mutatni: hány sort kell átírni, melyik bemenetre lesz rossz az eredmény, hányszor olvassa végig a fájlt. A „szebb” és a „modernebb” nem ilyen.
:::

:::check id=k-ketto-kozul objective="o7 o2" kind=choose
Egy éjszakánként futó program árfolyamokkal számol át összegeket. Néha olyan pénznem is jön, amely nincs az árfolyamok szótárában. Két jól működő változat közül választhatsz. Melyiket teszed ki?

- [ ] Az ismeretlen pénznemnél `arfolyam.get(nem, 1)` értékkel számol, így soha nem áll le.
  Ezer jen ezer forintnak látszana, és reggel senki nem tudná, melyik összeg rossz.
- [x] Az ismeretlen pénznemű sort kihagyja, és a jelentés elejére kiírja, hány sor maradt ki, melyik pénznem miatt.
  Az eredmény elkészül, és az is látszik belőle, mennyire teljes.
- [ ] Azt, amelyik rövidebb.
  A hossz nem mond semmit arról, mi történik éjjel egy váratlan adattal.
:::

:::solution for=k-ketto-kozul
Amelyik szól.

A megbízhatóság nem azt jelenti, hogy a program soha nem áll le és soha nem hagy ki semmit. Azt jelenti, hogy ha valami nincs rendben, azt az eredményből meg lehet tudni.
:::

## Vizsgafeladat

:::exam id=v-raktar objective="o1 o2 o3 o4" check=v_raktar
**Raktárkészlet.** A `mozgasok` mappában naponta egy `.txt` fájl keletkezik, benne soronként egy mozgás: `be;csavar;100` vagy `ki;csavar;30`. Írj programot, amely a fájlokat név szerinti sorrendben feldolgozza, és kiszámolja a készletet.

- Hibás a sor, ha nem három mezőből áll, ha az első mező nem `be` vagy `ki`, vagy ha a darabszám nem egész szám. Az üres sor nem hiba.
- Ha egy `ki` mozgás többet vinne el, mint amennyi van, a sor szintén hibás, és a készlet nem változik.
- A `keszlet.txt` fájlba árunként egy sor kerüljön, ábécérendben: `csavar: 70`. Ami elfogyott, az is szerepeljen, 0-val.
- A hibás sorok a `hibak.txt` fájlba kerüljenek, a feldolgozás sorrendjében: `2027-03-01.txt, 3. sor: ki;anya`. Ha nincs hiba, a fájl legyen üres.
- A program ismételt futtatásra ugyanazt az eredményt adja.
:::

```file name=mozgasok/2027-03-01.txt for=v-raktar
be;csavar;100
be;anya;40
ki;anya
ki;csavar;30
```

```file name=mozgasok/2027-03-02.txt for=v-raktar
ki;anya;50

be;anya;20
el;csavar;5
ki;anya;60
```

:::solution for=v-raktar
Az állapot két dolog: a készlet és a hibák listája, mindkettő az összes fájlon átível, ezért a ciklusok előtt jön létre. Egy sor sorsáról négy feltétel dönt, és a sorrendjük számít: a darabszámot csak akkor lehet megnézni, ha van harmadik mező, a készletet csak akkor, ha a darabszám már szám.

```python id=ex27 level=3
from pathlib import Path


def konyvel(sorok, keszlet):
    """A mozgásokat a készletre vezeti; a hibás sorokat (sorszám, sor) párokban adja vissza."""
    hibak = []
    for szam, sor in enumerate(sorok, start=1):
        sor = sor.strip()
        if not sor:
            continue
        mezok = sor.split(";")
        jo = len(mezok) == 3 and mezok[0] in ("be", "ki") and mezok[2].isdecimal()
        if jo and mezok[0] == "ki":
            jo = int(mezok[2]) <= keszlet.get(mezok[1], 0)
        if not jo:
            hibak.append((szam, sor))
            continue
        irany, aru, darab = mezok
        valtozas = int(darab) if irany == "be" else -int(darab)
        keszlet[aru] = keszlet.get(aru, 0) + valtozas
    return hibak


keszlet = {}
hibasorok = []
for ut in sorted(Path("mozgasok").glob("*.txt")):
    with open(ut, encoding="utf-8") as f:
        for szam, sor in konyvel(f, keszlet):
            hibasorok.append(f"{ut.name}, {szam}. sor: {sor}")

with open("keszlet.txt", "w", encoding="utf-8") as f:
    for aru in sorted(keszlet):
        print(f"{aru}: {keszlet[aru]}", file=f)
with open("hibak.txt", "w", encoding="utf-8") as f:
    for sor in hibasorok:
        print(sor, file=f)
print("Kész:", len(keszlet), "áru,", len(hibasorok), "hibás sor")
```

```output for=ex27
Kész: 2 áru, 3 hibás sor
```

```file name=keszlet.txt after=ex27
anya: 0
csavar: 70
```

```file name=hibak.txt after=ex27
2027-03-01.txt, 3. sor: ki;anya
2027-03-02.txt, 1. sor: ki;anya;50
2027-03-02.txt, 4. sor: el;csavar;5
```

Értékelési szempontok:

- több fájl egyetlen közös készletet épít;
- a túl nagy kivitel hibás sor, és nem változtat semmit;
- a hibák helye pontos, az üres sorok beleszámítanak a sorszámba;
- a `hibak.txt` hiba nélkül is létrejön, így a tegnapi hibák nem maradnak ott;
- a könyvelés fájl nélkül is kipróbálható.
:::

```file name=mozgasok/2027-03-01.txt for=ex27
be;csavar;100
be;anya;40
ki;anya
ki;csavar;30
```

```file name=mozgasok/2027-03-02.txt for=ex27
ki;anya;50

be;anya;20
el;csavar;5
ki;anya;60
```

:::explain for=ex27
- L1-5: A függvény a sorokat és a készletet kapja; a készletet helyben módosítja.
- L6-10: Hibagyűjtő, sorszám, üres sor.
- L11: A sorból lista lesz, a mezők száma még bármennyi lehet.
- L12: Három feltétel `and` kapcsolattal; az első hamisnál a többit a Python már nem nézi meg, ezért a `mezok[2]` nem ad hibát.
- L13-14: A kivitelnek még egy feltétele van: legyen elég.
- L15-17: A hibás sor nem változtat a készleten.
- L18-20: Csak itt nyúlunk az adathoz. A kivitel negatív változás.
- L21: A hívó dönt a hibák sorsáról.
- L24-25: A két közös gyűjtő, a fájlok ciklusa előtt.
- L26-29: Minden nap ugyanabba a készletbe könyvel; a hiba mellé a fájl neve is odakerül.
- L31-33: A készlet, ábécérendben.
- L34-36: A hibák. Ha nincs egy sem, a `"w"` miatt akkor is üres fájl jön létre.
- L37: Visszajelzés a képernyőre.
:::

## A saját programod

:::project id=pj-monitor builds_on="P7" thread=monitor check=pj_monitor
**A szervermonitor, 8. változat.** Eddig minden mérést kézzel gépeltél be. Valójában a szerverek maguk küldik az adataikat, és egy naplófájlba gyűlnek. A monitor mostantól ebből dolgozik, fájlba írja a jelentést, és emlékszik a korábbi futásokra.

A `meresek.log` egy sora: időpont, név, szerepkör, lemez mérete és foglalt része (GB), memória mérete és foglalt része (MiB), szóközökkel elválasztva: `2027-03-02T08:00 web01 web 500 365 16384 9830`.

**Mit tudjon a program?**

- Nem kérdez semmit. Beolvassa a `meresek.log` fájlt. Az üres és a `#` jellel kezdődő sorokat átlépi.
- Hibás a sor, ha nem hét mezője van, ha a négy szám valamelyike nem egész, ha egy méret 0, vagy ha a foglalt rész nagyobb a méretnél. Minden hibás sorhoz egy sort ír a képernyőre: `Hibás sor (4): …`, a sorszámmal és a sorral.
- Egy szerverről több mérés is lehet. A fájlban **később álló** számít. A neveket nagybetűsen tárolja.
- A jelentés a `jelentes.txt` fájlba kerül, minden futáskor újra: a táblázat, az összesítés, a szerepkörök, az átlag és a `Teendő` sor, a 7. változat formájában.
- Az `elozmeny.txt` végére minden futás egyetlen sort ír: az utolsó jó mérés időpontját és az összesítést, így: `2027-03-02T08:15 OK: 1, FIGYELEM: 1, KRITIKUS: 1`. A korábbi sorok megmaradnak.
- A képernyőre a hibás sorok után ennyi kerül: `3 szerver, 2 hibás sor`. Ha egyetlen jó mérés sincs, a `jelentes.txt` tartalma `Nincs mérés.`, és az előzmény nem változik.

**Amit te döntesz el:** melyik régi függvény marad változatlan, melyik szűnik meg, és hol lesz a határ az olvasás, a számolás és az írás között. Mielőtt írsz, húzd át a 7. változatban, amire nincs többé szükség; meg fogsz lepődni, mennyi marad.
:::

```file name=meresek.log for=pj-monitor
# időpont név szerepkör lemez foglalt memória foglalt
2027-03-02T08:00 web01 web 500 365 16384 9830
2027-03-02T08:00 db01 adatbázis 1000 860 65536 40000
2027-03-02T08:00 bk01 mentés 2000
2027-03-02T08:05 bk01 mentés 2000 1760 8192 1024

2027-03-02T08:10 web02 web 100 104 8192 4096
2027-03-02T08:15 web01 web 500 420 16384 9900
```

:::hint for=pj-monitor level=1
A 7. változatból az `egesz_bekeres`, a `szerver_bekeres` és a kérdező ciklus szűnik meg. A `rosszabbik`, az `allapot`, a `rangsor`, a `tablazat`, az `osszesites` és a `szerepek` marad, mert ezek már eddig sem kérdeztek és nem írtak ki semmit. Egyetlen új, nagyobb függvény kell: sorokból a megszokott `szerverek` szótár.
:::

:::hint for=pj-monitor level=2
Haladj ebben a sorrendben:

1. `beolvas(sorok)`, amely a szervereket, a hibás sorokat és az utolsó időpontot adja vissza, három `assert` próbával.
2. A jelentés sorai egy listába kerüljenek, és a végén egyszerre írd ki.
3. Az előzmény, `"a"` móddal.

A „később álló számít” szabályhoz nem kell külön vizsgálat: mit tesz az értékadás egy meglévő kulccsal?
:::

:::solution for=pj-monitor
A számoló függvények érintetlenek maradtak, mert a 7. változatban is adatot kaptak és adatot adtak vissza. Ez a jutalma a [5. fejezet](chapter:P5) óta tartó szétválasztásnak.

A `jelentes.txt` a pillanatnyi állapot, ezért `"w"`; az `elozmeny.txt` a múlt, ezért `"a"`. A kimeneteket csak akkor nyitjuk meg, amikor minden kiszámolt adat megvan: ha a feldolgozás elbukik, a tegnapi jelentés megmarad.

Az időpont egyelőre csak szöveg. Hogy két mérés között mennyi idő telt el, azt a [22. fejezet](chapter:D3) után tudod kiszámolni. Ha pedig a `meresek.log` hiányzik, a program most hibával leáll; ezt a [21. fejezetben](chapter:P9) javítod ki.
:::

:::summary
- Megnyitás mindig `with` blokkal és `encoding="utf-8"` megadásával. A blokk végén a fájl biztosan bezárul.
- A sor végén ott a `\n`: olvasáskor vágd le, íráskor tedd hozzá.
- Az olvasási hely csak előre halad. A fájl végén nem hiba jön, hanem üres szöveg.
- `"w"` a megnyitáskor kiürít, `"a"` a végére ír, `"x"` nem írja felül a meglévőt. A döntő kérdés: két futás után egy vagy két nyom legyen?
- Hibás sor: jelezd a sorszámával, és menj tovább. Üres sor nem hiba, de a sorszámba beleszámít.
- `Path`: `/` illeszt össze, `name`, `suffix`, `stem`, `parent` zárójel nélkül, `exists()`, `glob()` zárójellel. A `glob` eredményét rendezd.
- Ha két egyformának látszó fájl eltér, a bájtokat nézd meg: sorvége, kódolás, BOM vagy valódi különbség.
- Olvasás, számolás, írás külön. A számolás sorokat kap, ezért listával is kipróbálható.
- Két működő program közül öt kérdés dönt: átlátható, karbantartható, bővíthető, hatékony, megbízható. Mindegyikre bizonyítékkal felelj, ne ízléssel. A szabály jobb helyen van az adatban, mint tíz `elif` ágban.
- Következik a [21. fejezet](chapter:P9): mit tegyen a program, ha a fájl nincs ott, vagy menet közben történik valami, amire nem számított.
:::
