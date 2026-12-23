---
id: P9
title: "Kivételek és hibakezelés"
title_en: "Exceptions and error handling"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Egy kivételnél megmondod, mely sorok futottak le, hol folytatódik a program, és mi maradt meg abból, ami előtte történt.", competency: debugging, writes: false}
  - {id: o2, text: "Csak azt a kivételt kapod el, amelyre van értelmes válaszod, és a try blokkba csak azt teszed, ami elbukhat.", competency: python}
  - {id: o3, text: "Eldöntöd, melyik szinten kell kezelni egy hibát: ott, ahol keletkezik, soronként, vagy a főprogramban.", competency: python, writes: true}
  - {id: o4, text: "A függvényed a hibás adatot kivétellel és használható üzenettel jelzi, és ezt a próbáid is ellenőrzik.", competency: python}
  - {id: o5, text: "Úgy írsz eredményt, hogy egy sikertelen futás ne tegye tönkre a korábbit.", competency: python}
  - {id: o6, text: "A saját mappádban olyan programot írsz, amely várható bajnál üzenettel és hibát jelző kilépési kóddal áll le, a programozási hibát pedig nem rejti el.", competency: debugging, own_work: true}
terms: [kivétel, kivételkezelő, kivételcsalád, várható baj, programozási hiba, kilépési kód, ideiglenes fájl]
exempt: {}
---

# Kivételek és hibakezelés

A [20. fejezet](chapter:P8) monitora hibátlanul működik, amíg a `meresek.log` a helyén van. Ha egyszer nincs ott, hibaüzenettel leáll. Éjjel kettőkor, felügyelet nélkül, ez azt jelenti, hogy reggel nincs jelentés, és senki nem tudja, miért.

A hiba nem mindig a te tévedésed. Hiányzó fájl, elgépelt szám, megszakadt hálózat: ezek a legjobb programmal is előfordulnak. A kérdés az, hogy **ki tud róluk, és mit tesz**.

A Python erre a **kivételeket** adja. Három dolgot fogsz megtanulni: elkapni egy hibát, amelyre van válaszod; továbbengedni azt, amelyre nincs; és jelezni a sajátodat. A legnehezebb a második. A rosszul elkapott hiba ugyanis nem tűnik el, csak elnémul, és hetekkel később, rossz eredményként kerül elő.

:::prereq chapter=P8
A [20. fejezetből](chapter:P8): a `with open(…)` a blokk végén hiba esetén is bezár; a `"w"` már megnyitáskor kiürít; hiányzó fájlnál `FileNotFoundError` jön; a hibás sort a sorszámával jelezzük.
:::

:::prereq chapter=E1a
A [17. fejezetből](chapter:E1a): a hibaüzenetet alulról felfelé olvassuk. A legalsó sor mondja meg, mi történt, a fölötte lévők a hívások láncát mutatják.
:::

:::prereq chapter=D2
A [16. fejezetből](chapter:D2): az `assert` a tesztben megáll, ha egy állítás nem igaz. A sikeres program kilépési kódja 0.
:::

## Amikor a program megáll

Egy piaci árus az árakat szótárban tartja. A vásárló olyat is kér, ami nincs. Futtatás előtt tippelj: hány sort ír ki a program, mielőtt megáll, és látod-e a körte árát?

```python id=ex1 level=1 expect=error
arak = {"alma": 450, "körte": 620}
for nev in ["alma", "szilva", "körte"]:
    print(nev, arak[nev])
print("Kész")
```

```output for=ex1
KeyError: 'szilva'
```

:::explain for=ex1
- L1: Két ismert ár.
- L2: Három kérés, a középső nincs a szótárban.
- L3: Az almánál kiír egy sort. A szilvánál az `arak[nev]` nem tud értéket adni, ezért itt megáll minden: a körte sora sem készül el.
- L4: Ez sem fut le.
:::

Ilyenkor a Python **kivételt** vált ki (angolul *raise*, „emel”). A [[kivétel]] egy objektum: van típusa (`KeyError`), és van benne valami a hibáról (`'szilva'`). Ha senki nem foglalkozik vele, a program leáll. De foglalkozhatsz vele:

```python id=ex2 level=1
arak = {"alma": 450, "körte": 620}
for nev in ["alma", "szilva", "körte"]:
    try:
        print(nev, arak[nev])
    except KeyError:
        print(nev, "- nincs ára")
print("Kész")
```

```output for=ex2
alma 450
szilva - nincs ára
körte 620
Kész
```

:::explain for=ex2
- L1-2: Ugyanaz a két sor.
- L3-4: A `try` blokkban az van, ami elbukhat. Ha nincs baj, úgy fut, mintha a `try` ott sem lenne.
- L5-6: Ide csak `KeyError` esetén jut el a program. Utána **nem** megy vissza a `try` blokkba.
- L7: A ciklus végigment, a program a végéig eljutott.
:::

A szilvánál a `print(nev, arak[nev])` sorból semmi nem jelent meg, még a név sem. Az értékeket a Python a hívás **előtt** számolja ki, és mivel az egyik nem sikerült, a `print` el sem indult.

:::concept id=fo-try covers="try bi:KeyError"
**Milyen problémát old meg?** Van, amiről csak akkor derül ki, hogy nem megy, amikor megpróbálod. Egy ilyen hiba alapesetben az egész programot leállítja, akkor is, ha csak egyetlen tételt érint.

**Hogyan működik?** A Python elkezdi a `try` blokkot. Ha valamelyik sor kivételt vált ki, a blokk **hátralévő sorai kimaradnak**, és a Python megnézi az `except` ágat, a [[kivételkezelő|kivételkezelőt]]. Ha a megnevezett típus illik a hibára, lefut az ág, és a program utána, a teljes `try` szerkezet **alatt** folytatódik. Ha nem illik, a hiba továbbmegy.

Az `if` **előre** kérdez, a `try` **utólag** értesül. Az `if` ágai közül a feltétel választ, itt viszont a művelet sikere dönt, és erről csak a művelet közben derül ki az igazság.

**Mire használjuk?** Ott, ahol a hiba a program használatának része: hiányzó fájl, hibás sor, nem elérhető szolgáltatás.

**Miről ismered fel?** Meg tudod mondani, mit tegyen a program, ha **ez** a művelet nem sikerül. Ha erre nincs válaszod, nincs mit az `except` ágba írni.

**Mire figyelj?** A `try` nem csinálja vissza, ami már megtörtént. Ha a harmadik sor bukik el, az első kettő hatása megmarad: a változók megváltoztak, a fájlba már írtál.
:::

:::claim id=c-try
Ha a `try` blokkban kivétel keletkezik, a blokk maradék része kimarad; ha a típus illik az `except` után megnevezetthez, az ág lefut, és a program a `try` szerkezet után folytatódik.
:::

Nézd meg lépésenként is, és váltogasd a szöveget. Mielőtt futtatod, mondd ki, mely számok fognak megjelenni:

```python id=ex3 level=1 vary="szoveg:tíz|10|1.5|-3"
szoveg = "tíz"
try:
    print("1. próbálom")
    szam = int(szoveg)
    print("2. sikerült:", szam)
except ValueError:
    print("3. ez nem egész szám")
print("4. megyek tovább")
```

```output for=ex3
1. próbálom
3. ez nem egész szám
4. megyek tovább
```

:::explain for=ex3
- L1: Ezt a szöveget próbáljuk számmá alakítani.
- L2-3: A blokk első sora mindig lefut.
- L4: Itt dől el minden. A `"tíz"` szövegre az `int` `ValueError` kivételt vált ki.
- L5: Csak akkor fut le, ha az előző sor sikerült.
- L6-7: Csak akkor fut le, ha nem sikerült. A 2-es és a 3-as sor ezért soha nem jelenik meg együtt.
- L8: Mindkét úton ide jut a program.
:::

:::exercise id=pb-meddig objective=o1 kind=predict ladder=try check=pb_meddig
**Meddig jutott?** Futtatás nélkül írd be, mi lesz a három változó értéke a program végén.

```python runnable=false
kosar = []
osszeg = 0
hibas = 0
for tetel in ["3", "x", "4"]:
    try:
        kosar.append(tetel)
        osszeg += int(tetel)
    except ValueError:
        hibas += 1
```
:::

```python starter=pb-meddig
kosar = "?"
osszeg = "?"
hibas = "?"
```

```python solves=pb-meddig
kosar = ["3", "x", "4"]
osszeg = 7
hibas = 1
```

:::hint for=pb-meddig level=1
Az `"x"` körében a `try` blokk első sora még hiba nélkül lefut. Mi lett addigra a listával?
:::

:::solution for=pb-meddig
Az `"x"` már a listában van, amikor az `int` elbukik, és a kivétel nem veszi ki onnan. A `kosar` tehát három elemű, az összeg viszont csak a két jó számból áll.

A sorrend dönt: ha előbb alakítasz át, és csak utána teszed be a listába, a hibás tétel ki is marad. Érdemes így írni: előbb az, ami elbukhat, utána az, ami nyomot hagy.
:::

Hibás adatoknál érdemes **mindkét** fajtát számolni: ami sikerült, és ami nem. A kettő összege elárulja, hogy semmi nem tűnt el útközben:

```python id=exmindketto level=1
jo = []
rossz = 0
for szoveg in ["4", "x", "", "6"]:
    try:
        jo.append(int(szoveg))
    except ValueError:
        rossz += 1
    feldolgozva = len(jo) + rossz
print(jo, rossz, feldolgozva)
```

```output for=exmindketto
[4, 6] 2 4
```

:::explain for=exmindketto
- L1-2: Két gyűjtő: a jó számok listája és a hibásak száma.
- L3: Négy szöveg, kettő közülük nem szám.
- L4-5: Belülről kifelé: előbb az `int` fut le. Ha elbukik, az `append` el sem indul, ezért félkész elem nem kerülhet a listába.
- L6-7: Csak a hibás szövegnél fut le.
- L8: Ez már a `try` szerkezet **alatt** áll, ezért minden körben lefut, akár sikerült az átalakítás, akár nem.
- L9: Négy szöveg jött, négyet dolgoztunk fel. Ha a két szám eltérne, valami csendben kimaradt volna.
:::

:::trace id=kt-mindketto for=exmindketto watch="jo, rossz, feldolgozva" line=8 first="[4] | 0 | 1"
Mi van a három változóban minden kör végén? Kód futtatása nélkül töltsd ki. A második és a harmadik körnél állj meg egy pillanatra: melyik sorokon ment végig a program?
:::

### Mit mond a hiba?

Az `as` nevet ad a kivételnek, így megnézheted, és kiírhatod, mi volt a baj:

```python id=ex4 level=1
for szoveg in ["12", "12.5", ""]:
    try:
        print(int(szoveg))
    except ValueError as hiba:
        print(type(hiba).__name__, "->", hiba)
```

```output for=ex4
12
ValueError -> invalid literal for int() with base 10: '12.5'
ValueError -> invalid literal for int() with base 10: ''
```

:::explain for=ex4
- L1: Egy jó és két rossz szöveg.
- L2-3: Az első átmegy rajta.
- L4: A kivétel a `hiba` nevet kapja, de csak ezen az ágon belül használható.
- L5: A `type(hiba).__name__` a típus neve, a `hiba` kiírva pedig az üzenete. Az üzenet idézőjelben mutatja a kapott szöveget, így az üres is látszik.
:::

Egy ilyen sor három dolgot mond el, és kettőt elhallgat. Vedd külön a részeit:

| Rész | Mire felel? | Amit nem tudsz meg belőle |
| --- | --- | --- |
| `ValueError` | milyen **fajta** baj történt | hogy ki tehet róla: az adat vagy a program |
| `invalid literal for int() with base 10:` | melyik **művelet** bukott el | hogy ki hívta, és miért |
| `'12.5'` | pontosan milyen **értéket** kapott | hogy honnan jött ez az érték |

A jobb oldali oszlop a te munkád: ezt a kód olvasásával és kiírásokkal deríted ki.

Az üzenet a programozónak szól, angolul. Aki a programodat használja, annak írj sajátot: **mi** nem sikerült, **melyik** adatnál, és mit tehet. Az eredeti üzenetet mellé teheted.

### Megnézni előbb, vagy megpróbálni?

Eddig az `isdecimal` döntötte el, számmá alakítható-e egy szöveg. A [20. fejezetben](chapter:P8) látszott a baja: a negatív számra is nemet mond. Hasonlítsuk össze a két módszert:

```python id=ex5 level=2
def egesz(szoveg):
    """A szöveg egész számként, vagy None, ha nem az."""
    try:
        return int(szoveg)
    except ValueError:
        return None


for szoveg in ["42", "-5", " 7 ", "3.5", "²", ""]:
    print(repr(szoveg), "isdecimal:", szoveg.isdecimal(), "int:", egesz(szoveg))
```

```output for=ex5
'42' isdecimal: True int: 42
'-5' isdecimal: False int: -5
' 7 ' isdecimal: False int: 7
'3.5' isdecimal: False int: None
'²' isdecimal: False int: None
'' isdecimal: False int: None
```

:::explain for=ex5
- L1-2: A visszatérési érték vagy a szám, vagy `None`.
- L3-4: A `return` a `try` blokkban is azonnal kilép a függvényből, ha az átalakítás sikerült.
- L5-6: Csak sikertelen átalakításnál jut ide.
- L9: Hat szöveg, köztük negatív, szóközös, törtszám, felső index és üres.
- L10: Egymás mellett a két módszer válasza ugyanarra a szövegre.
:::

| | Előbb megnézem (`if`) | Megpróbálom (`try`) |
| --- | --- | --- |
| Átalakítás | újra le kell írnom, mi a jó szám, és könnyű kihagyni valamit | az dönt, aki az átalakítást is végzi |
| Fájl | az `exists()` és az `open` **között** is eltűnhet | nincs közben idő |
| Mikor jó? | ha a feltétel egyszerű, és a hiba gyakori: `if darab > 0:` | ha a művelet maga tudja a legjobban, sikerül-e |

Egyik sem mindig jobb. A szabály: ha a vizsgálat **pontosan** ugyanazt kérdezi, amitől a művelet függ, az `if` a világosabb. Ha csak hasonlót, próbáld meg. Az `int` egyébként többet is elfogad, mint gondolnád: az `"1_000"` nála ezer.

:::exercise id=pb-homero objective="o1 o2" kind=program ladder=try check=pb_homero recalls="P4.o1 P4.o3"
**Addig kérdez, amíg jó.** Kérj be egy hőmérsékletet egész fokban. Lehet negatív is. Ha a válasz nem egész szám, írd ki, hogy `Egész számot kérek.`, és kérdezd meg újra. Ha jó, írd ki így: `Mért érték: -4 fok`.
:::

```python starter=pb-homero
valasz = input("Hány fok van? ")
fok = int(valasz)
print(f"Mért érték: {fok} fok")
```

```python solves=pb-homero
while True:
    try:
        fok = int(input("Hány fok van? "))
        break
    except ValueError:
        print("Egész számot kérek.")
print(f"Mért érték: {fok} fok")
```

:::hint for=pb-homero level=1
A `while True` és a `break` a [4. fejezetből](chapter:P4) ismert. Hova kerüljön a `break`, hogy csak sikeres átalakítás után fusson le?
:::

:::solution for=pb-homero
A `break` a `try` blokkban, az átalakítás **után** áll. Ha az `int` elbukik, a `break` kimarad, az `except` ág kiírja a kérést, és a ciklus újraindul.

Az `isdecimal` itt hibás eredményt adna: a `-4` választ örökké visszadobná.
:::

## Melyik hibát kapd el?

Kezdők első ötlete, hogy ha már van hibakezelés, legyen széles: kapjon el mindent. Nézd meg, mi történik. A programban **elírás** van, keresd meg a kimenet alapján:

```python id=ex6 level=2
arak = {"alma": 450, "körte": 620}
osszeg = 0
for nev in ["alma", "körte"]:
    try:
        osszeg += ar[nev]
    except Exception:
        print(nev, "- nincs ára")
print("Összeg:", osszeg)
```

```output for=ex6
alma - nincs ára
körte - nincs ára
Összeg: 0
```

:::explain for=ex6
- L1-3: Mindkét gyümölcsnek van ára, és mindkettőt kérjük, tehát 1070-nek kellene kijönnie.
- L4-5: A szótár neve `arak`, itt viszont `ar` áll. Ez `NameError`, vagyis programozási hiba.
- L6-7: Az `Exception` majdnem minden kivételre illik, erre is. A kiírt mondat ezért **hazugság**: van ára.
- L8: A végeredmény 0, hibaüzenet nélkül.
:::

Ha az ág `except KeyError:` lett volna, a program az első körben leáll: `NameError: name 'ar' is not defined`, a sor számával. Egy perc alatt javítható. Így viszont egy hibás nulla ment tovább, és valaki az árlistában fogja keresni a bajt.

Ezért érdemes elválasztani a [[várható baj|várható bajt]] a [[programozási hiba|programozási hibától]]:

| | Várható baj | Programozási hiba |
| --- | --- | --- |
| Példa | hiányzó fájl, elgépelt adat, megszakadt kapcsolat | elírt név, rossz sorrend, elfelejtett eset |
| Ki tehet róla? | a külvilág | a program írója |
| Mi a jó válasz? | kezelni: kihagyni, alapértéket adni, szólni | hagyni, hogy leálljon, és **kijavítani** |
| Jellemző típus | `FileNotFoundError`, `ValueError` | `NameError`, `TypeError`, `AttributeError` |

:::concept id=fo-szuk covers="bi:Exception"
**Milyen problémát old meg?** Az `except` ág azt állítja: „tudom, mi történt, és erre ez a jó válasz”. Ha túl sokféle hibát kap el, ez az állítás nem igaz.

**Hogyan működik?** Két dolgot szűkítesz. A **típust**: azt nevezed meg, amelyre számítasz. És a **blokkot**: csak az a sor kerüljön a `try` alá, amelyik elbukhat, a többi elé vagy utána.

**Mire használjuk?** Minden `except` előtt tedd fel a kérdést: milyen konkrét helyzetben jut ide a program? Ha nem tudsz példát mondani, az ág nem kell.

**Miről ismered fel?** A túl széles ág jelei: `except Exception`, üres `except:`, vagy egy húszsoros `try` blokk, amelynek a végén ennyi áll: „Hiba történt”.

**Mire figyelj?** Az `except …: pass` a legveszélyesebb forma: semmi nyoma nem marad annak, hogy valami kimaradt. Ha tényleg nem kell tenni semmit, írd mellé megjegyzésben, miért.
:::

:::exercise id=pb-tipus objective=o1 kind=predict ladder=try check=pb_tipus
**Milyen típusú?** Melyik kivétel keletkezik az egyes soroknál? Írd be a nevét idézőjelben, például `"NameError"`. Ha nem vagy biztos benne, futtasd le a sort, és nézd meg az üzenet elejét.

```text
a)  {"alma": 450}["szilva"]
b)  [10, 20][2]
c)  int("1,5")
d)  "5" + 3
e)  100 / 0
f)  open("nincs_ilyen.txt", encoding="utf-8")
```
:::

```python starter=pb-tipus
a = "?"
b = "?"
c = "?"
d = "?"
e = "?"
f = "?"
```

```python solves=pb-tipus
a = "KeyError"
b = "IndexError"
c = "ValueError"
d = "TypeError"
e = "ZeroDivisionError"
f = "FileNotFoundError"
```

:::hint for=pb-tipus level=1
A `KeyError` szótárra, az `IndexError` listára vonatkozik. A másik pár: `TypeError`, ha a **típus** nem való a művelethez; `ValueError`, ha a típus jó, csak az **érték** nem.
:::

:::solution for=pb-tipus
A c) és a d) különbsége a legfontosabb. Az `int` szöveget kap, tehát a típus rendben van, csak ez a szöveg nem egész szám: `ValueError`. Szöveghez számot adni viszont semmilyen értéknél nem lehet: `TypeError`.

Ebből következik az is, melyiket szokás elkapni. A `ValueError` gyakran a bejövő adat hibája, a `TypeError` szinte mindig a programé.
:::

### Az üzenettől a javításig

Van egy rossz szokás, amely éppen most a legcsábítóbb: jön egy hibaüzenet, és rögtön `try` kerül a sor köré, hogy ne jöjjön többet. Ezzel az üzenetet tünteted el, nem a hibát. Előbb négy kérdésre felelj, ebben a sorrendben:

1. **Mi történt?** Az utolsó sor: a típus és az üzenet.
2. **Hol?** A legalsó olyan hely, amelyet te írtál ([17. fejezet](chapter:E1a)).
3. **Milyen értékkel?** Az üzenet vége gyakran megmondja. Ha nem, írasd ki a sor előtt, `repr` segítségével.
4. **Jó ez az érték?** Ez a kérdés dönti el, mit kell tenni.

Próbáljuk ki egy bolt havi bevételein. Futtasd a programot, és felelj te a négy kérdésre, mielőtt továbbolvasol:

```file name=merleg.txt for="exmerleg exmerlegjo"
január;1200
február;1 150
március;980
```

```python id=exmerleg level=2 expect=error
def bevetel(sor):
    honap, osszeg = sor.rstrip("\n").split(";")
    return int(osszeg)


osszes = 0
with open("merleg.txt", encoding="utf-8") as f:
    for sor in f:
        osszes += bevetel(sor)
print("Összesen:", osszes)
```

```output for=exmerleg
ValueError: invalid literal for int() with base 10: '1 150'
```

:::explain for=exmerleg
- L1-3: Egy sorból a hónap összege. Az átalakítás itt bukik el.
- L6-9: Az összegző ciklus. A második sornál a `bevetel` félbeszakad, és vele a ciklus is.
- L10: Ide már nem jut el, összeg tehát nincs.
:::

*Mi történt?* `ValueError`: az `int` olyan szöveget kapott, amely nem egész szám. *Hol?* A `bevetel` függvény utolsó sorában. *Milyen értékkel?* `'1 150'`, szóközzel a közepén.

*Jó ez az érték?* Itt érdemes megállni. Ember írta, ezres tagolással, és pontosan ezeregyszázötvenet jelent. Az adat tehát **jó**, csak más alakú, mint amire a program számított. Ha az `except ValueError` ágban kihagynád a sort, a februári bevétel eltűnne, és az összeg úgy lenne rossz, hogy közben szépen le van kezelve a hiba.

A negyedik kérdésre háromféle válasz van, és mindegyikhez más teendő tartozik:

| Jó az érték? | Mi a teendő? | Példa |
| --- | --- | --- |
| Jó, csak más alakú | **átalakítani**, mielőtt a művelet megkapja | `1 150`, `12,5`, `" igen "` |
| Nem jó, és kívülről jött | **kezelni**: kihagyni vagy pótolni, és szólni róla | `n/a`, üres mező, hiányzó fájl |
| Nem jó, és a programod állította elő | **javítani** azt a helyet, ahol elromlott | elírt kulcs, eggyel nagyobb index |

A bevételeknél tehát az első sor igaz, és nem is kell `try`:

```python id=exmerlegjo level=2
def bevetel(sor):
    honap, osszeg = sor.rstrip("\n").split(";")
    return int(osszeg.replace(" ", ""))


osszes = 0
with open("merleg.txt", encoding="utf-8") as f:
    for sor in f:
        osszes += bevetel(sor)
print("Összesen:", osszes)
```

```output for=exmerlegjo
Összesen: 3330
```

:::explain for=exmerlegjo
- L1-3: A `replace` minden szóközt kivesz, így az `int` már `"1150"` szöveget kap. A szóköz nélküli számokon ez nem változtat.
- L6-9: A ciklus ugyanaz.
- L10: Most mindhárom hónap benne van.
:::

És ha holnap `n/a` áll valamelyik hónapnál? Akkor a `bevetel` továbbra is `ValueError` hibát ad, és ez így jó: az már a táblázat második sora, külön döntés kell hozzá.

:::exercise id=pb-negy objective="o2 o1" kind=design ladder=try check=pb_negy
**Átalakítani, kezelni vagy javítani?** Öt program állt le. Mindegyiknél ott az üzenet és a sor, amelynél történt. Írd be a teendőt: `"átalakítani"`, `"kezelni"` vagy `"javítani"`.

- **a)** Egy időjárás-program a mérőállomások fájlját olvassa. `ValueError: could not convert string to float: '12,5'`, a sor: `fok = float(mezo)`.
- **b)** Egy program a saját eredményét írná ki. Korábban ezt tette el: `eredmeny["osszeg"] = 40`. Az üzenet: `KeyError: 'osszes'`, a sor: `print(eredmeny["osszes"])`.
- **c)** Egy partner minden éjjel feltölti a `mai.txt` fájlt, általában. `FileNotFoundError: [Errno 2] No such file or directory: 'mai.txt'`.
- **d)** Egy hőmérő `--` jelet ír, ha épp nem tudott mérni. `ValueError: could not convert string to float: '--'`, a sor: `fok = float(mezo)`.
- **e)** Egy program a lista utolsó elemét venné ki. `IndexError: list index out of range`, a sor: `utolso = nevek[len(nevek)]`.
:::

```python starter=pb-negy
a = "?"
b = "?"
c = "?"
d = "?"
e = "?"
```

```python solves=pb-negy
a = "átalakítani"
b = "javítani"
c = "kezelni"
d = "kezelni"
e = "javítani"
```

:::hint for=pb-negy level=1
Mindegyiknél ugyanaz a két kérdés: ki állította elő a rossz értéket, a külvilág vagy a program? És ha a külvilág, el lehet-e belőle olvasni, mit akart mondani?
:::

:::solution for=pb-negy
Az a) és a d) hibatípusa és sora ugyanaz, a teendő mégis más. A `12,5` egy jó mérés tizedesvesszővel, a `--` pedig azt jelenti, hogy nincs mérés. Az üzenet típusa tehát önmagában nem dönt, meg kell nézni az **értéket**.

A b) és az e) esetben hiába várnál jobb adatra: a kulcsot és az indexet a program írta rosszul. Ha itt `except` ágat írnál, a program minden futáskor ugyanúgy hibázna, csak nem mondaná.
:::

### Több ág, más-más válasz

Egy program a riasztási határt egy fájlból veszi. Két különböző dolog mehet rosszul:

```file name=hatar.txt for=ex7
85
```

```file name=rossz.txt for=ex7
nyolcvanöt
```

```python id=ex7 level=2
def hatar(fajl):
    """A fájlban lévő határérték; ha nincs használható, 90."""
    try:
        with open(fajl, encoding="utf-8") as f:
            return int(f.read())
    except FileNotFoundError:
        return 90
    except ValueError:
        print(f"{fajl}: nem egész szám van benne, 90-nel számolok")
        return 90


for fajl in ["hatar.txt", "nincs.txt", "rossz.txt"]:
    print(fajl, "->", hatar(fajl))
```

```output for=ex7
hatar.txt -> 85
nincs.txt -> 90
rossz.txt: nem egész szám van benne, 90-nel számolok
rossz.txt -> 90
```

:::explain for=ex7
- L1-2: A függvény mindig egy számot ad vissza.
- L3-5: A megnyitás és az átalakítás is elbukhat, más-más kivétellel.
- L6-7: A fájl nem kötelező, a hiánya rendben van. Nem kell szólni.
- L8-10: Itt viszont valaki beállított valamit, és nem érvényesül. Erről tudnia kell.
- L13-14: Három eset: jó fájl, hiányzó fájl, rossz tartalom.
:::

Kövesd végig a három hívást:

| Fájl | Melyik művelet bukik el? | Melyik ág fut le? | Mit ad vissza? |
| --- | --- | --- | --- |
| `hatar.txt` | egyik sem | egyik sem, a `return` a `try` blokkból lép ki | 85 |
| `nincs.txt` | az `open` | `FileNotFoundError` | 90 |
| `rossz.txt` | az `int` | `ValueError` | 90, előtte üzenettel |

Az ágakat a Python fentről lefelé nézi, és **az első illő** fut le, legfeljebb egy. Ebben az `elif` láncra hasonlít ([3. fejezet](chapter:P3)). Ha egyik sem illik, például mert a fájl kódolása miatt nem olvasható, akkor úgy megy tovább a hiba, mintha `try` sem lenne. Ha két típusra ugyanaz a válasz, zárójelben fel is sorolhatod őket: `except (KeyError, IndexError):`.

Miért nem ad a függvény a hibás fájlnál is csendben 90-et? Mert a két helyzet mást jelent annak, aki a programot használja. Ha nincs fájl, senki nem állított be semmit. Ha viszont van, és el van írva, akkor valaki azt hiszi, hogy a beállítása érvényes. Az ágakat ezért nem a típusok, hanem a **teendők** szerint érdemes szétválasztani.

### A kivételek családja

Miért illik az `except OSError` a hiányzó fájlra is? Mert a kivételek típusai családot alkotnak. A `FileNotFoundError` egyfajta `OSError`, az pedig egyfajta `Exception`. Egy `except` ág a megnevezett típusra és **minden leszármazottjára** illik.

```text
Exception
├── OSError                  a fájlrendszer és a hálózat hibái
│   ├── FileNotFoundError    nincs ilyen fájl
│   ├── PermissionError      nincs hozzá jogod
│   └── FileExistsError      már van ilyen
├── LookupError
│   ├── KeyError             nincs ilyen kulcs
│   └── IndexError           nincs ennyi elem
├── ValueError               a típus jó, az érték nem
│   └── UnicodeDecodeError   más kódolású fájl
├── TypeError                nem ilyen típus kell
└── NameError                nincs ilyen név
```

*(egyszerűsítés)* A teljes [[kivételcsalád]] ennél jóval nagyobb, de a mindennapokban ezekkel találkozol.

```file name=regi.txt for=ex8 encoding=cp1250
körte
```

```python id=ex8 level=2
for fajl in ["nincs.txt", "regi.txt"]:
    try:
        with open(fajl, encoding="utf-8") as f:
            print(f.read())
    except OSError as hiba:
        print(f"{fajl}: nem nyitható meg ({type(hiba).__name__})")
    except ValueError as hiba:
        print(f"{fajl}: nem UTF-8 szöveg ({type(hiba).__name__})")
```

```output for=ex8
nincs.txt: nem nyitható meg (FileNotFoundError)
regi.txt: nem UTF-8 szöveg (UnicodeDecodeError)
```

:::explain for=ex8
- L1: Az első fájl nincs meg, a második régi, cp1250 kódolású.
- L2-4: A `with` a hiba ellenére is bezárja a már megnyitott fájlt.
- L5-6: A hiányzó fájl kivétele `FileNotFoundError`, de az `OSError` ág is illik rá, mert a családjába tartozik.
- L7-8: A rossz kódolás `UnicodeDecodeError`, és ez egyfajta `ValueError`.
:::

:::claim id=c-csalad
Az `except` ág a megnevezett osztály kivételeire és a belőle származó osztályok kivételeire illik, fordítva nem.
:::

:::claim id=c-unicode
A `UnicodeDecodeError` a `ValueError` egyik fajtája.
:::

:::concept id=fo-csalad covers="bi:OSError bi:FileNotFoundError bi:IndexError bi:ZeroDivisionError"
**Milyen problémát old meg?** Nem kell minden lehetséges fájlhibát külön felsorolnod, ha mindegyikre ugyanaz a válasz.

**Hogyan működik?** A szülő neve a gyerekekre is illik, fordítva nem. Az `except OSError` elkapja a `FileNotFoundError` kivételt, de az `except FileNotFoundError` nem kapja el a `PermissionError` kivételt.

**Mire használjuk?** `FileNotFoundError`: ha csak a hiányzó fájl várható. `OSError`: ha bármilyen megnyitási gondra ugyanazt teszed.

**Miről ismered fel?** Nézd meg, mit jelez a művelet, amelyet hívsz. A dokumentációban a *raises* szót keresd ([13. fejezet](chapter:F7)): „*Raises ValueError if …*”.

**Mire figyelj?** Ha a szülő ága van elöl, a gyereké soha nem fut le. A szűkebb típus kerüljön előre.
:::

Az `elif` láncnál láttad, mi történik, ha a tágabb feltétel kerül előre. Itt ugyanez a helyzet. Tippeld meg, melyik mondat jelenik meg:

```python id=exsorrend level=2
try:
    with open("nincs.txt", encoding="utf-8") as f:
        print(f.read())
except OSError:
    print("Valami gond van a fájllal.")
except FileNotFoundError:
    print("Nincs nincs.txt. Jó mappában vagy?")
```

```output for=exsorrend
Valami gond van a fájllal.
```

:::explain for=exsorrend
- L1-3: A megnyitás `FileNotFoundError` kivétellel elbukik.
- L4-5: A Python itt nézi meg először, illik-e. A `FileNotFoundError` az `OSError` családjába tartozik, ezért igen, és ez az ág lefut.
- L6-7: Ide soha semmilyen hiba nem juthat el, mert ami ide illene, azt a fenti ág már elvitte. A hasznosabb mondatot senki nem fogja látni.
:::

Cseréld meg a két ágat, és futtasd újra. A szabály: **előre a szűkebb típus, a végére a tágabb**.

:::exercise id=pb-tul-szeles objective=o2 kind=debug ladder=try check=pb_tul_szeles
**Minden sor hibás?** A program egy verseny idejeit összesíti, és azt állítja, hogy mind a négy sor rossz. Pedig csak egy az. Szűkítsd a hibakezelést, olvasd el, mi a valódi hiba, és javítsd ki.
:::

```file name=idok.txt for=pb-tul-szeles
61
58
feladta
64
```

```python starter=pb-tul-szeles
legjobb = 1000
rosszak = 0
with open("idok.txt", encoding="utf-8") as f:
    for sor in f:
        try:
            ido = int(sor)
            if ido < legjob:
                legjobb = ido
        except Exception:
            rosszak += 1
print("Legjobb idő:", legjobb)
print("Kihagyott sorok:", rosszak)
```

```python solves=pb-tul-szeles
legjobb = 1000
rosszak = 0
with open("idok.txt", encoding="utf-8") as f:
    for sor in f:
        try:
            ido = int(sor)
        except ValueError:
            rosszak += 1
            continue
        if ido < legjobb:
            legjobb = ido
print("Legjobb idő:", legjobb)
print("Kihagyott sorok:", rosszak)
```

:::hint for=pb-tul-szeles level=1
Írd át az ágat `except ValueError:` formára, és futtasd le. A program most leáll, és megmondja, melyik sorban mi a baj.
:::

:::solution for=pb-tul-szeles
A `legjob` elírás `NameError` kivételt váltott ki, minden jó sornál. A széles ág ezt is „rossz sornak” számolta.

A javított program a `try` blokkot is leszűkíti: csak az átalakítás van benne. Így akkor sem tévesztene meg, ha az összehasonlításban lenne újabb hiba.
:::

## A hiba felfelé megy

Mi történik, ha a hiba egy függvény belsejében keletkezik, és ott senki nem kapja el? A függvény félbeszakad, és a kivétel megjelenik ott, **ahonnan hívták**. Ha ott sincs `try`, a hívó is félbeszakad, és így tovább, egészen a főprogramig. A [17. fejezetben](chapter:E1a) olvasott hibaüzenet pontosan ezt az utat írja le.

```python id=ex9 level=2
def ar(sor):
    nev, szoveg = sor.split(";")
    return int(szoveg)


def osszeg(sorok):
    teljes = 0
    for sor in sorok:
        teljes += ar(sor)
    return teljes


for sorok in [["alma;450", "körte;620"], ["alma;450", "szilva"], ["alma;sok"]]:
    try:
        print("Összeg:", osszeg(sorok))
    except ValueError as hiba:
        print("Nem számolható:", hiba)
```

```output for=ex9
Összeg: 1070
Nem számolható: not enough values to unpack (expected 2, got 1)
Nem számolható: invalid literal for int() with base 10: 'sok'
```

:::explain for=ex9
- L1-3: Két helyen is elbukhat: ha nincs két mező, és ha az ár nem szám. Mindkettő `ValueError`.
- L6-10: Itt nincs `try`. Ha az `ar` elbukik, ez a függvény is félbeszakad, a `return` nem fut le.
- L13: Egy jó és két rossz lista.
- L14-15: A kivétel két hívással lejjebb keletkezett, és itt áll meg.
- L16-17: Egy hibás sor miatt az egész lista összege elveszett. Lehet, hogy ez a jó, lehet, hogy nem.
:::

Az utolsó mondat a lényeg. Ugyanazt a hibát több helyen is el lehet kapni, és mindegyik **más viselkedést** ad. Az ábrán te döntesz arról, mi romlik el, és hol legyen `try`:

:::viz id=v-felfele kind=excclimb
```json
{"title": "Meddig jut a hiba?", "goals": [
 {"text": "A rossz sor maradjon ki, a többi viszont összeadódjon.", "met": "row"},
 {"text": "Hiányzó fájlnál a program írjon üzenetet, és jusson el a végéig.", "met": "file"},
 {"text": "Rejts el egy elírást: legyen a programban hiba úgy, hogy hibaüzenet nem jön.", "met": "hidden"},
 {"text": "Találj olyan beállítást, amely a hiányzó fájlt és a rossz sort is kezeli, de az elírást nem rejti el.", "met": "honest"}]}
```
A felső gombokkal azt választod ki, mi romlik el, a három listával azt, hol és mit kap el a program. A harmadik feladat a rossz példa: jegyezd meg, mit látna ilyenkor az, aki a programot használja.
:::

:::concept id=fo-szint
**Milyen problémát old meg?** Aki észreveszi a hibát, gyakran nem az, aki tudja, mit kell tenni. Az `ar` függvény tudja, hogy a sor rossz, de azt nem, hogy ez egy próbafájl vagy a havi könyvelés.

**Hogyan működik?** A `return` egy szintet lép vissza, a hívóhoz. A kivétel addig megy felfelé, amíg valaki válaszol rá. Három szokásos hely: az **átalakításnál** (alapérték kerül a helyére), a **ciklusban** (ez a tétel kimarad, a többi megy), és a **főprogramban** (az egész feladat nem végezhető el, üzenet).

**Mire használjuk?** Kérdezd meg: ha ez elromlik, **mekkora darab** nélkül van még értelme az eredménynek? Egy érték nélkül? Egy sor nélkül? Vagy semmi nélkül? A `try` ekkora darabot vegyen körül.

**Miről ismered fel?** Ha az `except` ágba nem tudsz értelmes sort írni, túl mélyen vagy: engedd tovább, a hívó többet tud.

**Mire figyelj?** Ne írj ugyanarra a hibára minden szinten `try` blokkot. Az első elkapja, a többi pedig soha nem fut le, de az olvasó azt hiszi, hogy számít.
:::

:::exercise id=pb-szint objective=o3 kind=modify ladder=try check=pb_szint
**Egy rossz sor ne vigye el az egészet.** A program a `leltar.txt` darabszámait adja össze, és működik, de egyetlen hibás sornál az egész leltárt eldobja. Az új kérés: a hibás sor maradjon ki, `Kihagyva: csavar;?` formában jelenjen meg, a többi pedig számítson bele az összegbe. Hiányzó fájlnál a mostani viselkedés maradjon.
:::

```file name=leltar.txt for=pb-szint
anya;40
csavar;?
alátét;15
```

```python starter=pb-szint
def darab(sor):
    nev, szoveg = sor.split(";")
    return int(szoveg)


try:
    osszes = 0
    with open("leltar.txt", encoding="utf-8") as f:
        for sor in f:
            osszes += darab(sor)
    print("Összesen:", osszes)
except ValueError:
    print("A leltár hibás.")
except FileNotFoundError:
    print("Nincs leltar.txt.")
```

```python solves=pb-szint
def darab(sor):
    nev, szoveg = sor.split(";")
    return int(szoveg)


try:
    osszes = 0
    with open("leltar.txt", encoding="utf-8") as f:
        for sor in f:
            try:
                osszes += darab(sor)
            except ValueError:
                print("Kihagyva:", sor.strip())
    print("Összesen:", osszes)
except FileNotFoundError:
    print("Nincs leltar.txt.")
```

:::hint for=pb-szint level=1
Mekkora darab maradjon ki? Egyetlen sor. A `ValueError` ágnak tehát a cikluson **belül** a helye, a hiányzó fájlénak viszont továbbra is kívül.
:::

:::solution for=pb-szint
A `darab` függvény nem változott: ő csak jelzi a bajt. Az változott, hogy ki válaszol rá.

A két ág más-más szinten van, mert más-más darabot érint. Hiányzó fájlnál nincs miből összeget számolni, rossz sornál a többiből igen.
:::

## Te is szólhatsz: raise

Eddig a Python jelezte a bajt. A saját függvényeid is megtehetik. Miért kellene? Nézd meg, mit ad egy függvény, amely mindent elfogad:

```python id=ex10 level=2
def szazalek(resz, egesz):
    return resz / egesz * 100


print(szazalek(50, 200))
print(szazalek(300, 200))
print(szazalek(-5, 200))
```

```output for=ex10
25.0
150.0
-2.5
```

:::explain for=ex10
- L1-2: Csak oszt és szoroz, nem néz meg semmit.
- L5-7: Az első rendes eset. A másik kettő nem az: egy lemez nem lehet 150 vagy −2,5 százalékig tele. Az eredmény mégis számnak látszik, és továbbmegy a jelentésbe.
:::

A függvény tudja, milyen adattal van értelme a dolgának. Ha nem olyat kap, a `raise` utasítással megáll, és megmondja, miért:

```python id=ex11 level=2
def szazalek(resz, egesz):
    """Hány százaléka a rész az egésznek. 0 <= rész <= egész, egész > 0."""
    if egesz <= 0:
        raise ValueError(f"az egész legyen pozitív, ez jött: {egesz}")
    if not 0 <= resz <= egesz:
        raise ValueError(f"a rész 0 és {egesz} közé essen, ez jött: {resz}")
    return resz / egesz * 100


for resz, egesz in [(50, 200), (5, 0), (300, 200)]:
    try:
        print(f"{szazalek(resz, egesz):.1f}%")
    except ValueError as hiba:
        print("Hibás adat:", hiba)
```

```output for=ex11
25.0%
Hibás adat: az egész legyen pozitív, ez jött: 0
Hibás adat: a rész 0 és 200 közé essen, ez jött: 300
```

:::explain for=ex11
- L1-2: A leírásban is benne van, mit vár a függvény.
- L3-4: Az első feltétel az osztást is megvédi a nullától. Az üzenet a szabályt **és** a kapott értéket is tartalmazza.
- L5-6: A második szabály. A `raise` után a függvény azonnal véget ér, mint a `return` után, csak nem értéket ad, hanem kivételt.
- L7: Ide már csak jó adattal jut el.
- L10: Egy jó és két rossz eset.
- L11-12: Sikeres hívásnál a kiszámolt érték jelenik meg.
- L13-14: A hívó dönti el, mi történjen. Itt kiírja a függvény üzenetét.
:::

Melyik típust váltsd ki? Ha az érték nem jó, `ValueError`; ha egyáltalán nem ilyen típus kell, `TypeError`. A kettővel az esetek nagy részét lefeded.

:::concept id=fo-raise covers="raise bi:ValueError"
**Milyen problémát old meg?** Egy rossz adat minél messzebb jut, annál nehezebb megtalálni, honnan jött. A `raise` a **belépésnél** állítja meg.

**Hogyan működik?** A `raise ValueError("üzenet")` kivételt vált ki azon a ponton. Innen minden ugyanúgy megy, mint a Python saját hibáinál: a függvény félbeszakad, a kivétel felfelé indul. A `print` csak a képernyőnek szól, a `return` a hívónak ad egy értéket, a `raise` pedig olyan jelzés a hívónak, amelyet nem lehet véletlenül figyelmen kívül hagyni.

**Mire használjuk?** Olyan függvényeknél, amelyek ígérnek valamit („százalékot adok”), és ezt nem minden bemenetre tudják teljesíteni.

**Miről ismered fel?** Le tudod írni a függvényed szabályát („pozitív”, „három mező”), és a megszegésekor az eredmény értelmetlen lenne.

**Mire figyelj?** Az üzenetbe kerüljön bele a **kapott érték**. A „hibás adat” semmit nem mond; a „0 és 200 közé essen, ez jött: 300” után rögtön tudni, mit kell keresni.
:::

:::exercise id=pb-kedvezmeny objective=o4 kind=program ladder=try check=pb_kedvezmeny
**Lehetetlen kedvezmény.** Írd meg a `kedvezmenyes(ar, szazalek)` függvényt: a kedvezménnyel csökkentett árat adja vissza. Az ár nem lehet negatív, a kedvezmény 0 és 100 közé eshet, a két határ is jó. Rossz adatnál váltson ki `ValueError` kivételt, és az üzenetben szerepeljen a rossz érték.
:::

```python starter=pb-kedvezmeny
def kedvezmenyes(ar, szazalek):
    return ar * (100 - szazalek) / 100


print(kedvezmenyes(2000, 25))
```

```python solves=pb-kedvezmeny
def kedvezmenyes(ar, szazalek):
    """A csökkentett ár. ar >= 0, szazalek 0 és 100 között."""
    if ar < 0:
        raise ValueError(f"az ár nem lehet negatív, ez jött: {ar}")
    if not 0 <= szazalek <= 100:
        raise ValueError(f"a kedvezmény 0 és 100 közé essen, ez jött: {szazalek}")
    return ar * (100 - szazalek) / 100


print(kedvezmenyes(2000, 25))
```

:::hint for=pb-kedvezmeny level=1
Két szabály, két `if … : raise …`, mindkettő a `return` előtt. A határokat próbáld ki külön: 0 és 100 még jó.
:::

:::solution for=pb-kedvezmeny
A szabályok a függvény elején állnak, egymás alatt. Aki olvassa, két sorból látja, mit fogad el.

Miért nem elég kiírni a hibát? A `print` után a függvény tovább számolna, és egy 120%-os kedvezménynél negatív árat adna vissza. A hívó program a képernyőt nem látja, a kivételt viszont nem tudja nem észrevenni.
:::

### None vagy kivétel?

A [6. példa](example:ex5) függvénye `None` értéket adott, ha nem sikerült az átalakítás. Mi a különbség? A `None` értéket **el lehet felejteni** megnézni. A következő program két ár összegét kéri. Futtasd, és nézd meg, kiderül-e az üzenetből, melyik áru hiányzik:

```python id=ex12 level=2 expect=error
arak = {"alma": 450, "körte": 620}


def ar(nev):
    """Az áru ára, vagy None, ha nincs ilyen."""
    return arak.get(nev)


print("Fizetendő:", ar("alma") + ar("szilva"))
```

```output for=ex12
TypeError: unsupported operand type(s) for +: 'int' and 'NoneType'
```

:::explain for=ex12
- L1: A szilva hiányzik.
- L4-6: A `get` a hiányzó kulcsra `None` értéket ad, és a függvény ezt adja tovább.
- L9: A hiba itt jön elő, az összeadásnál. Az üzenet nem mondja meg, melyik áru hiányzott, csak annyit, hogy `None` nem adható a számhoz.
:::

| | `return None` | `raise` |
| --- | --- | --- |
| Mit jelent? | „nincs ilyen”, és ez rendes válasz | „nem tudom teljesíteni, amit ígértem” |
| Ha a hívó elfelejti kezelni | a program rossz értékkel megy tovább | a program megáll, a pontos okkal |
| Példa | keresés: van-e ilyen nevű vendég? | átalakítás, számítás, mentés |

:::exercise id=pb-none objective=o4 kind=program ladder=try check=pb_none
**Ne menjen tovább.** Írd meg a `mezok(sor)` függvényt. Egy `nap;óra;perc` alakú sorból tuple-t ad vissza: a nap szöveg, az óra és a perc egész szám. Rossz adatnál `ValueError` keletkezzen, soha ne `None`:

- ha nem három mező van;
- ha az óra vagy a perc nem egész szám;
- ha az óra nem 0 és 23, vagy a perc nem 0 és 59 közötti.

Gondold végig, melyikről szól magától a Python, és melyikhez kell `raise`.
:::

```python starter=pb-none
def mezok(sor):
    return None


print(mezok("hétfő;8;05"))
```

```python solves=pb-none
def mezok(sor):
    """(nap, óra, perc) egy sorból; rossz sornál ValueError."""
    nap, ora, perc = sor.strip().split(";")
    ora, perc = int(ora), int(perc)
    if not 0 <= ora <= 23 or not 0 <= perc <= 59:
        raise ValueError(f"nincs ilyen időpont: {ora}:{perc}")
    return nap, ora, perc


print(mezok("hétfő;8;05"))
```

:::hint for=pb-none level=1
Próbáld ki külön: `a, b, c = "x;1".split(";")`, és `int("nyolc")`. Mindkettő kivételt vált ki. Melyik típust?
:::

:::solution for=pb-none
A kicsomagolás és az `int` is `ValueError` kivételt vált ki, ezért az első két szabályhoz nem kell semmit írni. A harmadikról a Python nem tud: a 25 rendes egész szám, csak óraként értelmetlen.

Nem kell mindent `if` vizsgálatokkal körbevenni. Az a kérdés, hogy a hívó megkapja-e a jelzést.
:::

### Más típus kell

Az `isinstance(érték, típus)` megmondja, adott típusú-e egy érték. Ott hasznos, ahol a rossz típus **nem** okozna hibát, csak rossz eredményt:

```python id=ex13 level=2
def atlag(szamok):
    """Számok listájának átlaga."""
    if isinstance(szamok, str):
        raise TypeError(f"számok listája kell, nem szöveg: {repr(szamok)}")
    if not szamok:
        raise ValueError("üres listának nincs átlaga")
    return sum(szamok) / len(szamok)


for adat in [[3, 4], [], "34"]:
    try:
        print(atlag(adat))
    except (TypeError, ValueError) as hiba:
        print(f"{type(hiba).__name__}: {hiba}")
```

```output for=ex13
3.5
ValueError: üres listának nincs átlaga
TypeError: számok listája kell, nem szöveg: '34'
```

:::explain for=ex13
- L1-2: Bármilyen sorozattal működne.
- L3-4: A szöveg is sorozat: hossza van, végig lehet menni rajta. Ezért itt külön szólunk.
- L5-6: Az üres lista `ZeroDivisionError` hibát adna. Az a típus az osztásról beszél, a miénk az okról.
- L7: Ide csak nem üres sorozat jut.
- L10: Jó lista, üres lista, szöveg.
- L11-12: A jó esetben az átlag jelenik meg.
- L13-14: Két típus, ugyanaz a válasz: a zárójel kötelező.
:::

:::concept id=fo-tipus covers="bi:isinstance bi:TypeError"
**Milyen problémát old meg?** Egy függvény olyat is kaphat, amilyenre nem készült, és ettől nem mindig áll meg.

**Hogyan működik?** Az `isinstance(x, str)` igaz, ha az `x` szöveg. Több típust is megadhatsz: `isinstance(x, (int, float))`. A családot is ismeri, akár az `except`.

**Mire használjuk?** Ritkán. Főleg ott, ahol a szöveg és a lista összetéveszthető, vagy ahol kívülről jövő adat típusa bizonytalan, például a JSON-nál a [23. fejezetben](chapter:P10).

**Miről ismered fel?** Rossz típussal a függvény nem hibát ad, hanem csendben rossz eredményt.

**Mire figyelj?** Ne vizsgáld minden paraméter típusát. Ha a művelet úgyis hibát ad, az is elég jelzés. Meglepetés: az `isinstance(True, int)` igaz, mert a `bool` az egész számok közé tartozik.
:::

### Többet tudsz, mint aki szólt

Az `int` csak a szöveget látja, azt nem tudja, melyik sorból jött. Aki a sorokat olvassa, ezt hozzáteheti: elkapja a kivételt, és egy beszédesebbet vált ki helyette. Futtasd, és válaszd ketté az üzenetet: melyik részét írta a `beolvas`, és melyiket az `int`?

```python id=ex14 level=2 expect=error
def beolvas(sorok):
    """Név -> pont szótár; hibás sornál ValueError, a sorszámmal."""
    pontok = {}
    for szam, sor in enumerate(sorok, start=1):
        try:
            nev, pont = sor.split(";")
            pontok[nev] = int(pont)
        except ValueError as hiba:
            raise ValueError(f"{szam}. sor ({repr(sor)}): {hiba}") from hiba
    return pontok


print(beolvas(["Anna;12", "Béla;9"]))
print(beolvas(["Anna;12", "Béla;kilenc"]))
```

```output for=ex14
ValueError: 2. sor ('Béla;kilenc'): invalid literal for int() with base 10: 'kilenc'
```

:::explain for=ex14
- L1-2: A leírásból kiderül, hogy a függvény nem hagy ki sort, hanem megáll.
- L3-4: A sorszám innen lesz meg.
- L5-7: Két művelet, amely `ValueError` kivételt adhat.
- L8-9: Új kivétel, a hiba helyével együtt. A `from hiba` megőrzi az eredetit is, így a teljes hibaüzenetben mindkettő látszik.
- L10: Ez csak akkor fut le, ha minden sor jó volt.
- L13: Az első hívás rendben megy.
- L14: A második megáll. A sorszámot és az idézett sort a `beolvas` írta az üzenetbe, a kettőspont utáni angol mondat az `int` eredeti panasza.
:::

A példa alatt csak az üzenet utolsó sora látszik. A terminálban ennél több jelenik meg, és elsőre ijesztő, mert **két** visszakövetés áll egymás alatt:

```terminal id=tketto level=2 files="pontok.py=ex14"
> python pontok.py
{'Anna': 12, 'Béla': 9}
Traceback (most recent call last):
  File "…\tanulas\pontok.py", line 7, in beolvas
    pontok[nev] = int(pont)
                  ^^^^^^^^^
ValueError: invalid literal for int() with base 10: 'kilenc'

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "…\tanulas\pontok.py", line 14, in <module>
    print(beolvas(["Anna;12", "Béla;kilenc"]))
          ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "…\tanulas\pontok.py", line 9, in beolvas
    raise ValueError(f"{szam}. sor ({repr(sor)}): {hiba}") from hiba
ValueError: 2. sor ('Béla;kilenc'): invalid literal for int() with base 10: 'kilenc'
```

:::explain for=tketto
- L1: Az első sor még az első hívás eredménye. Utána jön a két visszakövetés, közöttük egy angol mondattal.
:::

Olvasd ezt is alulról felfelé. **Alul** a te kivételed áll, a sorszámmal: innen tudod, melyik adatot keresd. **Fölötte** az eredeti, az `int` hibája: innen tudod, mi volt a baj vele. A kettőt összekötő mondat azt mondja, hogy a felső volt az alsónak a közvetlen oka. Ezt a `from hiba` írta oda.

Van egy hasonló mondat, amely egészen mást jelent, ezért érdemes megkülönböztetni őket:

| A két visszakövetés között ez áll | Mit jelent? |
| --- | --- |
| *The above exception was the direct cause of the following exception* | szándékos: valaki `from` segítségével beszédesebb hibára cserélte |
| *During handling of the above exception, another exception occurred* | az `except` ág futása **közben** jött egy új hiba; gyakran elírás van az ágban, amelyet addig senki nem próbált ki |

A második esetnél az alsó hibát javítsd ki először, és csak utána foglalkozz a felsővel.

Mikor érdemes átcsomagolni egy kivételt? Ha hozzá tudsz tenni valamit, amit az eredeti nem tudott: a sor számát, a fájl nevét, a szerver nevét. Ha nincs mit hozzátenni, engedd tovább változatlanul. Ha pedig csak meg akarod nézni, és ugyanazt továbbküldeni, elég egy üres `raise` az ágban, adat nélkül.

### Hogyan próbálod ki, hogy szól-e?

A függvényed ígér valamit a rossz adatra is: szólni fog. Ezt ugyanúgy ki kell próbálni, mint a jó eredményt, különben egy átalakítás után észrevétlenül elveszhet.

Az `assert` azonban azt nézi, igaz-e valami ([16. fejezet](chapter:D2)). Ha ezt írod: `assert szazalek(300, 200)`, a függvény kivételt vált ki, és a tesztfájl megáll, mielőtt az `assert` bármit megnézhetne. Pont a **jó** működés állítaná le a tesztet. Kell tehát egy kis segédfüggvény, amely a kivételből igaz értéket csinál:

```python id=ex15 level=2
def szazalek(resz, egesz):
    if egesz <= 0:
        raise ValueError(f"az egész legyen pozitív, ez jött: {egesz}")
    if not 0 <= resz <= egesz:
        raise ValueError(f"a rész 0 és {egesz} közé essen, ez jött: {resz}")
    return resz / egesz * 100


def szol(resz, egesz):
    """Igaz, ha a szazalek erre az adatra ValueError kivételt ad."""
    try:
        szazalek(resz, egesz)
    except ValueError:
        return True
    return False


assert szazalek(0, 200) == 0
assert szazalek(200, 200) == 100
assert szol(201, 200)
assert szol(-1, 200)
assert szol(0, 0)
print("Rendben")
```

```output for=ex15
Rendben
```

:::explain for=ex15
- L1-6: A vizsgált függvény, változatlanul.
- L9-10: A segéd egyetlen kérdésre felel: szólt-e?
- L11-12: Az eredmény itt nem érdekes, csak az, hogy eljut-e a következő sorig.
- L13-14: A várt típus jött. Más kivételt nem kapunk el, az a tesztet is megállítja, és ez így jó.
- L15: Ide akkor jut, ha nem volt kivétel.
- L18-19: A két határ még **jó** adat.
- L20-22: Közvetlenül a határokon túl, és a nullával osztás esete.
- L23: Minden állítás igaz volt.
:::

A segédre is igaz, amit a szűk hibakezelésről tanultál. Ha az `except ValueError` helyén `except Exception` állna, egy elírt név is „szólásnak” számítana, és a teszt akkor is átmenne, ha a függvény egyetlen sora sem működik.

És ne csak a rossz adatot próbáld. Egy olyan függvény, amely **mindenre** szól, minden `szol(…)` próbán átmegy. Ezért kell mellé a két határérték, amely még jó.

:::exercise id=pb-proba objective=o4 kind=program ladder=try check=pb_proba
**Írj rá próbát.** A `jegy(pont)` egy dolgozat pontszámából osztályzatot ad. Szabály: a pont 0 és 100 közé eshet, másra `ValueError` jön. Írj hozzá legalább öt `assert` sort, a `szol` segédfüggvénnyel. A készleted akkor jó, ha átmegy a helyes függvényen, és megfogja azokat a hibás változatokat, amelyeket az ellenőrzés a helyére tesz: ilyen, amelyik nem szól, és ilyen, amelyik jó adatra is szól.
:::

```python starter=pb-proba
def jegy(pont):
    """0-49: 1, 50-64: 2, 65-79: 3, 80-89: 4, 90-100: 5; másra ValueError."""
    if not 0 <= pont <= 100:
        raise ValueError(f"0 és 100 közötti pont kell, ez jött: {pont}")
    for hatar, osztalyzat in [(90, 5), (80, 4), (65, 3), (50, 2)]:
        if pont >= hatar:
            return osztalyzat
    return 1


def szol(pont):
    """Igaz, ha a jegy erre a pontra ValueError kivételt ad."""
    return False


assert jegy(70) == 3
```

```python solves=pb-proba
def jegy(pont):
    """0-49: 1, 50-64: 2, 65-79: 3, 80-89: 4, 90-100: 5; másra ValueError."""
    if not 0 <= pont <= 100:
        raise ValueError(f"0 és 100 közötti pont kell, ez jött: {pont}")
    for hatar, osztalyzat in [(90, 5), (80, 4), (65, 3), (50, 2)]:
        if pont >= hatar:
            return osztalyzat
    return 1


def szol(pont):
    """Igaz, ha a jegy erre a pontra ValueError kivételt ad."""
    try:
        jegy(pont)
    except ValueError:
        return True
    return False


assert jegy(0) == 1
assert jegy(49) == 1
assert jegy(50) == 2
assert jegy(100) == 5
assert szol(-1)
assert szol(101)
```

:::hint for=pb-proba level=1
Először a `szol` törzsét írd meg, a [20. példa](example:ex15) mintájára. Utána a határok: mi az utolsó jó, és mi az első rossz érték, alul és felül?
:::

:::solution for=pb-proba
Négy érték dönt a pontszám szabályáról: −1, 0, 100 és 101. A 0 és a 100 azért kell, mert a „túl szigorú” hiba csak ezeken látszik.

Ha csak a rossz adatot próbálod, egy olyan függvény is átmegy, amely mindig szól. Ha csak a jót, olyan is, amely soha.
:::

## A blokk végén: else és finally

A `try` szerkezetnek még két ága lehet. Az `else` akkor fut le, ha **nem** volt kivétel, a `finally` pedig mindenképp:

```python id=ex16 level=2 vary="szoveg:25|-3|hideg"
szoveg = "25"
try:
    fok = int(szoveg)
except ValueError:
    print("Ez nem szám:", szoveg)
else:
    print("Fagy:", fok < 0)
finally:
    print("Ez a mérés lezárva.")
```

```output for=ex16
Fagy: False
Ez a mérés lezárva.
```

:::explain for=ex16
- L1: Próbáld ki mindhárom értékkel.
- L2-3: Csak az van a blokkban, ami elbukhat.
- L4-5: Rossz szövegnél ez az ág fut.
- L6-7: Jó szövegnél ez. Ha itt keletkezne hiba, azt a fenti `except` már **nem** kapná el.
- L8-9: Mindkét esetben lefut, a szerkezet legvégén.
:::

Mire jó az `else`, ha a `try` blokk végére is írhatnád? Ott a sor az `except` védelme alatt állna, és egy benne lévő hibát is „ez nem szám” üzenettel jeleznél. Az `else` így a szűk `try` blokk párja.

Négy ág, négyféle történet. A táblázatban az látszik, mi fut le és milyen sorrendben:

| Mi történik a `try` blokkban? | Mi fut le ezután? | Hol folytatódik a program? |
| --- | --- | --- |
| semmi baj | `else`, majd `finally` | a szerkezet alatt |
| hiba, és van rá illő `except` | az az ág, majd `finally` | a szerkezet alatt |
| hiba, és nincs rá illő ág | csak a `finally` | a kivétel felfelé megy tovább |
| `return` egy függvényben | csak a `finally` | a hívónál, a visszaadott értékkel |

Az utolsó sor a meglepő: a `return` már kimondta az eredményt, a `finally` mégis lefut, mielőtt a függvény tényleg visszatér.

:::concept id=fo-finally covers="try-else finally"
**Milyen problémát old meg?** Van, amit hiba esetén is el kell végezni: lezárni, letörölni, visszakapcsolni. Ha ezt a `try` blokk végére írod, hibánál kimarad.

**Hogyan működik?** A `finally` ága a szerkezetből kilépve mindig lefut: sikernél, elkapott hibánál, el nem kapott hibánál, sőt `return` esetén is. Utána az el nem kapott kivétel továbbmegy.

**Mire használjuk?** Kézzel felvett dolgok visszaadására. Fájlnál nem kell: a `with` belül pontosan ezt teszi helyetted. A [20. fejezet](chapter:P8) táblázatában ezért zárt be hiba és `return` esetén is.

**Miről ismered fel?** A mondatban ott a „mindenképp”: „a végén mindenképp töröld az ideiglenes fájlt”.

**Mire figyelj?** A `finally` nem kezeli a hibát, csak rendet tesz. És ne írj bele `return` utasítást, mert elnyelné a kivételt.
:::

:::claim id=c-finally
A `finally` ág akkor is lefut, ha a kivételt senki nem kapta el, és a kivétel ezután halad tovább.
:::

:::exercise id=pb-utvonalak objective=o1 kind=predict ladder=try check=pb_utvonalak
**Milyen betűk jelennek meg?** Egy program minden ágában egy betűt ír ki. Írd be, milyen szöveg jelenik meg a három hívásnál, a betűket egymás mellé írva, például `"XYZ"`. A `print` most `end=""` miatt nem kezd új sort.

```python runnable=false
def proba(szoveg):
    try:
        print("A", end="")
        szam = int(szoveg)
        print("B", end="")
    except ValueError:
        print("C", end="")
        return 0
    else:
        print("D", end="")
    finally:
        print("E", end="")
    print("F", end="")
    return szam


proba("7")      # elso
proba("hét")    # masodik
proba([7])      # harmadik: az int listára TypeError kivételt ad
```
:::

```python starter=pb-utvonalak
elso = "?"
masodik = "?"
harmadik = "?"
```

```python solves=pb-utvonalak
elso = "ABDEF"
masodik = "ACE"
harmadik = "AE"
```

:::hint for=pb-utvonalak level=1
Tedd az ujjad a kódra, és kövesd soronként. A második hívásnál az `except` ágban `return` van: melyik ág fut le még a kilépés előtt, és melyik sor marad ki?
:::

:::solution for=pb-utvonalak
Az első hívásnál nincs hiba: a teljes `try`, az `else`, a `finally`, és utána a szerkezet alatti sor.

A másodiknál az `int` elbukik, ezért a `B` kimarad. Az ág `return` utasítása miatt az `F` is, de az `E` nem.

A harmadiknál `TypeError` jön, erre nincs ág. A `C` tehát nem jelenik meg, a `finally` igen, a kivétel pedig továbbmegy, és ha a hívó sem kapja el, a program leáll.
:::

### A tegnapi eredmény is érték

A `"w"` a megnyitás pillanatában kiürít. Mi van, ha az írás **közben** jön a hiba? A `jelentes.txt` a tegnapi, teljes jelentést tartalmazza:

```file name=jelentes.txt for="ex17 ex18"
alma: 18.0 Ft
körte: 25.0 Ft
szilva: 30.0 Ft
```

```python id=ex17 level=2
mai = [("alma", 9000, 450), ("körte", 6200, 0), ("szilva", 9000, 300)]
try:
    with open("jelentes.txt", "w", encoding="utf-8") as f:
        for nev, bevetel, darab in mai:
            print(f"{nev}: {bevetel / darab:.1f} Ft", file=f)
except ZeroDivisionError:
    print("Nem készült el a jelentés.")
```

```output for=ex17
Nem készült el a jelentés.
```

```file name=jelentes.txt after=ex17
alma: 20.0 Ft
```

:::explain for=ex17
- L1: A mai adatok; körtéből nem adtak el egyet sem.
- L2-3: A megnyitással a tegnapi jelentés már eltűnt.
- L4-5: Az első sor elkészül, a másodiknál nullával osztanánk.
- L6-7: Az üzenet igaz, de a kár már megtörtént.
:::

A fájlban most egy sor áll. Aki megnyitja, nem tudja, hogy csonka: rendes jelentésnek látszik, csak rövid. Ez rosszabb, mintha a tegnapi maradt volna meg.

A megoldás egy [[ideiglenes fájl]]: oda írunk, és csak a **teljes** eredményt tesszük a régi helyére.

```python id=ex18 level=2
from pathlib import Path

mai = [("alma", 9000, 450), ("körte", 6200, 0), ("szilva", 9000, 300)]
uj = Path("jelentes.uj")
try:
    with open(uj, "w", encoding="utf-8") as f:
        for nev, bevetel, darab in mai:
            print(f"{nev}: {bevetel / darab:.1f} Ft", file=f)
except ZeroDivisionError:
    uj.unlink()
    print("Nem készült el. A korábbi jelentés maradt.")
else:
    uj.replace("jelentes.txt")
    print("Elkészült.")
```

```output for=ex18
Nem készült el. A korábbi jelentés maradt.
```

:::explain for=ex18
- L1: Az átnevezés és a törlés a `Path` művelete.
- L3-4: Ugyanazok az adatok, és egy másik név.
- L5-8: A csonka szöveg most a `jelentes.uj` fájlba kerül. A `jelentes.txt` érintetlen.
- L9-11: Hiba esetén a félkész fájlt az `unlink` törli.
- L12-14: Siker esetén a `replace` az új fájlt a régi helyére teszi, felülírva azt.
:::

Vedd ki a nullát az adatokból, és futtasd újra: a második út is működik.

:::claim id=c-replace
A `Path.replace` a célfájlt akkor is lecseréli, ha már létezik.
:::

:::concept id=fo-felkesz covers="meth:unlink"
**Milyen problémát old meg?** Egy félbeszakadt írás után a fájl se nem régi, se nem új. A következő program pedig nem tudja, hogy csonka.

**Hogyan működik?** Két út van. Ha az eredmény elfér a memóriában: **előbb számolj ki mindent**, és csak utána nyisd meg a kimenetet. Ha nem fér el, vagy hosszú a futás: írj **másik névre**, és a végén `uj.replace(régi)`. Az `ut.unlink()` egy fájlt töröl.

**Mire használjuk?** Minden olyan fájlnál, amelyet más is olvas, vagy amelyből nincs másolat: jelentés, beállítás, állapot.

**Miről ismered fel?** Tedd fel a kérdést: ha **itt** elmegy az áram, mit talál reggel, aki megnyitja?

**Mire figyelj?** A `Path` `replace` művelete nem azonos a szövegekével: ez fájlt mozgat, és felülír. Az `unlink` nem a Lomtárba tesz, onnan nem lehet visszahozni.
:::

:::exercise id=pb-arfolyam objective=o5 kind=debug ladder=try check=pb_arfolyam
**Eltűnt árfolyamok.** A program naponta frissíti az `arfolyam.txt` fájlt a letöltött `uj.txt` alapján. Egyik nap a letöltés nem sikerült, `uj.txt` nem jött létre, és a program a **tegnapi** árfolyamokat is eltüntette. Javítsd ki: ha az `uj.txt` hiányzik, vagy bármelyik sora hibás (nem `név;egész szám`), az `arfolyam.txt` maradjon, ahogy volt, és a képernyőn `A tegnapi árfolyam maradt.` jelenjen meg. Ha minden jó, `Frissítve.`
:::

```file name=arfolyam.txt for=pb-arfolyam
EUR: 398
USD: 361
```

```python starter=pb-arfolyam
try:
    with open("arfolyam.txt", "w", encoding="utf-8") as ki:
        with open("uj.txt", encoding="utf-8") as be:
            for sor in be:
                nev, ertek = sor.split(";")
                print(f"{nev}: {int(ertek)}", file=ki)
    print("Frissítve.")
except FileNotFoundError:
    print("A tegnapi árfolyam maradt.")
```

```python solves=pb-arfolyam
sorok = []
try:
    with open("uj.txt", encoding="utf-8") as be:
        for sor in be:
            nev, ertek = sor.split(";")
            sorok.append(f"{nev}: {int(ertek)}")
except (FileNotFoundError, ValueError):
    print("A tegnapi árfolyam maradt.")
else:
    with open("arfolyam.txt", "w", encoding="utf-8") as ki:
        print("\n".join(sorok), file=ki)
    print("Frissítve.")
```

```python solves=pb-arfolyam alt="Ideiglenes fájllal"
from pathlib import Path

uj = Path("arfolyam.uj")
try:
    with open("uj.txt", encoding="utf-8") as be, open(uj, "w", encoding="utf-8") as ki:
        for sor in be:
            nev, ertek = sor.split(";")
            print(f"{nev}: {int(ertek)}", file=ki)
except (FileNotFoundError, ValueError):
    if uj.exists():
        uj.unlink()
    print("A tegnapi árfolyam maradt.")
else:
    uj.replace("arfolyam.txt")
    print("Frissítve.")
```

:::hint for=pb-arfolyam level=1
Melyik sor tünteti el a régi adatot? Az olvasás és az ellenőrzés legyen kész, **mielőtt** az a sor lefut.
:::

:::solution for=pb-arfolyam
A kimenet megnyitása az `else` ágba került, tehát csak akkor fut le, ha az új adat teljes és hibátlan. Két típust kell elkapni: a hiányzó fájlét és a hibás sorét.

Az eredeti program üzenete nem volt igaz: azt írta, hogy a tegnapi árfolyam maradt, pedig már üres volt a fájl. Az `except` ág mondatát mindig vesd össze azzal, ami addigra tényleg történt.
:::

## A program széle

Van, amit a program nem tud megoldani. Ha nincs bemenet, nincs miből dolgozni. Ilyenkor az a jó, ha **érthetően** áll le:

```python id=ex19 level=2 expect=error
try:
    with open("meresek.log", encoding="utf-8") as f:
        sorok = list(f)
except FileNotFoundError:
    raise SystemExit("Nincs meresek.log. Abból a mappából indítsd, amelyikben a napló van.")
print(len(sorok), "mérés")
```

```output for=ex19
Nincs meresek.log. Abból a mappából indítsd, amelyikben a napló van.
```

:::explain for=ex19
- L1-3: A bemenet beolvasása; csak ez van a `try` alatt.
- L4-5: A `SystemExit` is kivétel, de különleges: a Python nem ír ki hosszú hibaüzenetet, csak a megadott mondatot, és a program véget ér.
- L6: Ide csak akkor jut, ha megvan a napló.
:::

A terminálból nézve még valami történik:

```terminal id=t1 level=2 files="hianyzo.py=ex19"
> python hianyzo.py
Nincs meresek.log. Abból a mappából indítsd, amelyikben a napló van.
> $LASTEXITCODE
1
> python -c "print('minden jó')"
minden jó
> $LASTEXITCODE
0
```

:::explain for=t1
- L1-2: Csak a saját mondatunk jelenik meg.
- L3-4: A [[kilépési kód]] 1. Ezt nem ember olvassa, hanem az a program, amely elindította a tiédet.
- L5-8: Összehasonlításul egy sikeres program: 0.
:::

:::concept id=fo-hatar covers="bi:SystemExit"
**Milyen problémát old meg?** Aki a programot használja, nem a programodat akarja olvasni. Aki ütemezve futtatja, nem is látja a képernyőt.

**Hogyan működik?** A `raise SystemExit("mondat")` befejezi a programot: a mondat a képernyőre kerül, a kilépési kód 1. Üzenet nélkül, `raise SystemExit`, a kód 0.

**Mire használjuk?** Várható bajnál, a **főprogramban**: nincs bemenet, hibás beállítás, nem elvégezhető feladat. A mondat három dolgot mondjon: mi hiányzik, hol, és mit tegyen az olvasó.

**Miről ismered fel?** A további sorok már értelmetlenek lennének, és a hiba nem a programban van.

**Mire figyelj?** Függvény belsejéből ne léptesd ki a programot: a függvény `ValueError` vagy más kivétellel szóljon, és a főprogram döntsön. Az `except Exception` a `SystemExit` kivételt nem kapja el, szándékosan.
:::

:::claim id=c-exit
Ha a `SystemExit` szöveget kap, a szöveg a hibakimenetre kerül, és a kilépési kód 1.
:::

És a programozási hibák? Azokat **hagyd** hosszú hibaüzenettel leállni. Az az üzenet neked szól, benne van a fájl és a sor, és a kilépési kód akkor is 1. Rosszabb, ha egy „Váratlan hiba történt” mondatra cseréled: abból senki nem tudja kijavítani.

:::exercise id=pb-hatar objective="o2 o3" kind=modify ladder=try check=pb_hatar
**Érthetően álljon le.** A program egy oktatás átlagos létszámát számolja. Jó adatnál működik. Két esetben viszont hosszú hibaüzenettel áll le, pedig mindkettő várható: ha nincs `letszam.txt`, és ha a fájl üres. Az első legyen `Nincs letszam.txt.`, a második `A letszam.txt üres.` üzenet, mindkettő hibát jelző kilépési kóddal. Ha egy sorban nem szám áll, a mostani viselkedés maradjon.
:::

```file name=letszam.txt for=pb-hatar
12
15
9
```

```python starter=pb-hatar
with open("letszam.txt", encoding="utf-8") as f:
    letszamok = [int(sor) for sor in f]
print(f"Átlag: {sum(letszamok) / len(letszamok):.1f}")
```

```python solves=pb-hatar
try:
    with open("letszam.txt", encoding="utf-8") as f:
        letszamok = [int(sor) for sor in f]
except FileNotFoundError:
    raise SystemExit("Nincs letszam.txt.")
if not letszamok:
    raise SystemExit("A letszam.txt üres.")
print(f"Átlag: {sum(letszamok) / len(letszamok):.1f}")
```

:::hint for=pb-hatar level=1
A két eset nem egyforma. A hiányzó fájl kivételt vált ki, az üres fájl viszont nem: arra egy egyszerű `if` is elég.
:::

:::solution for=pb-hatar
Az üres listát `except ZeroDivisionError` ággal is el lehetne kapni, de az az osztásról beszél, nem az üres fájlról. Az `if not letszamok:` pontosan azt kérdezi, ami számít.

Ha `print` írná ki az üzenetet, a program a kiírás után továbbmenne, és a kilépési kódja 0 lenne. Egy ütemező ebből azt olvasná ki, hogy minden rendben.
:::

## Két hibakezelés, mindkettő működik

A [20. fejezetben](chapter:P8) öt szempont szerint vetettél össze két programot. Hibakezelésnél ugyanezek a kérdések jönnek elő, csak nehezebb a válasz, mert itt a „jobb” attól függ, mit kérnek tőled legközelebb.

Mindkét program rendelések értékét adja össze. Egy sor: áru, darab, egységár. A hibás sor kimarad, és megjelenik.

```python id=exegyenkent level=3
def szam(szoveg):
    """Egész szám, vagy None, ha a szöveg nem az."""
    try:
        return int(szoveg)
    except ValueError:
        return None


osszes = 0
for sor in ["toll;10;150", "füzet;sok;400", "radír;4;90"]:
    aru, darab_szoveg, ar_szoveg = sor.split(";")
    darab = szam(darab_szoveg)
    if darab is None:
        print("Kihagyva:", sor)
        continue
    ar = szam(ar_szoveg)
    if ar is None:
        print("Kihagyva:", sor)
        continue
    osszes += darab * ar
print("Összesen:", osszes)
```

```output for=exegyenkent
Kihagyva: füzet;sok;400
Összesen: 1860
```

:::explain for=exegyenkent
- L1-6: Az átalakítás külön függvény. A sikertelenséget `None` jelzi, ezt a hívónak meg kell néznie.
- L9-11: Három rendelés, a másodiknak rossz a darabszáma.
- L12-15: Az első mező átalakítása, és mindjárt a vizsgálata.
- L16-19: Ugyanez a második mezővel.
- L20: Ide csak akkor jut, ha mindkettő szám.
- L21: A két jó sor értéke.
:::

```python id=exegyben level=3
osszes = 0
for sor in ["toll;10;150", "füzet;sok;400", "radír;4;90"]:
    try:
        aru, darab, ar = sor.split(";")
        ertek = int(darab) * int(ar)
    except ValueError:
        print("Kihagyva:", sor)
        continue
    osszes += ertek
print("Összesen:", osszes)
```

```output for=exegyben
Kihagyva: füzet;sok;400
Összesen: 1860
```

:::explain for=exegyben
- L1-2: Ugyanaz a három rendelés.
- L3-5: Egyetlen blokkban van minden, ami egy soron elbukhat: a darabolás és a két átalakítás. Mindhárom `ValueError` kivételt ad.
- L6-8: Egy válasz mindhárom bajra.
- L9: Az összeadás már nincs a `try` blokkban, mert ott nem számítunk hibára.
- L10: Ugyanaz az összeg.
:::

:::compare id=ke-rendeles of="exegyenkent exegyben" names="Mezőnként vizsgál | Soronként egy try"
Mielőtt választasz, próbálj ki mindkettőn egy negyedik sort: `"ceruza;5"`.

- **Átlátható** B: A másodikban egymás alatt áll, mit csinálunk a jó sorral, és utána, mi történik a rosszal. Az elsőben a két dolog mezőnként váltakozik.
- **Karbantartható** B: Ha a `Kihagyva` szöveg változik, vagy a hibás sorokat listába kell gyűjteni, az elsőben két helyen kell átírni, a másodikban egyen.
- **Bővíthető** egyforma: Attól függ, mit kérnek. Ha jön egy harmadik számmező, a másodikban két sort kell kiegészíteni, az elsőhöz ezen felül négy új sor is kell. Ha viszont azt kérik, hogy a program mondja meg, **melyik** mező hibás, az első szinte kész, a másodikat pedig szét kellene szedni.
- **Hatékony** egyforma: Mindkettő egyszer megy végig a sorokon, és mezőnként egyszer alakít át.
- **Megbízható** B: A `"ceruza;5"` sornál az első leáll, mert a darabolás nincs `try` alatt. A második ezt is kihagyja, és szól róla.

A bővíthetőség sora mutatja, miért kell ismerni a feladatot, mielőtt választasz. Ha azt sem tudod, merre fog változni, válaszd az egyszerűbbet: abból könnyebb elindulni bármerre.
:::

:::exercise id=pb-melyikbol objective="o3 o2" kind=design ladder=try check=pb_melyikbol
**Melyikből indulnál el?** Az előző két program közül választhatsz: `"A"` a mezőnként vizsgáló, `"B"` a soronként egy `try`. Mindegyik kéréshez írd be azt, amelyikben **kevesebbet** kell változtatni.
:::

```python starter=pb-melyikbol
# A kihagyott sor mellett jelenjen meg, melyik mezővel van baj: "darab" vagy "ár".
mezo_neve = "?"

# Jön egy negyedik mező, a szállítási díj, amelyet hozzá kell adni a sor értékéhez.
negyedik_mezo = "?"

# Ha a darabszám hibás, 1 darabbal kell számolni; ha az ár hibás, a sor maradjon ki.
darab_alapertek = "?"

# Bármi baj van egy sorral, a sorszámát kell egy listába gyűjteni.
sorszam_lista = "?"
```

```python solves=pb-melyikbol
mezo_neve = "A"
negyedik_mezo = "B"
darab_alapertek = "A"
sorszam_lista = "B"
```

:::hint for=pb-melyikbol level=1
Kérdezd meg minden kérésnél: a mezőkre **külön** válasz kell, vagy mindegyikre ugyanaz? Az egyik program már most külön kezeli őket.
:::

:::solution for=pb-melyikbol
Az első és a harmadik kérésnél a két mező hibájára más a válasz. Az A program ezt már szétválasztotta, csak a két ágat kell átírni.

A másik kettőnél mindenre ugyanaz a válasz. A B programban ez egyetlen hely.

A `try` blokk nagysága tehát ugyanarról szól, mint a szintek: mekkora darabra adsz **egy** közös választ.
:::

## A gyakorlatban

A megszakadt kapcsolat gyakran néhány másodperc múlva helyreáll. Ezért hálózati műveletnél szokás újrapróbálni, de **nem örökké**. A példában egy lista játssza el a hálózat válaszait:

```python id=ex20 level=3
valaszok = ["nincs kapcsolat", "nincs kapcsolat", "21 fok"]


def lekerdez():
    """A következő válasz; kapcsolat nélkül OSError."""
    valasz = valaszok.pop(0)
    if valasz == "nincs kapcsolat":
        raise OSError(valasz)
    return valasz


for proba in range(1, 4):
    try:
        print("Mért érték:", lekerdez())
        break
    except OSError as hiba:
        print(f"{proba}. próba: {hiba}")
else:
    print("Három próba után feladom.")
```

```output for=ex20
1. próba: nincs kapcsolat
2. próba: nincs kapcsolat
Mért érték: 21 fok
```

:::explain for=ex20
- L1: A valódi hálózat helyett három előre megadott válasz.
- L4-5: A hálózati hibák is az `OSError` családba tartoznak.
- L6-8: Minden hívás a lista első elemét veszi ki, és kapcsolat nélkül szól.
- L9: Ide csak akkor jut, ha van kapcsolat, és a választ adja vissza.
- L12: Itt dől el, hogy legfeljebb háromszor próbálkozunk.
- L13-15: Siker után a `break` kilép a ciklusból.
- L16-17: Hiba után a ciklus magától a következő próbára lép.
- L18-19: A ciklus `else` ága ([4. fejezet](chapter:P4)) akkor fut le, ha nem volt `break`: egyik próba sem sikerült.
:::

Írj a listába három `"nincs kapcsolat"` elemet, és nézd meg a másik véget is. Éles programban a próbák közé várakozás is kell, hogy a másik oldalnak legyen ideje magához térni.

:::practice id=pr-mentes kind=sysadmin
**A mentés, amely hónapokig nem készült el.** Egy szerver éjszakai mentőprogramjában ez állt: `except Exception: pass`, hogy „egy zárolt fájl ne akassza meg”. Aztán megváltozott a célmappa neve, és onnantól **minden** másolás hibára futott. A program végigment, a kilépési kód 0 volt, a felügyelet zöldet mutatott. Akkor derült ki, amikor vissza kellett volna állítani belőle. Három szabály következik ebből: a kihagyott tételt mindig írd ki; ha bármi kimaradt, a kilépési kód ne legyen 0; és a mentés akkor kész, ha a **visszaállítást** is kipróbáltad.
:::

:::practice id=pr-kotegelt kind=enterprise
**Tízezer számla, három rossz.** Kötegelt feldolgozásnál előre el kell dönteni, mi az egység. *Tételenként*: a jók mennek, a rosszak listára kerülnek, és valaki másnap foglalkozik velük. Ez való számlák kiküldéséhez. *Mindent vagy semmit*: egyetlen rossz sor az egész köteget megállítja. Ez való utaláshoz vagy könyveléshez, ahol a félig elvégzett munka rosszabb, mint a semmi. A döntés nem programozási kérdés, a megrendelőtől kell megkérdezni. A kódban csak annyi a különbség, hogy a `try` a cikluson belül vagy kívül van.
:::

:::alternatives id=alt-jelzes
| Módszer | Mit tesz? | Mikor jó? | Mikor nem? |
| --- | --- | --- | --- |
| `return None` | üres választ ad | ha a „nincs ilyen” rendes eset | ha a hívó könnyen elfelejti megnézni |
| `raise ValueError(…)` | megállítja a hívót is | ha a függvény nem tudja teljesíteni, amit ígér | ha a hiány mindennapos |
| `print(…)` és `continue` | kihagyja a tételt | főprogram ciklusában, ha a többi nélküle is értelmes | függvény belsejében, mert a hívó nem tud róla |
| `raise SystemExit(…)` | befejezi a programot | a főprogramban, várható bajnál | függvényben, amelyet más is használna |
| `assert` | leállít, ha nem igaz | tesztben | bejövő adat ellenőrzésére: `python -O` kapcsolóval kimarad |
:::

:::claim id=c-assert
A `python -O` kapcsolóval futtatott programból az `assert` utasítások kimaradnak.
:::

:::misconception id=m-visszavon
**Tévhit:** Ha a `try` blokkban hiba történik, minden visszaáll a blokk előtti állapotba. **Valójában:** ami addig lefutott, annak a hatása megmarad. **Miért fontos:** félig módosított lista vagy félig írt fájl marad utána, és a program úgy megy tovább, mintha semmi nem történt volna.
:::

:::misconception id=m-tobb-jobb
**Tévhit:** Minél több `try` van egy programban, annál megbízhatóbb. **Valójában:** minden felesleges ág egy hely, ahol a hiba elnémulhat. **Miért fontos:** a megbízható program nem az, amelyik soha nem áll le, hanem az, amelyik soha nem ad **csendben** rossz eredményt.
:::

:::misconception id=m-hiba-nev
**Tévhit:** Az `except … as hiba` után a `hiba` később is használható. **Valójában:** az ág végén a Python törli ezt a nevet. **Miért fontos:** ha később kell, tedd el az üzenetét az ágon belül: `uzenet = str(hiba)`.
:::

:::misconception id=m-try-javit
**Tévhit:** Ha egy sor hibát ad, a `try` a javítás. **Valójában:** a `try` a válasz helye, nem a javításé. Ha az adat jó, csak más alakú, át kell alakítani; ha a program állította elő rosszul, ki kell javítani. **Miért fontos:** a köré írt `try` után a program lefut, és éppen ezért senki nem keresi tovább az okot.
:::

## Feladatok

:::worked id=mo-hutok
**A feladat** Egy étterem hűtőiben szenzorok mérnek. A `hutok.txt` sorolja fel a hűtőket, és mindegyiknek külön mérésfájlja van a `hutok` mappában. Reggel egy lista kell: melyik hűtő volt túl meleg (8 fok fölött). A szenzorok néha `--` jelet írnak szám helyett, és előfordul, hogy egy fájl nem érkezik meg.

**Terv** Írás előtt sorra veszem, mi romolhat el, és mindegyiknél megkérdezem: *mekkora darab nélkül van még értelme az eredménynek?*

1. *Egy mérés nem szám.* A többi mérés elég. Kihagyom, de megszámolom.
2. *Egy hűtő fájlja hiányzik, vagy nincs benne egyetlen szám sem.* A többi hűtő érdekel. De ezt a hűtőt **nem hagyhatom ki csendben**: aki a listát olvassa, azt hinné, rendben van. Kap egy feltűnő sort.
3. *A `hutok.txt` hiányzik.* Nem tudom, mit nézzek. Itt vége, üzenettel.

Három baj, három darab, három hely a `try` számára: a mérések ciklusa, a hűtők ciklusa, a program eleje. A számolás külön függvény lesz, sorokat kap, így fájl nélkül is kipróbálható.

**Megvalósítás**

```python id=ex21 level=3
def legmelegebb(sorok):
    """(legmagasabb érték, hibás sorok száma); mérés nélkül ValueError."""
    ertekek = []
    rosszak = 0
    for sor in sorok:
        try:
            ertekek.append(float(sor))
        except ValueError:
            rosszak += 1
    if not ertekek:
        raise ValueError("nincs benne egyetlen mérés sem")
    return max(ertekek), rosszak


assert legmelegebb(["4.5\n", "--\n", "-1\n"]) == (4.5, 1)

try:
    with open("hutok.txt", encoding="utf-8") as f:
        nevek = f.read().split()
except FileNotFoundError:
    raise SystemExit("Nincs hutok.txt, nem tudom, melyik hűtőket nézzem.")

for nev in nevek:
    try:
        with open(f"hutok/{nev}.txt", encoding="utf-8") as f:
            fok, rosszak = legmelegebb(f)
    except (FileNotFoundError, ValueError):
        print(f"{nev}: NINCS ADAT, nézd meg a hűtőt!")
        continue
    jel = "TÚL MELEG" if fok > 8 else "rendben"
    print(f"{nev}: {fok} fok, {jel}, hibás mérés: {rosszak}")
```

```output for=ex21
tej: 5.1 fok, rendben, hibás mérés: 0
hús: 9.4 fok, TÚL MELEG, hibás mérés: 1
gyümölcs: NINCS ADAT, nézd meg a hűtőt!
```

**Ellenőrzés** Kézzel: a tej legmagasabb értéke 5,1, a húsé 9,4 (és egy `--` van benne), gyümölcsfájl nincs. A kimenet ezt adja. Utána mindhárom bajt külön is előidézem: átnevezem a `hutok.txt` fájlt, kiürítem a `tej.txt` fájlt, és beleírok egy betűt az egyik mérésbe. Amelyik hibát nem idéztem elő, arról nem tudom, mit tesz a programom.
:::

```file name=hutok.txt for=ex21
tej
hús
gyümölcs
```

```file name=hutok/tej.txt for=ex21
4.5
5.1
4.8
```

```file name=hutok/hús.txt for=ex21
3.9
--
9.4
```

:::explain for=ex21
- L1-2: Két eredmény van: az érték és a kihagyott mérések száma.
- L3-4: A gyűjtő és a számláló.
- L5-9: A legkisebb darab: egyetlen mérés. Ami nem szám, azt megszámoljuk, és megyünk tovább.
- L10-11: Mérés nélkül a függvény nem tudja teljesíteni, amit ígér, ezért szól.
- L12: Ha idáig eljut, van legalább egy érték.
- L15: Próba fájl nélkül, egy hibás méréssel.
- L17-19: A hűtők listája; a neveket szóköz vagy sorvége választja el.
- L20-21: E nélkül semmit nem lehet csinálni, ezért a program üzenettel áll le.
- L23: Innen hűtőnként haladunk.
- L24-26: A közepes darab: egy hűtő fájlja. A megnyitás is, a függvény is szólhat.
- L27-29: A hiányzó adat feltűnő sort kap, és a többi hűtő következik.
- L30-31: Csak jó adattal jut ide.
:::

:::exercise id=gy-kviz objective="o2 o3 o4" kind=program ladder=guided check=gy_kviz
**Kvízeredmények.** A `pontok.txt` egy vetélkedő eredményeit tartalmazza, soronként `csapat;pont` alakban. A pont 0 és 50 közötti egész szám. A lépések:

1. Írd meg a `pont(szoveg)` függvényt: az egész számot adja vissza, és `ValueError` kivételt vált ki, ha a szöveg nem egész szám, vagy nem 0 és 50 közé esik.
2. Próbáld ki: egy jó érték, a két határ, és két olyan, amelyre szólnia kell.
3. Olvasd be a fájlt soronként. A hibás sor (nem két mező, vagy rossz pont) maradjon ki, és jelenjen meg a sorszámával: `3. sor hibás: Zsiráfok;sok`. Az üres sor nem hiba.
4. A végén írd ki az átlagot egy tizedesjeggyel és az érvényes sorok számát: `Átlag: 32.0 pont, 3 csapat`.
5. Ha nincs `pontok.txt`, a program ezzel álljon le: `Nincs pontok.txt.` Ha egyetlen érvényes sor sincs: `Nincs érvényes eredmény.`
:::

```file name=pontok.txt for="gy-kviz gy-koteg"
Baglyok;41
Rókák;23
Zsiráfok;sok
Medvék;32

Hódok;77
```

```python starter=gy-kviz
# 1. Szövegből pont, vagy ValueError.
def pont(szoveg):
    return 0


# 2. Próbák: jó érték, két határ, két rossz.


# 3. Beolvasás soronként; a hibás sor kimarad, és megjelenik.


# 4. Átlag.


# 5. A két eset, amikor nincs miből számolni.
```

```python solves=gy-kviz
def pont(szoveg):
    """0 és 50 közötti egész szám; másra ValueError."""
    ertek = int(szoveg)
    if not 0 <= ertek <= 50:
        raise ValueError(f"a pont 0 és 50 közé essen, ez jött: {ertek}")
    return ertek


def szol(szoveg):
    try:
        pont(szoveg)
    except ValueError:
        return True
    return False


assert pont("12") == 12
assert pont("0") == 0 and pont("50") == 50
assert szol("51") and szol("sok")

pontok = []
try:
    with open("pontok.txt", encoding="utf-8") as f:
        for szam, sor in enumerate(f, start=1):
            sor = sor.strip()
            if not sor:
                continue
            try:
                csapat, szoveg = sor.split(";")
                pontok.append(pont(szoveg))
            except ValueError:
                print(f"{szam}. sor hibás: {sor}")
except FileNotFoundError:
    raise SystemExit("Nincs pontok.txt.")

if not pontok:
    raise SystemExit("Nincs érvényes eredmény.")
print(f"Átlag: {sum(pontok) / len(pontok):.1f} pont, {len(pontok)} csapat")
```

:::hint for=gy-kviz level=1
Két `try` lesz, két különböző szinten. A külső a hiányzó fájlra felel, a belső egyetlen sorra. A [29. példában](example:ex21) ugyanez a felosztás van.
:::

:::hint for=gy-kviz level=2
A belső blokk két sora: `csapat, szoveg = sor.split(";")` és `pontok.append(pont(szoveg))`. Mindkét baj `ValueError`, ezért egy ág elég. Az átlag előtt nézd meg, nem üres-e a lista.
:::

:::solution for=gy-kviz
A `pontok.append(pont(szoveg))` sorban előbb a `pont` fut le. Ha szól, az `append` el sem indul, így félig feldolgozott sor nem kerülhet a listába.

Tipikus hiba az egyetlen, mindent körülvevő `try`: az első rossz sornál a ciklus is véget ér, és a Hódok sorát már senki nem nézi meg. A másik az `except Exception`: ha elírsz egy nevet, minden sor hibásnak látszik.
:::

:::exercise id=gy-masolo objective="o2 o6" kind=debug ladder=independent check=gy_masolo
**„Minden fájl elmentve.”** A program a `lista.txt` fájljait másolja a `forras` mappából a `mentes` mappába. Mindig ezt írja ki, a `mentes` mappa mégis üres. Két baja van: egy programozási hiba, és egy olyan hibakezelés, amely ezt elrejti. Javítsd ki, és tedd őszintévé:

- ha egy fájl nincs a `forras` mappában, jelenjen meg: `Hiányzik: terv.txt`, és a többi másolása folytatódjon;
- ha minden sikerült, a vége: `Elmentve: 2 fájl`;
- ha valami hiányzott, a program a végén ezzel álljon le: `1 fájl nem készült el.`
:::

```file name=lista.txt for=gy-masolo
naplo.txt
terv.txt
cimek.txt
```

```file name=forras/naplo.txt for=gy-masolo
hétfő: szerelés
```

```file name=forras/cimek.txt for=gy-masolo
Anna, Fő utca 1.
```

```python starter=gy-masolo
from pathlib import Path

nevek = Path("lista.txt").read_text(encoding="utf-8").split()
Path("mentes").mkdir(exist_ok=True)
for nev in nevek:
    try:
        adat = (Path("forras") / nev).read_bytes()
        (Path("mentes") / nev).write_bytes(adatok)
    except Exception:
        pass
print("Minden fájl elmentve.")
```

```python solves=gy-masolo
from pathlib import Path

nevek = Path("lista.txt").read_text(encoding="utf-8").split()
Path("mentes").mkdir(exist_ok=True)
hianyzik = 0
for nev in nevek:
    try:
        adat = (Path("forras") / nev).read_bytes()
    except FileNotFoundError:
        print("Hiányzik:", nev)
        hianyzik += 1
        continue
    (Path("mentes") / nev).write_bytes(adat)
if hianyzik:
    raise SystemExit(f"{hianyzik} fájl nem készült el.")
print(f"Elmentve: {len(nevek)} fájl")
```

:::hint for=gy-masolo level=1
Mielőtt bármit átírsz, vedd ki a hibakezelést, vagy szűkítsd `FileNotFoundError` típusra. Mit mond most a Python?
:::

:::hint for=gy-masolo level=2
A beolvasott tartalom neve két helyen nem ugyanaz. A `try` blokkba csak az olvasás való. Az utolsó mondat pedig attól függjön, hány fájl hiányzott: ehhez egy számláló kell.
:::

:::solution for=gy-masolo
Az elírt név `NameError` kivételt adott, minden egyes fájlnál. A `pass` mind elnyelte, az utolsó sor pedig feltétel nélkül sikert jelentett.

A javítás fontosabb fele a szűk `try` és az őszinte befejezés. Az elírást bárki megtalálja, ha a program szól róla. A mentőprogramnál ez különösen fontos: a hiánya akkor derül ki, amikor már szükség lenne rá.
:::

:::exercise id=gy-menetido objective="o3 o4" kind=program ladder=transfer check=gy_menetido
**Menetidők.** A `jaratok.txt` soronként egy járatot tartalmaz, indulással és érkezéssel: `7:45-9:10`. A program írja ki mindegyik menetidejét, és a végén az összeset:

```text
7:45-9:10: 85 perc
23:30-0:20: 50 perc
Hibás: 8:15-25:00
Összesen: 135 perc
```

Ha az érkezés kisebb szám, mint az indulás, a járat éjfél után ér be. A hibás sor kimarad az összegből. Ha nincs meg a fájl, a program üzenettel álljon le: `Nincs jaratok.txt.`

A programban legyen egy `percek(ido)` függvény, amely az `"7:45"` szövegből 465-öt ad, és `ValueError` kivételt vált ki, ha a szöveg nem létező időpont. A többi felosztást te döntöd el.
:::

```file name=jaratok.txt for=gy-menetido
7:45-9:10
23:30-0:20
8:15-25:00
```

```python starter=gy-menetido
```

```python solves=gy-menetido
def percek(ido):
    """Az éjfél óta eltelt percek; nem létező időpontra ValueError."""
    ora, perc = ido.split(":")
    ora, perc = int(ora), int(perc)
    if not 0 <= ora <= 23 or not 0 <= perc <= 59:
        raise ValueError(f"nincs ilyen időpont: {ido}")
    return ora * 60 + perc


def menetido(jarat):
    """Az indulás-érkezés szövegből a menetidő percben."""
    indul, erkezik = jarat.split("-")
    return (percek(erkezik) - percek(indul)) % (24 * 60)


assert percek("7:45") == 465
assert menetido("23:30-0:20") == 50

osszes = 0
try:
    with open("jaratok.txt", encoding="utf-8") as f:
        for sor in f:
            jarat = sor.strip()
            if not jarat:
                continue
            try:
                perc = menetido(jarat)
            except ValueError:
                print("Hibás:", jarat)
                continue
            print(f"{jarat}: {perc} perc")
            osszes += perc
except FileNotFoundError:
    raise SystemExit("Nincs jaratok.txt.")
print("Összesen:", osszes, "perc")
```

:::hint for=gy-menetido level=1
Három külön kérdés van benne: egy időpont percben, két időpont különbsége, és a fájl sorai. Az elsőt írd meg és próbáld ki, mielőtt a másodikhoz kezdesz.
:::

:::hint for=gy-menetido level=2
A `split(":")` két elemre bontása és az `int` magától szól a rossz alakra, a 25 óráról viszont neked kell szólnod. Éjfél után az érkezés percben kisebb; mit adsz hozzá, hogy a különbség jó legyen?
:::

:::solution for=gy-menetido
A `percek` nem tudja, mi lesz a hibás járattal, és nem is dolga. A főprogram ciklusa dönt: ez a sor kimarad.

Az éjfélnél a különbség negatív, ezért hozzá kell adni 1440 percet. A maradékos osztás ezt feltétel nélkül elintézi: a `-1390 % 1440` értéke 50. Az `if perc < 0: perc += 1440` ugyanolyan jó, és talán könnyebb olvasni.
:::

:::exercise id=gy-kartyak objective="o4 o2" kind=program ladder=transfer check=gy_kartyak recalls="F2.o1 P7.o5"
**Hány kártya van a leltárban?** Egy cég leltárában a hálózati kártyák címét többen, többféleképp írták be: `3C:52:82:0A:F1:07` és `3c-52-82-0a-f1-07` **ugyanaz** a kártya. Egy cím hat bájt, mindegyik pontosan két tizenhatos jegy. Az elválasztó `:` vagy `-`, de egy címen belül végig ugyanaz.

1. Írj `egyseges(cim)` függvényt: a címet nagybetűvel, kettőspontokkal adja vissza. Ha a szöveg nem cím, `ValueError` jöjjön, és az üzenetben szerepeljen a kapott szöveg.
2. A főprogram a `CIMEK` listából írja ki a hibás címeket, soronként egyet, `Hibás: ` kezdettel, utána az üzenettel. A végén írja ki, hány különböző kártya van: `Kártyák: 2`.

Próbáld ki a függvényt olyan szövegekkel is, amelyek majdnem jók. Gondolj arra, amit egy fáradt ember gépel: egy bájt kimarad, `0` helyett `O`, szóköz kerül egy jegy helyére.
:::

```python starter=gy-kartyak
CIMEK = [
    "3C:52:82:0A:F1:07",
    "3c-52-82-0a-f1-07",
    "00:1A:2B:3C:4D:5E",
    "3C:52:82:0A:F1",
    "3C:52:82:OA:F1:07",
]


def egyseges(cim):
    """A cím nagybetűvel, kettőspontokkal; ValueError, ha nem cím."""
    return cim


print("Kártyák:", len(CIMEK))
```

```python solves=gy-kartyak
CIMEK = [
    "3C:52:82:0A:F1:07",
    "3c-52-82-0a-f1-07",
    "00:1A:2B:3C:4D:5E",
    "3C:52:82:0A:F1",
    "3C:52:82:OA:F1:07",
]
JEGYEK = "0123456789ABCDEF"


def egyseges(cim):
    """A cím nagybetűvel, kettőspontokkal; ValueError, ha nem cím."""
    jel = "-" if "-" in cim else ":"
    bajtok = cim.upper().split(jel)
    if len(bajtok) != 6:
        raise ValueError(f"hat bájt kell: {repr(cim)}")
    for bajt in bajtok:
        if len(bajt) != 2 or bajt[0] not in JEGYEK or bajt[1] not in JEGYEK:
            raise ValueError(f"nem két tizenhatos jegy ({repr(bajt)}): {repr(cim)}")
    return ":".join(bajtok)


kartyak = set()
for cim in CIMEK:
    try:
        kartyak.add(egyseges(cim))
    except ValueError as hiba:
        print("Hibás:", hiba)
print("Kártyák:", len(kartyak))
```

:::hint for=gy-kartyak level=1
Két kérdés van egymás után. Hány részre esik a szöveg az elválasztónál? És jó-e mindegyik rész? A tizenhatos jegyeket a [9. fejezetben](chapter:F2) használtad, a különböző elemek megszámolására a [7. fejezet](chapter:P7) adott eszközt.
:::

:::hint for=gy-kartyak level=2
Kézenfekvő az `int(bajt, 16)`, és arra várni, hogy ő szóljon. Próbáld ki előbb ezeket: `int(" A", 16)`, `int("+A", 16)`. Mit adnak? Ha a jegyeket egyenként nézed meg, ilyen meglepetés nincs.
:::

:::solution for=gy-kartyak
Az egységes alak az, ami miatt a halmaz jól számol: két írásmódból egyetlen szöveg lesz, és az ismétlődés magától kiesik.

A buktató az `int`. A `"nyolc"` szövegre valóban szól, de a `" A"` és a `"+A"` szövegre nem: a szélső szóközt és az előjelet elnézi, és 10-et ad. Átalakításnak ez kényelmes, **ellenőrzésnek** kevés. Mielőtt egy beépített műveletre bíznád, hogy elutasítsa a rosszat, próbáld ki néhány majdnem jó szöveggel.

Az üzenetben két dolog áll: mi a baj, és melyik szöveggel. A főprogramnak ezért nem kell tudnia, hányféle hiba van, csak kiírja, amit kapott.
:::

:::exercise id=gy-koteg objective="o3 o5" kind=modify ladder=independent follows=gy-kviz check=gy_koteg recalls="P6.o4"
**Megváltozott a kérés: csak hibátlan listából készüljön eredmény.** A vetélkedő szervezői nem szeretnék, ha hiányos rangsor kerülne ki a falra. A program a `pontok.txt` alapján mostantól egy `rangsor.txt` fájlt ír, de csak akkor, ha **minden** sor jó:

- hibátlan bemenetnél a `rangsor.txt` csapatonként egy sort tartalmaz, a legtöbb ponttal kezdve, egyezésnél ábécérendben: `Baglyok: 41`; a képernyőre `Kész: 3 csapat` kerül;
- ha van hibás sor, mindegyik jelenjen meg a mostani formában, a program pedig ezzel álljon le: `2 hibás sor, a rangsor nem változott.` A korábbi `rangsor.txt` maradjon meg;
- a hiányzó fájl és az üres eredmény üzenete a régi.
:::

```file name=rangsor.txt for=gy-koteg
Medvék: 38
Rókák: 30
```

```python starter=gy-koteg
def pont(szoveg):
    """0 és 50 közötti egész szám; másra ValueError."""
    ertek = int(szoveg)
    if not 0 <= ertek <= 50:
        raise ValueError(f"a pont 0 és 50 közé essen, ez jött: {ertek}")
    return ertek


pontok = []
try:
    with open("pontok.txt", encoding="utf-8") as f:
        for szam, sor in enumerate(f, start=1):
            sor = sor.strip()
            if not sor:
                continue
            try:
                csapat, szoveg = sor.split(";")
                pontok.append(pont(szoveg))
            except ValueError:
                print(f"{szam}. sor hibás: {sor}")
except FileNotFoundError:
    raise SystemExit("Nincs pontok.txt.")

if not pontok:
    raise SystemExit("Nincs érvényes eredmény.")
print(f"Átlag: {sum(pontok) / len(pontok):.1f} pont, {len(pontok)} csapat")
```

```python solves=gy-koteg
def pont(szoveg):
    """0 és 50 közötti egész szám; másra ValueError."""
    ertek = int(szoveg)
    if not 0 <= ertek <= 50:
        raise ValueError(f"a pont 0 és 50 közé essen, ez jött: {ertek}")
    return ertek


pontok = {}
hibasak = 0
try:
    with open("pontok.txt", encoding="utf-8") as f:
        for szam, sor in enumerate(f, start=1):
            sor = sor.strip()
            if not sor:
                continue
            try:
                csapat, szoveg = sor.split(";")
                pontok[csapat] = pont(szoveg)
            except ValueError:
                print(f"{szam}. sor hibás: {sor}")
                hibasak += 1
except FileNotFoundError:
    raise SystemExit("Nincs pontok.txt.")

if hibasak:
    raise SystemExit(f"{hibasak} hibás sor, a rangsor nem változott.")
if not pontok:
    raise SystemExit("Nincs érvényes eredmény.")
with open("rangsor.txt", "w", encoding="utf-8") as f:
    for csapat, ertek in sorted(pontok.items(), key=lambda par: (-par[1], par[0])):
        print(f"{csapat}: {ertek}", file=f)
print(f"Kész: {len(pontok)} csapat")
```

:::hint for=gy-koteg level=1
Az első hibás sornál ne állj le: a szervezőknek az összes hiba kell. Mikor derül ki, hogy írhatsz-e? A ciklus után, tehát a kimenet megnyitásának ott a helye.
:::

:::hint for=gy-koteg level=2
Két változás a beolvasásban: a lista helyett szótár (csapat → pont), és egy számláló a hibás sorokhoz. A ciklus után három kérdés jön sorban: volt hiba? van adat? Ha igen, írás. A sorrendhez két szempont kell egyszerre; erre a [6. fejezet](chapter:P6) rendezési kulcsa való, egy tuple.
:::

:::solution for=gy-koteg
Az egység megváltozott: eddig a sor volt, most az egész lista. A hibás sort elkapó ág mégis bent maradt a ciklusban, mert a **jelzés** továbbra is soronként kell. A döntés került a végére.

Mivel az írás minden vizsgálat után jön, ideiglenes fájl nélkül sem veszhet el a régi rangsor.
:::

:::exercise id=gy-mentes objective="o6 o2 o3 o4 o5" kind=program ladder=independent check=gy_mentes place=folder start=mentes
**Mentőprogram a saját mappádban.** A kiinduló mappában egy `forras` mappa, egy `lista.txt` és egy korábbi mentés van. Készíts egy `mentes.py` programot, amely a listán szereplő fájlokat a `forras` mappából a `mentes` mappába másolja, és amelyben meg lehet bízni:

- ha egy fájl nincs meg, `Kimaradt: terv.txt` jelenik meg, a többi másolása folytatódik, és a korábbi mentett példány **megmarad**;
- ha minden sikerült, az utolsó sor `Elmentve: 3 fájl`, a kilépési kód 0;
- ha valami kimaradt, a program a végén egy üzenettel áll le, és a kilépési kód 1;
- ha nincs `lista.txt`, egyetlen érthető mondat jelenik meg, hosszú hibaüzenet nélkül, a kilépési kód 1;
- programozási hibát nem rejt el: `except Exception` és típus nélküli `except` nincs benne.

A lista feldolgozása külön fájlban legyen, `lista.py` néven, egy `nevek(sorok)` függvénnyel. Az üres és a `#` jellel kezdődő sorokat hagyja ki. A lista csak fájlneveket tartalmazhat: ha valamelyik sorban `/` vagy `\` van, `ValueError` keletkezzen, különben egy elgépelt sor a mappán kívülre is írhatna. Ilyenkor a program üzenettel álljon le, és egyetlen fájlt se másoljon.

Tartozzon hozzá egy `teszt_lista.py`, legalább négy állítással, köztük olyannal is, amely a kivételt várja.
:::

:::hint for=gy-mentes level=1
Írd le előbb egy táblázatba: mi romolhat el, mekkora darabot érint, és mi történjen. Ebből kiderül, hány `try` kell, és melyik hova kerül. Az első megírt fájl a `lista.py` legyen, a tesztjével.
:::

:::hint for=gy-mentes level=2
A főprogram eleje: a lista beolvasása egy `try` blokkban, két ággal (`FileNotFoundError` és `ValueError`), mindkettő `raise SystemExit(…)`. Utána ciklus a neveken, benne egy szűk `try` az olvasás körül. Az írás előtt a teljes tartalom már a memóriában van, ezért a régi példány csak sikeres olvasás után változik.
:::

:::solution for=gy-mentes
Ellenőrizd a sajátodat úgy, hogy mindegyik bajt előidézed: nevezd át a `lista.txt` fájlt, írj a listába egy nem létező nevet, majd egy `../titok.txt` sort. Mindegyik után nézd meg a kilépési kódot is: `$LASTEXITCODE`.

A `nevek` függvény azért nem lép ki a programból, mert nem tudja, ki hívja. A tesztnek például a kivétel kell, nem az, hogy a teszt is leálljon. Végül tedd verziókezelésbe; a `mentes` mappa a `.gitignore` fájlba való.
:::

## Ellenőrző kérdések

:::check id=k-hol-folytat objective=o1
A `try` blokk öt sorából a másodiknál kivétel keletkezik, és az `except` ág illik rá. Mi fut le ezután?

- [ ] A `try` blokk harmadik sora.
  A blokkba a program nem tér vissza.
- [x] Az `except` ág, majd a `try` szerkezet utáni sor.
  A harmadik, negyedik és ötödik sor kimarad.
- [ ] Az `except` ág, majd a `try` blokk az elejéről.
  Újrapróbálni csak ciklussal lehet.
:::

:::solution for=k-hol-folytat
Az `except` ág, és utána a szerkezet alatti sor.

Ezért nem mindegy, mi kerül a blokkba: ami az elbukó sor után áll, az kimarad, akkor is, ha semmi köze a hibához.
:::

:::check id=k-hatas objective=o1
Mi lesz a `lista` értéke? A blokk két sora: `lista.append("x")`, majd `int("x")`; az `except ValueError: pass` ág elkapja a hibát. A lista előtte üres volt.

- [ ] `[]`
  A kivétel nem vonja vissza a már lefutott sort.
- [x] `["x"]`
  Az `append` a hiba előtt lefutott, és a hatása megmaradt.
- [ ] A program leáll.
  Az ág illik a `ValueError` típusra.
:::

:::solution for=k-hatas
`["x"]`.

Ha a listába csak jó érték való, előbb az átalakítás jöjjön, és csak utána az `append`.
:::

:::check id=k-csalad objective=o2
Melyik `except` ág kapja el a hiányzó fájl kivételét?

- [ ] `except ValueError:`
  A `ValueError` egy másik ág a családban.
- [x] `except OSError:`
  A `FileNotFoundError` egyfajta `OSError`.
- [ ] `except PermissionError:`
  Az a testvére: az is `OSError`, de más baj.
:::

:::solution for=k-csalad
Az `except OSError:`.

Az ág a megnevezett típusra és minden leszármazottjára illik. A testvérekre nem.
:::

:::check id=k-szeles objective=o2 kind=choose
Egy program minden sort hibásnak jelez egy fájlban, pedig szemre jók. A ciklusban ez áll: `except Exception: print("Hibás sor")`. Mi az első lépésed?

- [ ] Kijavítom a fájl sorait.
  Még nem tudod, hogy a sorokkal van-e baj.
- [x] Az ágat a várt típusra szűkítem, és újrafuttatom.
  Ha a valódi hiba más típusú, a program leáll, és megmutatja a sorát.
- [ ] A `print` helyére `pass` kerül, hogy ne zavarjon.
  Ezzel az utolsó nyomot is eltünteted.
:::

:::solution for=k-szeles
A szűkítés.

A „minden sor” gyanús: ha tényleg az adat lenne rossz, néhány sor valószínűleg jó lenne. Ami minden sorban közös, az a program.
:::

:::check id=k-szint objective=o3 kind=choose
Egy program húsz kép kicsinyített változatát készíti el. Az egyik kép sérült, és a feldolgozó függvény kivételt ad. Hol legyen a `try`?

- [ ] A teljes ciklus körül.
  Az első sérült kép után a többi sem készülne el.
- [x] A cikluson belül, egy kép feldolgozása körül.
  A sérült kimarad, kiírod a nevét, a többi elkészül.
- [ ] A feldolgozó függvényben, és hiba esetén adjon vissza üres képet.
  Az üres kép jónak látszana, és senki nem tudná meg, mi történt.
:::

:::solution for=k-szint
Egy kép körül, a ciklusban.

A kérdés mindig az, mekkora darab nélkül van még értelme az eredménynek. Itt egy kép nélkül igen.
:::

:::check id=k-raise objective=o4
Miért jobb a függvényben `raise ValueError(…)`, mint `print("hibás adat")`?

- [ ] Mert a `raise` szebb üzenetet ír ki.
  A `raise` magától semmit nem ír ki.
- [x] Mert a hívó program is értesül róla, és nem kap rossz értéket.
  A kiírást csak ember látja, a program menne tovább.
- [ ] Mert a `print` függvényben nem használható.
  Használható, csak nem erre való.
:::

:::solution for=k-raise
Mert a hívó is értesül.

A függvény a kiírás után is visszaadna valamit, ha mást nem, `None` értéket, és azzal számolna tovább a program.
:::

:::check id=k-tesztel objective=o4 kind=choose
A `kor(ev)` függvénynek negatív évnél `ValueError` kivételt kell adnia. Melyik próba fogja meg, ha **elfelejtették** beleírni?

- [ ] `assert kor(2000) > 0`
  Ez jó adat, a hiányzó vizsgálat nem derül ki.
- [ ] `try: kor(-1)` és `except ValueError: pass`
  Ha nem jön kivétel, ez is csendben átmegy.
- [x] Egy segéd, amely igazat ad, ha jött `ValueError`, különben hamisat, és `assert szol(-1)`
  Ha a függvény nem szól, a segéd hamisat ad, és az `assert` megáll.
:::

:::solution for=k-tesztel
A harmadik.

A második a leggyakoribb tévedés: azt nézi, mi történik, **ha** jön a kivétel, azt nem, hogy **jött-e**.
:::

:::check id=k-felkesz objective=o5
Egy program `"w"` móddal megnyitja a jelentést, aztán kiszámolja a tartalmát, és közben hibára fut. Az `except` ág kiírja: „A régi jelentés maradt.” Igaz ez?

- [ ] Igaz, mert semmit nem írtunk bele.
  A kiürítés nem az íráskor történik.
- [x] Nem igaz, a fájl már üres.
  A `"w"` a megnyitáskor kiürített.
- [ ] Igaz, mert a `with` visszaállítja.
  A `with` csak bezárja.
:::

:::solution for=k-felkesz
Nem igaz.

Vagy számolj ki előbb mindent, és csak utána nyisd meg a kimenetet, vagy írj másik névre, és a végén cseréld le.
:::

:::check id=k-finally objective=o5
Az ideiglenes fájlt sikernél és hibánál is törölni kell. Hova írod a törlést?

- [ ] A `try` blokk végére.
  Hibánál oda már nem jut el a program.
- [ ] Az `except` ágba.
  Sikernél az nem fut le.
- [x] A `finally` ágba.
  Az mindkét esetben lefut.
:::

:::solution for=k-finally
A `finally` ágba.

A „mindenképp” szó a nyom. Ha a két esetben mást kell tenni, akkor viszont `except` és `else` kell.
:::

:::check id=k-kilepes objective=o6 kind=choose
Egy ütemező akkor küld értesítést, ha a program kilépési kódja nem 0. A program hiányzó bemenetnél ezt teszi: `print("Nincs bemenet.")`, és utána semmi más sora nincs. Mi történik?

- [ ] Jön értesítés, mert a program hibát írt ki.
  Az ütemező nem olvassa a szöveget.
- [x] Nem jön értesítés, mert a kilépési kód 0.
  A program rendben a végére ért. `raise SystemExit("Nincs bemenet.")` kell.
- [ ] Jön értesítés, mert a program nem végzett semmit.
  Ezt az ütemező nem tudja.
:::

:::solution for=k-kilepes
Nem jön értesítés.

A mondat az embernek szól, a kilépési kód a gépnek. A `SystemExit` szöveggel mindkettőt megadja.
:::

:::check id=k-rejt objective=o6 kind=choose
Egy ügyfélnek készülő program végére valaki ezt tenné: az egész főprogram egy `try` blokkban, és `except Exception: print("Váratlan hiba, hívja a rendszergazdát.")`. Mit mondasz?

- [ ] Jó ötlet, az ügyfél nem ijed meg.
  De a rendszergazda sem tud meg semmit.
- [x] Így elvész a hiba helye és típusa, és a kilépési kód is 0 lesz.
  A várható bajok kapjanak saját üzenetet, a programozási hiba maradjon látható.
- [ ] Mindegy, úgysem lesz hiba.
  Akkor az ág felesleges.
:::

:::solution for=k-rejt
Elvész belőle minden, ami a javításhoz kell.

Nagyobb programok a váratlan hibát teljes részletességgel naplófájlba írják, és az ügyfélnek adnak rövid üzenetet. Ezt a naplózásról szóló [37. fejezetben](chapter:P13b) építed meg.
:::

:::check id=k-tizedes objective=o2 kind=choose
Egy program árakat olvas egy fájlból, és ezzel áll le: `ValueError: could not convert string to float: '1290,50'`. Mit teszel először?

- [ ] `except ValueError: continue`, hogy a többi ár feldolgozható legyen.
  Ez egy jó árat dobna ki, és az összeg csendben kisebb lenne.
- [x] Megnézem az értéket: jó ár, tizedesvesszővel. Átalakítás előtt a vesszőt pontra cserélem.
  Az adat rendben van, a program várt túl szűk alakot.
- [ ] `except ValueError: ar = 0`, így legalább nem áll le.
  A nulla is ár. Aki az eredményt olvassa, ajándéknak hiszi.
- [ ] Kijavítom a fájlban a vesszőt pontra.
  Ma működne, a holnapi fájl viszont megint vesszővel jön.
:::

:::solution for=k-tizedes
Az értéket nézem meg.

A típus és a sor azt mondja meg, hol bukott el a program. Hogy mit kell tenni, azt az dönti el, hogy az érték jó-e, és ki állította elő.
:::

:::check id=k-ket-uzenet objective=o1
Egy program két visszakövetést ír ki, közöttük ezzel a mondattal: *During handling of the above exception, another exception occurred*. Az alsó: `NameError: name 'sorr' is not defined`. Mit jelent ez?

- [ ] A program kétszer futott le, és kétszer hibázott.
  Egyetlen futásról szól mindkettő.
- [x] Az eredeti hibát egy `except` ág elkapta, de az ágban is van egy elírás.
  A mondat azt jelenti: az első hiba kezelése közben jött a második.
- [ ] Valaki szándékosan beszédesebb hibára cserélte az eredetit.
  Akkor a `direct cause` mondat állna ott, és nem `NameError` lenne alul.
:::

:::solution for=k-ket-uzenet
Az ágban van elírás.

Az ilyen hiba sokáig rejtve marad, mert az `except` ág csak akkor fut le, ha baj van. Ezért kell a hibaágakat is kipróbálni, rossz adattal.
:::

## Vizsgafeladat

:::exam id=v-utalas objective="o2 o3 o4 o5" check=v_utalas
**Kötegelt utalás.** Az `egyenleg.txt` egyetlen egész számot tartalmaz, az `utalasok.txt` soronként egy utalást: `név;összeg`. A program levonja az utalásokat az egyenlegből, de csak akkor, ha **mindegyik** végrehajtható.

- Ha valamelyik fájl hiányzik: `Nincs egyenleg.txt.`, illetve `Nincs utalasok.txt.` üzenettel áll le. Ha mindkettő, elég az egyik.
- Ha az egyenleg nem egész szám: `Hibás egyenleg.` üzenettel áll le.
- Hibás a sor, ha nem két mezőből áll, vagy az összeg nem pozitív egész szám. Az üres sor nem hiba. Minden hibás sor jelenjen meg: `2. sor hibás: Kati;sok`, és a program álljon le: `1 hibás sor, nem történt utalás.`
- Ha az utalások összege nagyobb az egyenlegnél: `Nincs elég fedezet.` üzenettel áll le.
- Ha minden rendben, az `egyenleg.txt` az új egyenleget tartalmazza, a `naplo.txt` végére utalásonként egy sor kerül (`Kati: 12000`), a képernyőre pedig ennyi: `Új egyenleg: 80000`.
- Ha a program leáll, egyik fájl sem változhat.
:::

```file name=egyenleg.txt for="v-utalas ex22"
100000
```

```file name=utalasok.txt for="v-utalas ex22"
Kati;12000

Bence;8000
```

:::solution for=v-utalas
A leírás kétféle dolgot kér: vizsgálatokat és változtatásokat. A „csak akkor, ha mindegyik” miatt az összes vizsgálat előbb jön, és fájlt csak a program legvégén írunk. Innentől a sorrend magától adódik.

```python id=ex22 level=3
def olvas(fajl):
    """A fájl sorai sorvége jel nélkül; hiányzó fájlnál kilép."""
    try:
        with open(fajl, encoding="utf-8") as f:
            return f.read().splitlines()
    except FileNotFoundError:
        raise SystemExit(f"Nincs {fajl}.")


def utalas(sor):
    """(név, összeg) egy sorból; hibás sornál ValueError."""
    nev, szoveg = sor.split(";")
    osszeg = int(szoveg)
    if osszeg <= 0:
        raise ValueError(f"az összeg legyen pozitív, ez jött: {osszeg}")
    return nev, osszeg


try:
    egyenleg = int("".join(olvas("egyenleg.txt")))
except ValueError:
    raise SystemExit("Hibás egyenleg.")

utalasok = []
hibasak = 0
for szam, sor in enumerate(olvas("utalasok.txt"), start=1):
    if not sor.strip():
        continue
    try:
        utalasok.append(utalas(sor))
    except ValueError:
        print(f"{szam}. sor hibás: {sor}")
        hibasak += 1
if hibasak:
    raise SystemExit(f"{hibasak} hibás sor, nem történt utalás.")

uj = egyenleg - sum([osszeg for nev, osszeg in utalasok])
if uj < 0:
    raise SystemExit("Nincs elég fedezet.")

with open("naplo.txt", "a", encoding="utf-8") as f:
    for nev, osszeg in utalasok:
        print(f"{nev}: {osszeg}", file=f)
with open("egyenleg.txt", "w", encoding="utf-8") as f:
    print(uj, file=f)
print("Új egyenleg:", uj)
```

```output for=ex22
Új egyenleg: 80000
```

```file name=egyenleg.txt after=ex22
80000
```

```file name=naplo.txt after=ex22
Kati: 12000
Bence: 8000
```

Értékelési szempontok:

- minden vizsgálat megelőzi az első írást;
- minden hibás sor megjelenik, nem csak az első;
- a várható bajok egy-egy mondattal, hibát jelző kilépési kóddal zárulnak;
- nincs `except Exception`;
- a 0 és a negatív összeg is hibás.

Két fájl írása között elmehet az áram, és akkor a napló már új, az egyenleg még régi. Ezt fájlokkal nem lehet teljesen megoldani. Erre valók az adatbázisok tranzakciói, amelyekről később lesz szó.
:::

:::explain for=ex22
- L1-2: Két fájlt olvasunk ugyanúgy, ezért függvény lett belőle.
- L3-5: A teljes tartalom kell, soronként.
- L6-7: Ez a függvény csak ehhez a főprogramhoz készült, ezért itt kiléphet. Ha más program is használná, kivételt adna helyette.
- L10-11: Egy sor szabályai egy helyen.
- L12-13: A két mező és az egész szám: ezekről a Python szól.
- L14-15: A pozitív összegről nekünk kell.
- L16: A jó sorból pár lesz.
- L19-22: Az egyenleg egyetlen szám. A hiányzó fájl kivétele itt nem akad el, mert az `except ValueError` a `SystemExit` típusra nem illik.
- L24-25: A gyűjtő és a hibák száma.
- L26-28: Sorszám 1-től, üres sor kimarad.
- L29-33: Soronkénti `try`: minden hibát meg akarunk mutatni.
- L34-35: Itt dől el, hogy a köteg egyáltalán elindulhat-e.
- L37-39: A fedezet vizsgálata is az írás előtt van.
- L41-43: A napló végére, utalásonként egy sor.
- L44-46: Az új egyenleg a régi helyére, és a visszajelzés.
:::

## A saját programod

:::project id=pj-monitor builds_on="P8" thread=monitor check=pj_monitor wording=own
**A szervermonitor, 9. változat.** Eddig csak akkor működött, ha minden a helyén volt. Mostantól felügyelet nélkül is futhat: ha valami várható baj történik, megmondja, mi az, és nem rontja el a korábbi eredményt.

**Mit tudjon a program?** A 8. változat minden szabálya marad, ezekkel az eltérésekkel:

- Ha nincs `meresek.log`, a program ezzel áll le: `Nincs meresek.log.` A `jelentes.txt` és az `elozmeny.txt` nem változik.
- A hibás sor mellett az is megjelenik, **miért** hibás, a saját szavaiddal, például: `Hibás sor (4): hét mező kell, 5 van`. Négy ok lehet: nem hét mező; nem egész szám; a méret 0; a foglalt rész nagyobb a méretnél. Mindegyiknek más legyen a szövege.
- Ha nincs egyetlen jó mérés sem, a hibás sorok után a program ezzel áll le: `Nincs érvényes mérés.` A tegnapi `jelentes.txt` megmarad; a 8. változat ezt még felülírta.
- A határértékek egy `hatarok.txt` fájlból is jöhetnek, soronként `szerepkör;figyelmeztetés;kritikus`: `web;70;80`. Ami nincs benne, arra a beépített határ érvényes. Ha a fájl hiányzik, az nem hiba. Üres és `#` jellel kezdődő sor lehet benne.
- Ha a `hatarok.txt` valamelyik sora rossz (nem három mező, nem egész szám, vagy nem igaz, hogy 0 < figyelmeztetés < kritikus ≤ 100), a program leáll, az üzenet eleje: `hatarok.txt, 2. sor:`. Ilyenkor semmilyen fájl nem változik.
- A határértéket mostantól más írja be, ezért bármilyen egész szám jöhet. Ami pontosan a határon áll, az már számít: `web;58;70` esetén a 100-ból 58 foglalt `FIGYELEM`. Próbáld ki éppen ezt a számot.
- A `jelentes.txt` soha ne lehessen félkész, és a csere pillanatáig a tegnapi legyen a helyén.

**Amit te döntesz el:** melyik függvény szóljon kivétellel, és melyik szint válaszoljon rá. Gondold végig azt is, miért áll le a program egy rossz határértéknél, ha egy rossz mérésnél nem. Írás előtt készíts táblázatot: mi romolhat el, mekkora darabot érint, mi történjen.
:::

```file name=meresek.log for=pj-monitor
# időpont név szerepkör lemez foglalt memória foglalt
2027-03-03T08:00 web01 web 500 365 16384 9830
2027-03-03T08:00 db01 adatbázis 1000 860 65536 40000
2027-03-03T08:00 bk01 mentés 2000
2027-03-03T08:05 bk01 mentés 2000 1760 8192 1024
2027-03-03T08:10 web02 web 100 104 8192 4096
2027-03-03T08:15 web03 web 100 sok 8192 4096
```

```file name=hatarok.txt for=pj-monitor
# szerepkör;figyelmeztetés;kritikus
web;70;85
```

:::hint for=pj-monitor level=1
A 8. változat `rekord` függvénye `None` értékkel jelezte a hibás sort, ezért az ok elveszett. Írd át úgy, hogy `ValueError` kivételt adjon, az okkal. A `beolvas` ciklusa kapja el, és az üzenetet tegye a hibás sorok listájába.
:::

:::hint for=pj-monitor level=2
A főprogram sorrendje:

1. Határok.
2. Mérések.
3. A hibás sorok kiírása.
4. Van-e jó mérés?
5. A teljes jelentés elkészítése a memóriában.
6. Írás `jelentes.uj` néven, majd `replace`.
7. Előzmény.

A `hatarok(sorok)` függvény a [18. példa](example:ex14) mintájára teszi hozzá a sorszámot. Ha a `HATAROK` szótárat bővíted, az állapotot eldöntő függvényhez nem kell nyúlni.
:::

:::hint for=pj-monitor level=3
Ha az 58%-os próba `OK` állapotot ad, írasd ki a számolt százalékot formázás nélkül. A `58 / 100 * 100` értéke `57.99999999999999`, mert már az osztás eredménye is kerekített, és a szorzás ezt a hibát viszi tovább ([3. fejezet](chapter:P3)). Írd fel ugyanezt úgy, hogy az osztás maradjon a végére.
:::

:::solution for=pj-monitor
Miért áll le a program egy rossz határértéknél? Egy rossz mérés egyetlen szervert érint, és a hibás sor megjelenik. Egy rosszul beírt határ viszont azt jelenti, hogy a program **mást tart bajnak**, mint te. Ha csendben a beépített határral számolna, a jelentés jónak látszana, és nem lenne az. Ugyanaz a `ValueError`, más következmény, ezért más válasz.

A `jelentes.txt` ideiglenes fájlon át készül, így aki közben megnyitja, vagy a tegnapi teljes jelentést látja, vagy a mait.

A számoló függvények közül egyetlen sor változott, a `szazalek` függvényé: `resz * 100 / egesz`. Az egész számok szorzata pontos, és csak egy osztás marad, ezért ha a foglaltság éppen egész százalék, az eredmény is pontosan annyi. A régi sorrend 58%-nál `57.99999999999999`-et adott, a táblázatban pedig `58.0%` látszott: a jelentés 58%-ot mutatott, és mégis `OK` állt mellette. Eddig ez nem jöhetett elő, mert a beépített határok (70, 80, 85, 90, 95) mindkét sorrenddel pontosak. **Amikor egy rögzített szám beállítássá válik, a számítást is újra kell próbálni**, nem csak a beolvasást.

A többi számoló függvény maradt. A hibakezelés a széleken van: ahol az adat bejön, és ahol az eredmény kimegy.
:::

:::summary
- Kivételnél a `try` blokk hátralévő része kimarad. Ha egy ág illik rá, lefut, és a program a szerkezet után folytatódik. Ami már megtörtént, az megmarad.
- Szűk típus, szűk blokk. `except Exception` és `pass` helyett nevezd meg, mire számítasz.
- Várható baj: kezeld. Programozási hiba: hagyd leállni, és javítsd ki.
- Hibaüzenetnél négy kérdés: mi történt, hol, milyen értékkel, és jó-e az az érték? Ami jó, csak más alakú, azt átalakítod; ami kívülről jött rosszul, azt kezeled; amit a program rontott el, azt kijavítod.
- Az ágak közül az első illő fut le: előre a szűkebb típus. Annyi ág kell, ahány **más** teendő van.
- A kivétel felfelé megy a hívókon át. Ott kapd el, ahol tudod, mekkora darab maradhat ki.
- `raise ValueError(f"szabály, ez jött: {érték}")`: a függvény így jelzi, hogy nem tudja teljesíteni, amit ígért.
- `else`: ha nem volt kivétel. `finally`: mindenképp. Fájlnál a `with` elég.
- Előbb számolj, utána nyisd meg a kimenetet; vagy írj ideiglenes fájlba, és `replace`.
- `raise SystemExit("mi, hol, mit tegyél")`: érthető vég, 1-es kilépési kód. A `print` után a kód 0 marad.
- Próbáld ki mindegyik bajt, amelyre felkészültél. Amit nem idéztél elő, arról nem tudod, mit tesz a program.
- Következik a [22. fejezet](chapter:D3): dátumok és időpontok, vagyis mennyi idő telt el két mérés között.
:::
