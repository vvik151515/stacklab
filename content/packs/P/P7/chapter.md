---
id: P7
title: "Szótárak és halmazok"
title_en: "Dictionaries and sets"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Szótárat hozol létre, kulcs alapján olvasod és módosítod, és kezeled a hiányzó kulcsot.", competency: python}
  - {id: o2, text: "Végigmész egy szótáron, érték szerint rendezed, és tudod, mikor nem szabad bejárás közben módosítani.", competency: python}
  - {id: o3, text: "Elemeket számolsz meg és csoportosítasz szótárral, és a kérdéshez illő kulcsot választasz.", competency: python}
  - {id: o4, text: "Egy dolog adatait szótárban, több dologét egymásba ágyazott szerkezetben tárolod, és elkerülöd a véletlenül közös szótárat.", competency: python}
  - {id: o5, text: "Halmazzal kiszűröd az ismétlődést, és két állapotot hasonlítasz össze metszettel, különbséggel és unióval.", competency: python}
  - {id: o6, text: "Egy feladathoz kiválasztod a megfelelő adatszerkezetet (lista, tuple, szótár, halmaz), és megindoklod a döntést.", competency: python}
terms: [szótár, kulcs, kulcs–érték pár, hashelhető, számláló, csoportosítás, rekord, beágyazott szerkezet, halmaz, metszet, unió, különbség]
exempt: {}
---

# Szótárak és halmazok

A [6. fejezet](chapter:P6) végén a szervermonitor minden adatot megjegyez, de nehézkesen: a `szerver[1]` a lemez, a `szerver[2]` a memória, és ezt fejben kell tartani. Ha a `DB01` adataira vagy kíváncsi, végig kell nézni a teljes listát. Ha ugyanazt a szervert kétszer viszed be, kétszer szerepel a jelentésben.

Mindhárom gond ugyanonnan ered: a listában **hely** szerint érhető el az adat, te viszont **név** szerint keresed. Erre való a **szótár**: kulcsokhoz értékeket rendel, ahogy a telefonkönyv a nevekhez számokat. A **halmaz** a rokona: csak azt tudja, mi van benne, és minden elem egyszer szerepel.

A fejezet végén két programod lesz. A monitor szerverenként nevesített adatokkal, szerepkörönkénti határértékekkel dolgozik. A másikat, egy eszköznyilvántartót, az első vonaltól az utolsóig te tervezed: csak a követelményeket kapod meg.

:::prereq chapter=P6
A [6. fejezetből](chapter:P6) ezekre lesz szükség:

- A lista módosítható, és a `b = a` nem másol, hanem második nevet ad. Ez a szótárra és a halmazra is igaz.
- A tuple nem módosítható. Most kiderül, miért hasznos ez kulcsként.
- Kicsomagolás ciklusban: `for nev, szazalek in parok:`.
- `sorted(..., key=lambda x: ..., reverse=True)`, listaértelmezés, `split` és `join`.
:::

## Név szerint elérhető adat

A [[szótár]] kapcsos zárójelben [[kulcs–érték pár|kulcs–érték párokat]] sorol fel. A [[kulcs]] az, ami alapján keresel, az érték az, amit megtalálsz.

```python id=ex1 level=1 vary="keresett:https|ssh|dns"
portok = {"ssh": 22, "dns": 53, "https": 443}
keresett = "https"
print(keresett, "portja:", portok[keresett])

portok["smtp"] = 25
portok["https"] = 8443
print(portok)
print("Bejegyzések:", len(portok))
print("ssh" in portok, 22 in portok)
```

```output for=ex1
https portja: 443
{'ssh': 22, 'dns': 53, 'https': 8443, 'smtp': 25}
Bejegyzések: 4
True False
```

:::explain for=ex1
- L1: Három pár. A kulcs szöveg, az érték szám; közöttük kettőspont áll.
- L3: Szögletes zárójelben a kulcs áll, nem egy sorszám. Az eredmény a hozzá tartozó érték.
- L5: Az `smtp` kulcs még nincs a szótárban, ezért új pár jön létre.
- L6: A `https` már benne van, ezért az értéke lecserélődik. Egy kulcs csak egyszer szerepelhet.
- L7: A párok abban a sorrendben látszanak, ahogy a kulcsok bekerültek. A módosítás nem viszi hátra a `https` kulcsot.
- L9: Az `in` a **kulcsok** között keres. A 22 érték, nem kulcs, ezért a második válasz hamis.
:::

Az `ftp` nincs a szótárban. Szövegben a `find` ilyenkor −1-et adott, a lista a rossz indexnél leállt. Mit tesz a szótár? Tippelj, futtasd, és nézd meg, mit nevez meg az üzenet:

```python id=ex2 level=1 expect=error
portok = {"ssh": 22, "dns": 53, "https": 443}
print(portok["ftp"])
```

```output for=ex2
KeyError: 'ftp'
```

:::explain for=ex2
- L2: Az `ftp` nincs a három kulcs között, ezért a program leáll. A *KeyError* után maga a **hiányzó kulcs** áll, nem egy mondat. Idézőjelben van, tehát szöveget kerestél. Ez sokszor elárulja a bajt: a `KeyError: 'Ssh'` a nagybetűt, a `KeyError: '22'` azt, hogy szám helyett szöveggel kerestél.
:::

Ez sokszor jó így: ha egy kötelező adat hiányzik, derüljön ki azonnal. Ha viszont a hiány természetes, kérdezz rá előbb, vagy kérj alapértéket:

```python id=ex3 level=1
felelos = {"web01": "Anna", "db01": "Bence"}
print(felelos.get("web01"))
print(felelos.get("mail01"))
print(felelos.get("mail01", "nincs megadva"))
for nev in ["db01", "mail01"]:
    if nev in felelos:
        print(nev, "felelőse:", felelos[nev])
    else:
        print(nev, "gazdátlan")
```

```output for=ex3
Anna
None
nincs megadva
db01 felelőse: Bence
mail01 gazdátlan
```

:::explain for=ex3
- L2: Létező kulcsnál a `get` ugyanazt adja, mint a szögletes zárójel.
- L3: Hiányzó kulcsnál `None` az eredmény, hiba nélkül.
- L4: A második argumentum a hiány esetén adott érték. A szótárba ettől nem kerül be semmi.
- L6-7: Az `in` előre megmondja, létezik-e a kulcs, utána már biztonságos a szögletes zárójel.
- L8-9: Ha a hiány maga is jelentenivaló, külön ágat kap.
:::

A `get` nem tud semmi újat, csak rövidebb. Ez az elágazás és az alatta álló sor ugyanazt teszi:

```python runnable=false
if nev in felelos:
    kie = felelos[nev]
else:
    kie = "nincs megadva"

kie = felelos.get(nev, "nincs megadva")
```

:::exercise id=pb-szotarazo objective=o1 kind=program ladder=try check=pb_szotarazo
**Szótárazó.** A program magyar szavakat kér be, amíg üres sor nem jön. Mindegyikhez írja ki az angol megfelelőjét. Ami nincs a szótárban, arra azt írja, hogy `nincs benne`. A nagybetűvel írt `Alma` is működjön.
:::

```python starter=pb-szotarazo
szotar = {"alma": "apple", "körte": "pear", "szilva": "plum"}
```

```python solves=pb-szotarazo
szotar = {"alma": "apple", "körte": "pear", "szilva": "plum"}
while True:
    szo = input("Szó (üres: vége): ").lower()
    if szo == "":
        break
    print(szotar.get(szo, "nincs benne"))
```

:::hint for=pb-szotarazo level=1
A ciklus ugyanaz, mint a [6. fejezetben](chapter:P6), csak itt nem gyűjteni kell. A kulcsok kisbetűsek; mit kell tenni a beírt szóval, mielőtt keresel vele?
:::

:::solution for=pb-szotarazo
A magyar szó a kulcs, mert azt ismered, és azzal keresel. A hiányzó szó itt természetes eset, van rá értelmes válasz, ezért jó a `get`.

Fordítva, angolról magyarra ez a szótár nem használható: ahhoz az angol szónak kellene kulcsnak lennie.
:::

A szótár módosítható, akárcsak a lista. Beállításoknál gyakori, hogy a program alapértékeiből indulunk, és csak az eltéréseket adjuk meg:

```python id=ex4 level=2
alap = {"port": 8080, "naplozas": "info", "idokorlat": 30}
sajat = {"port": 9000, "naplozas": "debug"}
beallitas = dict(alap)
beallitas.update(sajat)
print(beallitas)
print("Az alap port maradt:", alap["port"])

print("Kivéve:", beallitas.pop("idokorlat"))
print(beallitas.pop("jelszo", "nem volt ilyen"))
del beallitas["port"]
print(list(beallitas.keys()))
```

```output for=ex4
{'port': 9000, 'naplozas': 'debug', 'idokorlat': 30}
Az alap port maradt: 8080
Kivéve: 30
nem volt ilyen
['naplozas']
```

:::explain for=ex4
- L2: Csak az, amiben ez a gép eltér.
- L3: A `dict(alap)` másolatot készít. A `beallitas = alap` csak második nevet adna, és a következő sor az alapértékeket is átírná.
- L4: Az `update` a másik szótár minden párját átveszi: a meglévő kulcs értékét lecseréli, az újat felveszi.
- L5: A port és a naplózás a saját érték, az időkorlát az alapérték maradt.
- L8: A `pop` kiveszi a kulcsot, és visszaadja az értékét.
- L9: Hiányzó kulcsnál a `pop` is hibát adna; a második argumentum ezt váltja ki.
- L10-11: A `del` csak töröl, nem ad vissza semmit. A `keys()` a megmaradt kulcsokat adja: itt egyetlen egyet.
:::

Összegyűjtve, hogy vissza tudj lapozni ide:

| Amit szeretnél | Így írod | Ha nincs ilyen kulcs |
| --- | --- | --- |
| kiolvasni, aminek ott kell lennie | `d["port"]` | `KeyError` |
| kiolvasni, ami hiányozhat | `d.get("port", 8080)` | a megadott alapérték |
| megkérdezni, van-e | `"port" in d` | `False` |
| felvenni vagy lecserélni | `d["port"] = 9000` | létrejön |
| átvenni egy másik szótár párjait | `d.update(masik)` | létrejön |
| kivenni, és megkapni az értékét | `d.pop("port")` | `KeyError`; a `d.pop("port", None)` nem hibázik |
| törölni | `del d["port"]` | `KeyError` |

:::exercise id=pb-arak objective=o1 kind=predict ladder=try check=pb_arak
**Mi van a szótárban?** Futtatás nélkül írd be a négy változó értékét. Írd le papíron a párokat minden sor után.

```python runnable=false
arak = {"tej": 420, "kenyér": 890}
arak["vaj"] = 1250
arak["tej"] = 450
kivett = arak.pop("kenyér")
sajt = arak.get("sajt", 0)
darab = len(arak)
van_450 = 450 in arak
```
:::

```python starter=pb-arak
kivett = "?"
sajt = "?"
darab = "?"
van_450 = "?"
```

```python solves=pb-arak
kivett = 890
sajt = 0
darab = 2
van_450 = False
```

:::hint for=pb-arak level=1
Két sornál lehet elcsúszni: az egyik nem új párt hoz létre, a másik nem vesz fel semmit, csak kérdez. Melyek ezek?
:::

:::solution for=pb-arak
`kivett` 890, `sajt` 0, `darab` 2, `van_450` `False`.

A második `"tej"` nem új pár, csak az ára változott. A `get` nem vette fel a sajtot, ezért a `pop` után két pár marad: a tej és a vaj. A 450 ott van a szótárban, de értékként, az `in` pedig a kulcsokat nézi.
:::

:::exercise id=pb-elgepelt objective=o1 kind=debug ladder=try check=pb_elgepelt
**Három szabad ágy, pedig kettő foglalt.** A 214-es szobában három ágy van, ebből kettő foglalt, a program mégis 3 szabad helyet ír. Hibaüzenet nincs. Javítsd ki, és írd át úgy, hogy ha egyszer valóban hiányzik valamelyik adat, a program ne számoljon tovább, hanem álljon le, és nevezze meg a hiányzó mezőt.
:::

```python starter=pb-elgepelt
def szabad_helyek(szoba):
    return szoba.get("ferohely", 0) - szoba.get("fogalt", 0)


print("Szabad:", szabad_helyek({"szam": 214, "ferohely": 3, "foglalt": 2}))
```

```python solves=pb-elgepelt
def szabad_helyek(szoba):
    return szoba["ferohely"] - szoba["foglalt"]


print("Szabad:", szabad_helyek({"szam": 214, "ferohely": 3, "foglalt": 2}))
```

:::hint for=pb-elgepelt level=1
Írasd ki külön a kivonás két oldalát. Amelyik nem az, amit vártál, annak a kulcsát olvasd el betűnként. Aztán gondold végig: melyik olvasási mód szólt volna erről a hibáról?
:::

:::solution for=pb-elgepelt
A `"fogalt"` elgépelés. A `get` nem talált ilyen kulcsot, és szó nélkül adta a 0-t, a program pedig hibátlannak látszó rossz számot írt.

A férőhely és a foglalt ágyak száma kötelező adat, ezért szögletes zárójel kell: az elgépelt vagy hiányzó kulcsnál `KeyError: 'foglalt'` jön, éppen ott, ahol a baj van.
:::

:::concept id=fo-szotar covers="dict bi:dict meth:get meth:update meth:keys" title="A szótár"
**Milyen problémát old meg?** Listában egy elemet a helye azonosít, és ha név szerint keresed, végig kell nézni az egészet. A szótárban a kulcs azonosít: egyetlen lépésben megkapod a `db01` adatait, akár tíz, akár tízezer szerver van benne.

**Hogyan működik?** Minden kulcshoz pontosan egy érték tartozik. A `d[kulcs]` olvas, a `d[kulcs] = ertek` létrehoz vagy lecserél, a `del d[kulcs]` töröl. A `get` hiányzó kulcsnál `None`-t vagy a megadott alapértéket adja. Üres szótár: `{}`. Hogy miért nem kell végignéznie az elemeket, azt a következő részben kipróbálhatod.

**Miről ismered fel?** *Valamihez tartozik valami*: a névhez telefonszám, a szobához vendég, a hibakódhoz magyarázat. Vagy azt veszed észre, hogy egy listán csak azért mész végig, hogy megtaláld azt az egyet, amelynek tudod a nevét.

**Mire figyelj?** A `d[kulcs]` hiányzó kulcsnál `KeyError`. Ha az adatnak kötelezően ott kell lennie, ez jó: a hiba a hiány helyén jelenik meg. A `get` a hiányt elfedi, ezért csak ott használd, ahol a hiányra van értelmes válasz. Az `in` a kulcsok között keres, nem az értékek között. A `b = a` itt sem másol; másolat a `dict(a)`.
:::

:::claim id=c-keyerror
A `d[key]` a kulcshoz tartozó elemet adja, és `KeyError` hibát vált ki, ha a kulcs nincs a szótárban.
:::

:::claim id=c-get
A `get(key, default)` a kulcs értékét adja, ha a kulcs létezik, különben a `default` értéket. Ha ez nincs megadva, `None` az alapérték, így a metódus soha nem ad `KeyError` hibát.
:::

:::claim id=c-order
A szótár megőrzi a beszúrás sorrendjét. Egy kulcs értékének módosítása nem változtat a sorrenden.
:::

:::claim id=c-hashtable
A CPython szótárai átméretezhető hash-táblák; ez a megoldás a keresésre, a leggyakoribb műveletre ad jó teljesítményt.
:::

### Miért ilyen gyors?

Ha egy listában keresel egy nevet, a Python sorban megnézi az elemeket. Tízezer névnél ez tízezer összehasonlítás is lehet. A szótár nem keres, hanem **kiszámolja, hová kell nyúlnia**. Az ötletet listákkal is ki lehet próbálni. Ez itt egy ötfiókos szekrény:

```python id=ex18 level=2 vary="keresett:mail01|web01|fw01|dns7" memory=open
fiokok = [[], [], [], [], []]
for nev in ["web01", "db01", "mail01", "fw01"]:
    hely = len(nev) % 5
    fiokok[hely].append(nev)

keresett = "mail01"
hely = len(keresett) % 5
print("Ezt a fiókot húzom ki:", hely)
print("Ennyi nevet nézek meg:", len(fiokok[hely]))
print("Megvan:", keresett in fiokok[hely])
```

```output for=ex18
Ezt a fiókot húzom ki: 1
Ennyi nevet nézek meg: 1
Megvan: True
```

:::explain for=ex18
- L1: Öt üres fiók: egy lista, amelynek minden eleme egy üres lista.
- L3-4: A név hosszából 0 és 4 közötti szám lesz, és ez a fiók sorszáma. Ugyanaz a név mindig ugyanabba a fiókba kerül.
- L7: Kereséskor ugyanez a számolás mondja meg, hol lehet a név. A másik négy fiókhoz hozzá sem nyúlunk.
- L10: A kihúzott fiókon belül már össze kell hasonlítani a neveket, de ott csak egy-kettő van.
:::

:::trace id=kt-fiokok for=ex18 watch="nev, hely" line=4
Melyik név melyik fiókba kerül? A `hely` kiszámítása: a név hossza, öttel osztva a maradék. Kód futtatása nélkül töltsd ki. Van olyan fiók, amelybe két név is jut?
:::

Nézd meg a `web01` és az `fw01` esetét is. A `db01` és az `fw01` egyforma hosszú, ezért közös fiókba kerültek, és ott kettő közül kell választani.

A Python ennél jobb számot képez: a kulcs teljes tartalmából készít egyet, ennek **hash** a neve, és ha a szekrény telni kezd, több fiókot vesz fel. *(egyszerűsítés)* Így ritkán jut kettő egy helyre, és tízezer szervernél is körülbelül annyi munka megtalálni egyet, mint tíznél.

### Mi lehet kulcs?

Az előző szekrényből már következik a válasz. Ha egy kulcs megváltozhatna, a fiókja is más lenne, és a szótár a régi helyén hiába keresné. Ezért kulcs csak olyan érték lehet, amelyik nem tud megváltozni.

A következő programban két adat **együtt** a kulcs: a gép és a port. Három sorban szerepel ilyen kulcs. Melyiknél tiltakozik a Python, és miben más az a sor?

```python id=ex5 level=2 expect=error
kapcsolat = {("web01", 443): "nyitva", ("web01", 22): "zárva"}
print(kapcsolat[("web01", 443)])
kapcsolat[["db01", 5432]] = "nyitva"
```

```output for=ex5
TypeError: unhashable type: 'list'
```

:::explain for=ex5
- L1: Két adat együtt azonosít: a gép **és** a port. Az ilyen összetett kulcs tuple.
- L2: Az olvasás ugyanígy megy; ez a sor még lefut, és kiírja, hogy `nyitva`.
- L3: Szögletes zárójellel lista lenne a kulcs. Az üzenet utolsó szava, a `'list'` nevezi meg a bajt okozó típust. Az *unhashable* azt jelenti, hogy nem [[hashelhető]]: a Python nem tud belőle állandó fiókszámot képezni.
:::

Kulcs lehet tehát a szöveg, a szám, a logikai érték, és az olyan tuple, amelynek minden eleme ilyen. A lista és a szótár nem, mert mindkettő módosítható.

:::claim id=c-hashable
Szöveg és szám mindig lehet kulcs, tuple akkor, ha csak ilyen, nem módosítható elemekből áll. Lista nem lehet kulcs, mert helyben módosítható.
:::

:::exercise id=pb-nezoter objective=o1 kind=program ladder=try check=pb_nezoter
**Nézőtér.** A `foglalt` szótárban a kulcs egy `(sor, szék)` tuple, az érték a néző neve. Írj egy `foglal(foglalt, sor, szek, nev)` függvényt. Ha a hely szabad, vegye fel a nézőt, és adjon vissza `True` értéket. Ha a hely foglalt, ne változtasson semmin, és `False` legyen az eredmény.
:::

```python starter=pb-nezoter
foglalt = {(1, 1): "Anna", (3, 5): "Béla"}
print(foglal(foglalt, 3, 5, "Csilla"))
print(foglal(foglalt, 5, 3, "Csilla"))
print(foglalt)
```

```python solves=pb-nezoter
def foglal(foglalt, sor, szek, nev):
    if (sor, szek) in foglalt:
        return False
    foglalt[(sor, szek)] = nev
    return True


foglalt = {(1, 1): "Anna", (3, 5): "Béla"}
print(foglal(foglalt, 3, 5, "Csilla"))
print(foglal(foglalt, 5, 3, "Csilla"))
print(foglalt)
```

:::hint for=pb-nezoter level=1
Egy helyet a sor és a szék **együtt** azonosít, ezért a kettőt egy tuple-be téve keresd. Előbb kérdezd meg, benne van-e, és csak utána írj a szótárba.
:::

:::solution for=pb-nezoter
A vizsgálatnak az értékadás **előtt** kell állnia. A `foglalt[(sor, szek)] = nev` ugyanis nem szól, ha ott már ül valaki: egyszerűen lecseréli.

A függvény a hívó szótárát módosítja, nem másolatot. Itt ez a cél: a foglalásnak a jegypénztár saját nyilvántartásában kell megjelennie.
:::

## Végigmenni egy szótáron

Egy listán végigmenni egyértelmű: minden kör egy elemet ad. A szótárban viszont kétféle adat van, ezért a `for` sorában el kell döntened, melyikre van szükséged. A szótár elején a `web01` áll, 73-mal. Az első körben ezt kapja a ciklusváltozó:

| Így írod | Az első kör | Mikor jó? |
| --- | --- | --- |
| `for nev in foglaltsag:` | `nev` = `"web01"` | elég a kulcs |
| `for szazalek in foglaltsag.values():` | `szazalek` = `73` | mindegy, melyik érték kié |
| `for nev, szazalek in foglaltsag.items():` | `nev` = `"web01"`, `szazalek` = `73` | mindkettő kell |

Mielőtt futtatod, számold meg: hány sort ír ki összesen a három ciklus?

```python id=ex6 level=2
foglaltsag = {"web01": 73, "db01": 91, "mail01": 40}
for nev in foglaltsag:
    print(nev)
for szazalek in foglaltsag.values():
    print(szazalek)
for nev, szazalek in foglaltsag.items():
    print(f"{nev:<8}{szazalek:>3}%")

print("Átlag:", sum(foglaltsag.values()) / len(foglaltsag))
```

```output for=ex6
web01
db01
mail01
73
91
40
web01    73%
db01     91%
mail01   40%
Átlag: 68.0
```

:::explain for=ex6
- L2-3: A `for` magán a szótáron a **kulcsokat** adja.
- L4-5: A `values()` csak az értékeket adja; hogy melyik kié, azt nem.
- L6-7: Az `items()` kulcs–érték párokat ad. Minden kör egy kételemű tuple, amelyet a két név rögtön kicsomagol, ahogy az `enumerate` párjait is.
- L9: Az átlaghoz a nevek nem kellenek, elég az értékek összege és a párok száma.
:::

:::trace id=kt-items for=ex6 watch="nev, szazalek" line=7
A harmadik ciklust kövesd. Melyik nevet és melyik számot kapja a két változó az egyes körökben? A párok sorrendje az, ahogyan a szótárban állnak.
:::

A harmadik ciklust az elsővel is meg lehetne írni: ha megvan a `nev`, a `foglaltsag[nev]` megadja a számot. Az `items()` ezt a külön keresést spórolja meg, és a `for` sorából rögtön látszik, hogy a ciklus mindkettőt használja.

**Mi van, ha az `items()` lemarad?** Ez gyakori elírás, és furcsa módon nem mindig ad hibát. Futtasd, és két dolgot nézz meg: mit írt ki az első kör, és melyik kulcsnál állt le a második.

```python id=ex27 level=2 expect=error
foglaltsag = {"mx": 55, "db01": 91}
for nev, szazalek in foglaltsag:
    print(f"{nev}: {szazalek}%")
```

```output for=ex27
ValueError: too many values to unpack (expected 2)
```

:::explain for=ex27
- L1: Az első kulcs két karakter, a második négy.
- L2: A `for` magán a szótáron kulcsot ad, tehát egy szöveget. A két név ezt próbálja szétszedni, karakterenként. A `"mx"` éppen kettő, ezért hiba nélkül szétesik: a `nev` értéke `m`, a `szazalek` értéke `x`. A `"db01"` négy karakter, és négy érték nem fér két névbe; ezt mondja az üzenet.
- L3: Az első körben ez jelenik meg: `m: x%`. Ha minden kulcs kétbetűs volna, például országkód, a program hiba nélkül írna ki értelmetlen sorokat.
:::

:::exercise id=pb-bevasarlas objective=o2 kind=program ladder=try check=pb_bevasarlas
**Mennyit kell fizetni?** Az `arak` szótárban az áruk ára van, a `kosar` szótárban az, hogy melyikből hányat veszel. Írd ki a végösszeget ebben a formában: `Fizetendő: 2240 Ft`. Más árakkal és más kosárral is működjön.
:::

```python starter=pb-bevasarlas
arak = {"kenyér": 890, "tej": 450, "vaj": 1250}
kosar = {"tej": 3, "kenyér": 1}
```

```python solves=pb-bevasarlas
arak = {"kenyér": 890, "tej": 450, "vaj": 1250}
kosar = {"tej": 3, "kenyér": 1}
osszeg = 0
for aru, darab in kosar.items():
    osszeg += arak[aru] * darab
print("Fizetendő:", osszeg, "Ft")
```

:::hint for=pb-bevasarlas level=1
Két szótár van, de csak az egyiken kell végigmenni. Melyik mondja meg, mit kell egyáltalán kifizetni? A másikból a közös kulccsal lehet olvasni.
:::

:::solution for=pb-bevasarlas
A kosáron megyünk végig, és minden árunál a nevével kikeressük az árát. Az `arak` bejárása is lehetséges, de akkor a boltban kapható összes árut végig kellene nézni, és a kosárban nem szereplőket kihagyni.

Két szótár, közös kulcs: az egyiken végigmész, a másikból olvasol. Ezzel a mintával sokszor találkozol még.
:::

### Érték szerint: a legnagyobb, a sorrend, az új szótár

A szótár kulcs szerint keres. Ha a kérdés az értékre vonatkozik, például hogy melyik a legtelibb, a párokkal dolgozunk tovább, a [6. fejezet](chapter:P6) eszközeivel.

```python id=ex19 level=2
foglaltsag = {"web01": 73, "db01": 91, "mail01": 40}

parok = list(foglaltsag.items())
print(parok)
sorrend = sorted(parok, key=lambda par: par[1], reverse=True)
print(sorrend)
print("Legtelibb:", sorrend[0][0])
print("Legtelibb:", max(foglaltsag, key=lambda nev: foglaltsag[nev]))

szabad = {}
for nev, szazalek in foglaltsag.items():
    szabad[nev] = 100 - szazalek
print(szabad)
print({nev: 100 - szazalek for nev, szazalek in foglaltsag.items()})
```

```output for=ex19
[('web01', 73), ('db01', 91), ('mail01', 40)]
[('db01', 91), ('web01', 73), ('mail01', 40)]
Legtelibb: db01
Legtelibb: db01
{'web01': 27, 'db01': 9, 'mail01': 60}
{'web01': 27, 'db01': 9, 'mail01': 60}
```

:::explain for=ex19
- L3-4: A szótárból tuple-ök listája lesz, és ezt már tudod rendezni.
- L5: A `par[1]` a pár második tagja, a százalék: ez dönti el a sorrendet. Az eredmény párok listája, nem szótár.
- L7: Két lépés, balról jobbra: a lista első eleme a `('db01', 91)` pár, annak az első tagja a név.
- L8: A `max` a kulcsokon megy végig, és mindegyikhez megkérdezi, mennyi tartozik hozzá. A legnagyobb számhoz tartozó **nevet** adja, nem a számot.
- L10-12: Új szótár készül, ugyanazokkal a kulcsokkal.
- L14: Ugyanez egy sorban, szótárértelmezéssel.
:::

A szótárértelmezés ugyanúgy keletkezik a ciklusból, mint a listaértelmezés: a `szabad = {}` helyett kapcsos zárójel áll, a `szabad[nev] = 100 - szazalek` sorból pedig `nev: 100 - szazalek` lesz, legelöl. A `for` sora változatlan. A köztes nevet a rendezésnél is elhagyhatod, `sorted(foglaltsag.items(), key=…)`, ha a párok listája másra nem kell.

:::exercise id=pb-dobogo objective=o2 kind=program ladder=try check=pb_dobogo
**A három legdrágább.** Írd ki az `arak` szótárból a három legdrágább áru nevét, soronként egyet, a legdrágábbal kezdve. Egyforma árnál a név szerinti sorrend döntsön. Ha háromnál kevesebb áru van, mindegyik jelenjen meg.
:::

```python starter=pb-dobogo
arak = {"villa": 900, "serpenyő": 7200, "tál": 2400, "lábas": 7200, "kés": 3100}
```

```python solves=pb-dobogo
arak = {"villa": 900, "serpenyő": 7200, "tál": 2400, "lábas": 7200, "kés": 3100}
sorrend = sorted(arak.items(), key=lambda par: (-par[1], par[0]))
for nev, ar in sorrend[:3]:
    print(nev)
```

:::hint for=pb-dobogo level=1
Előbb a párokat rendezd, aztán vedd az első hármat. Két szempont van, és az egyik csökkenő. Ezt a [6. fejezetben](chapter:P6) egy tuple-lel oldottad meg, amelynek az első tagja negatív volt.
:::

:::solution for=pb-dobogo
A kulcs `(-par[1], par[0])`: az ár csökkenő, a név növekvő. A `reverse=True` mindkettőt megfordítaná, és a serpenyő a lábas elé kerülne.

A `[:3]` szelet akkor sem hibázik, ha csak két áru van: annyit ad, amennyi van.
:::

:::exercise id=pb-megfordit objective=o2 kind=predict ladder=try check=pb_megfordit
**Ki lakik a 12-esben?** Valaki megfordította a szótárt, hogy szoba szerint is lehessen keresni. Futtatás nélkül írd be a három változó értékét.

```python runnable=false
lakok = {"Anna": 12, "Béla": 14, "Csilla": 12}
szobak = {szoba: nev for nev, szoba in lakok.items()}
darab = len(szobak)
tizenkettes = szobak[12]
van_anna = "Anna" in szobak
```
:::

```python starter=pb-megfordit
darab = "?"
tizenkettes = "?"
van_anna = "?"
```

```python solves=pb-megfordit
darab = 2
tizenkettes = "Csilla"
van_anna = False
```

:::hint for=pb-megfordit level=1
Írd ki ciklusként: három kör van, és minden körben egy `szobak[szoba] = nev` sor fut le. Mi történik a harmadik körben, ha a 12 már létezik?
:::

:::solution for=pb-megfordit
`darab` 2, `tizenkettes` `"Csilla"`, `van_anna` `False`.

A harmadik kör felülírta Annát, hibaüzenet nélkül. Megfordítani csak akkor szabad így, ha az értékek között nincs két egyforma. Ha lehet, a szobához nem egy név tartozik, hanem több; erre való a következő rész, a csoportosítás.
:::

:::concept id=fo-bejaras covers="meth:items meth:values" title="items, values, keys"
**Milyen problémát old meg?** A jelentéshez az összes pár kell, az átlaghoz csak az értékek, az ellenőrzéshez csak a nevek. A három metódus pontosan azt adja, amire szükség van.

**Hogyan működik?** Az `items()` a párokat, a `values()` az értékeket, a `keys()` a kulcsokat adja, a beszúrás sorrendjében. Egyik sem másolat: a szótár aktuális tartalmát mutatják, és ha listára van szükséged, `list(...)` kell köréjük. A `for x in d` ugyanaz, mint a `for x in d.keys()`.

**Miről ismered fel?** A kérdés nem egyetlen kulcsra vonatkozik, hanem az összesre: *mindegyiknek a…*, *melyiknél a legtöbb*, *átlagosan mennyi*. Ha csak egy kulcs érdekel, ne járd be: kérd el közvetlenül.

**Mire figyelj?** A `for nev, szazalek in foglaltsag:` hibás, hiányzik róla az `.items()`: a Python ilyenkor a kulcsot próbálja kétfelé szedni. Érték alapján a szótár nem tud keresni, ahhoz végig kell menni rajta. Ha ezt gyakran teszed, valószínűleg más kulcsot érdemes választani.
:::

A [6. fejezetben](chapter:P6) a bejárás közben törölt lista csendben hibázott: kihagyott egy elemet. Mit vársz a szótártól? Futtasd, és keresd meg az üzenetben, **mi** változott meg, és **mikor**:

```python id=ex7 level=2 expect=error
tetlen_perc = {"anna": 5, "bela": 120, "csilla": 45}
for nev in tetlen_perc:
    if tetlen_perc[nev] > 30:
        del tetlen_perc[nev]
```

```output for=ex7
RuntimeError: dictionary changed size during iteration
```

:::explain for=ex7
- L2: A ciklus a szótár kulcsain halad.
- L3-4: A 30 percnél régebben tétleneket kiléptetnénk. A `bela` törlése után a szótár kisebb lett (*changed size*), miközben a ciklus még járta (*during iteration*). Innen már nem tudna megbízhatóan továbbmenni, ezért a Python leállítja. A szabály tehát közös: amin éppen végigmész, abból ne törölj. A szótár annyival jobb, hogy szól.
:::

:::claim id=c-changed
Ha bejárás közben új kulcs kerül a szótárba, vagy törlődik belőle egy, a ciklus `RuntimeError` hibát adhat, vagy nem jut el minden elemhez.
:::

Két jó megoldás van:

```python runnable=false
# új szótár azokból, akik maradnak
aktiv = {nev: perc for nev, perc in tetlen_perc.items() if perc <= 30}

# törlés az eredetiből, a kulcsok másolatán végigmenve
for nev in list(tetlen_perc):
    if tetlen_perc[nev] > 30:
        del tetlen_perc[nev]
```

Az első egyszerűbb, és a régi adat is megmarad. A második akkor kell, ha éppen ezt a szótárt használja a program többi része is.

:::exercise id=pb-berletek objective=o2 kind=debug ladder=try check=pb_berletek
**Lejárt bérletek.** Egy uszoda a `berletek` szótárban tartja, kinek meddig érvényes a bérlete (az év hányadik napjáig). A `takarit` függvénynek ki kell vennie a lejártakat, de hibával leáll. Javítsd ki. A beléptető kapu ugyanezt a szótárt nézi, ezért a kapott szótárnak kell megváltoznia, nem elég egy újat visszaadni.
:::

```python starter=pb-berletek
def takarit(berletek, ma):
    """Kiveszi a lejárt bérleteket. Amelyik ma jár le, az ma még jó."""
    for nev in berletek:
        if berletek[nev] < ma:
            del berletek[nev]


berletek = {"Anna": 120, "Béla": 45, "Csilla": 88, "Dóra": 30}
takarit(berletek, 88)
print(berletek)
```

```python solves=pb-berletek
def takarit(berletek, ma):
    """Kiveszi a lejárt bérleteket. Amelyik ma jár le, az ma még jó."""
    for nev in list(berletek):
        if berletek[nev] < ma:
            del berletek[nev]


berletek = {"Anna": 120, "Béla": 45, "Csilla": 88, "Dóra": 30}
takarit(berletek, 88)
print(berletek)
```

:::hint for=pb-berletek level=1
A feladat kizárja az egyik jó megoldást. A másiknál egyetlen dolog változik: min megy végig a ciklus?
:::

:::solution for=pb-berletek
A `list(berletek)` a kulcsok másolata. A ciklus ezen halad, a törlés pedig az eredetiből történik.

A `berletek = {…}` a függvényen belül csak a helyi nevet vinné át egy új szótárra. A hívó szótára, és vele a kapu, a régi maradna.
:::

## Számlálás és csoportosítás

„Melyikből hány van?” Ez az üzemeltetés egyik leggyakoribb kérdése. A válasz egy szótár, amelyben a kulcs a vizsgált érték, az érték pedig egy [[számláló]].

```python id=ex8 level=2
hibas_belepes = ["anna", "root", "bela", "root", "admin", "root", "admin"]

darab = {}
for nev in hibas_belepes:
    if nev in darab:
        darab[nev] = darab[nev] + 1
    else:
        darab[nev] = 1
print(darab)
```

:::prediction id=pred-szamlalo objective=o3 for=ex8 lines=1
Mielőtt futtatod: mit ír ki a program? Haladj végig a listán papíron, és írd le a kulcsokat abban a sorrendben, ahogy megjelennek.
:::

```output for=ex8
{'anna': 1, 'root': 3, 'bela': 1, 'admin': 2}
```

:::explain for=ex8
- L1: Sikertelen belépési kísérletek, időrendben.
- L3: Üres szótár: még senkit nem számoltunk. Itt is a ciklus **előtt** áll, mint a gyűjtő lista.
- L5-6: Ha a név már szerepel, a mellette álló szám eggyel nő.
- L7-8: Az első találkozáskor létrejön a pár, 1 értékkel.
:::

**Hogyan lesz a négy sorból egy?** A két ág csak abban különbözik, mennyi volt az eddigi darab: a meglévő szám, vagy nulla. Pontosan ezt adja meg a `darab.get(nev, 0)`, ezért elég ennyi:

`darab[nev] = darab.get(nev, 0) + 1`

A Python a jobb oldallal kezdi. Így fut le, amikor a `root` másodszor jön:

| Lépés | Mi lesz belőle? |
| --- | --- |
| `darab.get("root", 0)` | `1`, mert egyszer már volt |
| `1 + 1` | `2` |
| `darab["root"] = 2` | az 1 helyére 2 kerül |

Számláláshoz kész eszköz is van, a `Counter`:

```python id=ex20 level=2
import collections

hibas_belepes = ["anna", "root", "bela", "root", "admin", "root", "admin"]

darab = {}
for nev in hibas_belepes:
    darab[nev] = darab.get(nev, 0) + 1
print(darab)

szamlalo = collections.Counter(hibas_belepes)
print(szamlalo.most_common(2))
print("root:", szamlalo["root"], "vendeg:", szamlalo["vendeg"])
```

```output for=ex20
{'anna': 1, 'root': 3, 'bela': 1, 'admin': 2}
[('root', 3), ('admin', 2)]
root: 3 vendeg: 0
```

:::explain for=ex20
- L1: A `Counter` a `collections` modulban van.
- L7: A rövid alak. Ugyanazt az eredményt adja, mint az elágazás.
- L10: A `Counter` ugyanezt a számlálást egy hívással végzi el.
- L11: A `most_common(2)` a két leggyakoribbat adja, (elem, darab) párok listájaként.
- L12: Hiányzó kulcsra 0-t ad, nem hibát. Máskülönben úgy használhatod, mint egy szótárt.
:::

:::exercise id=pb-pizzak objective=o3 kind=program ladder=try check=pb_pizzak
**Melyik pizzából hányat?** A `rendelesek` listában egy este összes pizzája benne van. Írd ki soronként, melyikből hányat rendeltek, abban a sorrendben, ahogy először előfordultak: `margherita: 3`. Azt, hogy milyen pizzák vannak, a program előre nem tudja.
:::

```python starter=pb-pizzak
rendelesek = ["margherita", "sonkás", "margherita", "gombás", "sonkás", "margherita"]
```

```python solves=pb-pizzak
rendelesek = ["margherita", "sonkás", "margherita", "gombás", "sonkás", "margherita"]
darab = {}
for pizza in rendelesek:
    darab[pizza] = darab.get(pizza, 0) + 1
for pizza, db in darab.items():
    print(f"{pizza}: {db}")
```

:::hint for=pb-pizzak level=1
Két ciklus kell, egymás után. Az első megtölti a szótárt, a második kiírja. Ha a kiírás az első ciklusban van, a félkész darabszámokat látod.
:::

:::solution for=pb-pizzak
Előbb számolunk, és csak a végén írunk ki, mert az utolsó rendelésig bármelyik szám változhat.

A `collections.Counter(rendelesek)` az első ciklust kiváltja, a kiírás ugyanaz marad. A kézi változatot azért érdemes tudni, mert a következő mintáknál, az összegzésnél és a csoportosításnál is erre építesz.
:::

### Csoportosítás: egy kulcs, sok elem

A [[csoportosítás]] ugyanez a minta, csak a szám helyén egy lista gyűlik. Nézd végig lépésenként: a külső szótárból nyilak vezetnek a belső listákhoz.

```python id=ex9 level=2 memory=open
szerverek = [("web01", "Győr"), ("db01", "Pécs"), ("web02", "Győr"), ("mail01", "Pécs")]

telephely = {}
for nev, hely in szerverek:
    if hely not in telephely:
        telephely[hely] = []
    telephely[hely].append(nev)
print(telephely)
```

```output for=ex9
{'Győr': ['web01', 'web02'], 'Pécs': ['db01', 'mail01']}
```

:::explain for=ex9
- L1: Név és telephely párok. A telephely ismétlődik, mert egy helyen több szerver is van.
- L5-6: Új telephelynél előbb egy üres lista kell, amelybe gyűjteni lehet.
- L7: Két lépés, balról jobbra: a `telephely[hely]` megadja a telephely listáját, az `append` pedig ezt bővíti. Ez a sor `else` nélkül, minden körben lefut.
:::

Az `if` és a mögötte álló értékadás egyetlen hívásba is belefér, ez a `setdefault`:

`telephely.setdefault(hely, []).append(nev)`

Két hívás egymás után. A `telephely.setdefault(hely, [])` a telephely listáját adja vissza; ha még nincs ilyen kulcs, előbb felveszi az üres listával. Az `append` ezért mindig kap egy listát, amelybe tehet.

```python id=ex21 level=2
import collections

szerverek = [("web01", "Győr"), ("db01", "Pécs"), ("web02", "Győr"), ("mail01", "Pécs")]

telephely = {}
for nev, hely in szerverek:
    telephely.setdefault(hely, []).append(nev)
for hely, nevek in telephely.items():
    print(f"{hely}: {len(nevek)} szerver ({', '.join(nevek)})")

csoport = collections.defaultdict(list)
for nev, hely in szerverek:
    csoport[hely].append(nev)
print(csoport["Győr"])
print(csoport["Szeged"], list(csoport.keys()))
```

```output for=ex21
Győr: 2 szerver (web01, web02)
Pécs: 2 szerver (db01, mail01)
['web01', 'web02']
[] ['Győr', 'Pécs', 'Szeged']
```

:::explain for=ex21
- L7: Ugyanaz a csoportosítás, elágazás nélkül.
- L8-9: Az érték itt egy lista, ezért lehet a hosszát kérni és összefűzni.
- L11-13: A `defaultdict(list)` olyan szótár, amely hiányzó kulcsnál magától létrehoz egy üres listát.
- L15: Ennek ára van. A `csoport["Szeged"]` csak kérdezni akart, mégis létrejött tőle egy üres telephely.
:::

Összegezni is ugyanígy lehet. A minta mindig azonos, csak az változik, mi gyűlik a kulcs mellé:

| Kérdés | Mi gyűlik? | A ciklus egyetlen sora |
| --- | --- | --- |
| hány van belőle | szám | `d[k] = d.get(k, 0) + 1` |
| mennyi összesen | részösszeg | `d[k] = d.get(k, 0) + ertek` |
| melyek tartoznak ide | lista | `d.setdefault(k, []).append(x)` |

:::exercise id=pb-koltes objective=o3 kind=program ladder=try check=pb_koltes
**Mire ment el a pénz?** A `kiadasok` listában `(kategória, összeg)` tuple-ök vannak. Írd ki kategóriánként, mennyit költöttél összesen, a legnagyobb összeggel kezdve: `élelmiszer: 18200 Ft`. Egyforma összegnél a kategória neve döntsön.
:::

```python starter=pb-koltes
kiadasok = [("élelmiszer", 12400), ("mozi", 3200), ("utazás", 9500), ("élelmiszer", 5800), ("mozi", 2900)]
```

```python solves=pb-koltes
kiadasok = [("élelmiszer", 12400), ("mozi", 3200), ("utazás", 9500), ("élelmiszer", 5800), ("mozi", 2900)]
osszeg = {}
for kategoria, ar in kiadasok:
    osszeg[kategoria] = osszeg.get(kategoria, 0) + ar
for kategoria, ar in sorted(osszeg.items(), key=lambda par: (-par[1], par[0])):
    print(f"{kategoria}: {ar} Ft")
```

:::hint for=pb-koltes level=1
Bontsd két feladatra. Az első egy szótár: kategória → összeg. A második ennek a rendezett kiírása, ezt már csináltad a három legdrágább árunál.
:::

:::solution for=pb-koltes
Csoportosítás részösszeggel, aztán rendezés érték szerint. A két rész külön is kipróbálható: a ciklus után írasd ki az `osszeg` szótárt, és ellenőrizd fejben az egyik kategóriát.

A rendezéshez az összes összegnek készen kell lennie, ezért nem lehet a kettőt egyetlen ciklusba tenni.
:::

### A kulcs a kérdés fordítása

Ugyanabból az adatból más kulccsal más jelentés készül. Itt a `kulcs` azt mondja meg, a tuple melyik tagja szerint csoportosítunk: a 0 a nap, az 1 a pincér. Állítsd át, és nézd meg, melyik kérdésre kapsz választ.

```python id=ex22 level=2 vary="kulcs:0:1:1"
eladasok = [("hétfő", "Anna", 3200), ("hétfő", "Béla", 1800), ("kedd", "Anna", 2500), ("kedd", "Anna", 900)]
kulcs = 0

osszeg = {}
for sor in eladasok:
    k = sor[kulcs]
    osszeg[k] = osszeg.get(k, 0) + sor[2]
print(osszeg)
```

```output for=ex22
{'hétfő': 5000, 'kedd': 3400}
```

:::explain for=ex22
- L1: Egy eladás három adat: nap, pincér, összeg.
- L6: Itt dől el minden. Ez az érték lesz a szótár kulcsa, vagyis e szerint alakulnak ki a csoportok.
- L7: Az összegzés ugyanaz, bármelyik kulcsot választod. A program tehát nem veszi észre, ha rosszat adtál meg.
:::

A kérdésben rendszerint ott a kulcs: *naponta*, *pincérenként*, *telephelyenként*, *melyik órában*. A szó töve az, ami szerint csoportosítasz.

:::exercise id=pb-kulcs objective=o3 kind=design ladder=try check=pb_kulcs
**Kérdésből kulcs.** Egy kávézó minden eladást felír: nap, óra, pincér, ital, ár. Program most nem kell. Írd be mindhárom kérdéshez, mi legyen a szótár kulcsa (`"nap"`, `"óra"`, `"pincér"` vagy `"ital"`), és mi gyűljön mellé (`"darab"`, `"összeg"` vagy `"lista"`).
:::

```python starter=pb-kulcs
# Melyik órában jön a legtöbb rendelés? Akkor kell még egy ember a pultba.
forgalom_kulcs = "?"
forgalom_gyujt = "?"

# Melyik ital mennyi bevételt hozott a héten?
bevetel_kulcs = "?"
bevetel_gyujt = "?"

# Milyen italokat vitt ki egy-egy pincér, sorban felsorolva?
kivitt_kulcs = "?"
kivitt_gyujt = "?"
```

```python solves=pb-kulcs
forgalom_kulcs = "óra"
forgalom_gyujt = "darab"

bevetel_kulcs = "ital"
bevetel_gyujt = "összeg"

kivitt_kulcs = "pincér"
kivitt_gyujt = "lista"
```

:::hint for=pb-kulcs level=1
Képzeld el a kész jelentést: mi áll a sorok elején? Az a kulcs. Mi áll a sorok végén: egy darabszám, egy pénzösszeg vagy egy felsorolás?
:::

:::solution for=pb-kulcs
Óránként darab, italonként összeg, pincérenként lista.

A harmadiknál könnyű megcserélni a kettőt, mert az ital is és a pincér is szerepel a kérdésben. A jelentés sorai *egy-egy pincérről* szólnak, tehát ő a kulcs. Ha azt kérdeznék, melyik italt kik vitték ki, fordítva volna.
:::

:::concept id=fo-szamlalas covers="meth:setdefault mod:collections meth:most_common" title="Számlálás, csoportosítás, Counter"
**Milyen problémát old meg?** Naplóból, leltárból, jegyrendszerből ugyanaz a kérdés jön: hány van belőle, és melyek tartoznak össze. Minden lehetséges értékhez külön változó kellene, de előre nem tudod, milyen értékek jönnek.

**Hogyan működik?** Egyetlen végigmenetelben minden elemhez kiszámolod a kulcsát, és a kulcshoz tartozó értéket frissíted. Számlálásnál az érték egy szám (`d[k] = d.get(k, 0) + 1`), csoportosításnál egy lista (`d.setdefault(k, []).append(x)`), összegzésnél egy részösszeg (`d[k] = d.get(k, 0) + osszeg`). A `collections.Counter` a számlálás kész változata, a `most_common(n)` a leggyakoribbakat adja.

**Miről ismered fel?** *Melyikből hány*, *kinél mennyi*, *naponta*, *osztályonként*. Az -onként, -enként végződés szinte mindig csoportosítás. Vagy azt veszed észre, hogy minden lehetséges értékhez külön számláló változót kezdenél írni.

**Mire figyelj?** A legfontosabb döntés a **kulcs**: ez fordítja le a kérdést. „Melyik címről jön a legtöbb hiba?” esetén a cím, „melyik nevet támadják?” esetén a név. Ha a `web01` és a `Web01` külön kulcs lesz, a számok szétesnek, ezért a kulcsot előbb egységesítsd (`strip`, `lower`). A `defaultdict` a `d[kulcs]` olvasásakor is létrehozza a hiányzó kulcsot, a `d.get(kulcs)` viszont nem: az `None`-t ad, és a szótár nem változik. A `Counter` a hiányzó `c[kulcs]`-ra nullát ad, és szintén nem veszi fel.
:::

:::claim id=c-counter
A `Counter` a szótárhoz hasonlóan használható, de hiányzó elemre `KeyError` helyett nullát ad. A `most_common` az azonos darabszámú elemeket az első előfordulás sorrendjében adja.
:::

:::claim id=c-defaultdict
Ha a `defaultdict` alapérték-készítője nem `None`, hiányzó kulcsnál a Python argumentum nélkül meghívja, és az eredményt be is szúrja a szótárba.
:::

## Egy dolog minden adata: rekord

Az előző fejezetben egy szerver egy tuple volt, és tudni kellett, hogy a `szerver[1]` a lemez. Két-három adatnál ez még megy, hatnál már nem. Szótárral minden adatnak neve van, és a program magát magyarázza. Az ilyen összetartozó, nevesített adat a [[rekord]].

```python id=ex23 level=2
szerver = {"nev": "db01", "szerep": "adatbázis", "cimek": ["10.0.0.5", "10.0.1.5"]}
print(szerver["nev"], "szerepe:", szerver["szerep"])
print("Első címe:", szerver["cimek"][0])

szerver["lemez"] = 91
print("Mezők:", list(szerver))
```

```output for=ex23
db01 szerepe: adatbázis
Első címe: 10.0.0.5
Mezők: ['nev', 'szerep', 'cimek', 'lemez']
```

:::explain for=ex23
- L1: Egy szerver három nevesített adattal. Az érték bármi lehet, itt az egyik egy lista.
- L3: Két lépés: előbb a `cimek` lista, abból a 0. elem.
- L5: Új mező egyetlen értékadás. A tuple-nél ehhez minden sort át kellett volna nézni, amely kicsomagolja.
:::

Sok szervernél a rekordokat is el kell tenni valahová. Ha név szerint keresed őket, egy újabb szótárba: a külső kulcsa a szerver neve, az értéke a szerver rekordja. Ez már [[beágyazott szerkezet]].

```python id=ex10 level=2 memory=open
leltar = {
    "web01": {"szerep": "web", "lemez": 73},
    "db01": {"szerep": "adatbázis", "lemez": 91},
}
print(leltar["db01"])
print(leltar["db01"]["lemez"])

leltar["db01"]["lemez"] = 84
leltar["mail01"] = {"szerep": "levelezés", "lemez": 40}
for nev, adat in leltar.items():
    print(f"{nev:<8}{adat['szerep']:<11}{adat['lemez']:>3}%")
```

```output for=ex10
{'szerep': 'adatbázis', 'lemez': 91}
91
web01   web         73%
db01    adatbázis   84%
mail01  levelezés   40%
```

:::explain for=ex10
- L2-3: Két szerver, mindkettőnél ugyanazok a belső kulcsok.
- L5-6: Egy zárójel egy egész rekordot ad, kettő már annak az egyik mezőjét.
- L8: Balról jobbra: a leltárból a `db01`, abból a `lemez`, és ez kap új értéket.
- L9: Új szerver felvétele egyetlen értékadás.
- L10-11: A pár második tagja most egy szótár. Az f-stringben a kulcs egyszeres idézőjelben áll, mert a szöveget dupla idézőjel határolja.
:::

Ha egy hosszabb láncban elakadsz, olvasd lépésenként, és mindegyik után mondd ki, mi van a kezedben:

| Kifejezés | Mit kapsz? |
| --- | --- |
| `leltar` | az egész szótár: név → rekord |
| `leltar["db01"]` | egy rekord: mezőnév → érték |
| `leltar["db01"]["lemez"]` | egy szám |

Mi van, ha a szerver sem biztos, hogy szerepel?

```python id=ex24 level=2 vary="keresett:web01|dns01"
leltar = {"web01": {"szerep": "web", "lemez": 73}}
keresett = "dns01"

adat = leltar.get(keresett, {})
print("A rekord:", adat)
print("Lemez:", adat.get("lemez", "nincs adat"))
```

```output for=ex24
A rekord: {}
Lemez: nincs adat
```

:::explain for=ex24
- L4: Hiányzó szervernél üres szótárt kérünk. A `None` itt nem volna jó, mert annak nincs `get` metódusa, és a következő sor hibát adna.
- L6: Az üres szótárban nincs `lemez`, ezért a második `get` a saját alapértékét adja.
:::

Egy sorban is látni fogod: `leltar.get(keresett, {}).get("lemez", "nincs adat")`. Ez ugyanaz a két lépés, köztes név nélkül.

:::exercise id=pb-utvonal objective=o4 kind=program ladder=try check=pb_utvonal
**Egy webes rendelés.** A webáruházak így küldik egymásnak az adatot: szótárban szótárak és listák. Írj ki belőle három sort: a vevő városát, az első tétel nevét és a rendelés végösszegét (darab × ár, összeadva).

`Város: Pécs`, `Első tétel: lámpa`, `Végösszeg: 20600`

Másik rendeléssel, több vagy kevesebb tétellel is működjön.
:::

```python starter=pb-utvonal
rendeles = {
    "vevo": {"nev": "Kiss Anna", "varos": "Pécs"},
    "tetelek": [
        {"aru": "lámpa", "db": 2, "ar": 7900},
        {"aru": "izzó", "db": 4, "ar": 1200},
    ],
}
```

```python solves=pb-utvonal
rendeles = {
    "vevo": {"nev": "Kiss Anna", "varos": "Pécs"},
    "tetelek": [
        {"aru": "lámpa", "db": 2, "ar": 7900},
        {"aru": "izzó", "db": 4, "ar": 1200},
    ],
}
print("Város:", rendeles["vevo"]["varos"])
print("Első tétel:", rendeles["tetelek"][0]["aru"])
osszeg = 0
for tetel in rendeles["tetelek"]:
    osszeg += tetel["db"] * tetel["ar"]
print("Végösszeg:", osszeg)
```

:::hint for=pb-utvonal level=1
Haladj kívülről befelé, és írasd ki a félutat is: `print(rendeles["tetelek"])`, majd `print(rendeles["tetelek"][0])`. Szótárnál kulcs, listánál index kell a zárójelbe.
:::

:::solution for=pb-utvonal
Az útvonal: `rendeles` → `"tetelek"` → `0` → `"aru"`. A két szöveg szótárkulcs, a 0 listaindex.

A végösszeghez a lista minden rekordja kell, ezért ott az index helyett ciklus van. Ilyen szerkezetű adatot kapsz majd a fájlokból és a hálózatról is, csak nagyobbat.
:::

**Lista vagy szótár legyen a külső?** Ha van egyedi azonosító, és aszerint keresel, szótár. Ha a sorrend számít, vagy a név ismétlődhet, rekordok **listája**, mint az előbbi tételeknél.

:::exercise id=pb-osztondij objective=o4 kind=program ladder=try check=pb_osztondij
**Új mező minden rekordban.** A `diakok` egy lista, minden eleme egy rekord. Írj egy `jelol(diakok, hatar)` függvényt, amely minden rekordba felvesz egy `"osztondij"` mezőt: `True`, ha az átlag eléri a határt, különben `False`. A függvény a kapott rekordokat bővíti, nem kell semmit visszaadnia.
:::

```python starter=pb-osztondij
diakok = [
    {"nev": "Anna", "atlag": 4.8},
    {"nev": "Béla", "atlag": 3.9},
]
jelol(diakok, 4.5)
print(diakok)
```

```python solves=pb-osztondij
def jelol(diakok, hatar):
    for diak in diakok:
        diak["osztondij"] = diak["atlag"] >= hatar


diakok = [
    {"nev": "Anna", "atlag": 4.8},
    {"nev": "Béla", "atlag": 3.9},
]
jelol(diakok, 4.5)
print(diakok)
```

:::hint for=pb-osztondij level=1
A ciklus változója nem másolat: ugyanarra a rekordra mutat, amelyik a listában van. Ha felveszel bele egy mezőt, a listában is látszik. Az összehasonlítás eredménye már `True` vagy `False`, `if` nem kell hozzá.
:::

:::solution for=pb-osztondij
A `diak` minden körben a lista egyik rekordjára mutat, ezért a `diak["osztondij"] = …` a listában lévő szótárt bővíti.

A `diak["atlag"] >= hatar` maga a logikai érték. Az `if … : True, else: False` ugyanezt mondaná el négy sorban.
:::

Beágyazásnál visszatér a közös lista csapdája. Hasonlítsd össze a két ciklust:

```python id=ex11 level=2 memory=open
meresek = [("web01", 73), ("db01", 91), ("mail01", 40)]

leltar = {}
adat = {}
for nev, lemez in meresek:
    adat["lemez"] = lemez
    leltar[nev] = adat
print(leltar)

leltar = {}
for nev, lemez in meresek:
    leltar[nev] = {"lemez": lemez}
print(leltar)
```

:::prediction id=pred-kozos objective=o4 for=ex11 lines=1
Mielőtt futtatod: az `adat = {}` sor a ciklus **előtt** áll. Mi lesz az első kiírt sor?
:::

```output for=ex11
{'web01': {'lemez': 40}, 'db01': {'lemez': 40}, 'mail01': {'lemez': 40}}
{'web01': {'lemez': 73}, 'db01': {'lemez': 91}, 'mail01': {'lemez': 40}}
```

:::explain for=ex11
- L4: Egyetlen belső szótár jön létre, a ciklus előtt.
- L5-7: Minden körben ugyanazt az egy szótárt írjuk át, és mindhárom névhez ugyanazt kötjük. Ezért mindenhol az utolsó érték, a 40 látszik.
- L12: A `{…}` itt a ciklusban áll, ezért minden körben **új** szótárt hoz létre.
:::

A memóriaképen jól látszik a különbség: az első változatnál három nyíl vezet egyetlen szótárhoz, a másodiknál mindegyik a sajátjához. A szabály: ami elemenként külön adat, azt a cikluson belül hozd létre.

:::concept id=fo-rekord title="Rekord és beágyazott szerkezet"
**Milyen problémát old meg?** Egy dologhoz sok adat tartozik, és a sorszámuk semmit nem mond. A `szerver["lemez"]` olvasható, és nem romlik el, ha holnap egy új adat kerül a többi közé.

**Hogyan működik?** A rekord egy szótár, amelyben a kulcsok a mezők nevei. A rekordok listába vagy egy külső szótárba kerülnek. A lánc balról jobbra halad: minden zárójel egy szinttel beljebb visz, és az értéke dönti el, hogy a következő zárójelbe kulcs vagy index kell.

**Miről ismered fel?** Egy dologról háromnál több adatot jegyzel fel. Vagy a tuple mezőihez magyarázatot kell írnod, hogy tudd, melyik micsoda.

**Mire figyelj?** Minden rekordban ugyanazok a kulcsok legyenek, ugyanazzal az írásmóddal; egy elgépelt mezőnév új mezőt hoz létre, hiba nélkül. A rekordot mindig ott készítsd, ahol az elem születik, a cikluson belül.
:::

## Halmaz: mi van benne, és mi hiányzik

A [[halmaz]] olyan, mint egy szótár értékek nélkül: csak azt jegyzi meg, mi van benne. Minden elem egyszer szerepel, sorrend nincs.

```python id=ex12 level=2
kerok = ["10.0.0.7", "10.0.0.9", "10.0.0.7", "10.0.0.7"]
egyedi = set(kerok)
print(len(kerok), "kérés,", len(egyedi), "különböző címről")

egyedi.add("10.0.0.12")
egyedi.add("10.0.0.9")
print(len(egyedi), "10.0.0.9" in egyedi)
print(sorted(egyedi))
print(type({"10.0.0.7"}), type({}), type(set()))
```

```output for=ex12
4 kérés, 2 különböző címről
3 True
['10.0.0.12', '10.0.0.7', '10.0.0.9']
<class 'set'> <class 'dict'> <class 'set'>
```

:::explain for=ex12
- L2-3: A `set(...)` halmazt készít, az ismétlődés eltűnik. A lista is megmaradt, ezért mindkét szám megvan.
- L5-6: Az `add` új elemet vesz fel. A második cím már benne volt, ezért nem történik semmi, hiba sincs.
- L8: A halmaznak nincs sorrendje, ezért kiírás előtt rendezd: a `sorted` listát ad. A címek itt szövegként rendeződnek, ezért áll a `10.0.0.12` a `10.0.0.7` előtt.
- L9: Kapcsos zárójel elemekkel: halmaz. Üresen viszont **szótár**; üres halmazt a `set()` ad.
:::

A halmaz igazi ereje két állapot összehasonlítása. A leltár szerint léteznek bizonyos szerverek, a figyelőrendszer pedig figyel valamennyit. Egyezik a kettő?

```python id=ex13 level=2
leltar = {"web01", "web02", "db01", "mail01"}
figyelt = {"web01", "db01", "teszt7"}

print("Rendben:", sorted(leltar.intersection(figyelt)))
print("Nem figyeljük:", sorted(leltar.difference(figyelt)))
print("Nincs a leltárban:", sorted(figyelt.difference(leltar)))
print("Bármilyen eltérés:", sorted(leltar.symmetric_difference(figyelt)))
print("Összes ismert gép:", len(leltar.union(figyelt)))
```

```output for=ex13
Rendben: ['db01', 'web01']
Nem figyeljük: ['mail01', 'web02']
Nincs a leltárban: ['teszt7']
Bármilyen eltérés: ['mail01', 'teszt7', 'web02']
Összes ismert gép: 5
```

:::explain for=ex13
- L4: [[metszet|Metszet]]: ami mindkettőben benne van.
- L5: [[különbség|Különbség]]: ami a leltárban van, de a figyeltek között nincs. Ezekről nem jönne riasztás.
- L6: A másik irány más kérdés: amit figyelünk, de a leltár nem ismer.
- L7: Ami pontosan az egyikben van benne. Ha ez üres, a két állapot egyezik.
- L8: [[unió|Unió]]: ami legalább az egyikben szerepel, egyszer számolva.
:::

:::figure id=f-halmazok src=halmazok.svg alt="Két egymásba érő kör. A bal kör a leltár, a jobb a figyelt gépek. Csak a balban: web02 és mail01, felirata leltar.difference(figyelt). A közös részben: web01 és db01, felirata intersection. Csak a jobban: teszt7, felirata figyelt.difference(leltar)."
Ugyanaz a két halmaz, három rész. Az unió a három rész együtt, a szimmetrikus különbség a két szélső. Mindegyik résznek más a teendője: a bal oldalit be kell kötni a figyelésbe, a jobb oldalit fel kell venni a leltárba, vagy le kell kapcsolni.
:::

:::exercise id=pb-halmazok objective=o5 kind=predict ladder=try check=pb_halmazok
**Két halmaz.** Futtatás nélkül írd be a négy változó értékét. Rajzolj két egymásba érő kört, és írd bele a számokat.

```python runnable=false
a = {1, 2, 3}
a.add(2)
a.add(5)
b = {3, 4, 5}
hossz = len(a)
kozos = a.intersection(b)
csak_b = b.difference(a)
osszes = len(a.union(b))
```
:::

```python starter=pb-halmazok
hossz = "?"
kozos = "?"
csak_b = "?"
osszes = "?"
```

```python solves=pb-halmazok
hossz = 4
kozos = {3, 5}
csak_b = {4}
osszes = 5
```

:::hint for=pb-halmazok level=1
A 2 már benne volt az `a` halmazban, mielőtt másodszor felvetted volna. A `b.difference(a)` a `b` elemeiből indul ki, és azokat veszi ki, amelyek az `a`-ban is megvannak.
:::

:::solution for=pb-halmazok
`hossz` 4, `kozos` `{3, 5}`, `csak_b` `{4}`, `osszes` 5.

Az unió nem a két hossz összege: 4 + 3 volna 7, de a közös két elem csak egyszer számít. A halmazt kapcsos zárójellel írd be, a sorrend mindegy.
:::

:::exercise id=pb-recept objective=o5 kind=program ladder=try check=pb_recept
**Mit kell venni?** A `recept` lista a szükséges hozzávalókat, az `otthon` lista az itthon lévőket tartalmazza. Írd ki, mit kell megvenni, név szerint rendezve, vesszővel elválasztva: `Venni kell: liszt, tojás`. Ha minden megvan, ez jelenjen meg: `Minden megvan.`
:::

```python starter=pb-recept
recept = ["tojás", "liszt", "cukor", "tojás", "vaj"]
otthon = ["cukor", "só", "vaj"]
```

```python solves=pb-recept
recept = ["tojás", "liszt", "cukor", "tojás", "vaj"]
otthon = ["cukor", "só", "vaj"]
hianyzik = sorted(set(recept).difference(otthon))
if hianyzik:
    print("Venni kell:", ", ".join(hianyzik))
else:
    print("Minden megvan.")
```

:::hint for=pb-recept level=1
Mondd ki a mondatot: ami a receptben **benne van**, de otthon **nincs**. Ez egy különbség, és az irányát a mondat első fele adja. A `difference` listát is elfogad a zárójelben, de előtte halmaznak kell állnia.
:::

:::solution for=pb-recept
A `set(recept).difference(otthon)` a hiányzókat adja, ismétlődés nélkül; a `sorted` rendezett listát készít belőle, amelyet a `join` összefűz.

A másik irány, `set(otthon).difference(recept)`, a sót adná: ami megvan, de ehhez a recepthez nem kell.
:::

:::concept id=fo-halmaz covers="set bi:set meth:add meth:intersection meth:difference meth:symmetric_difference meth:union" title="A halmaz"
**Milyen problémát old meg?** Két kérdésre ad gyors választ: „volt már ilyen?” és „miben tér el ez a két lista?”. Listákkal ehhez ciklus kell a ciklusban.

**Hogyan működik?** Az elemek hash alapján tárolódnak, mint a szótár kulcsai, ezért itt is csak hashelhető érték lehet elem. Az `add` felvesz, a `remove` töröl. A műveletek új halmazt adnak, az eredetiek nem változnak:

| Kérdés | Metódus | Rövid jel |
| --- | --- | --- |
| mindkettőben benne van | `a.intersection(b)` | `a & b` |
| `a`-ban igen, `b`-ben nem | `a.difference(b)` | `a - b` |
| legalább az egyikben | `a.union(b)` | `a \| b` |
| pontosan az egyikben | `a.symmetric_difference(b)` | `a ^ b` |

**Miről ismered fel?** *Hány különböző*, *volt-e már*, *mi hiányzik*, *miben tér el*. Csak az érdekel, hogy valami benne van-e; az nem, hányszor és hol. A csoportosításnál is jól jön: ha naponta a **különböző** látogatók kellenek, a kulcs mellé lista helyett halmaz gyűlik: `d.setdefault(nap, set()).add(nev)`.

**Mire figyelj?** A sorrend nem számít és nem is garantált: kiíráshoz `sorted`. Nem indexelhető, a `halmaz[0]` hiba. A különbség nem szimmetrikus: `a.difference(b)` és `b.difference(a)` két külön kérdés. Ha az is számít, hányszor fordult elő valami, nem halmaz kell, hanem számláló.
:::

:::claim id=c-set
A halmaz ismétlődés nélküli elemek rendezetlen gyűjteménye. Tipikus használata a tartalmazás vizsgálata és az ismétlődések kiszűrése; támogatja az unió, metszet, különbség és szimmetrikus különbség műveletet.
:::

:::claim id=c-emptyset
Üres halmazt a `set()` hívással hozunk létre, mert a `{}` üres szótárt jelent.
:::

:::claim id=c-difference
A `difference` olyan új halmazt ad, amelyben a halmaz azon elemei vannak, amelyek a többiben nem szerepelnek.
:::

## Előbb a kérdés, aztán a szerkezet

A [6. fejezetben](chapter:P6) az adat alakjával kezdted a tervezést. Most már négy szerkezet közül választhatsz, ezért egy lépéssel előbb kell kezdeni: **mit fogsz kérdezni az adattól?** Három kérdés majdnem mindig eldönti. Kapcsolgasd őket, és kövesd az utat az ábrán.

```python id=ex25 level=3 flow=open vary="tobb_dolog:False|True, azonositoval:False|True, csak_tagsag:False|True"
tobb_dolog = True
azonositoval = False
csak_tagsag = False
if not tobb_dolog:
    valasz = "rekord"
elif azonositoval:
    valasz = "szótár"
elif csak_tagsag:
    valasz = "halmaz"
else:
    valasz = "lista"
print(valasz)
```

```output for=ex25
lista
```

:::explain for=ex25
- L1: Sok egyforma dolog adatait tárolod, vagy egyetlen dologét? Egyetlen dologhoz rekord kell: szótár, amelynek a kulcsai a mezőnevek.
- L2: Ha megkérdeznek, egy névvel, kóddal vagy számmal keresed elő az adatot? A „melyikből hány” is ilyen: az azonosító a kulcs, a darabszám az érték.
- L3: Elég annyi, hogy valami szerepel-e közöttük?
- L4-11: A kérdések sorrendje számít. Ha valaminek adata is van, nem csak neve, a szótár megelőzi a halmazt.
:::

Nézzük végig egy egész feladaton.

> Egy kis szálloda recepcióján ezt kérdezik nap mint nap: Ki lakik a 14-es szobában? Hol lakik Nagy úr? Melyik szoba üres? Hány vendég van ma?

**1. Melyik kérdés jön a legtöbbször, és mi alapján?** A szobaszám alapján: takarítás, telefon, számla. A szobaszám egyedi, tehát jó kulcs.

**2. Írj le egyetlen bejegyzést, konkrét adatokkal.** `14: "Nagy"`. Itt meg kell állni: mi van, ha ketten laknak ott? Egy név kevés, lista kell: `14: ["Nagy"]`. Az üres szoba értéke pedig üres lista.

**3. Gondolj végig egy másik szerkezetet is.** Lehetne `vendég → szoba`. Akkor Nagy úr azonnal megvan, de a két Kovács közül az egyik felülírná a másikat, és az üres szobák sehol nem szerepelnének. Ezért marad a szoba.

**4. Nézd meg, kiolvasható-e minden válasz.** Az első kérdés egyetlen lépés. A másik háromhoz végig kell menni a szobákon, de egy szállodában ez pár tucat szoba, nem baj.

**5. Válassz próbaadatot,** amelyben ott van minden kellemetlen eset: üres szoba, két azonos nevű vendég, nem létező szobaszám.

```python id=ex26 level=3 vary="szoba:11:14:1"
szobak = {11: ["Kovács", "Kovács"], 12: [], 14: ["Nagy"]}
szoba = 14

print("Itt lakik:", szobak.get(szoba, "nincs ilyen szoba"))
print("Nagy szobája:", [szam for szam, vendegek in szobak.items() if "Nagy" in vendegek])
print("Üres:", [szam for szam, vendegek in szobak.items() if vendegek == []])
print("Vendégek:", sum(len(vendegek) for vendegek in szobak.values()))
```

```output for=ex26
Itt lakik: ['Nagy']
Nagy szobája: [14]
Üres: [12]
Vendégek: 3
```

:::explain for=ex26
- L1: Három szoba elég ahhoz, hogy fejben is ellenőrizni tudd, mégis mindegyik másféle.
- L4: Az első kérdés: kulcs alapján, egy lépésben. Állítsd a szobát 12-re és 13-ra is: az üres és a nem létező szoba nem ugyanaz a válasz.
- L5-6: Itt az érték alapján kérdezünk, ezért minden szobát meg kell nézni. Az eredmény lista, mert több szoba is lehet.
- L7: Szobánként a vendégek száma, összeadva.
:::

**Ha nem tudod, mi legyen a kulcs,** képzelj el egy kartotékdobozt. Mi áll a kartonok fülén, amikor a kérdésre gyorsan akarsz válaszolni? Az a kulcs. Ami a kartonon van, az az érték. Ha pedig két kartonnak ugyanaz volna a füle, vagy rossz a kulcs, vagy a kartonra több dolgot kell írni.

:::alternatives id=alt-szerkezet
| Szerkezet | Példa | Mit tud jól? | Mire nem való? | Kérdés, amelyre illik |
| --- | --- | --- | --- | --- |
| Lista | `["web01", "db01"]` | sorrend, ismétlődés, rendezés | név szerinti keresés | Milyen sorrendben? Mi az első három? |
| Tuple | `("web01", 443)` | rögzített, kis adat; lehet kulcs | sok mező | Mi ennek a két-három értéknek az együttese? |
| Szótár | `{"db01": 91}` | keresés kulcs alapján, nevesített mezők | érték szerinti keresés | Mi tartozik ehhez a névhez? |
| `Counter` | `Counter(nevek)` | számlálás, leggyakoribbak | egyéb adat tárolása | Melyikből hány van? |
| Halmaz | `{"web01", "db01"}` | egyediség, összehasonlítás | sorrend, darabszám | Benne van? Mi hiányzik? |
| Rekordok listája | `[{"nev": …}, …]` | sok egyforma dolog, rendezhető | gyakori név szerinti keresés | táblázatszerű adat |
| Rekordok szótára | `{"db01": {…}}` | sok egyforma dolog, azonnal megtalálható | ha a név ismétlődhet | leltár, amelyben név szerint keresel |
:::

:::exercise id=pb-szerkezet objective=o6 kind=design ladder=try check=pb_szerkezet
**Mit választanál?** Öt helyzet, program nélkül. Írd mindegyikhez, melyik illik rá a legjobban: `"lista"`, `"tuple"`, `"szótár"` vagy `"halmaz"`.
:::

```python starter=pb-szerkezet
# a parkoló kapuja: ezek a rendszámok jöhetnek be; csak igen vagy nem a válasz
rendszamok = "?"

# egy telefonos ügyfélszolgálat várakozói, abban a sorrendben, ahogy hívtak
varakozok = "?"

# ki hány órát dolgozott a héten; név alapján kérdezik
munkaorak = "?"

# egy pont az alaprajzon: vízszintes és függőleges távolság
pont = "?"

# egy könyv címe, szerzője, kiadója, oldalszáma és még hat adata
konyv = "?"
```

```python solves=pb-szerkezet
rendszamok = "halmaz"
varakozok = "lista"
munkaorak = "szótár"
pont = "tuple"
konyv = "szótár"
```

:::hint for=pb-szerkezet level=1
Tedd fel sorban a három kérdést: egy dologról van szó, vagy sokról? Azonosító alapján keresed? Elég tudni, hogy benne van-e? Az egyetlen dolognál még egy: hány adata van, és kell-e nekik név?
:::

:::solution for=pb-szerkezet
A rendszámoknál csak a „benne van-e” számít: halmaz. A várakozóknál a sorrend a lényeg: lista. A munkaórákat név alapján kérdezik: szótár. A pont két szám, amelynek a sorrendje magától értetődik: tuple. A könyv tíz adatához nevek kellenek: szótár, vagyis rekord.

Lista is tárolhatná a rendszámokat, és kevés autónál senki nem venné észre a különbséget. A halmaz azonban a szándékot is elmondja: itt nincs sorrend, nincs ismétlődés, csak tagság.
:::

## A gyakorlatban

:::practice id=pr-konfig kind=sysadmin
**Mi változott a szerveren?** Tegnap még működött, ma nem, és „senki nem nyúlt hozzá”. Ha van egy tegnapi és egy mai állapot a beállításokról, a különbség percek alatt megvan. Három kérdés: mi új, mi tűnt el, és mi az, ami megvan, de más az értéke? Az első kettőhöz a kulcsok halmaza elég, a harmadikhoz a közös kulcsok értékeit kell összevetni.
:::

A terv egyetlen kulcsra vonatkozik, és ezt ismételjük mindegyikre:

```plan
minden kulcsra, amely legalább az egyik állapotban szerepel:
    ha a régiben nincs benne:
        új beállítás
    különben ha az újban nincs benne:
        eltűnt
    különben ha a két érték nem egyezik:
        megváltozott
```

A döntő szó az első sorban a *legalább az egyik*. Ha csak a régi szótáron mennél végig, az új beállítások kimaradnának, pedig éppen ezeket kellene észrevenni. A két kulcshalmaz uniója mindet megadja.

```python id=ex14 level=3
def elteres(regi, uj):
    """Rövid, rendezett lista arról, mi változott két állapot között."""
    sorok = []
    for kulcs in sorted(set(regi).union(uj)):
        if kulcs not in regi:
            sorok.append(f"+ {kulcs} = {uj[kulcs]}")
        elif kulcs not in uj:
            sorok.append(f"- {kulcs} (volt: {regi[kulcs]})")
        elif regi[kulcs] != uj[kulcs]:
            sorok.append(f"~ {kulcs}: {regi[kulcs]} -> {uj[kulcs]}")
    return sorok

tegnap = {"PermitRootLogin": "no", "Port": "22", "MaxAuthTries": "3", "X11Forwarding": "no"}
ma = {"PermitRootLogin": "yes", "Port": "22", "X11Forwarding": "no", "AllowTcpForwarding": "yes"}
for sor in elteres(tegnap, ma):
    print(sor)
print("Változatlan összehasonlítása:", elteres(ma, ma))
```

```output for=ex14
+ AllowTcpForwarding = yes
- MaxAuthTries (volt: 3)
~ PermitRootLogin: no -> yes
Változatlan összehasonlítása: []
```

:::explain for=ex14
- L4: A `set(regi)` a kulcsok halmaza, az unió hozzáveszi az újakat. A rendezéstől a jelentés sorrendje mindig ugyanaz.
- L5-6: Ami a régiben nem volt, az új beállítás.
- L7-8: Ami az újban nincs, az eltűnt; a régi értéke még kiolvasható.
- L9-10: Ide csak az jut el, ami mindkettőben megvan, ezért itt már biztonságos a két szögletes zárójel. A változatlan kulcs egyik ágba sem jut be.
- L15-16: Minden eltérés egy sor. Biztonsági szempontból a harmadik a legsürgősebb: rendszergazdaként távolról is be lehet lépni.
- L17: Ellenőrzés: önmagához képest semmi nem változott.
:::

:::practice id=pr-koltseg kind=enterprise
**Melyik csapat mennyit költ?** A felhőszolgáltató havi számlája erőforrásonként sorol fel tételeket. A vezetőt az érdekli, melyik csapat mennyit költött, és melyik tételnek nincs gazdája. A címke nélküli tételt nem szabad csendben kihagyni: a jelentés végösszege akkor nem egyezne a számláéval, és éppen a gazdátlan gép az, amelyet le lehetne kapcsolni.
:::

Csoportosítás, a kulcs a csapat. Két dolog kell egy csapatról, az összeg és a tételek neve, ezért nem egy szám gyűlik a kulcs mellé, hanem egy kis rekord. Két sor tömör, ezeket érdemes előre szétszedni:

- `adat = csapatok.setdefault(csapat, {"eur": 0, "nevek": []})`: add ide a csapat rekordját, és ha még nincs, előbb vedd fel ezt az üreset. Utána az `adat` név a csapat rekordjára mutat, ezért a módosítása a `csapatok` szótárban is látszik.
- `sorted(csapatok.items(), key=lambda par: par[1]["eur"], reverse=True)`: a `par` egy `(csapat, rekord)` tuple. A `par[1]` a rekord, annak az `"eur"` mezője dönti el a sorrendet.

```python id=ex15 level=3
tetelek = [
    {"nev": "vm-web", "csapat": "webshop", "eur": 210.5},
    {"nev": "vm-teszt", "eur": 88.0},
    {"nev": "db-rendeles", "csapat": "webshop", "eur": 340.0},
    {"nev": "riport", "csapat": "pénzügy", "eur": 95.25},
    {"nev": "lemez-regi", "eur": 41.0},
]

csapatok = {}
for tetel in tetelek:
    csapat = tetel.get("csapat", "(gazdátlan)")
    adat = csapatok.setdefault(csapat, {"eur": 0, "nevek": []})
    adat["eur"] += tetel["eur"]
    adat["nevek"].append(tetel["nev"])

for csapat, adat in sorted(csapatok.items(), key=lambda par: par[1]["eur"], reverse=True):
    print(f"{csapat:<13}{adat['eur']:>8.2f} EUR  {', '.join(adat['nevek'])}")
szamla = sum(tetel["eur"] for tetel in tetelek)
felosztva = sum(adat["eur"] for adat in csapatok.values())
print(f"Számla: {szamla:.2f}, felosztva: {felosztva:.2f}")
```

```output for=ex15
webshop        550.50 EUR  vm-web, db-rendeles
(gazdátlan)    129.00 EUR  vm-teszt, lemez-regi
pénzügy         95.25 EUR  riport
Számla: 774.75, felosztva: 774.75
```

:::explain for=ex15
- L1-7: A számla: rekordok listája. Két tételnél hiányzik a `csapat` kulcs.
- L11: Hiányzó csapatnál egy jól látható helyettesítő név. Itt a hiánynak van értelmes jelentése, ezért jó a `get`.
- L12: Az első találkozáskor új rekord készül, utána a meglévőt kapjuk vissza.
- L13: Az összeg gyűlik. Itt szögletes zárójel áll: ha egy tételnek nincs ára, az hiba, és derüljön ki.
- L14: A tétel neve is megmarad, hogy utána lehessen nézni.
- L16-17: Költség szerint csökkenő sorrend, csapatonként egy sor.
- L18-20: Az eredeti számla összege és a csoportok összege. Ezt minden csoportosítás után érdemes megnézni: kiderül, ha egy tétel kimaradt.
:::

:::misconception id=m-in-ertek
**Tévhit:** A `22 in portok` megmondja, használatban van-e a 22-es port. **Valójában:** az `in` a kulcsok között keres. **Miért fontos:** nincs hibaüzenet, csak mindig hamis a válasz. Értékhez `22 in portok.values()` kell.
:::

:::misconception id=m-get-mindig
**Tévhit:** A `get` biztonságosabb, ezért mindig azt érdemes használni. **Valójában:** a `get` a hiányt elrejti. **Miért fontos:** ha egy elgépelt kulcsnál (`"lemz"`) `None` jön vissza hiba helyett, a program távolabb, érthetetlen helyen bukik el, vagy hibátlannak látszó rossz jelentést ír. Kötelező adatnál a `d["lemez"]` a jó.
:::

:::misconception id=m-ures-halmaz
**Tévhit:** A `{}` üres halmaz. **Valójában:** üres szótár. **Miért fontos:** az `add` hívásánál `AttributeError` jön, mert a szótárnak nincs ilyen metódusa. Üres halmaz: `set()`.
:::

:::misconception id=m-kozos-rekord
**Tévhit:** Ha a ciklusban átírom a belső szótárt, minden név a saját adatát kapja. **Valójában:** egyetlen közös szótár van, sok névvel. **Miért fontos:** a lista hossza és a nevek jók, csak az értékek egyformák, és ez kevés próbaadatnál könnyen elkerüli a figyelmet.
:::

## Feladatok

:::worked id=mo-belepes
**A feladat** Egy belépési napló soraiból azt kell megmondani, honnan próbálkoznak jelszótöréssel. Bemenet: soronként időpont, név, cím, eredmény (`siker` vagy `hiba`). Gyanús az a cím, ahonnan legalább három hibás kísérlet jött. A legsürgősebb az, ahonnan a hibák után a belépés **sikerült** is.

**Terv** Egy sor négy mező: `08:00:05 root 203.0.113.9 hiba`. Sok sorból kell keveset mondani, valami szerint összegyűjtve: ez csoportosítás, tehát a döntő kérdés a kulcs. Kézenfekvőnek látszik a felhasználónév: kinél volt sok hiba?

**Megvalósítás** Az első változat a hibás sorokból kigyűjti a neveket, és megszámolja őket:

```python runnable=false
import collections

hibas_nevek = []
for sor in naplo.split("\n"):
    ido, nev, cim, kimenetel = sor.split()
    if kimenetel == "hiba":
        hibas_nevek.append(nev)
nevenkent = collections.Counter(hibas_nevek)
print([nev for nev, db in nevenkent.items() if db >= 3])
```

Az eredmény üres lista, pedig a naplóban látszik a támadás. A támadó minden névvel csak egyszer próbálkozik, éppen azért, hogy a nevenkénti korlát ne vegye észre; ezt a módszert *password sprayingnek* hívják. A név tehát rossz kulcs. A kísérleteket a **cím** köti össze, ezért címenként gyűjtünk, és mivel három dolgot kell tudni egy címről, az érték egy rekord:

```python id=ex16 level=3
naplo = """08:00:01 anna 10.0.0.7 siker
08:00:05 root 203.0.113.9 hiba
08:00:06 admin 203.0.113.9 hiba
08:00:07 bela 203.0.113.9 hiba
08:00:09 csilla 203.0.113.9 siker
08:01:30 bela 10.0.0.8 hiba
08:01:41 bela 10.0.0.8 siker"""

def cimek(szoveg, hatar=3):
    """Címenként: hibák száma, próbált nevek, és kinek a nevében sikerült utána."""
    eredmeny = {}
    for sor in szoveg.split("\n"):
        ido, nev, cim, kimenetel = sor.split()
        adat = eredmeny.setdefault(cim, {"hibak": 0, "nevek": set(), "bejutott": []})
        if kimenetel == "hiba":
            adat["hibak"] += 1
            adat["nevek"].add(nev)
        elif adat["hibak"] >= hatar:
            adat["bejutott"].append(nev)
    return eredmeny

for cim, adat in cimek(naplo).items():
    if adat["hibak"] >= 3:
        print(f"{cim}: {adat['hibak']} hiba, {len(adat['nevek'])} névvel")
        print("  SÜRGŐS, bejutott:", ", ".join(adat["bejutott"]) or "senki")
```

```output for=ex16
203.0.113.9: 3 hiba, 3 névvel
  SÜRGŐS, bejutott: csilla
```

**Ellenőrzés** Kézzel: a `203.0.113.9` címről három hiba, három különböző névvel, és utána `csilla` belépett. A `10.0.0.8` egy elgépelt jelszó, egy hibával, nem gyanús. A `10.0.0.7` hibátlan.

A tanulság:

- a csoportosítás kulcsa a kérdés fordítása, és ha rossz, a program hibaüzenet nélkül ad téves megnyugvást;
- ha egy kulcshoz több adat kell, az érték legyen rekord;
- a nevek halmazban vannak, mert az számít, hány **különböző** nevet próbáltak.
:::

:::explain for=ex16
- L1-7: Hét sor. Egy rendes belépés, egy külső címről gyors egymásutánban három hiba, majd egy siker, végül valaki, aki elgépelte a jelszavát.
- L9: A határ paraméter, mert rendszerenként más lehet.
- L14: Új címnél kezdő rekord készül. A `{…}` minden híváskor új szótár, ezért nem lesz közös.
- L15-17: Hibás kísérlet: nő a darab, és a név bekerül a halmazba; ismétlődésnél nem változik.
- L18-19: Siker, de csak akkor érdekes, ha előtte már elég hiba volt.
- L22-24: A címekből csak a gyanúsakat írjuk ki: a hibák számát és azt, hány különböző nevet próbáltak.
- L25: Az `or` akkor adja a `"senki"` szöveget, ha a felsorolás üres.
:::

:::claim id=c-spraying
A password spraying során a támadó egy vagy néhány gyakori jelszót próbál ki sok különböző fiókon, hogy elkerülje a fiókok zárolását.
:::

:::exercise id=gy-beallitas objective="o1 o5" kind=program ladder=guided check=gy_beallitas
**Beállítások összerakása.** Egy szolgáltatás beállításai egy sorban érkeznek: `port=9000; naplozas=debug`. Ami nincs megadva, ott az alapérték érvényes. Az elgépelt kulcsot jelezni kell, mert különben a felhasználó azt hiszi, hogy a beállítása él. A lépések:

1. A `beolvas(szoveg)` adjon vissza szótárt. A párok között `;`, a kulcs és az érték között az **első** `=` áll; az értékben is lehet `=`. A kulcs és az érték körüli szóközök nem számítanak. Minden érték szöveg marad.
2. Üres szövegre üres szótár az eredmény.
3. A `kiegeszit(sajat, alap)` adjon vissza egy **új** szótárt: minden alapérték benne van, és ahol van saját érték, az győz. Az `alap` és a `sajat` nem változhat.
4. Az `ismeretlen(sajat, alap)` adja vissza azoknak a kulcsoknak a rendezett listáját, amelyek a `sajat`-ban szerepelnek, de az `alap`-ban nem.
:::

```python starter=gy-beallitas
# 1-2. Szövegből szótár.
def beolvas(szoveg):
    return {}


# 3. Új szótár: alapértékek, felülírva a saját értékekkel.
def kiegeszit(sajat, alap):
    return sajat


# 4. Azok a kulcsok, amelyeket a program nem ismer.
def ismeretlen(sajat, alap):
    return []


ALAP = {"port": "8080", "naplozas": "info", "cel": ""}
sajat = beolvas("port=9000; naplzas=debug; cel=http://10.0.0.5/?q=1")
print(kiegeszit(sajat, ALAP))
print("Ismeretlen beállítás:", ismeretlen(sajat, ALAP))
```

```python solves=gy-beallitas
def beolvas(szoveg):
    """Szótár a 'kulcs=érték; kulcs=érték' alakú szövegből."""
    beallitas = {}
    if not szoveg.strip():
        return beallitas
    for resz in szoveg.split(";"):
        kulcs, ertek = resz.split("=", 1)
        beallitas[kulcs.strip()] = ertek.strip()
    return beallitas


def kiegeszit(sajat, alap):
    """Új szótár: az alapértékek, felülírva a saját értékekkel."""
    eredmeny = dict(alap)
    eredmeny.update(sajat)
    return eredmeny


def ismeretlen(sajat, alap):
    """A program által nem ismert kulcsok, rendezve."""
    return sorted(set(sajat).difference(alap))


ALAP = {"port": "8080", "naplozas": "info", "cel": ""}
sajat = beolvas("port=9000; naplzas=debug; cel=http://10.0.0.5/?q=1")
print(kiegeszit(sajat, ALAP))
print("Ismeretlen beállítás:", ismeretlen(sajat, ALAP))
```

:::hint for=gy-beallitas level=1
Az első függvénynél előbb a `;`, majd minden darabnál az `=` mentén vágj, és egy üres szótárt tölts fel. Nézd meg, mit csinál a `split` második argumentuma a [6. fejezetben](chapter:P6). A `kiegeszit` ugyanaz a minta, mint a [4. példa](example:ex4) eleje. Az utolsó kérdés halmazkülönbség: melyik irányban?
:::

:::hint for=gy-beallitas level=2
A ciklusban: `kulcs, ertek = resz.split("=", 1)`, majd `beallitas[kulcs.strip()] = ertek.strip()`. Az üres szöveget a ciklus előtt kezeld. A `kiegeszit` három sor: `eredmeny = dict(alap)`, `eredmeny.update(sajat)`, `return eredmeny`. Az `ismeretlen`: `sorted(set(sajat).difference(alap))`.
:::

:::solution for=gy-beallitas
A három függvény három külön kérdés: mit írt a felhasználó, mi érvényes, és mi gyanús. A `kiegeszit` sorrendje számít: előbb az alap másolata, arra kerül rá a saját érték. A példában a `naplzas` elgépelés: a naplózás szintje `info` maradt, és ezt a harmadik függvény jelzi.

A második változat halmaz és `update` nélkül, ciklusokkal teszi ugyanezt. Hosszabb, de minden lépése látszik, és kevés kulcsnál semmivel sem rosszabb.

Tipikus hibák:

- `eredmeny = alap` másolás nélkül, ekkor az első hívás átírja a program alapértékeit;
- fordított sorrendű `update`, ekkor az alapérték győz;
- `split("=")` a `split("=", 1)` helyett, amely az `=` jelet tartalmazó értéknél `ValueError`;
- az üres szöveg nincs kezelve;
- `alap.difference(sajat)` irányban a kihagyott, nem az ismeretlen kulcsokat kapod.
:::

```python solves=gy-beallitas alt="Ciklussal, halmaz és update nélkül"
def beolvas(szoveg):
    """Szótár a 'kulcs=érték; kulcs=érték' alakú szövegből."""
    beallitas = {}
    if szoveg.strip():
        for resz in szoveg.split(";"):
            kulcs, ertek = resz.split("=", 1)
            beallitas[kulcs.strip()] = ertek.strip()
    return beallitas


def kiegeszit(sajat, alap):
    """Új szótár: az alapértékek, felülírva a saját értékekkel."""
    eredmeny = {}
    for kulcs, ertek in alap.items():
        eredmeny[kulcs] = ertek
    for kulcs, ertek in sajat.items():
        eredmeny[kulcs] = ertek
    return eredmeny


def ismeretlen(sajat, alap):
    """A program által nem ismert kulcsok, rendezve."""
    return [kulcs for kulcs in sorted(sajat) if kulcs not in alap]


ALAP = {"port": "8080", "naplozas": "info", "cel": ""}
sajat = beolvas("port=9000; naplzas=debug; cel=http://10.0.0.5/?q=1")
print(kiegeszit(sajat, ALAP))
print("Ismeretlen beállítás:", ismeretlen(sajat, ALAP))
```

:::exercise id=gy-visszajaro objective="o1" kind=program ladder=independent recalls="P1.o2 P5.o3" check=gy_visszajaro
**Visszajáró.** Egy jegyautomata készpénzt fogad el. Írj egy `visszajaro(ar, bedobott)` függvényt, amely megmondja, melyik címletből hányat adjon vissza, a lehető legkevesebb darabbal. Az eredmény szótár: címlet → darab, és csak az szerepel benne, amiből valóban ad.

- `visszajaro(3480, 5000)` → `{1000: 1, 500: 1, 20: 1}`
- `visszajaro(500, 500)` → `{}`, mert nem jár vissza semmi
- `visszajaro(500, 200)` → `None`, mert a bedobott pénz kevés

Az összegek öttel oszthatók. Használd a megadott címleteket, a legnagyobbtól lefelé.
:::

```python starter=gy-visszajaro
CIMLETEK = [10000, 5000, 2000, 1000, 500, 200, 100, 50, 20, 10, 5]


eredmeny = visszajaro(3480, 5000)
print(eredmeny)
```

```python solves=gy-visszajaro
CIMLETEK = [10000, 5000, 2000, 1000, 500, 200, 100, 50, 20, 10, 5]


def visszajaro(ar, bedobott):
    """Címlet -> darab, a legkevesebb pénzdarabbal; None, ha a pénz kevés."""
    if bedobott < ar:
        return None
    marad = bedobott - ar
    darabok = {}
    for cimlet in CIMLETEK:
        darab = marad // cimlet
        if darab > 0:
            darabok[cimlet] = darab
        marad = marad % cimlet
    return darabok


eredmeny = visszajaro(3480, 5000)
print(eredmeny)
```

:::hint for=gy-visszajaro level=1
Számold végig kézzel az 1520 forintot. Hány ezres fér bele, és mennyi marad utána? Ugyanezzel a két művelettel bontottad napokra és órákra az üzemidőt az [1. fejezetben](chapter:P1). A „nincs eredmény” jelzéséről az [5. fejezet](chapter:P5) szól.
:::

:::hint for=gy-visszajaro level=2
Egy ciklus megy a címleteken. Minden körben: `darab = marad // cimlet`, aztán a maradék `marad % cimlet`. A szótárba csak akkor kerül bejegyzés, ha a `darab` nagyobb nullánál. A kevés pénzt még a ciklus előtt vizsgáld meg.
:::

:::solution for=gy-visszajaro
Az 1520 útja a címleteken:

| Címlet | `marad` előtte | `darab` | `marad` utána |
| --- | --- | --- | --- |
| 10000, 5000, 2000 | 1520 | 0 | 1520 |
| 1000 | 1520 | 1 | 520 |
| 500 | 520 | 1 | 20 |
| 200, 100, 50 | 20 | 0 | 20 |
| 20 | 20 | 1 | 0 |

**Két különböző „semmi” van a feladatban.** Az üres szótár azt jelenti: rendben van, nem jár vissza pénz. A `None` azt jelenti: a vásárlás nem jött létre. Aki a függvényt hívja, és ennyit ír: `if not eredmeny:`, az a kettőt összekeveri, mert mindkettő hamisnak számít. Itt `if eredmeny is None:` kell.

A legnagyobbtól lefelé haladás azért ad kevés darabot, mert a forint címletei jól egymásra épülnek. Ez nem minden pénzrendszerben volna igaz: ha 1-es, 3-as és 4-es érme létezne, a 6-hoz ez az eljárás három darabot adna (4, 1, 1), pedig kettő is elég (3, 3).
:::

:::exercise id=gy-leltar objective="o3 o4" kind=debug ladder=independent check=gy_leltar
**Minden szerver egyforma?** A leltárkészítő program három különböző szervert kap, mégis mindegyiknél ugyanaz az adat jelenik meg. A szerepkörök összesítésében egyetlen szerepkör látszik, egy géppel, pedig két webszerver és egy adatbázis van. Hibaüzenet nincs. Két hiba van, függvényenként egy. Fogalmazd meg előbb, mit vártál és mit kaptál, aztán keresd meg az okot. A függvények neve és paraméterei maradjanak.
:::

```python starter=gy-leltar
def leltar(sorok):
    """Név -> {"szerep": ..., "lemez": ...} szótár."""
    eredmeny = {}
    adat = {}
    for nev, szerep, lemez in sorok:
        adat["szerep"] = szerep
        adat["lemez"] = lemez
        eredmeny[nev] = adat
    return eredmeny


def szerepek(gepek):
    """Szerepkör -> hány gépnek ez a szerepe."""
    darab = {}
    for adat in gepek.values():
        darab[adat["szerep"]] = 1
    return darab


sorok = [("web01", "web", 73), ("web02", "web", 41), ("db01", "adatbázis", 91)]
gepek = leltar(sorok)
print(gepek)
print(szerepek(gepek))
```

```python solves=gy-leltar
def leltar(sorok):
    """Név -> {"szerep": ..., "lemez": ...} szótár."""
    eredmeny = {}
    for nev, szerep, lemez in sorok:
        eredmeny[nev] = {"szerep": szerep, "lemez": lemez}
    return eredmeny


def szerepek(gepek):
    """Szerepkör -> hány gépnek ez a szerepe."""
    darab = {}
    for adat in gepek.values():
        darab[adat["szerep"]] = darab.get(adat["szerep"], 0) + 1
    return darab


sorok = [("web01", "web", 73), ("web02", "web", 41), ("db01", "adatbázis", 91)]
gepek = leltar(sorok)
print(gepek)
print(szerepek(gepek))
```

:::hint for=gy-leltar level=1
Az első hibához futtasd **Lépésenként**, és figyeld az `adat` és az `eredmeny` sorát: hány különböző belső szótár van? A másodikhoz írd le papíron a `darab` értékét az első és a második webszerver után.
:::

:::hint for=gy-leltar level=2
Az `adat = {}` a ciklus előtt áll, ezért egyetlen szótár van, és mindhárom név erre mutat. Hozd létre a ciklusban. A számlálásnál az `= 1` minden alkalommal felülírja az eddigit; az előző értékhez kell egyet adni, és az első találkozáskor 0-ból indulni.
:::

:::solution for=gy-leltar
**Miért egyforma mindegyik?** Mindenhol a `db01` adatai állnak, vagyis az utolsóé. Ilyenkor egyetlen közös belső szótárra érdemes gyanakodni, és ezt egy sorral meg lehet kérdezni: a `gepek["web01"] is gepek["db01"]` értéke `True`. A javítás: a belső szótár a cikluson belül jön létre.

**Miért csak egy webszerver?** Ez a hiba csak az első javítása után látszik: a kimenet `{'web': 1, 'adatbázis': 1}`. Az `= 1` értékadás minden alkalommal felülírja a régi számot, és nem hozzáad. A javítás: `darab.get(szerep, 0) + 1`.

Érdemes megfigyelni, hogy a két hiba takarja egymást: amíg a leltár rossz, a szerepkörök összesítése is értelmetlen (`{'adatbázis': 1}`), akármilyen jó a számlálás. Több hibánál az adat keletkezésének helyétől haladj a kiírás felé, és minden javítás után futtass újra.
:::

:::exercise id=gy-jogok objective="o4 o5 o6" kind=program ladder=transfer check=gy_jogok
**Jogosultságok felülvizsgálata.** Félévente össze kell vetni, kinek milyen csoporttagságra van szüksége a munkájához, és mije van valójában. Írj egy `felulvizsgal(kell, van)` függvényt. Mindkét szótárban a kulcs a felhasználó neve, az érték a csoportjai **listája**; a listában előfordulhat ismétlődés, és egy felhasználó hiányozhat bármelyik szótárból (új belépő, illetve már kilépett munkatárs).

Az eredmény egy szótár, amelyben csak azok a felhasználók szerepelnek, akiknél eltérés van. Az értékük egy két kulcsos szótár: a `"hiányzik"` azoknak a csoportoknak a rendezett listája, amelyek kellenének, de nincsenek meg; a `"fölös"` azoké, amelyek megvannak, de nem kellenek. A kapott adatok nem változhatnak meg. A fejezet ezt a feladatot így nem mutatta meg; előbb döntsd el, milyen szerkezet illik az egyes lépésekhez.
:::

```python starter=gy-jogok
def felulvizsgal(kell, van):
    """Felhasználó -> {"hiányzik": [...], "fölös": [...]}, csak ahol eltérés van."""
    return {}


kell = {"anna": ["vpn", "pénzügy"], "bela": ["vpn"], "dani": ["vpn"]}
van = {"anna": ["vpn", "admin"], "bela": ["vpn"], "csilla": ["vpn", "admin"]}
for nev, adat in felulvizsgal(kell, van).items():
    print(nev, adat)
```

```python solves=gy-jogok
def felulvizsgal(kell, van):
    """Felhasználó -> {"hiányzik": [...], "fölös": [...]}, csak ahol eltérés van."""
    eredmeny = {}
    for nev in sorted(set(kell).union(van)):
        szukseges = set(kell.get(nev, []))
        tenyleges = set(van.get(nev, []))
        if szukseges != tenyleges:
            eredmeny[nev] = {
                "hiányzik": sorted(szukseges.difference(tenyleges)),
                "fölös": sorted(tenyleges.difference(szukseges)),
            }
    return eredmeny


kell = {"anna": ["vpn", "pénzügy"], "bela": ["vpn"], "dani": ["vpn"]}
van = {"anna": ["vpn", "admin"], "bela": ["vpn"], "csilla": ["vpn", "admin"]}
for nev, adat in felulvizsgal(kell, van).items():
    print(nev, adat)
```

:::hint for=gy-jogok level=1
Két szint van. Kívül: kiket kell megnézni? Nem elég az egyik szótáron végigmenni, mert akkor vagy az új belépők, vagy a kilépettek kimaradnak. Belül: egy embernél két felsorolást hasonlítasz össze, és az ismétlődés nem számít. Melyik szerkezet való erre?
:::

:::hint for=gy-jogok level=2
A nevek: `set(kell).union(van)`. Egy névnél `szukseges = set(kell.get(nev, []))` és `tenyleges = set(van.get(nev, []))`; a `get` alapértéke kezeli, aki az egyikből hiányzik. Ha a két halmaz egyenlő, nincs teendő. Különben a két irányú `difference`, `sorted`-dal listává alakítva.
:::

:::solution for=gy-jogok
A nevek uniója biztosítja, hogy senki nem marad ki: a `dani` csak az elvárt, a `csilla` csak a tényleges oldalon szerepel. Egy embernél a kérdés halmazkülönbség, mindkét irányban. A `get(nev, [])` itt indokolt: aki az egyik oldalon hiányzik, annak ott valóban nincs egyetlen csoportja sem.

Tipikus hibák:

- csak a `kell` bejárása: a kilépett munkatárs megmaradt jogai, a legveszélyesebb eset, nem derülnek ki;
- a két irány felcserélése;
- listák összehasonlítása `==`-vel: más sorrend vagy ismétlődés is eltérésnek látszik;
- az eltérés nélküliek is bekerülnek, két üres listával, és elfedik a lényeget.

A `fölös` oldal a fontosabb: a legkisebb jogosultság elve szerint mindenkinek csak annyi hozzáférése legyen, amennyi a feladatához kell.
:::

:::claim id=c-leastprivilege
A legkisebb jogosultság elve szerint a rendszer a felhasználók hozzáférését a kijelölt feladatokhoz szükséges minimumra korlátozza.
:::

:::exercise id=gy-csoportok objective="o3 o4" kind=modify ladder=independent follows=gy-jogok check=gy_csoportok
**Megváltozott a kérés: csoportonként kell.** Az eltéréseket azok javítják ki, akik egy-egy csoportért felelnek. Nekik nem emberenként kell a jelentés, hanem csoportonként: kit vegyenek fel, és kit vegyenek ki.

Írj a meglévő program mellé egy `csoportonkent(elteres)` függvényt. A `felulvizsgal` eredményét kapja, és egy szótárt ad vissza: a kulcs a csoport, az érték egy két kulcsos szótár, `"felvenni"` és `"kivenni"`, mindkettő a nevek rendezett listája. Csak az érintett csoportok szerepeljenek, de náluk mindkét kulcs legyen meg, akkor is, ha az egyik lista üres. A `felulvizsgal` maradjon olyan, amilyen.

Írás előtt rajzold le papíron: mi volt eddig a kulcs, mi lesz az új, és mi gyűlik mellé?
:::

```python starter=gy-csoportok
def felulvizsgal(kell, van):
    """Felhasználó -> {"hiányzik": [...], "fölös": [...]}, csak ahol eltérés van."""
    eredmeny = {}
    for nev in sorted(set(kell).union(van)):
        szukseges = set(kell.get(nev, []))
        tenyleges = set(van.get(nev, []))
        if szukseges != tenyleges:
            eredmeny[nev] = {
                "hiányzik": sorted(szukseges.difference(tenyleges)),
                "fölös": sorted(tenyleges.difference(szukseges)),
            }
    return eredmeny


kell = {"anna": ["vpn", "pénzügy"], "bela": ["vpn"], "dani": ["vpn"]}
van = {"anna": ["vpn", "admin"], "bela": ["vpn"], "csilla": ["vpn", "admin"]}
print(felulvizsgal(kell, van))
```

```python solves=gy-csoportok
def felulvizsgal(kell, van):
    """Felhasználó -> {"hiányzik": [...], "fölös": [...]}, csak ahol eltérés van."""
    eredmeny = {}
    for nev in sorted(set(kell).union(van)):
        szukseges = set(kell.get(nev, []))
        tenyleges = set(van.get(nev, []))
        if szukseges != tenyleges:
            eredmeny[nev] = {
                "hiányzik": sorted(szukseges.difference(tenyleges)),
                "fölös": sorted(tenyleges.difference(szukseges)),
            }
    return eredmeny


def csoportonkent(elteres):
    """Csoport -> {"felvenni": [...], "kivenni": [...]}, név szerint rendezve."""
    eredmeny = {}
    for nev in sorted(elteres):
        for csoport in elteres[nev]["hiányzik"]:
            teendo = eredmeny.setdefault(csoport, {"felvenni": [], "kivenni": []})
            teendo["felvenni"].append(nev)
        for csoport in elteres[nev]["fölös"]:
            teendo = eredmeny.setdefault(csoport, {"felvenni": [], "kivenni": []})
            teendo["kivenni"].append(nev)
    return eredmeny


kell = {"anna": ["vpn", "pénzügy"], "bela": ["vpn"], "dani": ["vpn"]}
van = {"anna": ["vpn", "admin"], "bela": ["vpn"], "csilla": ["vpn", "admin"]}
for csoport, teendo in csoportonkent(felulvizsgal(kell, van)).items():
    print(csoport, teendo)
```

:::hint for=gy-csoportok level=1
Ez csoportosítás, csak az adat, amelyen végigmész, maga is szótár. Kívül az embereken haladsz, belül az egyik ember csoportjain. A gyűjtés kulcsa a csoport, és egy kulcshoz két lista tartozik.
:::

:::hint for=gy-csoportok level=2
Egy embernél két belső ciklus kell: az egyik az `elteres[nev]["hiányzik"]`, a másik a `"fölös"` listán. Mindkettő így kezd: `teendo = eredmeny.setdefault(csoport, {"felvenni": [], "kivenni": []})`, majd a megfelelő listához fűzi a nevet. Ha a neveket rendezve járod be, a listák is rendezettek lesznek.
:::

:::solution for=gy-csoportok
A régi szótár megfordul: ami eddig belül állt, a csoport, az lesz a kulcs. A lényeg a kezdő rekord: a `setdefault` mindkét listát létrehozza, ezért az a csoport is teljes lesz, amelyből csak kivenni kell.

A `felulvizsgal` egyetlen sora sem változott. Azért lehetett rá építeni, mert adatot ad vissza, nem kiír. Ha a hiányzókat ott rögtön kiírtad volna, most az egészet át kellene alakítani.

Tipikus hiba: ha a két listát külön szótárban gyűjtöd, a végén össze kell fésülni őket, és az a csoport, amely csak az egyikben szerepel, `KeyError` hibát ad.
:::

:::exercise id=gy-egyforma objective="o1 o3" kind=program ladder=independent recalls="P6.o3" check=gy_egyforma
**Kik dolgoznak ugyanazzal?** Ha többen pontosan ugyanazokat a csoporttagságokat kapták, érdemes nekik közös szerepkört létrehozni, és azt karbantartani. Írj egy `azonosak(tagsag)` függvényt. A `tagsag` kulcsa a felhasználó, az értéke a csoportjai listája. Az eredmény nevek listáiból álló lista: egy belső listában azok állnak, akiknek ugyanazok a csoportjaik.

- A felsorolás sorrendje és az ismétlődés nem számít: a `["vpn", "raktár"]` és a `["raktár", "vpn", "vpn"]` ugyanaz.
- Akinek nincs párja, az maradjon ki.
- A belső listák név szerint rendezettek, a külső pedig az első nevük szerint.
- A kapott szótár és a listái nem változhatnak meg.

A lenti adatokra `[["anna", "csaba"], ["bela", "eva"]]` a jó válasz.
:::

```python starter=gy-egyforma
tagsag = {
    "eva": ["vpn"],
    "anna": ["vpn", "raktár"],
    "bela": ["vpn"],
    "csaba": ["raktár", "vpn", "vpn"],
    "dora": ["pénzügy"],
}
print(azonosak(tagsag))
```

```python solves=gy-egyforma
def azonosak(tagsag):
    """Azok a nevek együtt, akiknek ugyanazok a csoportjaik."""
    egyutt = {}
    for nev in sorted(tagsag):
        kulcs = tuple(sorted(set(tagsag[nev])))
        egyutt.setdefault(kulcs, []).append(nev)
    return [nevek for nevek in egyutt.values() if len(nevek) > 1]


tagsag = {
    "eva": ["vpn"],
    "anna": ["vpn", "raktár"],
    "bela": ["vpn"],
    "csaba": ["raktár", "vpn", "vpn"],
    "dora": ["pénzügy"],
}
print(azonosak(tagsag))
```

:::hint for=gy-egyforma level=1
„Kiknek közös a …” – ez csoportosítás. Mi legyen a kulcs? Ha egyszerűen a listát teszed oda, a [6. példa](example:ex5) hibaüzenetét kapod. Milyen alakra kell hozni a csoportokat, hogy kulcs lehessen belőlük, és két embernél pontosan akkor legyen egyforma, amikor a tagságuk is az?
:::

:::hint for=gy-egyforma level=2
Az ismétlődést egy halmaz szűri ki, a sorrendet a `sorted` egységesíti, de az listát ad. Listából nem módosítható sorozatot a `tuple(...)` készít, ezt a [6. fejezetben](chapter:P6) láttad. Ha a neveket rendezve járod be, a listák maguktól jó sorrendben lesznek.
:::

:::solution for=gy-egyforma
A nehéz rész a kulcs. Három lépés készíti el, és mindegyik egy akadályt hárít el:

| Lépés | `csaba` esetén | Mire jó? |
| --- | --- | --- |
| `set(...)` | `{"vpn", "raktár"}` | eltűnik az ismétlődés |
| `sorted(...)` | `["raktár", "vpn"]` | mindenkinél ugyanaz a sorrend |
| `tuple(...)` | `("raktár", "vpn")` | nem változhat meg, tehát lehet kulcs |

Ha a `sorted` kimarad, a program többnyire jónak látszik. A halmaz sorrendje azonban nem garantált, és két azonos tagság két külön kulcs lehet. Az ilyen hiba egyszer jelentkezik, másszor nem.

Kulcs nélkül is megy: minden embert minden másikkal összehasonlítasz, két egymásba tett ciklussal. Húsz embernél ez 190 összehasonlítás, kétezernél már közel kétmillió. A szótárral mindkét esetben egyszer mész végig a neveken.
:::

## Ellenőrző kérdések

:::check id=k-kulcs-felulir objective=o1
Mi lesz a `d` értéke?

```python runnable=false
d = {"web01": 73}
d["web01"] = 80
d["db01"] = 91
```

- [ ] `{"web01": 73, "web01": 80, "db01": 91}`
  Egy kulcs csak egyszer szerepelhet.
- [x] `{"web01": 80, "db01": 91}`
  A meglévő kulcs értéke lecserélődik, az új kulcs bekerül.
- [ ] Hiba, mert a `db01` még nem létezett.
  Írásnál a hiányzó kulcs létrejön; hiba csak olvasásnál van.
:::

:::solution for=k-kulcs-felulir
`{"web01": 80, "db01": 91}`.

Ugyanaz az írásmód hoz létre és ír felül. Ha számít, hogy új-e a kulcs, előbb kérdezd meg: `if "web01" in d:`.
:::

:::check id=k-in-kulcs objective=o1
A `portok = {"ssh": 22, "https": 443}` után mit ad a `443 in portok`?

- [ ] `True`
  A 443 érték, az `in` pedig a kulcsokat nézi.
- [x] `False`
  Értékhez `443 in portok.values()` kellene.
- [ ] `KeyError`
  Az `in` soha nem ad `KeyError` hibát.
:::

:::solution for=k-in-kulcs
`False`.

Ha gyakran a portszám alapján keresel, fordítsd meg a szótárt: legyen a port a kulcs, és a szolgáltatás neve az érték.
:::

:::check id=k-get-vagy-zarojel objective=o1
Egy fizetési program a `tetel` szótárból olvassa az összeget, amelynek minden tételnél kötelező szerepelnie. Melyik a jobb?

- [ ] `tetel.get("osszeg", 0)`
  A hiányzó összeg csendben 0 lesz, és rossz végösszeg készül.
- [x] `tetel["osszeg"]`
  Ha hiányzik, a program azonnal, a hiányzó kulcs nevével jelez.
- [ ] Mindegy, a kettő ugyanaz.
  Hiányzó kulcsnál egészen másképp viselkednek.
:::

:::solution for=k-get-vagy-zarojel
A `tetel["osszeg"]`.

A `get` ott jó, ahol a hiánynak van értelmes jelentése, például a „gazdátlan” csapatnál. Kötelező adatnál a hangos hiba olcsóbb, mint a csendes tévedés.
:::

:::check id=k-lista-kulcs objective=o1
Miért nem lehet lista egy szótár kulcsa?

- [ ] Mert a listában több elem van, a kulcs pedig egyetlen érték.
  A tuple-ben is több elem van, mégis lehet kulcs.
- [x] Mert a lista megváltozhat, és a szótár a régi helyén keresné.
  A hely a kulcs tartalmából számolódik. Ami nem tud megváltozni, annak a helye is biztos.
- [ ] Mert a lista elemei nincsenek rendezve.
  A szövegkulcsoknak sem kell rendezettnek lenniük.
:::

:::solution for=k-lista-kulcs
Mert megváltozhat.

Ha két vagy három adat együtt azonosít valamit, tuple a megoldás: `foglalt[(3, 5)]`. Ennek a tagjai sem lehetnek listák.
:::

:::check id=k-items objective=o2
Mit ír ki a program?

```python runnable=false
lemez = {"web01": 73, "db01": 91}
for x in lemez:
    print(x)
```

- [x] A két nevet: `web01` és `db01`.
  A `for` a szótáron a kulcsokat adja.
- [ ] A két számot: `73` és `91`.
  Ehhez `lemez.values()` kell.
- [ ] A két párt, zárójelben.
  Ehhez `lemez.items()` kell.
:::

:::solution for=k-items
A két nevet, a beszúrás sorrendjében.

Ha a név és a szám is kell: `for nev, szazalek in lemez.items():`.
:::

:::check id=k-bejaras-torles objective=o2
Egy szótárból ki kell venni a 30 percnél régebbi munkameneteket. Melyik a jó megoldás?

- [ ] `for k in d:` és benne `del d[k]`, ha a feltétel teljesül
  Az első törlés után `RuntimeError` jön.
- [x] `d = {k: v for k, v in d.items() if v <= 30}`
  Új szótár készül azokból, amelyek maradnak.
- [ ] `for k in d.keys():` és benne `del d[k]`
  A `keys()` ugyanazt a szótárt mutatja, a hiba ugyanaz.
:::

:::solution for=k-bejaras-torles
A második.

Másik jó út, ha a kulcsokat előbb listába másolod: `for k in list(d):`. Ekkor a ciklus a másolaton megy végig, a törlés pedig az eredetiből történik.
:::

:::check id=k-szamlalo objective=o3
Mi hiányzik ebből a számlálásból?

```python runnable=false
darab = {}
for kod in [200, 404, 200]:
    darab[kod] = darab[kod] + 1
```

- [ ] Semmi, a végén `{200: 2, 404: 1}` lesz.
  Az első körben még nincs 200-as kulcs.
- [x] Az első előfordulás kezelése: `darab.get(kod, 0) + 1`.
  Enélkül az első kör `KeyError: 200` hibával leáll.
- [ ] A kulcs nem lehet szám.
  Lehet, a szám hashelhető.
:::

:::solution for=k-szamlalo
Az első előfordulás kezelése.

A jobb oldal előbb olvas, és akkor a kulcs még nem létezik. A `collections.Counter` ezt magától megoldja.
:::

:::check id=k-jo-kulcs objective=o3
Azt szeretnéd tudni, **melyik napszakban** jön a legtöbb hibajegy. Mi legyen a számlálás kulcsa?

- [ ] A hibajegy azonosítója
  Az minden jegynél más, minden darabszám 1 lenne.
- [ ] A bejelentő neve
  Ez azt mondaná meg, ki jelent a legtöbbet.
- [x] A bejelentés időpontjából vett óra
  A kulcs az, ami szerint a csoportokat látni akarod.
:::

:::solution for=k-jo-kulcs
Az óra.

A kulcs a kérdés fordítása. Ugyanabból az adatból más kulccsal egészen más jelentés készül.
:::

:::check id=k-valaszt-ertek objective="o3 o5" kind=choose
Egy webáruház naplójából azt kell megmondani, **naponta hány különböző** vásárló járt az oldalon. A szótár kulcsa a nap. Mi gyűljön mellé?

- [ ] Egy szám, amely minden látogatásnál eggyel nő.
  Aki aznap háromszor jött, háromszor számítana.
- [ ] A legutóbbi vásárló neve.
  Ezt minden új látogatás felülírná.
- [x] A vásárlók halmaza.
  Aki már benne van, másodszor nem kerül be; a végén a halmaz mérete a válasz.
- [ ] A vásárlók listája.
  Az ismétlődés benne marad. A végén még halmazzá kellene alakítani.
:::

:::solution for=k-valaszt-ertek
Halmaz: `napok.setdefault(nap, set()).add(vasarlo)`.

A lista sem reménytelen, `len(set(lista))` a végén ugyanazt adja. De akkor minden látogatást el kell tárolni, pedig a kérdéshez nem kellenek.
:::

:::check id=k-beagyazott objective=o4
Hogyan olvasod ki a `db01` első IP-címét?

```python runnable=false
leltar = {"db01": {"cimek": ["10.0.0.5", "10.0.1.5"]}}
```

- [ ] `leltar["cimek"]["db01"][0]`
  A külső szótárban a gép neve a kulcs, nem a `cimek`.
- [x] `leltar["db01"]["cimek"][0]`
  Kívülről befelé haladva: gép, mező, a lista első eleme.
- [ ] `leltar["db01"][0]`
  A `leltar["db01"]` szótár, ebben nincs 0 kulcs.
:::

:::solution for=k-beagyazott
`leltar["db01"]["cimek"][0]`.

Hosszabb láncnál írd ki a részeredményeket: `print(leltar["db01"])` megmutatja, mi az, amiből tovább kell menni.
:::

:::check id=k-kozos-rekord objective=o4
Egy leltárban minden gépnél ugyanaz az adat látszik, mindig az utolsóként beolvasott. Mi a valószínű ok?

- [ ] A kulcsok megegyeznek.
  Akkor csak egyetlen gép volna a leltárban.
- [x] A belső szótár a ciklus előtt jött létre, és minden név erre mutat.
  Egy közös szótárt írt át minden kör.
- [ ] A szótár csak az utolsó értéket jegyzi meg.
  Különböző kulcsokhoz külön érték tartozik.
:::

:::solution for=k-kozos-rekord
A közös belső szótár.

Ellenőrizni így lehet: `leltar["web01"] is leltar["db01"]`. Ha `True`, egyetlen objektumról van szó.
:::

:::check id=k-kulonbseg objective=o5
Az `elvart` azoknak az adatbázisoknak a halmaza, amelyekről mentésnek kell készülnie, a `mentett` azoké, amelyekről ma készült. Melyik adja azokat, amelyekről **nem** készült?

- [x] `elvart.difference(mentett)`
  Ami az elvártban van, de a mentettben nincs.
- [ ] `mentett.difference(elvart)`
  Ez azokat adja, amelyek mentését senki nem kérte.
- [ ] `elvart.intersection(mentett)`
  Ezek a rendben lévők.
:::

:::solution for=k-kulonbseg
`elvart.difference(mentett)`.

Mondd ki a mondatot: „ami az **elvártban** megvan, **de** a mentettben nincs”. Az első halmaz kerül előre. A másik irány is hasznos kérdés, de nem erre felel.
:::

:::check id=k-halmaz-vagy-szamlalo objective="o5 o6"
Egy naplóból azt kell megmondani, hány **különböző** felhasználó lépett be ma. Melyik a legegyszerűbb jó megoldás?

- [ ] `len(belepesek)`, ahol a `belepesek` a nevek listája
  Aki kétszer lépett be, kétszer számít.
- [x] `len(set(belepesek))`
  A halmazban minden név egyszer van.
- [ ] Rendezni a listát, és megszámolni a váltásokat
  Működik, de sokkal hosszabb, és könnyebb elrontani.
:::

:::solution for=k-halmaz-vagy-szamlalo
`len(set(belepesek))`.

Ha az is kérdés, ki hányszor lépett be, a halmaz már kevés: arra a `Counter` való, és annak a hossza egyben a különböző nevek száma is.
:::

:::check id=k-melyik-szerkezet objective=o6 kind=choose
Kétezer eszköz adatait tárolod, és naponta sokszor keresel leltári szám alapján, amely minden eszköznél más. Melyik illik rá legjobban?

- [ ] Tuple-ök listája, a leltári szám az első mező
  Minden kereséshez végig kell menni a listán.
- [ ] A leltári számok halmaza
  Megmondja, létezik-e, de az adatokat nem tárolja.
- [x] Szótár, amelynek kulcsa a leltári szám, értéke az eszköz rekordja
  Egy lépésben megvan, és a mezőknek nevük van.
:::

:::solution for=k-melyik-szerkezet
A rekordok szótára.

A döntést két kérdés viszi: mi alapján keresek, és ismétlődhet-e az. Ha a leltári szám ismétlődhetne, a második eszköz csendben felülírná az elsőt.
:::

## Vizsgafeladat

:::exam id=v-szoftver objective="o1 o2 o3 o5 o6" check=v_szoftver
**Melyik szoftver hol van fent?** A leltárprogram géplistát ad: soronként a gép neve, kettőspont, és vesszővel elválasztva a telepített szoftverek. A biztonsági csapat viszont szoftver szerint kérdez: ha egy termékben hibát találnak, mely gépeket kell frissíteni? Írj három függvényt:

1. `beolvas(szoveg)`: gép → szoftverek halmaza. Olyan gép is lehet, amelyen nincs semmi.
2. `szoftverenkent(gepek)`: szoftver → gépek rendezett listája.
3. `hianyos(gepek, kotelezo)`: azok a gépek, amelyekről legalább egy kötelező szoftver hiányzik; gép → a hiányzók rendezett listája.

A főprogram írja ki a szoftvereket aszerint csökkenő sorrendben, hogy hány gépen vannak fent (egyezésnél név szerint), majd a hiányos gépeket. Az ellenőrzés a három függvényt próbálja ki; a főprogram kiírását a mintamegoldáshoz hasonlítva te nézd át.
:::

:::solution for=v-szoftver
A második függvény megfordítja a szótárt: ami érték volt, kulcs lesz. Mivel egy szoftver több gépen is fent lehet, az új érték lista, vagyis ez is csoportosítás.

A főprogram leghosszabb sorát belülről kifelé olvasd. A `szoftverenkent(gepek)` egy szótár: szoftver → gépek. Az `.items()` a párjait adja, például `("putty", ["pc01"])`. A rendezés kulcsa `(-len(par[1]), par[0])`: elöl a gépek száma csökkenően, egyezésnél a szoftver neve.

```python id=ex17 level=3
leltar = """pc01: openssl, putty, vedelem
pc02: vedelem
pc03: openssl
pc04:"""

def beolvas(szoveg):
    """Gép -> telepített szoftverek halmaza."""
    gepek = {}
    for sor in szoveg.split("\n"):
        nev, lista = sor.split(":", 1)
        gepek[nev.strip()] = {sz.strip() for sz in lista.split(",") if sz.strip()}
    return gepek

def szoftverenkent(gepek):
    """Szoftver -> a gépek rendezett listája."""
    eredmeny = {}
    for nev in sorted(gepek):
        for szoftver in gepek[nev]:
            eredmeny.setdefault(szoftver, []).append(nev)
    return eredmeny

def hianyos(gepek, kotelezo):
    """Gép -> a hiányzó kötelező szoftverek, csak ahol hiányzik valami."""
    hiany = {nev: sorted(set(kotelezo).difference(van)) for nev, van in gepek.items()}
    return {nev: lista for nev, lista in hiany.items() if lista}

gepek = beolvas(leltar)
for szoftver, hol in sorted(szoftverenkent(gepek).items(), key=lambda par: (-len(par[1]), par[0])):
    print(f"{szoftver:<9}{len(hol)} gépen: {', '.join(hol)}")
for nev, lista in hianyos(gepek, ["vedelem"]).items():
    print(f"{nev}: hiányzik: {', '.join(lista)}")
```

```output for=ex17
openssl  2 gépen: pc01, pc03
vedelem  2 gépen: pc01, pc02
putty    1 gépen: pc01
pc03: hiányzik: vedelem
pc04: hiányzik: vedelem
```

A `pc04` a buktató: nincs rajta semmi, a `"".split(",")` mégis egy üres szöveget ad. Szűrés nélkül egy névtelen szoftver jelenne meg a jelentésben.

Értékelési szempontok:

- az üres gép kezelve van, és a hiányosak között szerepel;
- a megfordításnál több gép is gyűlik egy szoftverhez, nem írja felül egyik a másikat;
- a halmazt kiírás előtt rendezted;
- a rendezés két szempontú;
- a függvények nem írnak a képernyőre;
- a kapott adatok nem változnak.
:::

:::explain for=ex17
- L1-4: Négy gép: az elsőn három szoftver, a következő kettőn egy-egy, az utolsón semmi.
- L10: Soronként az első kettőspontnál vágunk.
- L11: Halmazértelmezés: mint a szótárértelmezés, de csak elemekkel. Az üres darabok kimaradnak.
- L17-19: A megfordítás. Ha a gépeket rendezve járjuk be, a listák maguktól rendezettek lesznek.
- L24: Halmazkülönbség gépenként; a `difference` irányát a kérdés dönti el.
- L25: Az üres lista hamisnak számít, ezért csak a hiányosak maradnak.
- L28-29: A szoftverek darabszám szerint csökkenő, azon belül név szerinti sorrendben.
- L30-31: A hiányos gépek és ami hiányzik róluk.
:::

## A saját programod

:::project id=pj-monitor builds_on="P6" thread=monitor check=pj_monitor
**A szervermonitor, 7. változat.** A [6. fejezet](chapter:P6) programja minden szervert egyforma mércével mér, pedig egy adatbázisnál a 85% már vészhelyzet, egy mentésszervernél a 85% hétköznapi. A monitor mostantól tudja, melyik szerver mire való.

**Mit tudjon a program?** Ami eddig, és ezek:

- A név után kérdezze meg a **szerepkört**, utána jön a négy szám a megszokott sorrendben. A szerepkör kisbetűvel tárolódjon; ha üres, `egyéb` legyen.
- A határértékek szerepkörtől függnek: `adatbázis` esetén 70%-tól FIGYELEM, 85%-tól KRITIKUS; `mentés` esetén 90 és 95; minden más esetben a megszokott 80 és 90.
- Ha egy szerver nevét másodszor is megadják, az új adatok lépjenek a régiek helyére. A program jelezze ezt egy sorral, amelyben szerepel a `frissít` szó. A jelentésben a szerver csak egyszer legyen.
- A táblázatban elöl a KRITIKUS, utána a FIGYELEM, végül az OK szerverek álljanak; ezen belül a rosszabbik érték szerint csökkenő, egyezésnél név szerinti sorrendben.
- Az összesítés után szerepkörönként egy sor, név szerint rendezve, ebben a formában: `web: 2 szerver, FIGYELEM`. Az állapot a szerepkör legrosszabb szerveréé.
- Az átlag, a `Teendő` sor és az üres bevitel kezelése nem változik.

**Amit te döntesz el:** mi lesz a szerkezet kulcsa, és mi tartozik egy szerverhez; hol tárolod a határértékeket. Jó próbakő a tervhez: ha holnap a `levelezés` szerepkör is saját határt kap, hány sort kell átírni? Ha egynél többet, gondold át újra.
:::

:::hint for=pj-monitor level=1
Az első döntés az adat alakja. A „másodszor is megadják” követelmény elárulja, mi legyen a kulcs. Kezdd azzal, hogy a tuple helyén szótár van, és minden függvény a mező nevét használja; a jelentés ekkor még ugyanaz, mint eddig. Csak ha ez működik, jöjjön a szerepkör, aztán a határértékek, végül az összesítés. A szerepkörönkénti sorhoz ez a fejezet csoportosító mintája kell.
:::

:::hint for=pj-monitor level=2
A szerkezet: `szerverek[nev] = {"szerep": …, "lemez": …, "memoria": …}`. A határok egy szótárban: `HATAROK = {"adatbázis": (70, 85), "mentés": (90, 95)}`, az olvasásuk `HATAROK.get(szerep, ALAP_HATAR)`. A sorrendhez az állapotnak szám kell: `SULY = {"KRITIKUS": 0, "FIGYELEM": 1, "OK": 2}`, a kulcs pedig `(SULY[allapot(adat)], -rosszabbik(adat), nev)`. Csoportosítás: `setdefault(adat["szerep"], []).append(allapot(adat))`, a legrosszabb állapot ebből `min(allapotok, key=lambda a: SULY[a])`.
:::

:::solution for=pj-monitor
A szerkezet szótár a szótárban: a kulcs a név, az érték a szerver rekordja. A frissítés ettől magától működik, mert egy kulcs csak egyszer szerepelhet; csak a jelzést kell hozzátenni, egy `in` vizsgálattal az értékadás **előtt**.

A határértékek adatként, egy szótárban állnak, nem elágazásokban. Ez a döntés sokszor visszatér majd: ha egy szabály adat, új eset felvétele egy sor, és nem kell hozzá a program logikájához nyúlni. A [23. fejezettől](chapter:P10) ez a szótár egy konfigurációs fájlból jön.

Hasonlítsd össze a 6. változatoddal: hány helyen állt `szerver[1]` vagy `szerver[2]`? Ha egy ötödik adatot is fel kell venni, melyik változatban könnyebb?
:::

## Önálló program: eszköznyilvántartó

Ezzel a fejezettel lezárul a tanulási út második szakasza. Az alábbi programhoz nincs kiinduló kód, nincsenek megadott függvények, és a fejezetben sem szerepelt hasonló. Csak azt tudod, mit várnak tőle, ahogy a munkában is lenni szokott. Minden, ami kell hozzá, az első hét fejezetben megvan.

:::project id=pj-eszkozok builds_on="P4 P5 P6" check=pj_eszkozok
**Ki mit vitt el?** Egy kis IT-csapat kölcsönadható eszközeit (laptopok, kivetítők, dokkolók) eddig egy füzetben vezették. Írj programot, amely parancsokat olvas, soronként egyet, és üres sorra befejezi. A szavak között több szóköz is lehet.

| Parancs | Mit csinál? | Mit ír ki? |
| --- | --- | --- |
| `ki laptop07 Kiss Anna` | kiadja az eszközt; a név több szóból is állhat | `KIADVA laptop07: Kiss Anna` |
| ugyanez, de az eszköz már kint van | semmit nem változtat | `FOGLALT laptop07: Kiss Anna` (akinél éppen van) |
| `vissza laptop07` | visszaveszi | `VISSZA laptop07: Kiss Anna` (akinél volt) |
| ugyanez, de nincs kint | semmit nem változtat | `NINCS KINT laptop07` |
| `lista` | a kint lévő eszközök név szerint rendezve, soronként egy | `laptop07: Kiss Anna`, vagy `Minden eszköz bent van.` |
| `emberek` | kinél hány eszköz van most; a legtöbbel kezdve, egyezésnél név szerint | `Kiss Anna - 2 db`, vagy `Minden eszköz bent van.` |
| bármi más, vagy hiányos parancs (`ki Kiss`: nincs meg a név vagy az eszköz) | semmit nem változtat | olyan sor, amelyben szerepel: `Nem értem` |

Az üres sor után két sor zárja a programot: `Kiadások összesen: 5` (a sikeres kiadások száma) és `Kint maradt: 2`.

**Amit te döntesz el:** minden mást. Milyen szerkezet tárolja, mi van kint? Hogyan bontod részekre a sort és a programot? Milyen sorrendben építed fel, hogy minden lépés után legyen valami, ami már fut? A tervhez játszd végig papíron ezt a négy sort, és írd mellé, mi van a szerkezetedben mindegyik után: `ki laptop07 Kiss Anna`, `ki laptop07 Nagy Béla`, `vissza laptop07`, `lista`.
:::

:::hint for=pj-eszkozok level=1
Ha nem tudod, hol kezdd: írj olyan programot, amely csak a `ki` parancsot ismeri, minden másra annyit ír, hogy `Nem értem`, és üres sorra megáll. Futtasd le. Utána vedd fel egyesével a többit; minden új parancs egy új ág. Ami egynél több parancsban előkerül, abból lehet függvény. A mit-hol-tárolok kérdéshez nézd meg, mi alapján keres a `ki` és a `vissza`.
:::

:::hint for=pj-eszkozok level=2
Egyetlen szótár elég: eszköz → akinél van. A visszahozott eszközt a `pop` ki is veszi, és meg is mondja, kinél volt. A sor felbontása: `reszek = sor.split(maxsplit=2)`, így a név egyben marad, és a dupla szóköz sem zavar; a parancs a `reszek[0]`, és a `len(reszek)` megmutatja, hiányos-e. Az `emberek` a szótár értékeinek megszámlálása, és egy két szempontú rendezés. A kiadások számát külön gyűjtsd, mert a visszahozott eszközök már nincsenek a szótárban.
:::

:::solution for=pj-eszkozok
A döntő kérdés, hogy mi a kulcs. A `ki` és a `vissza` is eszköz alapján keres, és egy eszköz egyszerre csak egy embernél lehet, tehát az eszköz a kulcs, az ember az érték. Az „ember → eszközök listája” is működne, de ott a `vissza` parancshoz végig kellene nézni mindenkit, és semmi nem akadályozná meg, hogy egy eszköz két embernél legyen. A jó szerkezet a hibás állapotot sem engedi létrejönni.

A minta minden parancsnak külön függvényt ad, amely **visszaadja** a kiírandó sorokat. A főciklus így csak olvas, választ és kiír. A feltételek sorrendje számít: előbb azt nézi, értelmes-e a parancs, és csak utána nyúl az adathoz.

Nézd meg a saját megoldásodat ezekkel a kérdésekkel: melyik részét tudnád billentyűzet nélkül kipróbálni? Ha holnap a kiadás dátuma is kellene, mi változna? Van-e olyan sor, amelyet kétszer írtál le? És a legfontosabb: mennyit változott a terved, amíg elkészült? Ez nem hiba, így készülnek a programok.
:::

```python solves=pj-eszkozok
import collections


def kiad(kint, eszkoz, ember):
    """Kiadja az eszközt, ha bent van; a kiírandó sort adja vissza."""
    if eszkoz in kint:
        return f"FOGLALT {eszkoz}: {kint[eszkoz]}"
    kint[eszkoz] = ember
    return f"KIADVA {eszkoz}: {ember}"


def visszavesz(kint, eszkoz):
    """Visszaveszi az eszközt, ha kint van."""
    if eszkoz not in kint:
        return f"NINCS KINT {eszkoz}"
    return f"VISSZA {eszkoz}: {kint.pop(eszkoz)}"


def lista(kint):
    """A kint lévő eszközök, soronként egy."""
    if not kint:
        return "Minden eszköz bent van."
    return "\n".join([f"{eszkoz}: {kint[eszkoz]}" for eszkoz in sorted(kint)])


def emberek(kint):
    """Kinél hány eszköz van, a legtöbbel kezdve."""
    darab = collections.Counter(kint.values())
    parok = sorted(darab.items(), key=lambda par: (-par[1], par[0]))
    return "\n".join([f"{ember} - {db} db" for ember, db in parok]) or "Minden eszköz bent van."


kint = {}  # eszköz -> akinél van
kiadasok = 0

while True:
    sor = input("> ").strip()
    if not sor:
        break
    reszek = sor.split(maxsplit=2)
    parancs = reszek[0]
    if parancs == "ki" and len(reszek) == 3:
        valasz = kiad(kint, reszek[1], reszek[2].strip())
        if valasz.startswith("KIADVA"):
            kiadasok += 1
    elif parancs == "vissza" and len(reszek) == 2:
        valasz = visszavesz(kint, reszek[1])
    elif sor == "lista":
        valasz = lista(kint)
    elif sor == "emberek":
        valasz = emberek(kint)
    else:
        valasz = f"Nem értem: {sor}"
    print(valasz)

print("Kiadások összesen:", kiadasok)
print("Kint maradt:", len(kint))
```

:::summary
- A szótár kulcshoz értéket rendel. A `d[k]` hiányzó kulcsnál `KeyError`, a `d.get(k, alap)` alapértéket ad. Kötelező adathoz az első való, értelmes hiányhoz a második.
- Kulcs csak hashelhető érték lehet: szöveg, szám, vagy olyan tuple, amelynek minden eleme hashelhető. Az `in` a kulcsokat nézi.
- Bejárás: `items()` párok, `values()` értékek, magában a kulcsok. Bejárás közben ne adj hozzá és ne törölj; készíts új szótárt.
- Számlálás: `d[k] = d.get(k, 0) + 1` vagy `Counter`. Csoportosítás: `d.setdefault(k, []).append(x)`. A kulcs választása maga a kérdés.
- Egy dolog adatai: rekord, nevesített mezőkkel. Több dologé: rekordok szótára vagy listája. A belső szótárt a cikluson belül hozd létre.
- A halmaz egyedi elemeket tárol, sorrend nélkül. Elvárt és tényleges állapot összevetése: `difference` mindkét irányban. Üres halmaz: `set()`.
- Szerkezetet a kérdés alapján válassz: mi alapján keresek, számít-e a sorrend, ismétlődhet-e, és tartozik-e hozzá más adat.
- Következik a [8. fejezet](chapter:F1): hogyan működik a számítógép. A programjaid adatai eddig a memóriában éltek, és a kilépéssel elvesztek; kiderül, miért.
:::
