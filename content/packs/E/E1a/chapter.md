---
id: E1a
title: "Hibakeresés I: előidézés, szűkítés, nyomkövetés"
title_en: "Debugging I: reproduce, narrow down, trace"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Egy hibajelentésből megbízhatóan előidézed a hibát, és a lehető legkisebb példára csökkented.", competency: debugging}
  - {id: o2, text: "Hibaüzenetből és köztes értékekből megmondod, melyik lépésnél tér el a program attól, amit várnál.", competency: debugging}
  - {id: o3, text: "Felezéssel megkeresed a hiba helyét egy hosszú adatsorban vagy egy több lépéses számításban.", competency: debugging}
  - {id: o4, text: "Hibanaplót vezetsz: tünet, feltevés, próba, eredmény, ok; a javítást teszttel zárod.", competency: debugging, own_work: true}
terms: [hibakeresés, tünet, ok, előidézés, legkisebb példa, visszakövetés, köztes érték, töréspont, felezés, feltevés, hibanapló]
exempt: {}
---

# Hibakeresés I: előidézés, szűkítés, nyomkövetés

A programod rossz eredményt ad. Ránézel a kódra, és jónak látszik. Átírsz egy sort, hátha. Nem az volt. Átírsz egy másikat. Fél óra múlva már nem tudod, melyik módosítás volt próbálkozás és melyik javítás, és közben egy új hiba is keletkezett.

Mindenki csinálta már így. A gyakorlott programozó nem azért gyorsabb, mert jobban látja a hibát, hanem mert **nem nézi** a kódot, hanem kérdéseket tesz fel neki. Ez a módszer a [[hibakeresés]], és ebben a fejezetben ezt tanulod meg: hogyan lesz a „valami nem jó” mondatból néhány perc alatt egy sorszám, és hogyan lesz a sorszámból olyan javítás, amelyben biztos vagy.

:::prereq chapter=D2
A [16. fejezetből](chapter:D2): az `assert`, a határértékek, és hogy hibajavítás előtt olyan tesztet írsz, amely elbukik.

Emellett a korábbi fejezetekből a függvényhívás menete kell, és az, hogy a hibaüzenet utolsó sora mondja meg, mi történt.
:::

## A tünet nem az ok

Egy futóverseny programja csapatok átlagidejét számolja. Tegnap még ment, ma leáll:

```python id=ex1 level=1
def masodperc(ido):
    perc, mp = ido.split(":")
    return int(perc) * 60 + int(mp)

def atlag(idok):
    osszeg = sum(masodperc(ido) for ido in idok)
    return osszeg / len(idok)

def osszesites(csapatok):
    for nev, idok in csapatok.items():
        print(nev, atlag(idok))

osszesites({"Kék": ["24:10", "26:30"]})
```

```output for=ex1
Kék 1520.0
```

:::explain for=ex1
- L1-3: A „perc:másodperc” alakú szövegből másodperc lesz. A `split` eredményét két névhez rendeljük, ezért a szövegnek **pontosan** két darabra kell szétesnie.
- L5-7: Egy csapat átlaga: minden időt átvált és összead, aztán oszt a létszámmal.
- L9-11: Az összes csapaton végigmegy, és kiírja az átlagukat. Három függvény hívja tehát egymást: `osszesites`, `atlag`, `masodperc`.
- L13: Ezzel az adattal még működik.
:::

A mai adatokkal, a saját gépen indítva:

```terminal id=t1 level=1 start=verseny
> python verseny.py
Kék 1520.0
Traceback (most recent call last):
  File "…\tanulas\verseny.py", line 16, in <module>
    osszesites({"Kék": ["24:10", "26:30"], "Piros": ["25:05", "DNF"]})
  File "…\tanulas\verseny.py", line 13, in osszesites
    print(nev, atlag(idok))
               ^^^^^^^^^^^
  File "…\tanulas\verseny.py", line 7, in atlag
    osszeg = sum(masodperc(ido) for ido in idok)
             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "…\tanulas\verseny.py", line 7, in <genexpr>
    osszeg = sum(masodperc(ido) for ido in idok)
                 ^^^^^^^^^^^^^^
  File "…\tanulas\verseny.py", line 2, in masodperc
    perc, mp = ido.split(":")
    ^^^^^^^^
ValueError: not enough values to unpack (expected 2, got 1)
```

:::explain for=t1
- L1: Az első csapat rendben van, a másodiknál leáll.
:::

:::concept id=fo-visszakovetes title="Visszakövetés"
**Milyen problémát old meg?** A hiba egy függvény mélyén keletkezett, amelyet egy másik hívott, azt pedig egy harmadik. Tudni kell, melyik úton jutott oda a program.

**Hogyan működik?** A [[visszakövetés]] (*traceback*) a hívások láncát mutatja. **Alulról felfelé** olvasd. Az utolsó sor mondja meg, mi történt. Fölötte az a hely, ahol: fájl, sor, függvény. Afölött az, aki őt hívta, és így tovább a főprogramig. A Python azt írja elé: *most recent call last*, a legutóbbi hívás van legalul. A `^^^` jelek a soron belül mutatják, melyik résznél tart. A `<module>` a főprogram, a `<genexpr>` a zárójelek közti `… for … in …` kifejezés.

**Miről ismered fel?** A kimenet így kezdődik: `Traceback (most recent call last)`. Ne ijesszen meg a hossza: a legalsó sorral kezdd, és onnan menj felfelé, amíg a saját kódodhoz érsz.

**Mire figyelj?** Az a sor, ahol a program megáll, gyakran teljesen jó. Itt is: a `split` helyesen dolgozik, csak olyan adatot kapott, amilyenre senki nem számított. Ha a legalsó hely nem a te fájlod, hanem egy könyvtáré, menj feljebb az első sorig, amelyet **te** írtál.
:::

:::claim id=c-visszakovetes
A hibaüzenet utolsó sora előtti rész a hiba környezetét mutatja: a hívások láncát, a forráskód soraival.
:::

Az utolsó sor első szava a hiba fajtája. Nem kell fejből tudni mindet, de mindegyikhez tartozik egy jó első kérdés:

| Hiba fajtája | Mit jelent? | Az első kérdés |
| --- | --- | --- |
| `NameError` | ilyen nevet nem ismer | Elírtam, vagy még nem kapott értéket ezen az ágon? |
| `TypeError` | ilyen típussal ezt nem lehet | Mi van a változóban: szám, szöveg vagy `None`? |
| `ValueError` | a típus jó, a tartalom nem | Pontosan milyen szöveget próbált átalakítani? |
| `IndexError` | nincs ennyi elem | Hány elemű a lista, és honnan jött a sorszám? |
| `KeyError` | nincs ilyen kulcs | Betűre pontosan ugyanaz a kulcs? Milyen kulcsok vannak? |
| `AttributeError` | ennek nincs ilyen metódusa | Tényleg az a típus, amelynek gondolom? |
| `ZeroDivisionError` | nullával osztana | Mikor lehet üres a lista, amelyiknek a hosszával osztok? |

A kérdések közös része: **mi van most a változóban?** Az üzenet a gyanút adja, a választ a program értékei.

:::exercise id=pb-nyom objective=o2 kind=predict ladder=try check=pb_nyom
**Olvasd el alulról.** Egy bolt programja így állt le (a `^` jelek sorai nélkül):

> `Traceback (most recent call last):`
> `File "bolt.py", line 21, in <module>`
> `    nyugta(["alma 3", "körte", "szilva 12"])`
> `File "bolt.py", line 15, in nyugta`
> `    osszeg += tetel(sor)`
> `File "bolt.py", line 8, in tetel`
> `    darab = int(sor.split()[1])`
> `IndexError: list index out of range`
:::

```python starter=pb-nyom
# Melyik függvényben állt meg a program?
megallt = "?"

# Melyik függvény hívta azt?
hivta = "?"

# Melyik listaelemnél történt? (a szöveg)
adat = "?"

# A "szilva 12" sor már sorra került? "igen" vagy "nem"
szilva = "?"
```

```python solves=pb-nyom
megallt = "tetel"
hivta = "nyugta"
adat = "körte"
szilva = "nem"
```

:::hint for=pb-nyom level=1
Az `IndexError` szerint a `split` eredményében nincs 1-es sorszámú elem. A három szöveg közül melyik esik egyetlen darabra?
:::

:::solution for=pb-nyom
Alulról: a `tetel` függvény 8. sorában állt meg, őt a `nyugta` hívta a 15. sorból. Hogy melyik adatnál, azt a visszakövetés **nem** írja ki, ki kellett következtetni: `"körte".split()` egyelemű lista, nincs `[1]` eleme. A szilva már nem került sorra.

Ha a lista ezer elemű volna, ránézésre nem menne. Ilyenkor a megállás elé kerül egy `print(f"{sor=}")`, és az utolsó kiírt sor a keresett adat.
:::

Két szót érdemes külön tartani. A [[tünet]] az, amit látsz: a program leáll az `atlag` közben. Az [[ok]] az, ami miatt történt: az egyik futó nem ért célba, és az ideje helyén ez áll: `DNF` (*did not finish*). A tünetet el lehet tüntetni úgy is, hogy az ok megmarad: például ha a rossz sort egyszerűen átugrod, elkészül egy átlag, amelyből hiányzik egy futó, és erről senki nem tud. Egy csendben rossz szám rosszabb, mint egy hibaüzenet.

A visszakövetés tehát megmondja a helyet, de azt nem, **melyik adatnál** történt. Ezt neked kell megkérdezned.

:::exercise id=pb-hely objective="o2" kind=program ladder=try check=pb_hely
**Az első saját sor.** Írj egy `hely(szoveg)` függvényt, amely egy visszakövetés szövegéből megadja a legalsó olyan helyet, amely **nem** könyvtárban van. A helyet tartalmazó sorok alakja: `  File "verseny.py", line 6, in atlag`. Egy fájl akkor könyvtári, ha az útvonalában szerepel a `Lib` mappa: `\Lib\`.

Az eredmény egy pár: a függvény neve és a sor száma egész számként. Ha nincs saját sor, az eredmény `None`.
:::

```python starter=pb-hely
SZOVEG = r'''Traceback (most recent call last):
  File "verseny.py", line 14, in <module>
    osszesites(csapatok)
  File "verseny.py", line 6, in atlag
    return mean(idok)
  File "…\Lib\statistics.py", line 510, in mean
    raise StatisticsError('mean requires at least one data point')
statistics.StatisticsError: mean requires at least one data point'''


def hely(szoveg):
    return None


print(hely(SZOVEG))
```

```python solves=pb-hely
SZOVEG = r'''Traceback (most recent call last):
  File "verseny.py", line 14, in <module>
    osszesites(csapatok)
  File "verseny.py", line 6, in atlag
    return mean(idok)
  File "…\Lib\statistics.py", line 510, in mean
    raise StatisticsError('mean requires at least one data point')
statistics.StatisticsError: mean requires at least one data point'''


def hely(szoveg):
    talalat = None
    for sor in szoveg.split("\n"):
        if sor.startswith('  File "') and "\\Lib\\" not in sor:
            reszek = sor.split(", ")
            talalat = (reszek[-1][3:], int(reszek[-2][5:]))
    return talalat


print(hely(SZOVEG))
```

:::hint for=pb-hely level=1
Menj végig a sorokon, és mindig jegyezd meg az utolsó megfelelőt: a végén az lesz a legalsó. A sort a vesszőknél vágva hátulról számold a darabokat, mert az útvonalban is lehet vessző.
:::

:::solution for=pb-hely
A ciklus nem áll meg az első találatnál, hanem felülírja: így marad meg a legalsó.

A `[-1]` és a `[-2]` a sor végétől számol, ezért mindegy, hány vessző van az útvonalban. Fejben ugyanezt csinálod: lentről indulsz, átugrod a könyvtár sorait, és megállsz a saját kódodnál.
:::

:::exercise id=pb-tunet objective="o1 o4" kind=design ladder=try check=pb_tunet
**Tünet vagy ok?** Egy színház jegyfoglalójáról hat mondat érkezett. Írd be mindegyikhez: `"tünet"` (amit látni), `"ok"` (ami miatt történik, és javítani lehet), vagy `"találgatás"` (sem nem látta senki, sem nem ellenőrizhető így).
:::

```python starter=pb-tunet
# „A 12. sor 5. széket ketten is megkapták.”
a = "?"

# „Biztos túlterhelt a szerver.”
b = "?"

# „A program előbb nyomtat, és csak utána jegyzi fel, hogy a szék elkelt.”
c = "?"

# „A foglalás gomb után harminc másodpercig nem történik semmi.”
d = "?"

# „Valami gond van az adatbázissal.”
e = "?"

# „A székek listája 0-tól számoz, a jegy 1-től, és a kiírásnál elmaradt a + 1.”
f = "?"
```

```python solves=pb-tunet
a = "tünet"
b = "találgatás"
c = "ok"
d = "tünet"
e = "találgatás"
f = "ok"
```

:::hint for=pb-tunet level=1
Az okból tudni lehet, mit kell átírni. A tünetet egy képernyőképpel lehetne igazolni.
:::

:::solution for=pb-tunet
Az `a` és a `d` megfigyelés: aki ott volt, látta. A `c` és az `f` megnevezi a program egy lépését, és azonnal látszik belőle a javítás.

A `b` és az `e` magabiztosan hangzik, de nem következik belőle semmi. Ettől még igaz lehet: feltevés lesz belőle, ha hozzáteszed, mit kellene látni, ha így volna. „Ha a szerver túlterhelt, akkor éjjel gyors.” Ez már ellenőrizhető.
:::

### Visszafelé: honnan jött ez az érték?

A visszakövetés megmutatja, hol állt meg a program. Az ok keresése innen **visszafelé** halad. Fogd azt az értéket, amelyik nem jó, és kérdezd meg, melyik sor állította elő. Aztán nézd meg, abba a sorba mi érkezett, és így tovább, amíg egy olyan helyre nem érsz, ahol a rossz érték született.

Egy zöldséges a napi bevételét számolja. Futtasd, és az üzenetből mondd meg: a szorzás melyik oldala `None`, és melyik sor adta neki ezt az értéket?

```python id=exhonnan level=2 expect=error
ARAK = {"alma": 450, "körte": 620}

def tetel(sor):
    aru, darab = sor.split(";")
    return aru, int(darab)

def bevetel(sorok):
    osszes = 0
    for sor in sorok:
        aru, darab = tetel(sor)
        ar = ARAK.get(aru)
        osszes += ar * darab
    return osszes

print(bevetel(["alma;3", "körte ;2"]))
```

```output for=exhonnan
TypeError: unsupported operand type(s) for *: 'NoneType' and 'int'
```

:::explain for=exhonnan
- L1: Két áru van, mindkettőnek ismerjük az árát.
- L3-5: Egy sorból az áru neve és a darabszám lesz.
- L7-12: Minden sornál előkeresi az árat, és hozzáadja a sor értékét. A `get` nem áll le, ha nincs ilyen kulcs, hanem `None` értéket ad ([7. fejezet](chapter:P7)).
- L13: Az eredményig már nem jut el.
- L15: A bemenet két sora. Nézd meg jól a másodikat.
:::

Az üzenet szerint `None` és egész szám nem szorozható össze. Kövesd visszafelé, és minden lépésnél kérdezd meg, rendben van-e az érték:

| Lépés visszafelé | Az érték itt | Rendben van? | Honnan jött? |
| --- | --- | --- | --- |
| `osszes += ar * darab` | `ar=None` | nem, egy árnak kellene lennie | az előtte álló sorból |
| `ar = ARAK.get(aru)` | `aru='körte '` | nem, **szóköz** van a végén | a `tetel` függvényből |
| `aru, darab = sor.split(";")` | `sor='körte ;2'` | ilyen a bemenet | aki a sort beírta |

Három lépés, és nem maradt kérdés. A szóközt egy sima `print` nem mutatta volna meg. Az idézőjelek árulják el, ezért ilyenkor `print(f"{aru=}")` vagy `print(repr(aru))` kell.

A lánc bármelyik pontján **lehetne** javítani, de az eredmény nem ugyanaz:

| Hol javítasz? | Mi lesz a `körte ;2` sorral? | És ha holnap elírva, `körde;2` jön? |
| --- | --- | --- |
| a megállásnál: `if ar is not None:` | kimarad, az összeg 1350, és erről senki nem tud | az is csendben kimarad |
| a keresésnél: `ARAK.get(aru, 0)` | nulla forintért megy el, az összeg megint 1350 | az is ingyen van |
| ahol a név bejön: `return aru.strip(), int(darab)` | jó, az összeg 2590 | újra megáll, és ez így helyes: ilyen áru nincs |

Az első kettő után nincs több hibaüzenet, a bevétel viszont hamis. **Ott javíts, ahol a rossz érték született vagy belépett**, ne ott, ahol kiderült.

:::exercise id=pb-honnan objective=o2 kind=predict ladder=try check=pb_honnan
**A leghosszabb dal.** Egy lejátszó a dalok hosszát kétféle alakban kapja: `3:20` (perc és másodperc), vagy csak másodpercben: `95`. A program így állt le: `TypeError: '>' not supported between instances of 'NoneType' and 'int'`, az utolsó előtti sorban.

```python runnable=false
def masodperc(ido):
    if ":" in ido:
        perc, mp = ido.split(":")
        return int(perc) * 60 + int(mp)

def leghosszabb(dalok):
    hosszak = []
    for cim, ido in dalok:
        hosszak.append(masodperc(ido))
    return max(hosszak)

print(leghosszabb([("Reggel", "3:20"), ("Eső", "95"), ("Part", "4:05")]))
```

Futtatás nélkül menj visszafelé az értéken.
:::

```python starter=pb-honnan
# Mi van a hosszak listában, amikor a max megkapja? (három elem)
hosszak = "?"

# Melyik dalnál keletkezett a rossz érték?
dal = "?"

# Melyik függvényben kell javítani: "leghosszabb" vagy "masodperc"?
hol = "?"

# Mi hiányzik onnan? "egy strip", "egy return" vagy "egy try"
mi = "?"
```

```python solves=pb-honnan
hosszak = [200, None, 245]
dal = "Eső"
hol = "masodperc"
mi = "egy return"
```

:::hint for=pb-honnan level=1
Játszd le a `masodperc` függvényt a `"95"` szöveggel. Az `if` hamis. Melyik sor jön ezután, és mit ad vissza egy függvény, amely `return` nélkül ér a végére ([5. fejezet](chapter:P5))?
:::

:::solution for=pb-honnan
Visszafelé: a `max` két elemet hasonlított össze, az egyik `None`. A lista elemeit a `masodperc` adta. A kettőspont nélküli időnél egyetlen `return` sem fut le, ezért `None` az eredmény.

A javítás egy sor a függvény végére: `return int(ido)`. Ha a `leghosszabb` függvényben dobnád ki a `None` elemeket, a hibaüzenet eltűnne, de egy 95 másodperces dal soha nem kerülne be a számításba, akkor sem, ha 9500 másodperces volna.
:::

## Idézd elő, aztán kicsinyítsd

Amíg nem tudod **bármikor** előidézni a hibát, addig azt sem fogod tudni, megjavítottad-e. Az első cél ezért nem a javítás, hanem egy olyan bemenet, amelynél mindig jelentkezik.

A második cél az, hogy ez a bemenet kicsi legyen. Kétszáz futó adatai között bármi lehet a baj. Két futónál alig marad kérdés. A csökkentés szinte gépiesen megy: hagyj el valamit, nézd meg, megvan-e még a hiba. Ha megvan, az elhagyott rész nem számított.

### Ha ötleted sincs, hol kezdd

A legrosszabb pillanat az, amikor a kód jó, az eredmény rossz, és semmi nem jut eszedbe. Ilyenkor ne ötletet keress, hanem tedd fel sorban ezeket a kérdéseket. Mindegyikre van válasz, és mindegyik elvesz valamennyit a lehetőségekből:

1. **Mit vártam, és mit kaptam?** Szó szerint, leírva. Meglepően sokszor itt derül ki, hogy a várakozás volt téves.
2. **Működött már valaha?** Ha igen, mi változott azóta: a kód, az adat vagy a gép? Erre a [15. fejezet](chapter:O7a) `git diff` parancsa a leggyorsabb.
3. **Mindig jelentkezik?** Ha nem: mi a közös azokban az esetekben, amikor igen?
4. **Mi a legkisebb bemenet, amellyel még megvan?**
5. **Melyik az utolsó pont, ahol az érték még biztosan jó?**

Az ötödik kérdésnél már nem ötletre van szükség, csak egy kiíratásra. A harmadik, a negyedik és az ötödik kérdéshez külön módszer tartozik. Ezek következnek, ebben a sorrendben.

### Néha jó, néha nem: mi a közös?

A bejelentések többsége így szól: „néha rossz”. A *néha* mögött mindig van egy feltétel, csak a bejelentő nem ismeri. Hogy megtaláld, gyűjts eseteket, és ne csak rosszakat. Egy könyvtár programja azt számolja, hány napig volt valakinél egy könyv:

| Eset | Kivétel | Visszahozás | A program szerint | Kézzel számolva |
| --- | --- | --- | --- | --- |
| 1. | március 3. | március 9. | 6 | 6 |
| 2. | március 28. | április 2. | **−26** | 5 |
| 3. | március 12. | március 30. | 18 | 18 |
| 4. | április 10. | április 24. | 14 | 14 |
| 5. | április 25. | május 1. | **−24** | 6 |

Írd össze, mi lehet a közös a két rosszban, és mindegyik gyanúhoz keress olyan **jó** esetet, amely ellene szól:

| Gyanú | Illik a két rosszra? | Szól ellene jó eset? |
| --- | --- | --- |
| a rövid kölcsönzést számolja rosszul | igen, 5 és 6 nap | az 1. is 6 nap, és jó: **elvetve** |
| az áprilissal van baja | igen, mindkettőben szerepel | a 4. végig április, és jó: **elvetve** |
| átnyúlik a következő hónapba | igen | nem, egyetlen jó sem ilyen: **marad** |

A munkát a jó esetek végezték el. Ha csak a két rosszat írod fel, könnyen az áprilist hibáztatod. A megmaradt gyanúból pedig azonnal kis példa lesz, a lehető legrövidebb kölcsönzés két hónap határán:

```python id=exkozos level=2
def napok(kivetel, vissza):
    """Két (hónap, nap) pár között eltelt napok száma."""
    return vissza[1] - kivetel[1]

for kivetel, vissza in [((3, 3), (3, 9)), ((4, 10), (4, 24)), ((3, 31), (4, 1))]:
    print(kivetel, vissza, napok(kivetel, vissza))
```

```output for=exkozos
(3, 3) (3, 9) 6
(4, 10) (4, 24) 14
(3, 31) (4, 1) -30
```

:::explain for=exkozos
- L1-3: Csak a két nap sorszámát vonja ki egymásból. A hónapot, vagyis a párok 0. elemét, meg sem nézi: ez az ok.
- L5: Két jó eset és a határon lévő.
- L6: Az utolsónak 1 napot kellene adnia.
:::

Most, hogy tudod, **mikor** rossz, a kódban már egyetlen kérdéssel jársz: hol kezeli a hónapváltást? Sehol. (A javítása hosszabb, mert a hónapok nem egyforma hosszúak. A [22. fejezetben](chapter:D3) kész eszközt kapsz hozzá.)

:::exercise id=pb-kozos objective=o1 kind=predict ladder=try check=pb_kozos
**Az uszoda pénztárgépe.** A szabály: 14 év alatt 900 Ft, 65 évtől 1100 Ft, mindenki másnak 1800 Ft, és hétvégén mindegyik 300 forinttal drágább. „Néha rossz árat ír ki”, mondja a pénztáros. Hat nyugtát kértél tőle:

| Sor | Kor | Nap | A gép szerint | A szabály szerint |
| --- | --- | --- | --- | --- |
| 1 | 13 | hétfő | 900 | 900 |
| 2 | 65 | szombat | 2100 | 1400 |
| 3 | 40 | vasárnap | 2100 | 2100 |
| 4 | 70 | szombat | 1400 | 1400 |
| 5 | 65 | szerda | 1800 | 1100 |
| 6 | 14 | kedd | 1800 | 1800 |
:::

```python starter=pb-kozos
# Valaki szerint csak hétvégén rossz. Melyik ROSSZ sor cáfolja meg?
nem_a_hetvege = "?"

# Más szerint a nyugdíjas kedvezmény egyáltalán nem működik. Melyik JÓ sor cáfolja meg?
nem_a_kedvezmeny = "?"

# Milyen korral idézed elő biztosan a hibát?
kor = "?"

# Melyik feltétel állhat a programban? "kor > 65", "kor >= 65" vagy "kor < 65"
feltetel = "?"
```

```python solves=pb-kozos
nem_a_hetvege = 5
nem_a_kedvezmeny = 4
kor = 65
feltetel = "kor > 65"
```

:::hint for=pb-kozos level=1
Karikázd be a két rossz sort. Miben egyeznek, és miben különböznek? Amiben különböznek, az nem lehet a feltétel.
:::

:::solution for=pb-kozos
A két rossz sorban a nap más, a kor ugyanaz. A 4. sor nyugdíjasa jó árat kapott, tehát a kedvezmény működik, csak a **határon** nem. A program `kor > 65` feltétellel dolgozik a „65 évtől” helyett.

A pénztáros mondatából ez nem derült ki, hat nyugtából igen. Ha legközelebb azt hallod, hogy „néha”, két dolgot kérj: egy rosszat és egy hozzá nagyon hasonló jót.
:::

### Egyre kisebb bemenet

Egy futóverseny átlagideje néha fél másodperccel kevesebb, mint amit kézzel számolnak. Ezzel a hat idővel biztosan előjön: 24:10, 26:30, 25:05, 31:00, 28:45, 24:59. A program 1604 másodpercet ad, kézzel 1604,83 jön ki.

Hat szám közül melyik számít? Hagyj el sorban egyet-egyet, és minden alkalommal kérdezd meg: megvan-e **még** a hiba?

| Elhagyod | Marad | Program | Kézzel | Megvan a hiba? | Tehát |
| --- | --- | --- | --- | --- | --- |
| 24:10 | a másik öt | 1635 | 1635,8 | igen | nem kellett, végleg kimarad |
| 26:30 | 25:05, 31:00, 28:45, 24:59 | 1647 | 1647,25 | igen | kimarad |
| 25:05 | 31:00, 28:45, 24:59 | 1694 | 1694,67 | igen | kimarad |
| 31:00 | 28:45, 24:59 | 1612 | 1612 | **nem** | fontos, visszateszed |
| 28:45 | 31:00, 24:59 | 1679 | 1679,5 | igen | kimarad |
| 24:59 | 31:00 | 1860 | 1860 | **nem** | fontos, visszateszed |

Hat próba után két idő maradt. Ennyi lépést papíron is végig lehet vinni, kétszáz futóval már nem. A következő program ugyanezt a táblázatot járja be. Egyetlen új dolog van benne: neki azt is meg kell mondani, **mikor hibás** egy eredmény.

```python id=ex2 level=2
def atlag(idok):
    osszeg = 0
    for ido in idok:
        perc, mp = ido.split(":")
        osszeg += int(perc) * 60 + int(mp)
    return osszeg // len(idok)

def hibas(idok):
    mp = 0
    for ido in idok:
        mp += int(ido[:2]) * 60 + int(ido[3:])
    return atlag(idok) != mp / len(idok)

idok = ["24:10", "26:30", "25:05", "31:00", "28:45", "24:59"]
print("eredeti:", len(idok), "adat, hibás:", hibas(idok))
i = 0
while i < len(idok):
    nelkule = idok[:i] + idok[i + 1:]
    if nelkule and hibas(nelkule):
        idok = nelkule
    else:
        i += 1
print("legkisebb:", idok, atlag(idok))
```

```output for=ex2
eredeti: 6 adat, hibás: True
legkisebb: ['31:00', '24:59'] 1679
```

:::explain for=ex2
- L1-6: A vizsgált függvény összead, majd oszt. Néha fél másodpercnyivel eltér a kézzel számolt átlagtól.
- L8-12: Ahhoz, hogy a gép keresse a legkisebb példát, neki kell eldöntenie, hibás-e egy eredmény. Ezért az átlagot egy másik úton is kiszámoljuk: a szöveg elejéből és végéből, és a `/` jellel osztva. Ha a kettő eltér, megvan a hiba.
- L14-15: Hat adat, amelynél a hiba jelentkezik. Az első lépés mindig ez: tényleg előidézi-e?
- L16-18: Sorban minden elemre megnézzük, milyen lenne a lista **nélküle**.
- L19-20: Ha nélküle is hibás az eredmény, az az elem nem kellett a hibához, végleg elhagyjuk. Az `i` nem nő, mert a helyére a következő elem csúszott.
- L21-22: Ha nélküle eltűnt a hiba, akkor az az elem fontos: marad, és továbblépünk.
- L23: A végeredmény két futó. Ennyi adatnál a hibát már fejben is követni lehet.
:::

Ugyanaz a két idő maradt, mint a táblázatban, és ezeket már fejben is ki lehet számolni: 31:00 az 1860, 24:59 az 1499 másodperc, az összegük 3359, a fele 1679,5. A függvény 1679-et ad: a `//` elhagyja a törtrészt. A kis példa szinte rámutat az okra.

:::concept id=fo-elo title="Előidézés és legkisebb példa"
**Milyen problémát old meg?** A „néha rossz” nem vizsgálható. Amíg a hiba magától jön és megy, minden módosítás után csak reménykedsz.

**Hogyan működik?** Az [[előidézés]] azt jelenti, hogy ismered azt a bemenetet és azokat a lépéseket, amelyek után a hiba **mindig** jelentkezik. A [[legkisebb példa]] az a bemenet, amelyből már semmit nem lehet elhagyni úgy, hogy a hiba megmaradjon. Közben minden elhagyott elem egy kizárt gyanúsított.

**Miről ismered fel?** „Néha rossz.” „Nálam működik.” „Kétszáz sornál leáll.” Ezekből a mondatokból hiányzik az, hogy **mikor**. Akkor is ez kell, ha segítséget kérsz: a legkisebb példából gyakran magadtól rájössz az okra, mielőtt elküldenéd. A végén ez lesz a regressziós teszted.

**Mire figyelj?** Figyeld, hogy **ugyanaz** a hiba maradjon meg, ne egy másik. Ha a csökkentés közben üres listáig jutsz, és nullával osztás miatt áll le a program, az már egy másik történet. Ezért van a fenti ciklusban a `nelkule and` rész.
:::

:::claim id=c-minimalis
A jó hibapélda a lehető legkevesebb kódot tartalmazza, amely ugyanazt a hibát mutatja.
:::

:::exercise id=pb-kicsi objective="o1" kind=program ladder=try check=pb_kicsi
**Melyik kettő együtt?** Egy lejátszási lista két dala együtt okoz hibát; külön-külön egyik sem. Írj egy `legkisebb(elemek, hibas)` függvényt. A `hibas` egy függvény: egy listára `True`, ha a hiba jelentkezik. Hagyj el elemeket egyenként, amíg lehet, és add vissza, ami marad, az eredeti sorrendben. Ha az eredeti lista sem hibás, az eredmény `None`.
:::

```python starter=pb-kicsi
def legkisebb(elemek, hibas):
    return elemek


print(legkisebb([5, 8, 3, 9, 1], lambda lista: 8 in lista and 1 in lista))
```

```python solves=pb-kicsi
def legkisebb(elemek, hibas):
    if not hibas(elemek):
        return None
    i = 0
    while i < len(elemek):
        nelkule = elemek[:i] + elemek[i + 1:]
        if hibas(nelkule):
            elemek = nelkule
        else:
            i += 1
    return elemek


print(legkisebb([5, 8, 3, 9, 1], lambda lista: 8 in lista and 1 in lista))
```

:::hint for=pb-kicsi level=1
Ha egy elemet elhagytál, a helyére a következő csúszik. Ilyenkor az `i` maradjon, különben kihagysz valakit.
:::

:::solution for=pb-kicsi
Az első feltétel az előidézés: ha a teljes lista sem hibás, nincs mit kicsinyíteni, és ezt jobb kimondani, mint visszaadni egy ártatlan listát.

Az új lista szeleteléssel készül, ezért a hívó eredeti listája érintetlen marad. Az `elemek.pop(i)` tömörebb volna, de a hívó adatát is elrontaná.
:::

## Nézz bele: köztes értékek

Ha a program nem áll le, csak rosszat ad, nincs visszakövetés. Ilyenkor te döntöd el, hol akarsz belenézni. Egy több lépéses számításnál a kérdés mindig ugyanaz: **melyik lépésig volt még jó?**

A verseny eredménylistája rossz sorrendet ad. A 9:58-as futó a lista végén van:

```python id=ex3 level=2
def eredmenylista(sorok):
    parok = [sor.split(";") for sor in sorok]
    print(f"1. {parok=}")
    befutok = [(ido, nev.strip()) for nev, ido in parok if ido != "DNF"]
    print(f"2. {befutok=}")
    rendezve = sorted(befutok)
    print(f"3. {rendezve=}")
    return [nev for ido, nev in rendezve]

print(eredmenylista(["Anna;10:02", "Béla;9:58", "Cili ;DNF", "Dani;11:40"]))
```

```output for=ex3
1. parok=[['Anna', '10:02'], ['Béla', '9:58'], ['Cili ', 'DNF'], ['Dani', '11:40']]
2. befutok=[('10:02', 'Anna'), ('9:58', 'Béla'), ('11:40', 'Dani')]
3. rendezve=[('10:02', 'Anna'), ('11:40', 'Dani'), ('9:58', 'Béla')]
['Anna', 'Dani', 'Béla']
```

:::explain for=ex3
- L1-3: Az első lépés a sorok felvágása, és rögtön megnézzük az eredményét. Az `f"{nev=}"` a változó **nevét és értékét** is kiírja, idézőjelekkel. Ezért jobb, mint a sima `print`: látszik a szöveg és a szám közti különbség.
- L4-5: A második lépés kiszűri azokat, akik nem értek célba, és a párt megfordítja, hogy az idő álljon elöl. Ezután is megnézzük, mi lett belőle.
- L6-7: A harmadik lépés a rendezés. A kiírások közül az az első érdekes, amelyik már mást mutat, mint amit vártál: a hiba az előtte lévő lépésben van.
- L8: Az eredmény már csak a neveket tartalmazza.
- L10: Kis bemenet, amelyben minden fontos eset benne van: kétjegyű és egyjegyű perc, és egy feladó versenyző.
:::

Az 1. és a 2. sor jó. A 3. nem: a `'9:58'` a `'11:40'` mögött áll. Az idők **szövegként** rendeződtek, és a `9` karakter nagyobb, mint az `1`. A hiba tehát a rendezésnél vált láthatóvá, az oka viszont az, hogy a 2. lépés szöveget adott tovább szám helyett.

:::figure id=f-nyom src=nyom.svg alt="Egy számítás négy állomása nyilakkal: bemenet, vágás, szűrés, rendezés, eredmény. A bemenet, a vágás és a szűrés mellett pipa, a rendezés és az eredmény mellett kereszt. A szűrés és a rendezés közé mutató nyíl fölött felirat: itt romlott el."
Az eredményről tudjuk, hogy rossz, a bemenetről, hogy jó. A keresett hely ott van, ahol a kettő találkozik.
:::

:::concept id=fo-koztes title="Köztes érték, töréspont"
**Milyen problémát old meg?** A kód azt mondja meg, mit **kellene** tennie a programnak. Azt, hogy mit tesz valójában, csak futás közben lehet megnézni.

**Hogyan működik?** A [[köztes érték]] az, ami két lépés között a változókban van. A legegyszerűbb módszer kiíratni. A második a lépésenkénti futtatás: a StackLabban a *Lépésenként* gomb, a saját gépeden a szerkesztő hibakeresője. Ott [[töréspont|töréspontot]] teszel egy sorra (kattintás a sorszám elé), F5-tel indítasz, és a program ott megáll. Minden változó értéke látszik, az F10 pedig egy sorral továbblép.

**Miről ismered fel?** Nincs hibaüzenet, csak rossz szám, és a számítás több lépésből áll. Mielőtt megnéznéd egy lépés értékét, **mondd ki, mit vársz**. Ha egyezik, az a lépés tisztázva van. Ha nem, megvan a hely, ahonnan visszafelé kell menni.

**Mire figyelj?** A kiíratás is módosítás. A végén vedd ki mindet; a `git diff` megmutatja, maradt-e. És ne írass ki mindent: ötven sor kimenetben ugyanúgy keresgélni kell, mint a kódban.
:::

:::exercise id=pb-lepes objective="o2" kind=program ladder=try check=pb_lepes
**Az első eltérés.** Írj egy `elso_elteres(lepesek, bemenet, vartak)` függvényt. A `lepesek` függvények listája: az első a bemenetet kapja, minden további az előző eredményét. A `vartak` a lépések utáni várt értékek.

Add vissza az első olyan lépés sorszámát (1-től), amelynek az eredménye eltér a várttól, vagy `None` értéket, ha mind egyezik. Az eltérés utáni lépéseket már **ne** futtasd le: rossz adattal akár le is állhatnak.
:::

```python starter=pb-lepes
def elso_elteres(lepesek, bemenet, vartak):
    return None


LEPESEK = [lambda s: s.split(";"), lambda lista: sorted(lista), lambda lista: lista[0]]
print(elso_elteres(LEPESEK, "10;9;30", [["10", "9", "30"], ["9", "10", "30"], "9"]))
```

```python solves=pb-lepes
def elso_elteres(lepesek, bemenet, vartak):
    ertek = bemenet
    for sorszam, (lepes, vart) in enumerate(zip(lepesek, vartak), 1):
        ertek = lepes(ertek)
        if ertek != vart:
            return sorszam
    return None


LEPESEK = [lambda s: s.split(";"), lambda lista: sorted(lista), lambda lista: lista[0]]
print(elso_elteres(LEPESEK, "10;9;30", [["10", "9", "30"], ["9", "10", "30"], "9"]))
```

:::hint for=pb-lepes level=1
Egyetlen változó viszi tovább az értéket lépésről lépésre. A `zip` párba állítja a lépést a várt értékével.
:::

:::solution for=pb-lepes
A `return` azonnal kilép, ezért a hibás érték nem jut tovább.

A fejben végzett munka itt a `vartak` lista: a gép csak összehasonlít. Aki nem tudja megmondani, minek kellene lennie a 2. lépés után, az még nem a hibát keresi, hanem a feladatot tanulja. Ez is hasznos, csak jó tudni, melyiknél tartasz.
:::

:::exercise id=pb-ugyanaz objective=o2 kind=debug ladder=try recalls="F3.o4" check=pb_ugyanaz
**Megvan, mégsem találja.** Egy könyvtárban az olvasó nevét a pultnál gépelik be, a kölcsönzések listája egy másik gépről érkezik. A bejelentés: *„Kiss Rékánál két könyv van, a program mégis üres listát ad. Nagy Gábornál jó.”* Valaki már kiíratta a két nevet, és ezt látta:

```text
nev='Kiss Réka' olvaso='Kiss Réka' egyezik: False
```

1. Keress egy másik kiíratást, amely már **különbséget** mutat a két név között.
2. Javítsd ki a `konyvei` függvényt. A másféle írás bármelyik oldalon előfordulhat. Ami viszont valóban más név, az maradjon más: `Kiss Réka` és `Kiss Reka` két külön olvasó.
:::

```python starter=pb-ugyanaz
KOLCSONZESEK = ["Nagy Gábor;Dűne", "Kiss Réka;Rumini", "Kiss Réka;Momo"]


def konyvei(nev, sorok):
    cimek = []
    for sor in sorok:
        olvaso, cim = sor.split(";")
        if olvaso == nev:
            cimek.append(cim)
    return cimek


print(konyvei("Nagy Gábor", KOLCSONZESEK))
print(konyvei("Kiss Réka", KOLCSONZESEK))
```

```python solves=pb-ugyanaz
import unicodedata

KOLCSONZESEK = ["Nagy Gábor;Dűne", "Kiss Réka;Rumini", "Kiss Réka;Momo"]


def egyseges(szoveg):
    return unicodedata.normalize("NFC", szoveg)


def konyvei(nev, sorok):
    cimek = []
    for sor in sorok:
        olvaso, cim = sor.split(";")
        if egyseges(olvaso) == egyseges(nev):
            cimek.append(cim)
    return cimek


print(konyvei("Nagy Gábor", KOLCSONZESEK))
print(konyvei("Kiss Réka", KOLCSONZESEK))
```

:::hint for=pb-ugyanaz level=1
A kiírás szerint a két szöveg egyforma, az `==` szerint nem. Mit lehet még kérdezni egy szövegről azon kívül, hogy hogyan néz ki? Kezdd a legegyszerűbbel: hány karakterből áll?
:::

:::hint for=pb-ugyanaz level=2
Kilenc és tíz. Az `ascii(olvaso)` a helyét is megmutatja. Hogy miért áll egy `é` néha két karakterből, és hogyan lesz a két írásmódból egy, azt a [10. fejezetben](chapter:F3) láttad.
:::

:::solution for=pb-ugyanaz
A `len` az egyik névre 9, a másikra 10. Az `ascii(olvaso)` eredménye `'Kiss Re\u0301ka'`: az `é` itt egy `e` betű és egy külön ékezet. Gábor azért volt jó, mert az ő nevében az `á` mindkét gépen egyetlen karakter.

Az `f"{x=}"` elárulja a típust és a felesleges szóközt, de ezt nem, mert a képernyő a két írásmódot ugyanúgy rajzolja ki. Ha egy köztes érték jónak **látszik**, a gép mégsem egyezteti, kérdezz rá másképp ugyanarra az értékre: `len`, `type`, `ascii`.

Az ékezetek teljes elhagyása is megoldaná Réka gondját, csak összekeverné Kiss Rékát Kiss Rekával. A javítás akkor jó, ha a hibát tünteti el, a valódi különbséget nem.
:::

## Szűkíts: mindig a felét

Egy napi fájlban háromezer mérés van, és valahol az egyik elrontja az összesítést. Egyenként kipróbálni reménytelen. Kérdezd meg inkább ezt: **az első ezerötszázzal** is jelentkezik?

```python id=ex4 level=2
meresek = [20 + i % 7 for i in range(3000)]
meresek[1874] = -999

def hibas(adatok):
    return min(adatok) < -50

jo, rossz, probak = 0, len(meresek), 0
while rossz - jo > 1:
    kozep = (jo + rossz) // 2
    probak += 1
    if hibas(meresek[:kozep]):
        rossz = kozep
    else:
        jo = kozep
print(f"{rossz}. adat: {meresek[rossz - 1]}, {probak} próba")
```

```output for=ex4
1875. adat: -999, 12 próba
```

:::explain for=ex4
- L1-2: Háromezer mérés 20 és 26 fok között, és köztük egy elromlott: a műszer −999-cel jelzi, hogy nem tudott mérni.
- L4-5: Ez a kérdés bármennyi adatra feltehető, és igen vagy nem a válasz. Enélkül nem lehet felezni.
- L7: A két ismert végpont: nulla adattal biztosan jó, az összessel biztosan rossz.
- L8-10: Amíg a jó és a rossz nem szomszédos, a kettő közepén kérdezünk. A `probak` csak azt számolja, hányszor kellett.
- L11-12: Ha az első `kozep` darab adattal már jelentkezik a hiba, a rossz adat ezek között van, tehát a felső határ jön lejjebb.
- L13-14: Ha nem, hátrébb kell keresni, tehát az alsó határ megy feljebb.
- L15: A végén a `rossz` az első olyan darabszám, amellyel a hiba jelentkezik, vagyis az utoljára bevett adat a hibás. A lista 0-tól számoz, ezért kell a `- 1`.
:::

:::concept id=fo-felezes title="Felezés"
**Milyen problémát old meg?** Sok a gyanúsított, és mindegyik egyformán gyanús.

**Hogyan működik?** A [[felezés]] során egyetlen próba kizárja a gyanúsítottak felét. Ehhez két biztos pont kell: egy, ahol még jó, és egy, ahol már rossz. A kettő között középen kérdezel, és az egyik végpontot odahúzod. Háromezer adathoz tizenkét kérdés elég, egymillióhoz húsz.

**Miről ismered fel?** Hosszú a sor, és a két végéről tudsz valamit: az eleje még jó, a vége már rossz. Ez lehet adatsor (melyik elem?), számítás (a középső lépés után még jó?), beállítás (a felét visszaállítva is rossz?) vagy előzmény (melyik commit?).

**Mire figyelj?** Csak akkor működik, ha a jó és a rossz között **egyetlen** váltás van. Ha két hibás adat van, az elsőt találod meg; javítás után kezdd újra. Ha a hiba véletlenszerűen jön, a felezés félrevisz.
:::

:::claim id=c-felezes
Nagy rendszernél a felezés gyorsabb a sorban haladásnál: kettéosztod a rendszert, eldöntöd, melyik fele működik rendben, és ezt ismétled.
:::

:::exercise id=pb-utvonal objective=o3 kind=predict ladder=try check=pb_utvonal
**Merre lép?** Tizenhat láda alma közül a sorban valahol megbújik egy romlott, és egy szaglóműszer annyit tud megmondani, van-e romlott az **első n ládában**. A [7. példa](example:ex4) módszerével keresel: `jo = 0`, `rossz = 16`. A romlott a 11. ládában van, de ezt csak mi tudjuk.
:::

```python starter=pb-utvonal
# Melyik n értékekkel kérdezed meg a műszert, sorban?
kerdesek = [8]

# Hány kérdés kellene egy 64 ládás sorhoz?
hatvannegy = "?"
```

```python solves=pb-utvonal
kerdesek = [8, 12, 10, 11]
hatvannegy = 6
```

:::hint for=pb-utvonal level=1
Két számot jegyezz: `jo` és `rossz`. A kérdés mindig a kettő fele. Az első 8 ládában nincs romlott, tehát a `jo` lesz 8.
:::

:::solution for=pb-utvonal
| `jo` | `rossz` | kérdés | van benne romlott? |
| --- | --- | --- | --- |
| 0 | 16 | 8 | nincs, `jo = 8` |
| 8 | 16 | 12 | van, `rossz = 12` |
| 8 | 12 | 10 | nincs, `jo = 10` |
| 10 | 12 | 11 | van, `rossz = 11` |

A kettő szomszédos, tehát a 11. a romlott. Tizenhatnál négy kérdés kellett, és minden duplázás csak **egyet** ad hozzá: 32-nél öt, 64-nél hat.
:::

Ugyanez a módszer egy számítás lépései között is működik. Itt nincs műszer: neked kell megmondanod minden értékről, hogy jó-e.

:::viz id=v-nyomozas kind=probe
```json
{"title": "Melyik lépés rontotta el?", "items": [{"title": "Egy könyvesbolt napi bevételéből szállítási költséggel együtt számla készül. Ha egy könyvből összesen 5000 forint fölött fogyott, arra 10% kedvezmény jár; 10 000 forint alatt a szállítás 990 forint.", "input": "['Dűne;2;3490', 'Micimackó; 1;2990', 'Dűne;1;3490']", "want": "'Fizetendő: 12413 Ft'", "steps": [{"does": "sorok felvágása a pontosvesszőnél", "code": "[sor.split(\";\") for sor in x]", "value": "[['Dűne', '2', '3490'], ['Micimackó', ' 1', '2990'], ['Dűne', '1', '3490']]"}, {"does": "a darab és az ár számmá alakítása", "code": "[(cim, int(db), int(ar)) for cim, db, ar in x]", "value": "[('Dűne', 2, 3490), ('Micimackó', 1, 2990), ('Dűne', 1, 3490)]"}, {"does": "darab szorozva az árral", "code": "[(cim, db * ar) for cim, db, ar in x]", "value": "[('Dűne', 6980), ('Micimackó', 2990), ('Dűne', 3490)]"}, {"does": "összevonás könyvenként", "code": "dict(x)", "value": "{'Dűne': 3490, 'Micimackó': 2990}", "want": "{'Dűne': 10470, 'Micimackó': 2990}"}, {"does": "10% kedvezmény 5000 forint fölött", "code": "{cim: ar * 90 // 100 if ar > 5000 else ar for cim, ar in x.items()}", "value": "{'Dűne': 3490, 'Micimackó': 2990}"}, {"does": "végösszeg", "code": "sum(x.values())", "value": "6480"}, {"does": "szállítás hozzáadása 10 000 forint alatt", "code": "x + 990 if x < 10000 else x", "value": "7470"}, {"does": "kiírás", "code": "f\"Fizetendő: {x} Ft\"", "value": "'Fizetendő: 7470 Ft'"}], "fixed": "{cim: sum(ar for c, ar in x if c == cim) for cim, _ in x}", "why": "A dict(…) egy kulcshoz egy értéket tart meg: a második Dűne-sor felülírta az elsőt. A hiányzó 6980 forint miatt nincs kedvezmény, és szállítási költség is került a számlára. Egyetlen rossz lépésből így lett három furcsaság."}, {"title": "Három nap méréseiből a legmelegebb nap neve kell nagybetűvel. A 10 foknál hidegebb napok nem számítanak.", "input": "'kedd 14.5, szerda 9, csütörtök 21'", "want": "'CSÜTÖRTÖK'", "steps": [{"does": "felvágás a vesszőknél", "code": "x.split(\",\")", "value": "['kedd 14.5', ' szerda 9', ' csütörtök 21']"}, {"does": "a szélső szóközök levágása", "code": "[resz.strip() for resz in x]", "value": "['kedd 14.5', 'szerda 9', 'csütörtök 21']"}, {"does": "nap és érték szétválasztása", "code": "[resz.split() for resz in x]", "value": "[['kedd', '14.5'], ['szerda', '9'], ['csütörtök', '21']]"}, {"does": "az érték számmá alakítása", "code": "[(nap, float(fok)) for nap, fok in x]", "value": "[('kedd', 14.5), ('szerda', 9.0), ('csütörtök', 21.0)]"}, {"does": "a 10 foknál hidegebbek kihagyása", "code": "[par for par in x if par[1] >= 10]", "value": "[('kedd', 14.5), ('csütörtök', 21.0)]"}, {"does": "rendezés, a legmelegebb elöl", "code": "sorted(x, key=lambda par: par[1])", "value": "[('kedd', 14.5), ('csütörtök', 21.0)]", "want": "[('csütörtök', 21.0), ('kedd', 14.5)]"}, {"does": "az első nap neve", "code": "x[0][0]", "value": "'kedd'"}, {"does": "nagybetűsítés", "code": "x.upper()", "value": "'KEDD'"}], "fixed": "sorted(x, key=lambda par: par[1], reverse=True)", "why": "A rendezés növekvő sorrendet ad, ezért a leghidegebb nap került előre. A két utolsó lépés hibátlanul dolgozott, csak rossz listát kapott."}]}
```
Az eredmény rossz, a bemenet jó, és nyolc lépés van a kettő között. Kérdezz rá annyi lépésre, amennyire kell, és mindegyiknél döntsd el, jó-e még az érték. Az ábra kizárja, amit a válaszod kizár. Háromnál több kérdésre egyik esetnél sincs szükség.
:::

:::exercise id=pb-felez objective="o3" kind=program ladder=try check=pb_felez
**Hányadik oldalon?** Egy könyvet oldalanként tördel egy program. Az elejétől számított oldalszám egy ideig jó, aztán valahol elcsúszik, és onnantól végig rossz. A `rossz(oldal)` függvény megnéz egy oldalt, és `True`, ha ott már rossz a szám. Az 1. oldal biztosan jó, az utolsó biztosan rossz.

Írj egy `elcsuszas(utolso, rossz)` függvényt, amely megadja az első rossz oldalt. Egy oldal megnézése lassú: ezer oldalnál legfeljebb **tízszer** hívd meg a `rossz` függvényt.
:::

```python starter=pb-felez
def elcsuszas(utolso, rossz):
    for oldal in range(1, utolso + 1):
        if rossz(oldal):
            return oldal


print(elcsuszas(1000, lambda oldal: oldal in range(618, 1001)))
```

```python solves=pb-felez
def elcsuszas(utolso, rossz):
    jo_oldal, rossz_oldal = 1, utolso
    while rossz_oldal - jo_oldal > 1:
        kozep = (jo_oldal + rossz_oldal) // 2
        if rossz(kozep):
            rossz_oldal = kozep
        else:
            jo_oldal = kozep
    return rossz_oldal


print(elcsuszas(1000, lambda oldal: oldal in range(618, 1001)))
```

:::hint for=pb-felez level=1
A két végpontot nem kell megnézni: a feladat megmondta, milyenek. Melyik végpont mozdul, ha a középső rossz?
:::

:::solution for=pb-felez
A ciklus addig fut, amíg a két ismert oldal között van ismeretlen. Amikor szomszédosak, a rossz oldal az **első** rossz.

A kiinduló megoldás is helyes eredményt adott, csak 618 megnézéssel. Ha egy próba egy percig tart, az tíz óra, a felezés pedig tíz perc.
:::

## A hibanapló

A fenti módszerek kérdéseket adnak. A hibanapló a válaszokat gyűjti. Nem kell hozzá semmi különleges, egy szövegfájl a projekt mappájában:

```terminal id=t2 level=2 start=naplo
> Get-Content hibanaplo.md -Encoding utf8
# Az eredménylista rossz sorrendje

## Tünet
A 9:58-as Béla a 10:02-es Anna mögött áll a listában.

## Előidézés
Két futó elég hozzá: "10:02" és "9:58". Mindig jelentkezik.

## Feltevések
- A lista csökkenő sorrendbe áll. Próba: 10:02 és 11:40. Eredmény: jó a sorrend. Elvetve.
- Az idők szövegként rendeződnek. Próba: 9:58 és 10:02. Eredmény: felcserélve. Igazolva.

## Ok
A szűrés után az idő még szöveg, és a "9" nagyobb, mint az "1".

## Javítás
Rendezés másodpercek szerint. Teszt: teszt_verseny.py, a két futóval.
```

:::explain for=t2
- L1: Egy valódi keresés naplója. A tünet után feltevések jönnek, mindegyikhez egy próba, és az, hogy mi lett belőle. Az elvetett feltevés ugyanolyan fontos sor, mint a beigazolódott.
:::

:::concept id=fo-naplo title="Hibanapló"
**Milyen problémát old meg?** Fél óra keresés után nem emlékszel, mit zártál ki, és ugyanazt próbálod újra. Vagy egyszerre három dolgot írsz át, és nem tudod, melyik segített.

**Hogyan működik?** A [[hibanapló]] egy hibáról szól, öt résszel: **tünet** (mit látsz, pontosan), **előidézés** (mitől jelentkezik mindig), **feltevések** (mi okozhatja, melyik próba dönti el, mi lett az eredménye), **ok**, **javítás** (melyik teszt őrzi). A [[feltevés]] akkor jó, ha van olyan próba, amely **megcáfolhatja**. „Valami az adatokkal” nem az; „a vessző miatt háromfelé vágja” igen.

**Miről ismered fel?** Öt perce keresed, és még nincs meg. Vagy azon kapod magad, hogy olyasmit próbálsz, amit egyszer már kipróbáltál. A leírás közben gyakran magadtól észreveszed, mit hagytál ki.

**Mire figyelj?** Egyszerre egy dolgot változtass, és próba után állítsd vissza. Ha egy próba cáfol, ne magyarázd meg, miért lehet mégis igazad: írd le, hogy elvetve, és menj tovább.
:::

:::claim id=c-feltevesek
A hibakeresés során a megfigyelésekből lehetséges okokat feltételezünk, és ezeket a feltevéseket próbáljuk ellenőrizni, újra és újra.
:::

:::claim id=c-negativ
Az a próba is értékes, amely megcáfolja a feltevést: biztosat mond.
:::

:::exercise id=pb-dont objective="o4" kind=program ladder=try check=pb_dont
**Melyik próba dönt?** Két gyanúd van, `a` és `b`: két függvény, amely megmondja, mit adna a program egy bemenetre, ha **az** a feltevés volna igaz. Írj egy `donto(a, b, bemenetek)` függvényt, amely az első olyan bemenetet adja vissza, amelynél a két feltevés **mást** jósol. Csak az ilyen próbából derül ki valami. Ha nincs ilyen, az eredmény `None`.
:::

```python starter=pb-dont
def donto(a, b, bemenetek):
    return bemenetek[0]


szoveg = lambda idok: sorted(idok)
hossz = lambda idok: sorted(idok, key=len)
print(donto(szoveg, hossz, [["1:10", "1:20"], ["9:58", "9:59"], ["10:02", "9:58"], ["2:00", "10:00"]]))
```

```python solves=pb-dont
def donto(a, b, bemenetek):
    for bemenet in bemenetek:
        if a(bemenet) != b(bemenet):
            return bemenet
    return None


szoveg = lambda idok: sorted(idok)
hossz = lambda idok: sorted(idok, key=len)
print(donto(szoveg, hossz, [["1:10", "1:20"], ["9:58", "9:59"], ["10:02", "9:58"], ["2:00", "10:00"]]))
```

:::hint for=pb-dont level=1
Ha mindkét feltevés ugyanazt jósolja, a próba eredménye egyiket sem zárja ki, akármi jön is ki.
:::

:::solution for=pb-dont
A példában az első két lista mindkét feltevés szerint ugyanúgy rendeződik. Aki ezekkel próbálkozik, „igazolva” látja azt, amelyiket éppen hiszi.

Ez a legfontosabb szokás az egész fejezetben: próba **előtt** mondd ki, mit jósol a feltevésed, és mi volna az az eredmény, amelytől elveted.
:::

### Ha segítséget kérsz

A napló másra is jó: ebből lesz a jó kérdés, akár kollégának, akár egy fórumra írod. Aki válaszol, nem látja a gépedet, ezért öt dolgot kell megkapnia:

| Rész | Rossz | Jó |
| --- | --- | --- |
| mit szeretnél | „nem megy a program” | „a futók listáját idő szerint szeretném rendezni” |
| a legkisebb példa | a teljes, háromszáz soros fájl | négy sor, amely magában is lefut |
| mit vártál | „hogy jó legyen” | `['9:58', '10:02']` |
| mit kaptál | „hibát ír” | szó szerint bemásolva: `['10:02', '9:58']` |
| mit zártál ki | „mindent próbáltam” | „két 10 perc fölötti idővel jó a sorrend” |

A példából vedd ki, ami bizalmas: neveket, jelszavakat, útvonalakat. Ha kitalált adattal is jelentkezik a hiba, azt küldd el.

:::exercise id=pb-kerdes objective="o1 o4" kind=design ladder=try check=pb_kerdes
**Mi hiányzik belőle?** Valaki ezt írta egy fórumra:

> Sziasztok! A születésnapokat szeretném időrendbe rakni, és sehogy sem jó. Itt a kód:
> `print(sorted(["3.12", "11.2", "7.30"]))`
> Ezt írja ki: `['11.2', '3.12', '7.30']`
> Tudtok segíteni?

Nézd végig az öt részt. Mindegyikhez írd be: `"megvan"` vagy `"hiányzik"`.
:::

```python starter=pb-kerdes
celja = "?"
legkisebb_pelda = "?"
mit_vart = "?"
mit_kapott = "?"
mit_zart_ki = "?"

# Mi az ok? "a sorted hibás" / "szövegként rendez" / "rossz a vesszők száma"
ok = "?"
```

```python solves=pb-kerdes
celja = "megvan"
legkisebb_pelda = "megvan"
mit_vart = "hiányzik"
mit_kapott = "megvan"
mit_zart_ki = "hiányzik"
ok = "szövegként rendez"
```

:::hint for=pb-kerdes level=1
Hasonlítsd össze a táblázat második oszlopával. Az okhoz: milyen típusú a lista három eleme?
:::

:::solution for=pb-kerdes
Ez egy egészen jó kérdés: van célja, egysoros példája, és a kimenet is ott van. Hiányzik, hogy **mit várt** (`['3.12', '7.30', '11.2']`), és hogy mit zárt ki.

Ha a várt sort is odaírta volna, valószínűleg maga is meglátja: csak a 11. hónap van rossz helyen, az egyetlen kétjegyű. A dátumok szövegek, és az `1` karakter megelőzi a `3`-at.
:::

## A gyakorlatban

:::practice id=pr-szkenner kind=enterprise
**A két és fél perces ellenőrzés.** A StackLab feltöltés előtt a teljes Git-előzményt átnézi, nincs-e benne bizalmas adat. Ahogy nőtt a projekt, ez egyre lassabb lett. Mérés: 862 bejegyzés, **148,5 másodperc**. A kézenfekvő feltevés az volt, hogy a keresőminták lassúak, hiszen azokból sok van. A mérés elvetette: a minták alig vittek el időt. A valódi ok az volt, hogy a program minden bejegyzéshez külön elindította a Gitet, és Windowson egy program elindítása drága. Egyetlen, végig futó Git-folyamattal ugyanez **0,6 másodperc** lett. A javítást az igazolta, hogy a régi és az új változat kimenete bejegyzésenként egyezett. Aki mérés nélkül a mintákat gyorsítja, napokat tölt azzal, ami az idő töredéke.
:::

:::practice id=pr-nyomtato kind=sysadmin
**„Nem megy a nyomtató.”** A bejelentés egy szobából jön. Felezés kérdésekkel: másnak nyomtat? Igen, tehát a nyomtató és a hálózat jó. Ennek a gépnek más programból nyomtat? Igen, tehát a gép és a meghajtó is. Ugyanabból a programból másik dokumentum? Az is megy. Marad egyetlen dokumentum, amelyben az oldalméret A3-ra van állítva. Három kérdés, és egyik sem igényelte, hogy bárki felálljon az asztaltól.
:::

### Melyiket mikor?

:::alternatives id=alt-kereses
| Módszer | Előny | Hátrány | Mikor válaszd |
| --- | --- | --- | --- |
| Visszakövetés olvasása | azonnal helyet ad | csak ha a program leállt | mindig ez az első |
| Kiíratás `f"{x=}"` alakban | mindenhol működik, a kimenet megmarad | módosítani kell a kódot | sok ismétlésnél, ha a változás menete érdekel |
| Lépésenként, törésponttal | minden változó látszik, nem kell átírni semmit | hosszú futásnál lassú | ha nem tudod, melyik változót nézd |
| Felezés | sok gyanúsítottnál is gyors | egyetlen váltás kell | hosszú adatsor, sok lépés, sok commit |
| A kód újraolvasása | néha azonnal meglátod | azt látod, amit írni akartál | rövid függvénynél, legfeljebb öt percig |
:::

:::misconception id=m-hely
**Tévhit:** A hiba abban a sorban van, ahol a program leállt. **Valójában:** ott derült ki; a rossz érték gyakran jóval korábban keletkezett. **Miért fontos:** aki a leállás helyén javít, a tünetet tünteti el, és a rossz adat máshol bukkan fel.
:::

:::misconception id=m-probalgat
**Tévhit:** Addig írogatom át, amíg jó nem lesz. **Valójában:** ha nem tudod, **miért** lett jó, azt sem tudod, hogy jó-e. **Miért fontos:** a véletlenül eltűnt tünet más bemenetnél visszajön.
:::

:::misconception id=m-gep
**Tévhit:** Ha biztos vagyok a kódomban, a Python vagy a gép a hibás. **Valójában:** szinte mindig a saját feltevésünk téves. **Miért fontos:** a legjobb kérdés: „mi az, amiben annyira biztos vagyok, hogy meg sem néztem?”
:::

## Feladatok

:::worked id=mo-beosztas
**A feladat** Egy könyvesbolt heti beosztást készít. A bejelentés: *„Annát hétfő délelőttre írtam be, és minden napra beírta.”*

**Terv**

1. Előidézés: a lehető legkisebb hét, egyetlen beírás.
2. Feltevések, mindegyikhez egy jóslat. A: a beíró függvény minden napon végigmegy. Ekkor a kódban ciklus van a beírásnál. B: a napok ugyanazt a listát használják. Ekkor bármelyik nap módosítása mindet módosítja, akkor is, ha a beíró függvény ki van hagyva.
3. A próba: beírás a függvény **nélkül**, közvetlenül.

**Megvalósítás** A próba a B feltevést igazolja. Az `is` megmutatja, hogy a két nap ugyanaz a lista. A javítás minden napnak saját listát készít:

```python id=ex5 level=3
def hibas_het(napok):
    return [["szabad"] * 2] * napok

def javitott_het(napok):
    return [["szabad"] * 2 for _ in range(napok)]

for nev, keszit in [("hibás", hibas_het), ("javított", javitott_het)]:
    het = keszit(3)
    het[0][0] = "Anna"
    print(nev, het, "közös lista:", het[0] is het[1])

het = javitott_het(3)
het[0][0] = "Anna"
assert het == [["Anna", "szabad"], ["szabad", "szabad"], ["szabad", "szabad"]]
```

```output for=ex5
hibás [['Anna', 'szabad'], ['Anna', 'szabad'], ['Anna', 'szabad']] közös lista: True
javított [['Anna', 'szabad'], ['szabad', 'szabad'], ['szabad', 'szabad']] közös lista: False
```

**Ellenőrzés** Az A feltevés elvetve: a hiba a beíró függvény nélkül is jelentkezett. A naplóba ez is bekerül. Az `assert` a bejelentett esetet őrzi, a lehető legkisebb hétre. Végül egy rokon kérdés: van-e máshol is `[[…]] * n` a programban? Ugyanaz az ok gyakran több helyen is ott van.
:::

:::explain for=ex5
- L1-2: A hibás változatban a külső `* napok` ugyanazt a belső listát teszi be többször, nem másolatokat.
- L4-5: A javított változatban a lista minden napnál újra elkészül, ezért minden nap saját listát kap.
- L7-9: Mindkét változaton ugyanaz a legkisebb próba: három nap, két műszak, és egyetlen beírás az első napra. A program többi része nem kell hozzá.
- L10: Az eredmény mellett azt is kiírjuk, hogy az első két nap ugyanaz a lista-e. Ezzel a feltevést közvetlenül ellenőrizzük, nem csak a tünetét.
- L12-14: A regressziós teszt: egyetlen beírás, és az pontosan egy helyen látszik.
:::

:::exercise id=gy-olvasonaplo objective="o1 o2 o4" kind=debug ladder=guided check=gy_olvasonaplo
**Az olvasónapló.** Egy könyvtár nyári olvasóversenyének programja két hibával ment ki. A bejelentések:

- *„Zoli három könyvet olvasott, összesen 540 oldalt, de az összesítőben csak 120 van mellette.”*
- *„A kicsiknél Lili 95 oldalt olvasott, Marci 240-et, a lista mégis Lilit teszi előre.”*

1. Futtasd a programot, és nézd meg, valóban ezt látod-e.
2. Csökkentsd a bemenetet: melyik két sor elég az első hibához? A második hiba a `NAPLO` adataival nem látszik; készíts hozzá te kétsoros bemenetet.
3. Írj ki köztes értéket az `f"{oldalak=}"` alakkal a ciklus belsejében. Hol tér el attól, amit vársz?
4. Javítsd ki az első hibát, és csak utána foglalkozz a másodikkal.
5. A második hibánál mondd ki a feltevést, mielőtt átírod: milyen sorrendet jósol, ha szöveget rendez, és milyet, ha számot?
:::

```python starter=gy-olvasonaplo
def osszesit(sorok):
    oldalak = {}
    for sor in sorok:
        nev, cim, darab = sor.split(";")
        oldalak[nev] = int(darab)
    return oldalak


def rangsor(oldalak):
    sorok = [f"{darab} oldal: {nev}" for nev, darab in oldalak.items()]
    return sorted(sorok, reverse=True)


NAPLO = [
    "Zoli;Kincses sziget;240",
    "Eta;A két torony;420",
    "Zoli;Rumini;180",
    "Eta;A gyűrű szövetsége;600",
    "Zoli;Pöttyös Panni;120",
]
print(rangsor(osszesit(NAPLO)))
```

```python solves=gy-olvasonaplo
def osszesit(sorok):
    oldalak = {}
    for sor in sorok:
        nev, cim, darab = sor.split(";")
        oldalak[nev] = oldalak.get(nev, 0) + int(darab)
    return oldalak


def rangsor(oldalak):
    parok = sorted(oldalak.items(), key=lambda par: par[1], reverse=True)
    return [f"{darab} oldal: {nev}" for nev, darab in parok]


NAPLO = [
    "Zoli;Kincses sziget;240",
    "Eta;A két torony;420",
    "Zoli;Rumini;180",
    "Eta;A gyűrű szövetsége;600",
    "Zoli;Pöttyös Panni;120",
]
print(rangsor(osszesit(NAPLO)))
```

```python solves=gy-olvasonaplo alt="lépésenként, nevesített segédfüggvénnyel"
def osszesit(sorok):
    oldalak = {}
    for sor in sorok:
        nev, cim, darab = sor.split(";")
        if nev not in oldalak:
            oldalak[nev] = 0
        oldalak[nev] += int(darab)
    return oldalak


def oldalszam(par):
    return par[1]


def rangsor(oldalak):
    parok = sorted(oldalak.items(), key=oldalszam, reverse=True)
    sorok = []
    for nev, darab in parok:
        sorok.append(f"{darab} oldal: {nev}")
    return sorok


NAPLO = [
    "Zoli;Kincses sziget;240",
    "Eta;A két torony;420",
    "Zoli;Rumini;180",
    "Eta;A gyűrű szövetsége;600",
    "Zoli;Pöttyös Panni;120",
]
print(rangsor(osszesit(NAPLO)))
```

:::hint for=gy-olvasonaplo level=1
Az első hiba két Zoli-sorral is előjön. A 120 pontosan az utolsó könyvének az oldalszáma: mit tesz az értékadás, ha a kulcs már létezik?
:::

:::hint for=gy-olvasonaplo level=2
A második hiba két sorral is előjön: `"95 oldal"` és `"240 oldal"` szövegként rendeződik, és a `9` nagyobb, mint a `2`. Előbb rendezz számok szerint, és csak utána készíts belőle szöveget.
:::

:::solution for=gy-olvasonaplo
Az első hiba: az értékadás felülír, gyűjteni kell. A második: a rendezés a kész **szövegeket** hasonlította össze.

A hosszabb megoldás ugyanezt lassabban mondja el: külön lépés, amikor egy név először fordul elő, és külön függvény mondja meg, mi szerint rendezünk. Hibakereséskor ez előny, mert minden lépés után van hely egy kiíratásnak.

Vedd észre, hogy az egyik hiba eltakarta a másikat. A `NAPLO` adataival a kiírt két szám 600 és 120: mindkettő három jegyű, ezért a rendezés jónak látszott. Az első javítás után 1020 és 540 a helyes összeg, és a rossz sorrend itt is megjelenik. Ezért javítunk egyszerre egyet, és ezért futtatunk utána mindent újra.
:::

:::exercise id=gy-keret objective=o1 kind=modify follows=pb-kicsi ladder=independent check=gy_keret
**Véges türelemmel.** A [6. próba](task:pb-kicsi) megoldása jó, csak a valóságban egy próba percekig is tarthat. Két új kérés:

- A függvény mondja meg, hányszor hívta meg a `hibas` függvényt. Az eredmény ezért egy pár: `(lista, próbák száma)`. Ha az eredeti lista sem hibás, `(None, 1)`.
- Legyen egy elhagyható, harmadik adata, a `keret`: legfeljebb ennyi próbát tehet, az elsőt is beleszámítva. Ha elfogyott, adja vissza, ameddig eljutott. Keret nélkül addig megy, amíg lehet. A keret legalább 1.
:::

```python starter=gy-keret
def legkisebb(elemek, hibas):
    if not hibas(elemek):
        return None
    i = 0
    while i < len(elemek):
        nelkule = elemek[:i] + elemek[i + 1:]
        if hibas(nelkule):
            elemek = nelkule
        else:
            i += 1
    return elemek


def baj(lista):
    return 8 in lista and 1 in lista


print(legkisebb([5, 8, 3, 9, 1], baj))
```

```python solves=gy-keret
def legkisebb(elemek, hibas, keret=None):
    probak = 1
    if not hibas(elemek):
        return None, probak
    i = 0
    while i < len(elemek) and (keret is None or probak < keret):
        nelkule = elemek[:i] + elemek[i + 1:]
        probak += 1
        if hibas(nelkule):
            elemek = nelkule
        else:
            i += 1
    return elemek, probak


def baj(lista):
    return 8 in lista and 1 in lista


print(legkisebb([5, 8, 3, 9, 1], baj))
print(legkisebb([5, 8, 3, 9, 1], baj, 3))
```

:::hint for=gy-keret level=1
Hol hívja meg a függvény a `hibas`-t? Két helyen, tehát a számláló is két helyen változik.
:::

:::hint for=gy-keret level=2
A ciklus feltétele két részből áll: van még elem, **és** (nincs keret, vagy még nem fogyott el).
:::

:::solution for=gy-keret
A számláló 1-ről indul, mert az első hívás már az előidézés ellenőrzésénél megtörténik.

A keretet a ciklus **feltétele** figyeli, ezért az utolsó megengedett próba eredménye még beleszámít. Ha a vizsgálat a ciklus végén állna, `keret = 1` esetén is lefutna egy próba.

Az elért lista keret esetén nem feltétlenül a legkisebb, de **hibás**: minden pillanatban olyan listánk van, amelynél a hiba jelentkezik. Ezért bármikor abba lehet hagyni, és ettől jó módszer ez a gyakorlatban.
:::

:::exercise id=gy-allomas objective="o1 o3 o4" kind=debug ladder=independent check=gy_allomas place=folder start=allomas
**Az időjárás-állomás.** Hozd létre a kiinduló mappát. Az `allomas.py` egy hónap óránkénti méréseiből (a `meresek.py` 720 adata) napi átlagokat számol. A bejelentés a `bejelentes.txt` fájlban van.

Készítsd el:

1. **`hibanaplo.md`**: legyen benne a `Tünet`, `Előidézés`, `Feltevések`, `Ok` és `Javítás` cím, a feltevéseknél legalább két sor, és legalább az egyiknél szerepeljen, hogy elvetve.
2. **`teszt_allomas.py`**: importálja az `allomas.py` függvényeit, az eredeti programon elbukik, a javítotton lefut. Kicsi, kézzel ellenőrizhető adatokat használjon, ne a 720 mérést.
3. A **javítást** az `allomas.py` fájlban. A `meresek.py` az eredeti adat, azon ne változtass.
:::

:::hint for=gy-allomas level=1
Melyik nap átlaga rossz? Abban a napban 24 mérés van. Írasd ki azt a szeletet, vagy felezd. A bejelentés azt is megmondja, mit jelent, ha egy mérés hiányzik.
:::

:::hint for=gy-allomas level=2
A műszer a hiányzó mérést egy lehetetlen értékkel jelöli. Az ilyet ki kell hagyni az átlagból, és az osztóból is. Mi legyen azzal a nappal, amelyen egyetlen használható mérés sincs? A bejelentés erre is válaszol.
:::

:::solution for=gy-allomas
Az ok: a műszer −999-cel jelzi, ha nem tudott mérni, a program pedig igazi hőmérsékletnek vette. A 18. nap egyetlen ilyen értéke 40 fokkal húzza le az átlagot, a 25. napon pedig egész nap nem volt mérés.

A javítás kihagyja a −999 értéket, és üres napra `None` értéket ad. Kézenfekvő, de rossz javítás volna minden negatív szám kihagyása: januárban a valódi mérések egy része is negatív. A teszted akkor jó, ha ezt is megfogja.

A naplóban természetes elvetett feltevés például: „a napok határa csúszott el egy órával”. Próba: a többi nap átlaga kézzel számolva is jó, tehát nem.
:::

:::exercise id=gy-terv objective="o1 o4" kind=design ladder=independent check=gy_terv
**Kétszer jött a meghívó.** Egy könyvklub programja hetente levelet küld a tagoknak. A bejelentés: *„Néhányan két példányt kapnak, a többiek egyet.”* A programot egy időzítő indítja minden hétfőn. Három feltevés van:

- **A**: a program hétfőnként kétszer indul el;
- **B**: ezek a tagok kétszer szerepelnek a listában, eltérő írásmóddal (`eva@example.com`, `Eva@example.com`);
- **C**: a küldés hiba esetén újrapróbálkozik, és néha az első levél is odaért.

Tervezd meg a keresést, még a kód megnyitása előtt. Ahol betű a válasz, `"A"`, `"B"` vagy `"C"`.
:::

```python starter=gy-terv
# Melyik feltevést zárja ki már maga a bejelentés?
kizarva = "?"

# A lista kisbetűsítve 40 különböző címet ad, eredetileg 43 sor van benne. Melyiket erősíti ez?
lista = "?"

# Ha a C az igaz, a következő héten ugyanazok kapnak kettőt? "igen" / "nem feltétlenül"
jovo_het = "?"

# Melyik a legkisebb példa a B kipróbálásához?
# "a teljes lista" / "ugyanaz a cím kétféle írással" / "két különböző cím"
pelda = "?"

# Kinek küldöd a próbát?  "a tagoknak" / "saját magadnak"
cimzett = "?"
```

```python solves=gy-terv
kizarva = "A"
lista = "B"
jovo_het = "nem feltétlenül"
pelda = "ugyanaz a cím kétféle írással"
cimzett = "saját magadnak"
```

:::hint for=gy-terv level=1
Ha a program kétszer futna le, hányan kapnának két levelet?
:::

:::hint for=gy-terv level=2
Mindegyik feltevésnél kérdezd meg: ha ez igaz, mit kellene látnom? Hol tér el a három jóslat?
:::

:::solution for=gy-terv
Ha a program kétszer indulna, **mindenki** két levelet kapna. A bejelentés egyetlen szava, a „néhányan” kizárta az A feltevést, próba nélkül.

A három fölösleges sor a B mellett szól. A C mást jósolna: hetente más és más tag járna így. Ha ezt is ki akarod zárni, nézd meg, két héten ugyanazok voltak-e.

A próba két sorból áll, és a te címedre megy. Élő rendszeren keresni a hibát úgy, hogy közben mindenki kap még egy levelet, új bejelentéseket szül.
:::

:::exercise id=gy-szallito objective="o2 o3" kind=debug ladder=transfer check=gy_szallito
**Öt lépés, egy rossz szám.** Egy étterem heti rendelését számolja ki egy ötlépéses program. A séf szerint a `RENDELES` adataira hagymából **6 zsák** kellene (egy zsák 5 kg), de a program mást ír. Találd meg a hibás lépést úgy, hogy a **középső** lépés eredményével kezded, és onnan felezel. Javítsd ki; a többi lépéshez ne nyúlj.
:::

```python starter=gy-szallito
from math import ceil

RENDELES = ["gulyás:60", "hagymaleves:67", "gulyás:20", "rántott hús:80"]
HAGYMA_GRAMM = {"gulyás": 150, "hagymaleves": 200}
ZSAK_KG = 5


def adagok(rendeles):
    parok = []
    for sor in rendeles:
        etel, db = sor.split(":")
        parok.append((etel, int(db)))
    return parok


def osszevon(parok):
    ossz = {}
    for etel, db in parok:
        ossz[etel] = ossz.get(etel, 0) + db
    return ossz


def grammok(ossz):
    return {etel: db * HAGYMA_GRAMM[etel] for etel, db in ossz.items() if etel in HAGYMA_GRAMM}


def kilok(gramm):
    return round(sum(gramm.values()) / 1000)


def zsakok(kg):
    return ceil(kg / ZSAK_KG)


def hagyma(rendeles):
    parok = adagok(rendeles)
    ossz = osszevon(parok)
    gramm = grammok(ossz)
    kg = kilok(gramm)
    return zsakok(kg)


print(hagyma(RENDELES))
```

```python solves=gy-szallito
from math import ceil

RENDELES = ["gulyás:60", "hagymaleves:67", "gulyás:20", "rántott hús:80"]
HAGYMA_GRAMM = {"gulyás": 150, "hagymaleves": 200}
ZSAK_KG = 5


def adagok(rendeles):
    parok = []
    for sor in rendeles:
        etel, db = sor.split(":")
        parok.append((etel, int(db)))
    return parok


def osszevon(parok):
    ossz = {}
    for etel, db in parok:
        ossz[etel] = ossz.get(etel, 0) + db
    return ossz


def grammok(ossz):
    return {etel: db * HAGYMA_GRAMM[etel] for etel, db in ossz.items() if etel in HAGYMA_GRAMM}


def kilok(gramm):
    return sum(gramm.values()) / 1000


def zsakok(kg):
    return ceil(kg / ZSAK_KG)


def hagyma(rendeles):
    parok = adagok(rendeles)
    ossz = osszevon(parok)
    gramm = grammok(ossz)
    kg = kilok(gramm)
    return zsakok(kg)


print(hagyma(RENDELES))
```

:::hint for=gy-szallito level=1
A középső lépés a `grammok`. Számold ki kézzel, hány gramm hagyma kell a gulyáshoz és a leveshez összesen, és vesd össze.
:::

:::hint for=gy-szallito level=2
A grammok rendben vannak: 12 000 + 13 400. Hány kiló ez? Mit ad tovább a következő lépés, és hány zsák lesz belőle?
:::

:::solution for=gy-szallito
Összesen 25,4 kg kell. A `kilok` lépés 25-re kerekítette, abból pedig pontosan 5 zsák jön ki, így 40 dekagramm hagyma hiányzik. A `zsakok` jól számol, csak már rossz számot kapott.

A tanulság általános: kerekíteni a számítás **végén** szabad, közben nem. A felezés itt három próba helyett kettővel célba ért: a `grammok` jó, tehát az első három lépés tisztázva van, és csak a `kilok` és a `zsakok` maradt.
:::

## Ellenőrző kérdések

:::check id=k-elso objective=o1
Bejelentés érkezik: „néha rossz a végösszeg”. Mi a legjobb első lépés?

- [ ] Végigolvasom az összeadó függvényt.
  Lehet, hogy jó, és az adat rossz. Előbb tudni kell, mikor jelentkezik.
- [x] Megkérdezem, melyik rendelésnél, és azzal az adattal előidézem.
  Amíg nem tudod előidézni, a javítást sem tudod ellenőrizni.
- [ ] Kerekítést teszek a végére, a „néha” általában attól van.
  Ez egy feltevés, próba nélkül.
:::

:::solution for=k-elso
Előidézés konkrét adattal.

A „néha” szó azt jelenti: van egy feltétel, amelyet még nem ismersz. A pontos eset ezt szűkíti a leggyorsabban.
:::

:::check id=k-kicsi objective=o1
Egy 200 soros bemenetet 3 sorra csökkentettél, de most már egy **másik** hibaüzenet jelenik meg. Mi a helyes következtetés?

- [ ] Jó, kisebb lett a példa.
  Másik hibát kicsinyítettél.
- [x] Az utolsó elhagyott rész kellett az eredeti hibához; egy lépést vissza.
  A csökkentés közben ugyanannak a tünetnek kell megmaradnia.
- [ ] Két hiba van, mindkettőt egyszerre javítom.
  Lehet, hogy kettő van, de egyszerre egyet érdemes vizsgálni.
:::

:::solution for=k-kicsi
Vissza az utolsó olyan bemenethez, amelynél az **eredeti** hiba jelentkezett.

A másik hibát írd fel, és térj vissza rá később.
:::

:::check id=k-nyom objective=o2
Egy visszakövetés utolsó helye: `File "…\Lib\json\decoder.py", line 355, in raw_decode`. Mi a teendő?

- [ ] Megnyitom a `decoder.py` 355. sorát, és kijavítom.
  A könyvtár kódja szinte biztosan jó; az rossz, amit kapott.
- [x] Följebb megyek az első saját fájlomig, és megnézem, mit adott át.
  A saját kód utolsó sora az a pont, ahol még te döntöttél.
- [ ] Újratelepítem a Pythont.
  A leállásnak oka van, és az üzenet utolsó sora meg is nevezi.
:::

:::solution for=k-nyom
A saját kód legalsó sora.

Írasd ki az átadott értéket `f"{adat=}"` alakban, közvetlenül a hívás előtt.
:::

:::check id=k-koztes objective=o2
Egy köztes érték kiírása ezt mutatja: `darab='12'`. A következő lépés `darab * 2`, és utána `1212` lesz. Mi történt?

- [ ] A szorzás rossz.
  Szövegnél a `*` ismétlést jelent, és azt is csinálta.
- [x] A `darab` szöveg; számmá kellett volna alakítani, mielőtt idáig jut.
  Az idézőjel az `f"{darab=}"` kimenetében azonnal elárulja.
- [ ] A 2 a hibás érték.
  A 2 szám, és ismételni is annyiszor ismételt.
:::

:::solution for=k-koztes
Az átalakítás maradt ki, valahol korábban.

A sima `print(darab)` ennyit mutatna: 12. Ebből nem derülne ki semmi.
:::

:::check id=k-hany objective=o3
Egy hiba 1000 sor közül pontosan egynél keletkezik, és felezéssel keresed. Legfeljebb hány próba kell?

- [ ] 500
  Ennyi átlagosan akkor kellene, ha egyesével haladsz.
- [x] 10
  Tíz felezés 1024 lehetőséget különböztet meg.
- [ ] 32
  Ennyi akkor jönne ki, ha előbb 32-es csoportokat néznél.
:::

:::solution for=k-hany
Tíz.

Egy tizenegyedik próba kétezer sorhoz is elég volna. Ezért éri meg a kérdést úgy feltenni, hogy felezni lehessen.
:::

:::check id=k-mikornem objective=o3
Mikor vezet félre a felezés?

- [ ] Ha sok az adat.
  Éppen akkor hasznos.
- [x] Ha a hiba ugyanarra a bemenetre hol jelentkezik, hol nem.
  Egyetlen téves válasz a rossz felébe küld, és onnan nincs visszaút.
- [ ] Ha nem ismered a program szerkezetét.
  Adatokat a kód ismerete nélkül is lehet felezni.
:::

:::solution for=k-mikornem
Ha a válasz nem megbízható.

Ilyenkor előbb az előidézést kell rendbe tenni: több ismétlés ugyanarra a bemenetre, rögzített véletlen, rögzített idő.
:::

:::check id=k-feltevés objective=o4
Melyik a jó feltevés egy hibanaplóban?

- [ ] „Valami baj van a dátumokkal.”
  Nem mondja meg, milyen próba cáfolná.
- [x] „A 31-i napok kimaradnak, mert a ciklus 30-ig megy.”
  Pontos jóslat: július 31. hiányzik, június 30. nem. Egy próbával eldönthető.
- [ ] „A dátumkezelés rossz, át kell írni.”
  Ez már döntés, próba nélkül.
:::

:::solution for=k-feltevés
A második: van benne jóslat.

Ha a próba szerint július 31. megvan, a feltevés elvetve, és ez is haladás.
:::

:::check id=k-harom objective=o4
Három dolgot írtál át egyszerre, és a hiba eltűnt. Mi a következő lépés?

- [ ] Kész, commit.
  Nem tudod, melyik javított, és a másik kettő mit rontott el.
- [x] Visszaállítom, és egyenként próbálom ki őket.
  Így derül ki az ok, és nem marad fölösleges módosítás.
- [ ] Írok egy negyedik módosítást is, biztos, ami biztos.
  Ezzel csak nő a bizonytalanság.
:::

:::solution for=k-harom
Egyenként.

Lehet, hogy mind a három kellett, de ezt is csak így tudod meg.
:::

:::check id=k-valaszt-modszer objective="o2 o3" kind=choose
Egy program 5000 sort dolgoz fel, és az egyiknél leáll: `ValueError: could not convert string to float: ''`. A visszakövetés megadja a függvényt és a sort. Mi a leggyorsabb út a hibás **adathoz**?

- [ ] Felezem az 5000 sort
  Működne, tizenhárom futtatással. De van gyorsabb.
- [x] A leálló sor elé kiíratom az éppen feldolgozott sort, és az utolsó kiírást nézem
  Egy futtatás. A program maga vezet oda, mert pontosan a rossz adatnál áll meg.
- [ ] Átolvasom az 5000 sort üres mezőt keresve
  Fárasztó, és egy szóköz üresnek látszik, pedig nem az.
:::

:::solution for=k-valaszt-modszer
Kiíratás a leállás előtt.

A felezés akkor kell, ha a program **nem** mondja meg, hol a baj, csak a végeredmény rossz. Ha leáll, a megállás helye ingyen adott információ.
:::

:::check id=k-valaszt-ido objective="o1 o4" kind=choose
Egy hiba hetente egyszer jelentkezik, és eddig senki nem tudta előidézni. Mit teszel a programmal ma?

- [ ] Kijavítom a legvalószínűbb okot, és várok egy hetet
  Ha egy hétig nem jön, abból nem tudod, javult-e, vagy csak szerencséd volt.
- [x] Beleteszek egy naplózást, amely legközelebb leírja a bemenetet és a köztes értékeket
  Nem javít semmit, de a következő alkalom után lesz mivel előidézni.
- [ ] Lezárom, amíg valaki elő nem idézi
  A bejelentő sem tudja megmondani, mit figyeljen.
:::

:::solution for=k-valaszt-ido
Előbb adatot gyűjtesz.

A naplózásról a [37. fejezet](chapter:P13b) szól majd részletesen. Addig is elég, ha a program a furcsa pillanatban kiírja a bemenetét egy fájlba.
:::

:::check id=k-neha objective=o1
Egy recepteket átszámoló program „néha” rossz mennyiséget ad. Három rossz esetet már ismersz. Mit kérsz a bejelentőtől?

- [ ] Még tíz rossz esetet.
  Ezekből látszik, mi lehet a közös, de az nem, hogy a közös vonásból melyik számít.
- [x] Olyan jó eseteket, amelyek a rosszakra nagyon hasonlítanak.
  Egy hasonló jó eset egyszerre több gyanút is kizárhat.
- [ ] A program forráskódját.
  Abból azt látod, mit kellene tennie. Azt, hogy mikor romlik el, az esetek mondják meg.
:::

:::solution for=k-neha
Hasonló jó eseteket.

Ha két eset csak egyetlen dologban tér el, és az egyik jó, a másik rossz, akkor az az egy dolog a kulcs. Tíz rossz esetből ez nem derül ki.
:::

:::check id=k-hol-javits objective=o2 kind=choose
Egy program `TypeError` hibával áll le, mert `ar` értéke `None`. Az ár egy szótárból jön, a kulcs egy fájlból, és a fájlban a név végén szóköz van. Hol javítod?

- [ ] A leálló sornál: `if ar is not None:`
  A hibaüzenet eltűnik, és vele a sor is, észrevétlenül.
- [ ] A keresésnél: `get(nev, 0)`
  Egy nulla forintos ár jónak látszó, hamis összeget ad.
- [x] A beolvasásnál: `nev.strip()`
  Itt lép be a rossz érték a programba, és innentől mindenhol jó lesz.
:::

:::solution for=k-hol-javits
A beolvasásnál.

Próba: képzeld el, hogy holnap ugyanezt a nevet egy másik függvény is használja. Az első két javítás azon nem segít, a harmadik igen.
:::

## Vizsgafeladat

:::exam id=v-klub objective="o1 o2 o4" check=v_klub
**A filmklub szavazása.** A program a tagok szavazataiból a heti filmet választja ki. Egy sor: `név;film;pont`, a pont 1 és 5 közötti. A szabály: egy tag egy filmre csak egyszer szavazhat, **később leadott** szavazata felülírja a korábbit. A sorrend: a legtöbb összpont, egyenlőségnél ábécérend. A nevek és a filmcímek elején és végén lévő szóköz, a neveknél a kis- és nagybetű sem számít.

Három bejelentés jött:

- *„Anna módosította a pontját, és mindkettőt beszámította.”*
- *„Egyenlő pontszámnál fordítva van az ábécérend.”*
- *„Péter kétszer szerepel, mert egyszer kisbetűvel írta a nevét.”*

Javítsd ki az `eredmeny` függvényt. Az ellenőrzés a három bejelentésen kívül azt is nézi, ami eddig jó volt. Írj mindhárom hibához egy naplósort: a legkisebb bemenet, amely előidézi, és az ok.
:::

```python starter=v-klub
def eredmeny(sorok):
    pontok = {}
    for sor in sorok:
        nev, film, pont = sor.split(";")
        kulcs = (nev.strip(), film.strip())
        pontok[kulcs] = pontok.get(kulcs, 0) + int(pont)
    ossz = {}
    for (nev, film), pont in pontok.items():
        ossz[film] = ossz.get(film, 0) + pont
    return sorted(ossz.items(), key=lambda par: (par[1], par[0]), reverse=True)


print(eredmeny(["Anna;Macskafogó;5", "Péter;Liliomfi;4", "Anna;Macskafogó;2", "péter;Liliomfi;2"]))
```

:::solution for=v-klub
Mindhárom hiba egy-egy sorban van, és mindegyikhez elég egy vagy két szavazat.

```python id=ex6 level=3
def eredmeny(sorok):
    """(film, összpont) párok, a győztes elöl."""
    pontok = {}
    for sor in sorok:
        nev, film, pont = sor.split(";")
        kulcs = (nev.strip().lower(), film.strip())
        pontok[kulcs] = int(pont)
    ossz = {}
    for (nev, film), pont in pontok.items():
        ossz[film] = ossz.get(film, 0) + pont
    return sorted(ossz.items(), key=lambda par: (-par[1], par[0]))

assert eredmeny(["Anna;A;5", "Anna;A;2"]) == [("A", 2)]
assert eredmeny(["Anna;B;3", "Anna;A;3"]) == [("A", 3), ("B", 3)]
assert eredmeny(["Péter;A;4", "péter;A;2"]) == [("A", 2)]
print(eredmeny(["Anna;Macskafogó;5", "Péter;Liliomfi;4", "Anna;Macskafogó;2", "péter;Liliomfi;2"]))
```

```output for=ex6
[('Liliomfi', 2), ('Macskafogó', 2)]
```

**A naplósorok.**

1. Két szavazat ugyanattól ugyanarra: a `get(…) + pont` összeadott, pedig felülírni kellett volna.
2. Két film azonos ponttal: a `reverse=True` a pontot **és** a nevet is megfordította.
3. Ugyanaz a név kétféle betűvel: a kulcsba az eredeti írásmód került.

**Értékelés.** A megoldás jó, ha mindhárom bejelentett esetet javítja, és közben egy tag több filmre, több tag ugyanarra a filmre továbbra is szavazhat. A naplósorok akkor jók, ha a bemenetből semmit nem lehet elhagyni, és az ok a kódról szól, nem a tünetről („kétszer számolta” még tünet).
:::

:::explain for=ex6
- L1-3: Szavazatok érkeznek, és rangsor lesz belőlük. A `pontok` kulcsa a név **és** a film együtt, az értéke a legutóbbi pont.
- L4-7: Sorban haladunk, és sima értékadást használunk, ezért ugyanannak az embernek a későbbi szavazata felülírja a korábbit. A név egységes alakban kerül a kulcsba, hogy a „Péter” és a „péter” egy ember legyen.
- L8-10: Itt viszont gyűjteni kell: egy filmhez több ember pontja adódik össze.
- L11: Csökkenő pont, azon belül növekvő név szerint rendez: a mínusz csak a pontot fordítja meg.
- L13-15: A három bejelentés legkisebb esete, mindegyik egy-egy állításban. Ha valamelyik hiba visszajönne, itt derülne ki.
- L16: Az eredeti, teljes példa.
:::

## A saját programod

:::project id=pj-hibanaplo objective="o4" builds_on="D2" check=pj_hibanaplo place=folder
**Egy valódi hiba a saját programodban.** Biztosan van benne. Vedd elő a műhely egyik projektjét, és keress egyet: add meg neki azt az öt bemenetet, amelyre íráskor nem gondoltál. Üres bemenet, egyetlen elem, nagyon nagy szám, ékezetes vagy szóközös szöveg, kétszer ugyanaz.

Követelmények a projektmappára, amelyet a végén megadsz:

- van benne `hibanaplo.md` a `Tünet`, `Előidézés`, `Feltevések`, `Ok` és `Javítás` címmel, mindegyik alatt legalább egy sorral;
- a feltevések között legalább kettő van, és legalább az egyik elvetve;
- a `Javítás` rész megnevezi azt a tesztfájlt, amely a hibát mostantól őrzi, és ez a fájl hiba nélkül lefut.

**Amit te döntesz el:** melyik hibát választod. Ha hibaüzenet nélküli, csendben rossz eredményt találsz, azzal foglalkozz: abból lehet a legtöbbet tanulni.
:::

:::hint for=pj-hibanaplo level=1
Ha egyik bemenet sem okoz hibát, nézd meg, mit **ír ki** a program. Az üres bemenetre adott „átlag: 0” hiba vagy helyes válasz? Ezt a leírás dönti el; ha nincs róla szó benne, az is hiány.
:::

:::hint for=pj-hibanaplo level=2
A naplót a keresés **közben** írd. A tünet legyen szó szerinti: másold be a kimenetet. Egy feltevés sora például: „a rendezés szövegként hasonlít; próba: 9 és 10; eredmény: a 9 került hátra; igazolva”.
:::

:::solution for=pj-hibanaplo
Nincs egyetlen jó megoldás. Egy lehetséges napló a figyelőhöz: tünet, hogy üres mérési listára *leghosszabb kiesés: 0 perc, minden rendben*; ok, hogy a program nem különbözteti meg a „nem volt hiba” és a „nem volt mérés” esetet; javítás, hogy üres listára *nincs adat* a válasz, és a `teszt_allapot.py` őrzi.

Mérd le magad ezzel: ha a naplót valaki más kapná meg, a program ismerete nélkül elő tudná idézni a hibát a javítás előtti változaton?
:::

:::summary
- A tünet az, amit látsz; az ok az, ami miatt történt. Az okot javítsd.
- Visszakövetés: alulról felfelé, az első **saját** sorig.
- A rossz értéken menj visszafelé: melyik sor állította elő? Ott javíts, ahol született vagy belépett.
- „Néha rossz”: gyűjts jó eseteket is. Az a gyanú marad, amelynek egyetlen jó eset sem mond ellent.
- Előbb előidézés, aztán a legkisebb példa, és csak utána a kód.
- Köztes értéknél előbb mondd ki, mit vársz; az `f"{x=}"` a típust is elárulja.
- Sok gyanúsítottnál felezz: egy jó és egy rossz pont között mindig középen kérdezz.
- A feltevés akkor ér valamit, ha van próba, amely megcáfolhatja. Egyszerre egy változtatás.
- Következik a [18. fejezet](chapter:E2a): mi a teendő, ha a hibás kódot nem te írtad, hanem egy AI.
:::
