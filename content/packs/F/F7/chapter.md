---
id: F7
title: "Önálló tanulás: dokumentáció, szabványok, RFC-k olvasása"
title_en: "Learning on your own: reading documentation, standards and RFCs"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Egy függvény hivatalos leírásából megmondod, mit vár, mi az alapértelmezés, és melyik hívás lesz hibás.", competency: self-directed-learning, writes: false}
  - {id: o2, text: "Egy addig ismeretlen függvényt kizárólag a leírása alapján használsz, és rövid kísérlettel igazolod a határeseteit.", competency: self-directed-learning}
  - {id: o3, text: "Egy szabvány mondataiból és nyelvtanából ellenőrizhető követelménylistát, abból működő programot készítesz.", competency: self-directed-learning}
  - {id: o4, text: "Eldöntöd, mennyire bízhatsz meg egy forrásban: ki írta, melyik változatról szól, és érvényes-e még.", competency: english-technical}
terms: [dokumentáció, referencia, szignatúra, kulcsszavas argumentum, kísérlet, elsődleges forrás, szabvány, RFC, követelmény, nyelvtan]
exempt: {}
---

# Önálló tanulás: dokumentáció, szabványok, RFC-k olvasása

Eddig minden új függvényt úgy ismertél meg, hogy valaki elmagyarázta. A Python szabványos könyvtárában viszont több ezer függvény van, és a világ többi könyvtárában milliónyi. Ezeket senki nem fogja mind elmagyarázni neked. Egy gyakorlott fejlesztő sem ismeri őket fejből: **el tudja olvasni a leírásukat**, és ki tudja próbálni, jól értette-e.

Ez a fejezet ezt a képességet építi fel. A példákban szereplő új függvényeket nem kell megjegyezned. A módszer a lényeg: mire keresel, melyik mondat számít, mit hagyhatsz ki, és hogyan győződsz meg róla, hogy igazad van.

:::prereq chapter=P7
A [7. fejezetből](chapter:P7) és az előzőekből: függvény alapértelmezett és név szerint átadott argumentummal, lista, `split`, `sorted`, szótár.

A leírások angolul vannak. Ha nehezen megy, az nem baj: a mondatok nagy része ugyanabból a pár szóból áll. A [14. fejezet](chapter:I5a) kizárólag erről szól; itt a fontos mondatokat lefordítjuk.
:::

:::prereq chapter=D1
A [12. fejezetből](chapter:D1): parancs indítása a terminálból, `python -c "…"` egy sornyi kód kipróbálására, és saját projektmappa.
:::

## Hol keressem?

A hivatalos [[dokumentáció]] nem egyetlen könyv, hanem több, más-más céllal. Aki rosszat nyit ki, könnyen azt hiszi, hogy a dokumentáció olvashatatlan.

| Kérdésed | Mit nyiss ki? | A Pythonnál |
| --- | --- | --- |
| Még semmit sem tudok róla, hol kezdjem? | bevezető (*tutorial*) | Tutorial |
| Egy konkrét dolgot akarok megcsinálni | útmutató (*how-to*) | HOWTOs |
| Pontosan mit csinál ez a függvény? | [[referencia]] | Library Reference |
| Pontosan mit jelent ez a nyelvi elem? | nyelvi referencia | Language Reference |

:::claim id=c-konyvtar
A Python könyvtári referenciája a nyelvvel együtt terjesztett szabványos könyvtárat írja le.
:::

A leggyakoribb kérdésed ez lesz: „pontosan mit csinál ez?” Erre a referencia felel. A StackLab profiloldaláról az egész Python-dokumentáció letölthető, és utána internet nélkül is megnyílik.

:::concept id=fo-fajtak covers="mod:textwrap" title="Négyféle leírás"
**Milyen problémát old meg?** Egy kezdőnek magyarázat kell, egy gyakorlottnak egy pontos mondat. Ugyanaz a szöveg nem tudja mindkettőt jól adni, ezért a jó dokumentáció szétválasztja őket.

**Hogyan működik?** A **bevezető** kézen fog, és sorrendben halad. Az **útmutató** egyetlen feladatot old meg lépésekben. A **referencia** minden részletet leír, magyarázat nélkül, kereshető sorrendben. A negyedik fajta, a **háttéranyag**, a „miért” kérdésre válaszol.

**Miről ismered fel?** Ha elakadsz, előbb nevezd meg, melyik kérdésed van. „Hogyan kezdjek hozzá?” esetén a referencia elriaszt. „Mi történik, ha üres a szöveg?” esetén a bevezető nem segít. Az oldal is elárulja magát: a bevezető mesél, az útmutató lépéseket sorol, a referencia fejlécekkel és rövid mondatokkal van tele.

**Mire figyelj?** A referenciát nem elejétől végéig olvassuk. Megkeresed a függvényt, és négy dolgot nézel meg: a fejlécét, mit ad vissza, mit csinál különleges esetben, és melyik változattól létezik. A Python referenciája modulonként halad; a modulok téma szerint állnak. A szövegkezelők között van például a `textwrap`, amely hosszú szövegeket tördel és rövidít. Később a leírásából kell majd megtanulnod.
:::

:::exercise id=pb-hol objective=o4 kind=design ladder=try check=pb_hol
**Melyiket nyitod ki?** Négy kérdés, négy leírásfajta. Mindegyik mellé azt írd, amelyik a leggyorsabban felel: `"bevezető"`, `"útmutató"`, `"referencia"` vagy `"háttéranyag"`.
:::

```python starter=pb-hol
# Mit ad vissza a sum, ha üres a lista?
elso = "?"

# Soha nem írtam még weboldalt. Mivel kezdjem?
masodik = "?"

# Miért nem változtatható meg egy szöveg a Pythonban?
harmadik = "?"

# Egy könyvtárat már használok; most e-mailt is kell küldenem vele.
negyedik = "?"
```

```python solves=pb-hol
elso = "referencia"
masodik = "bevezető"
harmadik = "háttéranyag"
negyedik = "útmutató"
```

:::hint for=pb-hol level=1
Mit szeretnél a végén: egy pontos mondatot, egy induló tudást, egy elvégzett feladatot, vagy azt, hogy értsd az okát?
:::

:::solution for=pb-hol
A `sum` üres listára adott eredménye egyetlen pontos mondat: **referencia**. A teljesen új témához **bevezető** kell. A „miért” **háttéranyag**. Az e-mail egy konkrét feladat, az alapokat már ismered: **útmutató**.

A második és a negyedik kérdés könnyen összekeverhető. A bevezető tanítani akar, és ő választja a példát. Az útmutató feltételezi az alapokat, és a te feladatodat oldja meg.
:::

## Egy függvény leírásának részei

A terminál is meg tudja mutatni a leírást, a `help` függvénnyel. Olyat választunk, amelyet még nem használtál:

```terminal id=t1 level=1
> python -c "help(divmod)"
Help on built-in function divmod in module builtins:

divmod(x, y, /)
    Return the tuple (x//y, x%y).  Invariant: div*y + mod == x.

```

:::explain for=t1
- L1: A `help` a függvény **nevét** kapja, zárójel nélkül. Nem meghívjuk a `divmod` függvényt, csak kérdezünk róla.
:::

Két sor, és minden benne van:

- **`divmod(x, y, /)`** a fejléc: két argumentumot vár.
- **Return the tuple (x//y, x%y)**: egy tuple-t ad vissza, benne az egész osztás eredményével és a maradékkal.
- **Invariant**: ami mindig igaz. A hányados szorozva az osztóval, plusz a maradék, visszaadja az eredeti számot. Ezzel ellenőrizni is lehet.

Lássuk, igaz-e:

```python id=ex1 level=1
print(divmod(200, 60))
perc, masodperc = divmod(200, 60)
print(perc, "perc", masodperc, "másodperc")
print(perc * 60 + masodperc == 200)
```

```output for=ex1
(3, 20)
3 perc 20 másodperc
True
```

:::explain for=ex1
- L1: Kettő argumentum, egy tuple az eredmény.
- L2: Kicsomagolva rögtön két beszédes névhez jutunk.
- L3: Egy 200 másodperces dal hossza.
- L4: A leírásban ígért összefüggés teljesül.
:::

A fejléc neve [[szignatúra]]. A bonyolultabbak elsőre titkosírásnak látszanak, pedig csak néhány jel ismétlődik bennük:

Műveleteket is kérdezhetsz így. A `partition` a szövegek művelete, ezért a `str` (szöveg) típus nevével együtt kell leírni:

```terminal id=t2 level=1
> python -c "help(str.partition)"
Help on method_descriptor:

partition(self, sep, /) unbound builtins.str method
    Partition the string into three parts using the given separator.
…
```

:::explain for=t2
- L1: A `str.partition` jelentése: a szövegek `partition` művelete.
:::

A sor végi megjegyzés azt mondja, minek a művelete: a `str` típusé. A fejléc első neve, a `self`, meglepő lehet. Nem kell megadnod: a `self` az a szöveg, amely a **pont előtt** áll. A `"nyelv: hu".partition(":")` hívásban a `self` a `"nyelv: hu"`, a `sep` pedig a `":"`. A weboldal ezt el is hagyja, és így írja: `str.partition(sep)`.

A `sorted` fejlécében már több jel van:

:::figure id=f-szignatura src=szignatura.svg alt="A sorted függvény fejléce részekre bontva: sorted, zárójelben iterable, perjel, csillag, key egyenlő None, reverse egyenlő False. A perjel előtti iterable csak hely szerint adható át. A csillag utáni key és reverse csak név szerint. Az egyenlőségjel utáni érték az alapértelmezés, ezért ez a kettő elhagyható."
A `sorted` fejléce. A perjel és a csillag nem argumentum: csak elválasztja, mit hogyan lehet átadni.
:::

| Jel | Jelentése | Példa |
| --- | --- | --- |
| `név` | kötelező argumentum | `divmod(x, y, /)`: mindkettő kell |
| `név=érték` | elhagyható; ha nem adod meg, ez az érték | `reverse=False` |
| `/` | ami **előtte** van, azt csak hely szerint adhatod meg | `divmod(x=5, y=2)` hibás |
| `*` | ami **utána** van, azt csak név szerint adhatod meg | `sorted(lista, True)` hibás |
| `*név` | akárhány érték | `print(*objects, …)` |
| `[név]` | régebbi jelölés: elhagyható | `str.lstrip([chars])` |

Próbáld ki a jeleket, mielőtt hibát kapnál tőlük a saját programodban. A hívást te írod, az ábra pedig megmutatja, melyik érték hová kerül:

:::viz id=v-fejlec kind=signature
```json
{"title": "Melyik érték hová kerül?", "samples": [{"header": "sorted(iterable, /, *, key=None, reverse=False)", "call": "sorted([71, 94, 88])"}, {"header": "print(*objects, sep=' ', end='\\n')", "call": "print('alma', 'körte')"}, {"header": "rajzol(alak, /, szin='fekete', *, vastag=1)", "call": "rajzol('kör')"}], "goals": [{"text": "sorted: kérj csökkenő sorrendet.", "got": {"reverse": "True"}}, {"text": "sorted: add a True értéket név nélkül, és olvasd el, miért hibás.", "says": "legfeljebb"}, {"text": "print: három érték kerüljön az objects helyére, kötőjel legyen köztük.", "got": {"sep": "'-'"}}, {"text": "rajzol: legyen piros, de a szin nevet ne írd le.", "got": {"szin": "'piros'"}}, {"text": "rajzol: érd el, hogy kétszer kapjon értéket a szin.", "says": "Kétszer"}]}
```
A kék felső szélű dobozok a hívásodból kaptak értéket, a szürkék az alapértékükkel dolgoznak, a pirosnak nincs miből. A függvény közben nem fut le: csak a fejléc szabályait követjük végig.
:::

A Python ugyanezt teszi minden hívásnál, még mielőtt a függvény első sora lefutna. Ha valami nem illik a fejlécre, `TypeError` lesz belőle. Az ábrán láttad, hogy a `sorted` a `True` értéket név nélkül nem fogadja el. Futtasd ugyanezt, és keresd meg az üzenetben: hány argumentumot vár így, és hányat kapott? Vajon miért annyit vár, amikor a fejlécben három név is áll?

```python id=ex2 level=1 expect=error
pontok = [71, 94, 88]
print(sorted(pontok))
print(sorted(pontok, reverse=True))
print(sorted(pontok, True))
```

```output for=ex2
TypeError: sorted expected 1 argument, got 2
```

:::explain for=ex2
- L1-2: Három versenyző pontszáma, növekvő sorrendben: `[71, 88, 94]`. A `reverse` elhagyható, mert van alapértéke, a `False`.
- L3: Név szerint átadva csökkenő: `[94, 88, 71]`.
- L4: Név nélkül hibás: egyet vár, kettőt kapott. Az üzenet csak a **hely szerint** átadott értékeket számolja. Ilyen helye egyedül az `iterable` névnek van, a másik kettő a `*` után áll, oda név nélkül semmi nem kerülhet.
:::

:::claim id=c-kulcsszo
A `sorted` két elhagyható argumentumát csak név szerint lehet megadni.
:::

:::concept id=fo-szignatura covers="bi:help bi:divmod" title="Szignatúra: a fejléc olvasása"
**Milyen problémát old meg?** Egy függvényt meghívni csak akkor tudsz, ha tudod, mit vár, milyen sorrendben, és mi hagyható el. Ezt egyetlen sorban, félreérthetetlenül kell leírni.

**Hogyan működik?** Balról jobbra olvasod. Az egyenlőségjel nélküli nevek kötelezők. Az egyenlőségjelesek elhagyhatók. A `*` utániakat ki kell írni névvel: az ilyen [[kulcsszavas argumentum]] azért jó, mert a hívásnál is látszik, mit jelent. A `sorted(pontok, True)` olvasójának fogalma sem volna, mire vonatkozik a `True`.

**Miről ismered fel?** Ez az első, amit megnézel egy új függvénynél, és akkor is ide térsz vissza, ha `TypeError` hibát kapsz, amelyben *argument* szerepel. A `help(divmod)` a gépeden lévő változat leírását írja ki, a weboldal ugyanezt példákkal.

**Mire figyelj?** A fejléc azt mondja meg, **hogyan** hívd, azt nem, hogy **mit** csinál. A `Return …` kezdetű mondatot mindig olvasd el: abból derül ki, hogy új értéket kapsz-e, vagy a függvény a kapott listát alakítja át, és `None` jön vissza.
:::

:::exercise id=pb-visszaad objective=o1 kind=predict ladder=try check=pb_visszaad
**Mit kapsz vissza?** Három leírás első mondatai, és mindegyik alatt egy hívás. Csak a mondatokból dolgozz, ne futtasd.
:::

```python starter=pb-visszaad
# random.shuffle(x): Shuffle the sequence x in place.
#   uj = random.shuffle(nevek)
# Mi lesz az uj?  "kevert lista" / "None"
uj = "?"

# random.sample(population, k): Returns a new list containing elements from
# the population while leaving the original population unchanged.
#   harom = random.sample(nevek, 3)
# A nevek listában 10 név volt. Hány lesz benne a hívás után?
maradt = "?"

# dict.pop(key[, default]): If key is in the dictionary, remove it and return
# its value, else return default.
#   pont = pontok.pop("Eszti", 0)
# A pontok szótárban nincs "Eszti". Mi lesz a pont?
pont = "?"
```

```python solves=pb-visszaad
uj = "None"
maradt = 10
pont = 0
```

:::hint for=pb-visszaad level=1
Keresd meg minden mondatban az igét: *shuffle … in place*, *returns a new list*, *remove … and return*. Mi történik a kapott adattal, és mi jön vissza?
:::

:::solution for=pb-visszaad
Az *in place* azt jelenti: helyben. A `shuffle` a kapott listát keveri meg, és nem ad vissza semmit, vagyis `None` jön. A `sample` **új** listát ad, az eredeti változatlan (*unchanged*), tehát marad a 10 név. A `pop` harmadik mondatrésze a hiányzó kulcsról szól: *else return default*, ezért `0`.

A `nevek = random.shuffle(nevek)` sor emiatt gyakori hiba: a megkevert lista elveszik, a `nevek` értéke `None` lesz.
:::

:::exercise id=pb-dal objective="o2" kind=program ladder=try check=pb_dal
**Lejátszási idő.** Írj egy `ido(masodperc)` függvényt, amely a `200` értékre a `"3:20"` szöveget adja. A másodperc mindig két számjegy legyen: `185` → `"3:05"`.

A számjegyek feltöltéséhez ezt a leírást találtad a szövegek műveletei között:

> **str.zfill(width)** Return a copy of the string left filled with ASCII '0' digits to make a string of length *width*.

Magyarul: a szöveg másolatát adja vissza, balról `0` jegyekkel feltöltve, hogy a hossza `width` legyen.
:::

```python starter=pb-dal
def ido(masodperc):
    return ""


print(ido(200))
print(ido(185))
```

```python solves=pb-dal
def ido(masodperc):
    perc, mp = divmod(masodperc, 60)
    return f"{perc}:{str(mp).zfill(2)}"


print(ido(200))
print(ido(185))
```

:::hint for=pb-dal level=1
A `str.zfill` a leírás szerint **szövegen** működik. A `divmod` számokat ad, tehát előbb át kell alakítani.
:::

:::solution for=pb-dal
A `divmod` adja a percet és a maradék másodpercet, a `zfill(2)` pedig két jegyre egészíti ki. A leírásokban a `str.zfill` azt jelenti: „egy szöveg `zfill` művelete”, a gyakorlatban `"5".zfill(2)`.

Az f-string `:02` formája ugyanezt tudja. Mindkettő jó.
:::

:::exercise id=pb-hivas objective="o1" kind=debug ladder=try check=pb_hivas
**Rossz helyen a beállítás.** A `dobogo` függvénynek a három legjobb pontszámot kellene visszaadnia, a legnagyobbal kezdve. Olvasd el a hibaüzenetet és a `sorted` fejlécét, és javítsd ki a hívást:

> sorted(iterable, /, *, key=None, reverse=False)
:::

```python starter=pb-hivas
def dobogo(pontok):
    return sorted(pontok, None, True)[:3]


print(dobogo([71, 94, 88, 90, 65]))
```

```python solves=pb-hivas
def dobogo(pontok):
    return sorted(pontok, reverse=True)[:3]


print(dobogo([71, 94, 88, 90, 65]))
```

:::hint for=pb-hivas level=1
Mi áll a fejlécben a `*` előtt, és mi utána? A `*` utániakat névvel kell megadni.
:::

:::solution for=pb-hivas
A `reverse=True` elég: név szerint adtuk át, ahogy a `*` megkívánja.

A `key` alapértéke `None`, vagyis „nincs külön rendezési szempont”; amit alapértéken hagysz, azt nem kell kiírni.
:::

## Ne higgy, próbáld ki

Egy leírást félre lehet érteni. A **kísérlet** két perc alatt megmutatja, jól olvastad-e. Vegyük ezt a mondatpárt a `str.lstrip` leírásából:

> The *chars* argument is a string specifying the set of characters to be removed. […] The *chars* argument is not a prefix; rather, all combinations of its values are stripped.

A `chars` egy **karakterhalmazt** ad meg, nem egy előtagot. Aki csak a függvény nevét nézi, mást vár:

```python id=ex3 level=2
cim = "www.wikipedia.org"
print(cim.lstrip("www."))
print(cim.removeprefix("www."))
print("wikipedia.org".removeprefix("www."))
```

```output for=ex3
ikipedia.org
wikipedia.org
wikipedia.org
```

:::explain for=ex3
- L1: Szeretnénk levágni az elejéről a `www.` részt.
- L2: Hibás: a bal oldalról **minden** `w` és `.` eltűnt, a `wikipedia` első betűje is.
- L3: Ez a jó művelet: pontosan az előtagot veszi le.
- L4: Ha nincs előtag, a szöveg változatlan. Ezt is a leírás ígéri.
:::

Miért csak a bal szélről tűnnek el a betűk, és mikor áll meg? A kísérlet az eredményt mutatja, a belsejét nem. Ha írsz egy saját, egyszerű változatot, a szabály is láthatóvá válik:

```python id=ex9 level=2
def levag(szoveg, jelek):
    """Amit az lstrip a leírása szerint tesz."""
    marad = szoveg
    while marad != "" and marad[0] in jelek:
        marad = marad[1:]
    return marad

print(levag("w.wiki.hu", "w."))
print("w.wiki.hu".lstrip("w."))
```

```output for=ex9
iki.hu
iki.hu
```

:::explain for=ex9
- L1-2: Két adat: a szöveg, és azok a jelek, amelyeket le szabad venni.
- L3: Kezdetben az egész szöveg megvan.
- L4: Két feltétel. Az első megvéd attól, hogy üres szövegből kérjünk első betűt. A második azt kérdezi, benne van-e a **bal szélső** jel a levehetők között.
- L5: Ha benne van, egy jel elmarad az elejéről, és jöhet a következő kör.
- L6: Az első olyan jelnél, amely nincs a készletben, vége. Ami utána áll, ahhoz már nem nyúlunk.
- L8-9: A saját változat és a beépített ugyanazt adja. Ez is kísérlet: a magyarázatunkat ellenőrizzük vele.
:::

:::trace id=kt-lstrip for=ex9 watch="marad" line=5 first=".wiki.hu"
Mi marad a szövegből minden alkalommal, amikor a `marad = marad[1:]` sor lefutott? Figyeld meg, melyik betűnél nem áll meg, pedig te megállnál.
:::

Az ilyen hiba azért veszélyes, mert a legtöbb címnél **jó** az eredmény: a `www.python.org` hibátlanul átmegy. Csak a `w` betűvel kezdődőnél romlik el.

:::claim id=c-lstrip
Az `lstrip` argumentuma nem előtag, hanem a levágandó karakterek halmaza.
:::

:::concept id=fo-kiserlet covers="meth:lstrip meth:rstrip meth:removeprefix meth:removesuffix meth:partition meth:rpartition meth:zfill" title="Kísérlet a leírás mellé"
**Milyen problémát old meg?** Az olvasás után **azt hiszed**, hogy érted. A saját programodban viszont nem a hit számít, hanem az, hogy a függvény mit csinál a te eseteidben.

**Hogyan működik?** Egy [[kísérlet]] három részből áll: mit vársz, mit futtatsz, mit kaptál. A várakozást **előbb** kell kimondani, különben utólag bármilyen eredményt természetesnek látsz. Három esetet mindig érdemes kipróbálni: egy szokásosat, egy üreset, és azt, amikor nem található, amit keresel.

**Miről ismered fel?** Olyan függvényt írnál be a programodba, amelyet még nem használtál, vagy azon kapod magad, hogy „biztosan így működik”. Kísérletezz külön fájlban vagy a `python -c` paranccsal, hogy egyszerre csak egy dolgot vizsgálj.

**Mire figyelj?** A kísérlet csak arra az esetre felel, amelyet kipróbáltál. A leírás minden esetre vonatkozik, de félreérthető. A kettő **együtt** ad biztos tudást.
:::

:::exercise id=pb-varom objective=o2 kind=predict ladder=try check=pb_varom
**Előbb a várakozás.** A `zfill` leírásából eddig csak az első mondatot olvastad. A többi:

> A leading sign prefix (`'+'`/`'-'`) is handled by inserting the padding *after* the sign character rather than before. The original string is returned if *width* is less than or equal to `len(s)`.

Magyarul: ha előjellel kezdődik, a nullák az előjel **után** kerülnek; ha a szöveg már elég hosszú, változatlanul jön vissza. Írd be, mit vársz, és csak utána ellenőrizd.
:::

```python starter=pb-varom
# "7".zfill(3)
szokasos = "?"

# "2027".zfill(2)
hosszabb = "?"

# "-5".zfill(4)
elojeles = "?"

# "".zfill(2)
ures = "?"
```

```python solves=pb-varom
szokasos = "007"
hosszabb = "2027"
elojeles = "-005"
ures = "00"
```

:::hint for=pb-varom level=1
Mind a négy eset az idézett mondatok egyikéhez tartozik. A teljes hossz a `width`, az előjel is beleszámít.
:::

:::solution for=pb-varom
`007`, `2027`, `-005`, `00`.

A második a legfontosabb: a `zfill` **nem vág**. Aki azt hiszi, hogy a `zfill(2)` mindig két jelet ad, annak a `2027` meglepetés. A `-005` négy jel, mert az előjel is számít.

Ha valamelyiket elvétetted, nézd meg, melyik mondat döntötte volna el. Az a mondat a tanulság, nem az eredmény.
:::

### Ha a nevét sem tudod

Eddig mindig megkaptad a függvény nevét. A saját programodnál viszont csak azt tudod, mit szeretnél elérni. A név megkeresése külön lépés, és nem emlékezetből megy:

1. **Mondd ki, miből mi legyen.** Például: egy szövegből két rész, az első kettőspontnál kettévágva. Amíg ezt nem tudod egy mondatban leírni, a keresés sem fog menni.
2. **Kérdezd meg, minek a művelete.** Szövegből indulsz, tehát a szövegek műveletei között keresel. Lista, szótár, véletlen: mind külön fejezet a referenciában.
3. **Fusd végig a neveket.** A legtöbb egy angol ige vagy egy darabja: *split* (vág), *find* (keres), *part* (rész). A `dir` ki is írja őket.
4. **Két-három jelöltnek olvasd el az első mondatát.** Ennyi elég, hogy kiderüljön, érdemes-e tovább olvasni.
5. **Ha nincs ilyen, rakd össze abból, amit ismersz.** Egy saját tízsoros függvény is jó megoldás. Ha később találsz rá készet, kicseréled.

```python id=ex8 level=2
muveletek = [nev for nev in dir(str) if not nev.startswith("_")]
print(muveletek[:5])

for nev in muveletek:
    if "split" in nev or "part" in nev:
        print(nev)
```

```output for=ex8
['capitalize', 'casefold', 'center', 'count', 'encode']
partition
rpartition
rsplit
split
splitlines
```

:::explain for=ex8
- L1: A `dir(str)` a szövegek összes műveletének nevét adja, listában. Az aláhúzással kezdődők a Python belső ügyei, ezeket kihagyjuk.
- L2: Az első öt név, ábécésorrendben. Van köztük ismerős?
- L4-6: Csak azokat írjuk ki, amelyek nevében a vágás vagy a rész angol szava szerepel. Öt jelölt maradt a több tucatból.
:::

:::concept id=fo-dir covers="bi:dir" title="dir: mit tud ez a típus?"
**Milyen problémát old meg?** Tudod, milyen adatod van, de nem tudod, mit lehet vele csinálni. Találgatni hosszú volna.

**Hogyan működik?** A `dir` egy típus vagy modul nevét kapja, és szövegek listájaként visszaadja minden műveletének a nevét. Csak neveket ad, magyarázatot nem: ahhoz a `help` vagy a weboldal kell.

**Miről ismered fel?** Van egy adatod, és úgy kezdődik a kérdésed: „lehet ezzel olyat csinálni, hogy…”. A név keresése ilyenkor jön, a leírás olvasása csak utána.

**Mire figyelj?** A lista a **te** Python-változatod műveleteit mutatja, ezért arra is jó, hogy eldöntsd, megvan-e nálad egy művelet. Attól viszont, hogy egy név ígéretes, még nem biztos, hogy azt csinálja, amire gondolsz.
:::

:::worked id=mo-partition
**A feladat** Beállításfájlok sorait kell kettévágni névre és értékre: `nyelv: hu`. Az érték maga is tartalmazhat kettőspontot, például `cim: http://gep:8080`. Olyan sor is van, amelyben nincs kettőspont.

**Terv**

1. Megnevezem, mi kell: vágás az **első** kettőspontnál.
2. Megnézem, elég-e, amit ismerek: a `split(":")` minden kettőspontnál vág.
3. A szövegek műveleteinek listájában végigfutom a neveket; a *partition* felosztást jelent.
4. Elolvasom a leírását.
5. Három kísérlet: szokásos, több kettőspont, nincs kettőspont.
6. Csak ezután írom meg a függvényt.

A leírás: *Split the string at the first occurrence of sep, and return a 3-tuple containing the part before the separator, the separator itself, and the part after the separator. If the separator is not found, return a 3-tuple containing the string itself, followed by two empty strings.* Magyarul: az első előfordulásnál vág, és három részt ad: ami előtte van, maga az elválasztó, ami utána van. Ha nincs elválasztó, a teljes szöveget és két üres szöveget ad.

**Megvalósítás** Előbb a kísérletek, utána a függvény:

```python id=ex4 level=2
print("nyelv: hu".partition(":"))
print("cim: http://gep:8080".partition(":"))
print("nyelv".partition(":"))

def beallitas(sor):
    """(név, érték) pár; ha a sorban nincs kettőspont, None."""
    nev, jel, ertek = sor.partition(":")
    if jel == "":
        return None
    return nev.strip(), ertek.strip()

for sor in ["nyelv: hu", "cim: http://gep:8080", "ures:", "nyelv"]:
    print(beallitas(sor))
```

```output for=ex4
('nyelv', ':', ' hu')
('cim', ':', ' http://gep:8080')
('nyelv', '', '')
('nyelv', 'hu')
('cim', 'http://gep:8080')
('ures', '')
None
```

**Ellenőrzés** A harmadik kísérlet árulta el, hogyan lehet megkülönböztetni az `ures:` és a `nyelv` sort. Az értékük mindkettőnél üres, de a középső elem csak akkor üres, ha **nem volt** kettőspont. Ezt a kétféle sort a leírás elolvasása nélkül könnyű lett volna összekeverni.
:::

:::explain for=ex4
- L1: Szokásos eset: három rész, a középső maga az elválasztó.
- L2: Csak az első kettőspontnál vág. Ez kellett.
- L3: Nincs elválasztó: a másik két rész üres.
- L5: A kísérletek után már biztosan írható a függvény.
- L6: A leírásban szerepel a különleges eset is.
- L7: Mindig pontosan három rész jön, ezért a kicsomagolás biztonságos.
- L8: Üres középső rész: nem volt kettőspont.
- L9: Ezt a hívó meg tudja különböztetni az üres értéktől.
- L10: A szóközöket mindkét oldalról levágjuk.
- L12: Négy sor: két rendes, egy üres értékű, egy hibás.
- L13: Az `ures:` sorhoz üres érték tartozik, a `nyelv` sorhoz `None`.
:::

### Az ismerkedés menete

A feladat terve nem csak a `partition` műveletre jó. Ugyanez a hat lépés végigvisz bármelyik ismeretlen függvényen, ezért kap nevet: ez az **ismerkedés menete**. A fejezet hátralévő feladatai csak ennyit mondanak majd: menj végig rajta.

1. **Mi kell?** Egy mondat: miből mi legyen.
2. **Van-e már ilyenem?** Lehet, hogy egy ismert művelet is elég. Ha nem, jöhet a név keresése.
3. **Hogyan hívjam?** A fejléc: mi kötelező, mi hagyható el, mit kell névvel megadni.
4. **Mit ad vissza?** A *Return* kezdetű mondat. Új értéket kapok, vagy a sajátom változik meg?
5. **Mi történik a szélén?** A leírásban az *if* kezdetű mondatok, a gépen három kísérlet: szokásos, üres, nem található. Előbb a várakozás, utána a futtatás.
6. **Csak ezután a program.** A függvény neve az első öt lépés után kerül be a saját kódodba.

Az első két lépésen a legkönnyebb átsiklani. Aki a harmadiknál kezdi, könnyen egy olyan függvényt tanul meg alaposan, amelyre nincs is szüksége.

:::exercise id=pb-valto objective=o2 kind=program ladder=try recalls="P6.o3 P4.o4" check=pb_valto
**Visszajáró.** Egy jegyautomata a lehető legkevesebb pénzérmével ad vissza. Írj egy `visszajaro(osszeg, ermek)` függvényt. Az `ermek` lista a legnagyobb értékkel kezdődik, például `[200, 100, 50, 20, 10, 5]`. Az eredmény egy lista: érménként egy `(érték, darab)` pár, de csak azok, amelyekből legalább egy kell. A `visszajaro(385, [200, 100, 50, 20, 10, 5])` eredménye `[(200, 1), (100, 1), (50, 1), (20, 1), (10, 1), (5, 1)]`.

Az összeg mindig kifizethető a megadott érmékkel. A fejezetben megismert függvények egyike egyetlen hívással megadja, hány érme kell, és mennyi marad utána.
:::

```python starter=pb-valto
print(visszajaro(385, [200, 100, 50, 20, 10, 5]))
print(visszajaro(400, [200, 100, 50, 20, 10, 5]))
```

```python solves=pb-valto
def visszajaro(osszeg, ermek):
    """(érték, darab) párok, a legnagyobb érmével kezdve."""
    parok = []
    for erme in ermek:
        darab, osszeg = divmod(osszeg, erme)
        if darab > 0:
            parok.append((erme, darab))
    return parok


print(visszajaro(385, [200, 100, 50, 20, 10, 5]))
print(visszajaro(400, [200, 100, 50, 20, 10, 5]))
```

:::hint for=pb-valto level=1
Fizesd ki papíron a 385-öt, egyetlen érmefajtával egyszerre: hány 200-as fér bele, és mennyi marad? A maradékkal ugyanez jön a 100-assal. Ha a ciklusban változó értéket nehéz követni, a [4. fejezet](chapter:P4) nyomkövető táblázata segít, a párokból álló listát pedig a [6. fejezetben](chapter:P6) láttad.
:::

:::solution for=pb-valto
A `divmod` mindkét számot egyszerre adja, és a maradék rögtön az `osszeg` új értéke lesz. A következő kör már csak azzal dolgozik, amit még ki kell fizetni.

Mindig a legnagyobb beleférő érmét venni **mohó** módszer, ahogy a [11. fejezetben](chapter:M1) a leggyakoribb szó választása is az volt. A magyar érméknél ez adja a legkevesebb darabot. Kitalált érméknél nem mindig: ha 4, 3 és 1 értékű érme van, a 6-ot 4 + 1 + 1 formában fizeti ki, pedig 3 + 3 is elég volna.
:::

:::exercise id=pb-csapat objective=o2 kind=program ladder=try recalls="P5.o5 P6.o2" check=pb_csapat
**Csapatok sorsolása.** Egy táborban véletlenszerűen osztják csapatokba a gyerekeket. Írj egy `csapatok(nevek, letszam)` függvényt: az eredmény csapatok listája, mindegyik csapat `letszam` név listája. Ha a nevek száma nem osztható maradék nélkül, az utolsó csapat kisebb. Mindenki pontosan egy csapatba kerül.

A `nevek` listát a program később a névsorhoz is használja, ezért annak a hívás után is az eredeti sorrendben kell lennie. A véletlenhez a `random` modul két műveletének leírását már olvastad a „Mit kapsz vissza?” feladatban. Menj végig rajtuk az ismerkedés 4. lépése szerint, és válassz.
:::

```python starter=pb-csapat
import random

nevek = ["Anna", "Bence", "Csaba", "Dóra", "Emma"]
random.seed(4)
print(csapatok(nevek, 2))
print(nevek)
```

```python solves=pb-csapat
import random


def csapatok(nevek, letszam):
    """Véletlen csapatok; a kapott lista nem változik."""
    kevert = random.sample(nevek, len(nevek))
    eredmeny = []
    for eleje in range(0, len(kevert), letszam):
        eredmeny.append(kevert[eleje : eleje + letszam])
    return eredmeny


nevek = ["Anna", "Bence", "Csaba", "Dóra", "Emma"]
random.seed(4)
print(csapatok(nevek, 2))
print(nevek)
```

:::hint for=pb-csapat level=1
Az egyik művelet a kapott listát keveri meg, a másik új listát ad. Mi történik a névsorral az első esetben? A „helyben változik” és a „másolat” különbsége a [6. fejezetben](chapter:P6), a véletlen az [5. fejezetben](chapter:P5) szerepelt.
:::

:::hint for=pb-csapat level=2
A `random.sample(nevek, len(nevek))` az összes nevet kéri, véletlen sorrendben: ez egy megkevert másolat. A csapatokhoz szeleteld fel: a `range(0, len(kevert), letszam)` a csapatok kezdőhelyeit adja.
:::

:::solution for=pb-csapat
A `random.sample` leírása szerint *a new list … while leaving the original population unchanged*, vagyis az eredeti érintetlen. Ha annyi elemet kérsz, ahány van, megkevert másolatot kapsz.

A `random.shuffle` is jó, ha előbb te készítesz másolatot: `kevert = nevek.copy()`, aztán `random.shuffle(kevert)`. Másolat nélkül a csapatok jók lennének, csak a névsor keveredne össze, és ez a hiba a program egy egészen más részén bukkanna fel.

A lista végén kisebb csapatot nem kell külön kezelni: a szelet ott megáll, ahol a lista.
:::

## Kinek higgyek?

Ha beírsz egy kérdést a keresőbe, blogbejegyzést, fórumválaszt, videót és ma már AI-választ is kapsz. Ezek hasznosak lehetnek, de nem egyenrangúak.

:::concept id=fo-forras title="Elsődleges forrás és változat"
**Milyen problémát old meg?** Két leírás ellentmond egymásnak. Mindkettő magabiztos. Melyik szerint írd meg a programot?

**Hogyan működik?** Az [[elsődleges forrás]] az, amelyet a dolog készítője ír és tart karban: a Python dokumentációja, egy eszköz kézikönyve, egy szabvány szövege. Minden más ennek a magyarázata, és az eredeti változását nem feltétlenül követi. A második szempont a **változat**: a leírás arról a kiadásról szól-e, amelyet te használsz. A Python-oldalak bal felső sarkában kiválasztható a verzió, a függvényeknél pedig ott áll: *Added in version 3.9*, vagyis korábbi Pythonban nincs ilyen.

**Mire használjuk?** Magyarázatért nyugodtan olvass blogot, kérdezz fórumot vagy AI-t. Amire viszont a program épül, azt az elsődleges forrásban nézd meg: az ötlet jöhet bárhonnan, a bizonyíték onnan.

**Mire figyelj?** Az elsődleges forrás is tévedhet, és a program is eltérhet tőle. Ezért kell mellé kísérlet. Amire nincs leírás, csak megfigyelésed, arra ne építs: a következő kiadásban megváltozhat.
:::

Két szempont, és az első fontosabb. Hogyan lesz ebből sorrend? Írjunk minden találat mellé egy párt: **nem** elsődleges-e, és **nem** a mi változatunkról szól-e.

```python id=ex10 level=2
verzio = (3, 12)
talalatok = [
    ("fórumválasz", "másodlagos", (3, 12)),
    ("hivatalos leírás", "elsődleges", (3, 8)),
    ("hivatalos leírás", "elsődleges", (3, 12)),
]

for nev, fajta, melyik in talalatok:
    nem_elsodleges = fajta != "elsődleges"
    mas_valtozat = melyik != verzio
    print((nem_elsodleges, mas_valtozat), nev, melyik)

print(sorted([(True, False), (False, True), (False, False)]))
```

```output for=ex10
(True, False) fórumválasz (3, 12)
(False, True) hivatalos leírás (3, 8)
(False, False) hivatalos leírás (3, 12)
[(False, False), (False, True), (True, False)]
```

:::explain for=ex10
- L1-6: A saját változatunk és három találat.
- L8-11: Mindkét kérdést úgy tesszük fel, hogy a `False` legyen a jó válasz. A párban a fontosabb szempont áll elöl.
- L13: A párok rendezése az első elemmel kezdődik, és csak egyenlőségnél nézi a másodikat. A `False` megelőzi a `True` értéket, ezért a legjobb találat párja, a `(False, False)` kerül előre.
:::

A rendezésnek már csak meg kell mondani, hogy ezt a párt számolja ki minden elemhez. Erre való a `key`, amelynek a `*` utáni helyét az előbb láttad:

```python id=ex5 level=2
FORRASOK = [
    ("blogbejegyzés", "másodlagos", (3, 6)),
    ("fórumválasz", "másodlagos", (3, 12)),
    ("hivatalos leírás", "elsődleges", (3, 8)),
    ("hivatalos leírás", "elsődleges", (3, 12)),
]

def rangsor(forrasok, verzio):
    """A legjobb forrás elöl: előbb az elsődleges, azon belül a pontos változat."""
    def rossz_pontok(forras):
        nev, fajta, melyik = forras
        return (fajta != "elsődleges", melyik != verzio)

    return sorted(forrasok, key=rossz_pontok)

for nev, fajta, melyik in rangsor(FORRASOK, (3, 12)):
    print(f"{fajta:<12}{melyik[0]}.{melyik[1]:<4}{nev}")
```

```output for=ex5
elsődleges  3.12  hivatalos leírás
elsődleges  3.8   hivatalos leírás
másodlagos  3.12  fórumválasz
másodlagos  3.6   blogbejegyzés
```

:::explain for=ex5
- L1-6: Négy találat. Mindegyikről azt jegyeztük fel, milyen fajta, és melyik Python-változatról szól.
- L8-9: Rangsorolni csak a saját változatunk ismeretében lehet, ezért az is paraméter.
- L10-12: A segédfüggvény egyetlen találathoz adja meg az előbbi párt. Belül van, ezért látja a `verzio` értékét.
- L14: A `sorted` minden elemre meghívja, és a kapott párok szerint rendez. A találatok maguk nem változnak.
- L16-17: A 3.12-es változathoz keresünk, és a pontos változatú hivatalos leírás lesz az első.
:::

Ugyanez egy sorban, `lambda` alakban: `key=lambda f: (f[1] != "elsődleges", f[2] != verzio)`. Rövidebb, de az olvasónak fejben kell tartania, mi az `f[1]` és az `f[2]`.

A fórumválasz a 3.12-es változatról szól, mégis a régebbi hivatalos leírás mögé került. Ez döntés kérdése: ha a dolog a 3.8 óta változott, a friss fórumválasz hasznosabb lehet. A szabály csak segít; a végső szó a kísérleté a saját gépeden.

:::exercise id=pb-azota objective="o4" kind=program ladder=try check=pb_azota
**Van nálam ilyen?** Egy programot régebbi gépeken is futtatni kell. Írj egy `hianyzik(fuggvenyek, verzio)` függvényt. A `fuggvenyek` szótár: név → melyik változattól létezik, például `{"removeprefix": (3, 9)}`. A visszatérési érték azoknak a neveknek a listája, amelyek a megadott `verzio` alatt **még nincsenek meg**, a szótár sorrendjében.

A tuple-ök összehasonlíthatók: `(3, 8) < (3, 12)`.
:::

```python starter=pb-azota
def hianyzik(fuggvenyek, verzio):
    return []


print(hianyzik({"removeprefix": (3, 9), "zfill": (2, 2)}, (3, 8)))
```

```python solves=pb-azota
def hianyzik(fuggvenyek, verzio):
    hianyzok = []
    for nev, ettol in fuggvenyek.items():
        if ettol > verzio:
            hianyzok.append(nev)
    return hianyzok


print(hianyzik({"removeprefix": (3, 9), "zfill": (2, 2)}, (3, 8)))
```

:::hint for=pb-azota level=1
Egy függvény akkor hiányzik, ha a megjelenése **későbbi**, mint a mi változatunk. Mi legyen, ha pontosan egyenlő?
:::

:::solution for=pb-azota
A ciklus egyetlen feltételes listaépítés, ezért így is írható: `[nev for nev, ettol in fuggvenyek.items() if ettol > verzio]`.

Ha a függvény a `(3, 9)`-ben jelent meg, a `(3, 9)`-ben már megvan, tehát szigorú `>` kell.

Szövegként összehasonlítva rossz volna az eredmény: a `"3.12"` a betűrendben megelőzi a `"3.9"` szöveget. Ez a hiba valódi programokban is előfordult, amikor megjelent a 3.10.
:::

## Szabványok: amikor mindenkinek ugyanazt kell érteni

A Python leírását a Python készítői írják, mert a függvény az övék. De kié a dátum? Ha egy magyar bolt programja `27.03.05.` alakban küld dátumot, a japán partneré másképp olvassa. Ilyenkor kell egy közös megállapodás: ez a [[szabvány]].

Az internet szabályait **RFC** nevű, sorszámozott dokumentumok írják le. Az [[RFC]] rövidítés jelentése *Request for Comments*, vagyis „észrevételeket kérünk”; a név régi, a dokumentumok ma már nem vitairatok. A dátumokról például az RFC 3339 szól.

:::claim id=c-rfcsorozat
Az RFC-sorozat az internetes szabványok hivatalos közzétételi csatornája.
:::

Egy RFC több tíz oldal. Ezt sem kell végigolvasni:

1. **Fejléc:** szám, dátum, és hogy van-e utódja. Az *Obsoleted by* azt jelenti, hogy egy újabb felváltotta. Az *Updated by* azt, hogy egy másik dokumentum módosítja.
2. **Abstract** és tartalomjegyzék: erről szól-e egyáltalán, és melyik fejezet kell.
3. **A szabályt leíró fejezet**, általában a nyelvtannal.
4. **Példák** a végén: ezekből lesznek a próbaeseteid.

:::concept id=fo-must title="MUST, SHOULD, MAY"
**Milyen problémát old meg?** A hétköznapi „kell” nem elég pontos. Hibás a program, ha nem teljesíti, vagy csak nem szép?

**Hogyan működik?** Az RFC 2119 nagybetűs kulcsszavakat rögzít. A **MUST** feltétlen követelmény, a **MUST NOT** feltétlen tiltás. A **SHOULD** ajánlás: el lehet térni tőle, de csak megfontolt okból. A **MAY** valódi szabadság: a másik félnek mindkét esetre fel kell készülnie.

**Miről ismered fel?** Nagybetűs angol segédigéket látsz egy leírásban. Olvasás közben minden ilyen mondatból egy [[követelmény]] lesz, és minden követelményből egy ellenőrzés. A MUST megsértése hiba, a SHOULD megsértése figyelmeztetés, a MAY pedig egy olyan eset, amelyet a programnak el kell fogadnia.

**Mire figyelj?** Ezeket a szavakat csak akkor kell így érteni, ha a dokumentum ezt kimondja, és nagybetűvel írja őket. A saját leírásaidban is használhatod őket, de akkor következetesen.
:::

:::claim id=c-must
Az RFC 2119 szerint a MUST a leírás feltétlen követelményét jelöli.
:::

:::claim id=c-should
A SHOULD ajánlás: különleges körülmények között lehet érvényes ok arra, hogy valaki eltérjen tőle.
:::

:::exercise id=pb-must objective=o3 kind=design ladder=try check=pb_must
**Kaputelefon névtáblája.** Egy társasház kaputelefonjához ez a leírás tartozik, és az elején ott áll, hogy a kulcsszavakat az RFC 2119 szerint kell érteni:

> 1. The name MUST NOT be empty.
> 2. The name SHOULD be at most 20 characters long.
> 3. The name MAY contain a flat number.
> 4. The keyboard is easy to clean.

Mit tegyen a program a négy esetben? `"hiba"`, `"figyelmeztetés"`, `"elfogadja"` vagy `"nem követelmény"`.
:::

```python starter=pb-must
# A név: "" (üres)
ures = "?"

# A név: "Szentgyörgyváry-Kovács Eszter"
hosszu = "?"

# A név: "Kovács 3/2"
szamos = "?"

# A 4. mondat: mit ellenőrizzen belőle a program?
billentyuzet = "?"
```

```python solves=pb-must
ures = "hiba"
hosszu = "figyelmeztetés"
szamos = "elfogadja"
billentyuzet = "nem követelmény"
```

:::hint for=pb-must level=1
Keresd meg mind a négyhez a mondatát, és abban a nagybetűs szót. Hol nincs ilyen?
:::

:::solution for=pb-must
Az üres név MUST NOT, tehát **hiba**. A 29 betűs név SHOULD: a program **figyelmeztet**, de elfogadja, mert lehet jó oka. A lakásszám MAY: **elfogadja**, szó nélkül. A negyedik mondat csak tájékoztat, nincs mit ellenőrizni rajta.

A MAY mondatot könnyű átugrani, mert nem tilt semmit. Pedig ez is munkát ad: aki csak betűket enged a névbe, az elutasít egy olyan nevet, amely a leírás szerint jó.
:::

A szabványok az alakot gyakran nem mondatokkal, hanem **nyelvtannal** írják le. Ez az RFC 3339-ben a dátum:

> date-fullyear = 4DIGIT
> date-month = 2DIGIT ; 01-12
> date-mday = 2DIGIT ; 01-28, 01-29, 01-30, 01-31 based on month/year
> full-date = date-fullyear "-" date-month "-" date-mday

:::concept id=fo-nyelvtan title="Nyelvtan olvasása"
**Milyen problémát old meg?** „Az évszám, a hónap és a nap kötőjellel elválasztva”: jó így a `2027-3-5`? A mondatból nem derül ki. Egy [[nyelvtan]] minden ilyen kérdést eldönt.

**Hogyan működik?** Minden sor egy nevet határoz meg: bal oldalon a név, jobb oldalon az, miből áll. A `4DIGIT` pontosan négy számjegy. Az idézőjelben álló jelet szó szerint kell leírni. A `;` utáni rész megjegyzés. A `/` választást jelent, a szögletes zárójel elhagyható részt, az `1*DIGIT` egy vagy több számjegyet.

**Miről ismered fel?** Rövid sorokat látsz: név, egyenlőségjel, aztán jelek és más nevek. Alulról felfelé érdemes olvasni: előbb a legkisebb részeket, aztán azt, hogyan állnak össze. Bemenet ellenőrzéséhez és próbaesetek gyűjtéséhez ez a legpontosabb forrás.

**Mire figyelj?** A nyelvtan az **alakot** írja le, az értelmet nem mindig. A `2027-02-31` minden részének jó az alakja, mégsem létező nap. Ezért áll a sor mellett a megjegyzés, és ezért van a szabványban külön fejezet a megkötésekről. Egy meglepetés: az idézőjelben álló **betű** kis- és nagybetűként is jó, tehát a `"Z"` a `z` jelet is megengedi.
:::

:::claim id=c-abnf
Az RFC-k nyelvtanában (ABNF) az idézőjelbe tett betűk kis- és nagybetűs alakja egyenértékű.
:::

:::viz id=v-nyelvtan kind=grammar
```json
{"title": "Melyik szabály melyik jelet veszi el?", "rules": ["date-fullyear = 4DIGIT", "date-month = 2DIGIT ; 01-12", "date-mday = 2DIGIT ; 01-31, a hónaptól függ", "full-date = date-fullyear \"-\" date-month \"-\" date-mday"], "samples": ["2027-03-05", "2027-3-5", "2027/03/05", "2027-02-31", "2027-03-051"]}
```
Próbáld végig a kész szövegeket, aztán írj sajátot. Melyiknél akad el előbb, és mire várt volna? Keress olyan szöveget is, amelynek jó az alakja, mégsem létező nap. A nyelvtan alul átírható: hogyan engednéd meg a `2027-3-5` alakot is?
:::

Alakítsuk át követelménylistává, és írjuk meg:

| # | Követelmény | Honnan? |
| --- | --- | --- |
| 1 | három rész, kötőjellel elválasztva | full-date |
| 2 | 4, 2 és 2 jel hosszú részek | 4DIGIT, 2DIGIT |
| 3 | minden jel `0` és `9` közötti számjegy | DIGIT |
| 4 | a hónap 1 és 12 közötti | megjegyzés |
| 5 | a nap a hónapnak megfelelő, szökőévvel | megjegyzés, 5.7. szakasz |

Az első négy követelmény egy-egy egyszerű kérdés. Az ötödik nehezebb, ezért külön oldjuk meg. Az RFC szerint szökőév az, amelyik néggyel osztható, kivéve a századfordulókat; azok közül csak a 400-zal oszthatók. Két alakban írjuk meg:

```python id=ex11 level=3
def szokoev(ev):
    if ev % 400 == 0:
        return True
    if ev % 100 == 0:
        return False
    return ev % 4 == 0

def szokoev_tomor(ev):
    return ev % 4 == 0 and (ev % 100 != 0 or ev % 400 == 0)

for ev in (2027, 2028, 1900, 2000):
    print(ev, szokoev(ev), szokoev_tomor(ev))

elteres = [ev for ev in range(1, 3001) if szokoev(ev) != szokoev_tomor(ev)]
print("eltérés:", elteres)
```

```output for=ex11
2027 False False
2028 True True
1900 False False
2000 True True
eltérés: []
```

:::explain for=ex11
- L1-3: A legritkább eset jön elöl: a 400-zal osztható év biztosan szökőév, itt vége.
- L4-5: Ide csak az jut, ami 400-zal nem osztható. Ha százas, akkor nem szökőév.
- L6: Ami ezután marad, annál már csak a négyes szabály számít.
- L8-9: Ugyanez egyetlen kifejezésben: osztható néggyel, **és** vagy nem százas, vagy 400-zal is osztható. A zárójel nélkül a sor mást jelentene, mert az `and` erősebben köt, mint az `or`.
- L11-12: Négy év, mindegyik más úton jut el a válaszig.
- L14-15: Két alakról nem ránézésre döntjük el, hogy ugyanaz. Háromezer évre összevetjük, és nincs eltérés.
:::

Az első alakot mondatról mondatra a szabályból írtuk, a második tömörebb. A programba az első kerül: ha valaki a szabvánnyal veti össze, könnyebb dolga lesz. A többi követelmény:

```python id=ex6 level=3
def szokoev(ev):
    if ev % 400 == 0:
        return True
    if ev % 100 == 0:
        return False
    return ev % 4 == 0

def napok_szama(ev, honap):
    if honap == 2:
        return 29 if szokoev(ev) else 28
    if honap in (4, 6, 9, 11):
        return 30
    return 31

def csak_szamjegy(szoveg):
    for jel in szoveg:
        if jel not in "0123456789":
            return False
    return True

def datum_hiba(szoveg):
    """Az első megsértett követelmény, vagy None (RFC 3339, full-date)."""
    reszek = szoveg.split("-")
    if len(reszek) != 3:
        return "1: három rész kell"
    if [len(resz) for resz in reszek] != [4, 2, 2]:
        return "2: rossz hosszúságú rész"
    if not csak_szamjegy("".join(reszek)):
        return "3: nem számjegy"
    ev, honap, nap = [int(resz) for resz in reszek]
    if not 1 <= honap <= 12:
        return "4: nincs ilyen hónap"
    if not 1 <= nap <= napok_szama(ev, honap):
        return "5: nincs ilyen nap"
    return None

probak = [
    "2027-03-05", "2027-3-5", "2027/03/05", "2027-0a-05",
    "2027-13-05", "2027-02-29", "2028-02-29",
]
for proba in probak:
    print(proba, datum_hiba(proba))
```

```output for=ex6
2027-03-05 None
2027-3-5 2: rossz hosszúságú rész
2027/03/05 1: három rész kell
2027-0a-05 3: nem számjegy
2027-13-05 4: nincs ilyen hónap
2027-02-29 5: nincs ilyen nap
2028-02-29 None
```

:::explain for=ex6
- L1-6: Az előbbi függvény, változatlanul.
- L8-13: Hány napos a hónap? A február az évtől is függ, négy hónap harmincnapos, a többi harmincegy.
- L15-19: A harmadik követelmény külön függvényt kapott. Az első rossz jelnél `False`; ha a ciklus végigért, minden jel számjegy volt. Az `isdecimal` más írások számjegyeit is elfogadná, ezért itt nem elég.
- L21-22: A függvény az első megsértett követelményt adja vissza, és a leírása megnevezi, melyik szabályt ellenőrzi.
- L23-25: Az első követelmény szerint a szövegnek három részre kell esnie. Az üzenet sorszáma visszavezet a táblázathoz.
- L26-27: A második követelmény a részek pontos hossza. A `2027-3-5` itt bukik el.
- L28-29: A harmadik: a részeket összefűzve egyszerre nézzük át a jeleket.
- L30: Innentől a részek biztosan számmá alakíthatók. Ezért kellett a jeleket előbb ellenőrizni.
- L31-32: A negyedik követelmény a hónap határai.
- L33-34: Az ötödik a napé. Ezt csak jó hónappal lehet kiszámolni, tehát a sorrend sem mindegy.
- L35: Ide csak akkor jut el a program, ha egyik követelmény sem sérült.
- L37-42: Hét próba: két jó, és minden szabályhoz egy olyan, amely csak azt sérti. A `None` azt jelenti, nincs hiba.
:::

:::claim id=c-szokoev
Az RFC 3339 szerint a szökőév néggyel osztható, kivéve a századfordulókat, amelyek csak akkor szökőévek, ha 400-zal is oszthatók.
:::

:::exercise id=pb-nyelvtan objective="o3" kind=program ladder=try check=pb_nyelvtan
**Egy sor nyelvtan.** Egy óra gyártójának leírásában ez áll:

> alarm = 2DIGIT ":" 2DIGIT [ "!" ]

Írj egy `jo_alak(szoveg)` függvényt, amely `True`, ha a szöveg megfelel ennek az **alaknak**. Az értékeket most nem kell nézni: a `99:99` alakja jó.
:::

```python starter=pb-nyelvtan
def jo_alak(szoveg):
    return False


for proba in ["06:30", "06:30!", "6:30", "06:30!!"]:
    print(proba, jo_alak(proba))
```

```python solves=pb-nyelvtan
def ket_szamjegy(resz):
    if len(resz) != 2:
        return False
    return resz[0] in "0123456789" and resz[1] in "0123456789"


def jo_alak(szoveg):
    torzs = szoveg.removesuffix("!")
    ora, jel, perc = torzs.partition(":")
    return jel == ":" and ket_szamjegy(ora) and ket_szamjegy(perc)


for proba in ["06:30", "06:30!", "6:30", "06:30!!"]:
    print(proba, jo_alak(proba))
```

:::hint for=pb-nyelvtan level=1
A szögletes zárójel elhagyható részt jelöl, legfeljebb egyszer. Vedd le előbb a felkiáltójelet, ha van (`removesuffix`), és utána csak a fennmaradó részt vizsgáld.
:::

:::solution for=pb-nyelvtan
A `2DIGIT` kétszer szerepel a nyelvtanban, ezért külön függvény lett belőle. Így a `jo_alak` utolsó sora majdnem úgy olvasható, mint maga a szabály.

A `removesuffix` legfeljebb **egy** felkiáltójelet vesz le, ezért a `06:30!!` helyesen bukik el.

Az `rstrip("!")` mindkettőt levágná, és átengedné. Próbáld ki a szabályt az előző ábrában is: a nyelvtan átírható.
:::

## A gyakorlatban

:::practice id=pr-naplo kind=sysadmin
**Két rendszer, egy időpont.** Egy cég két programja naplózza ugyanazt az eseményt: az egyik `03/04/27` alakban, a másik `2027-04-03T10:15:00Z` alakban. Az első márciust vagy áprilist jelent? A fájlból nem lehet kideríteni. A második az RFC 3339 szerint készült: az év elöl áll, a `Z` pedig megmondja, hogy világidőről van szó. Hibakeresésnél ez órákat takarít meg, és a szövegek betűrendje is megegyezik az idő sorrendjével.
:::

:::practice id=pr-kapcsolo kind=sysadmin
**Kapcsoló a kézikönyvből.** Egy üzemeltető blogból másol ki egy mentési parancsot. A blog szerint a kapcsoló „kihagyja a változatlan fájlokat”. A kézikönyv szerint **törli** a célhelyen azokat a fájlokat, amelyek a forrásban már nincsenek meg. Mindkettő igaz lehetett: az egyik a blog szerzőjének használatát írja le, a másik azt, amit a program tesz. Olyan parancsnál, amely törölhet vagy felülírhat, a kapcsolókat mindig a kézikönyvben kell megnézni, és először egy próbamappán futtatni.
:::

### Melyiket mikor?

:::alternatives id=alt-forras
| Forrás | Előny | Hátrány | Mikor válaszd |
| --- | --- | --- | --- |
| Hivatalos referencia | pontos, a változathoz kötött | tömör, nem magyaráz | ha tudod a nevét, és biztos választ akarsz |
| Hivatalos bevezető | sorrendben halad, ellenőrzött | lassabb, nem teljes | új témakör kezdetén |
| Blog, videó, fórum | példa, tapasztalat, más megfogalmazás | elavulhat, tévedhet | ötletért, ha elakadtál |
| AI-válasz | gyors, a saját kérdésedre szól | magabiztosan is tévedhet, kitalálhat függvényt | keresőszónak és magyarázatnak; utána ellenőrizd a referenciában |
| Kísérlet | a te gépeden, a te esetedben mutatja meg | csak a kipróbált esetre igaz | mindig, a leírás mellé |
:::

:::misconception id=m-fejbol
**Tévhit:** Aki jól programoz, fejből tudja a függvényeket. **Valójában:** a gyakoriakat megjegyzi, a többinél tudja, hol keresse, és mit nézzen meg. **Miért fontos:** ha a magolásra mennek el az óráid, a fontosabb képesség marad gyakorlatlan.
:::

:::misconception id=m-mukodik
**Tévhit:** Ha nálam jól működik, jól értettem a leírást. **Valójában:** a `www.python.org` az `lstrip("www.")` után is jó. **Miért fontos:** a kipróbált eset lehet éppen az, amelyiknél a két értelmezés egybeesik. A határeset különbözteti meg őket.
:::

:::misconception id=m-szabvany
**Tévhit:** Egy szabványt az elejétől a végéig kell elolvasni. **Valójában:** a fejléc, a megfelelő fejezet, a nyelvtan és a példák kellenek. **Miért fontos:** aki ötven oldaltól megijed, inkább másolja másnak a félreértését.
:::

## Feladatok

:::exercise id=gy-fajlnev objective="o1 o2" kind=program ladder=guided check=gy_fajlnev
**Név és kiterjesztés.** Egy fényképrendező programnak a fájlnevet kell szétvágnia. Írj egy `szetvag(fajlnev)` függvényt, amely egy párt ad: a név és a kiterjesztés, pont nélkül.

- `"tabor.2026.jpg"` → `("tabor.2026", "jpg")`
- `"README"` → `("README", "")`: nincs kiterjesztés
- `".gitignore"` → `(".gitignore", "")`: ha csak a név elején van pont, az nem kiterjesztés

Menj végig az ismerkedés menetén. A leírás, amelyre szükséged lesz:

> **str.rpartition(sep)** Split the string at the last occurrence of *sep*, and return a 3-tuple containing the part before the separator, the separator itself, and the part after the separator. If the separator is not found, return a 3-tuple containing two empty strings, followed by the string itself.

1. Fogalmazd meg magyarul, miben más, mint a `partition`. Két különbség van.
2. Írj le magadnak három várt eredményt, aztán futtasd le őket: szokásos név, nincs pont, a név ponttal kezdődik.
3. Csak ezután írd meg a függvényt.
:::

```python starter=gy-fajlnev
# 2. lépés: kísérletek
print("tabor.2026.jpg".rpartition("."))


def szetvag(fajlnev):
    return fajlnev, ""


for nev in ["tabor.2026.jpg", "README", ".gitignore"]:
    print(szetvag(nev))
```

```python solves=gy-fajlnev
def szetvag(fajlnev):
    nev, pont, vege = fajlnev.rpartition(".")
    if nev == "":
        return fajlnev, ""
    return nev, vege


for nev in ["tabor.2026.jpg", "README", ".gitignore"]:
    print(szetvag(nev))
```

```python solves=gy-fajlnev alt="a pont helyét keresve, rfind művelettel"
def szetvag(fajlnev):
    hol = fajlnev.rfind(".")
    if hol <= 0:
        return fajlnev, ""
    return fajlnev[:hol], fajlnev[hol + 1:]


for nev in ["tabor.2026.jpg", "README", ".gitignore"]:
    print(szetvag(nev))
```

:::hint for=gy-fajlnev level=1
Az egyik különbség: az **utolsó** előfordulásnál vág. A másik a „nem található” eset: itt a teljes szöveg a tuple **végére** kerül, nem az elejére.
:::

:::hint for=gy-fajlnev level=2
A `"README"` és a `".gitignore"` esetében is üres a tuple első eleme. Mindkettőnél a teljes fájlnév a jó név, üres kiterjesztéssel, tehát egyetlen feltétel elég.
:::

:::solution for=gy-fajlnev
Az első rész akkor üres, ha nincs pont, vagy ha az egyetlen pont a név elején van. Mindkét esetben ugyanaz a válasz.

A másik megoldás a már ismert `rfind` művelettel dolgozik: a `-1` és a `0` hely ugyanazt a két különleges esetet jelenti. Rövid, de két dologra magadnak kell figyelned: a `+ 1` eltolásra és arra, hogy a `-1` index is érvényes hely. Az `rpartition` ezeket elintézi helyetted.

Tipikus hiba, ha valaki a `split(".")` első és utolsó elemét veszi: a `tabor.2026.jpg` nevéből így eltűnik a `2026`. Egy másik, ha azt gondolja, hogy a „nem található” eset ugyanolyan, mint a `partition` esetében: akkor a `README` név helyett kiterjesztés lesz.
:::

:::exercise id=gy-cimke objective="o2" kind=debug ladder=independent check=gy_cimke
**Eltűnő betűk a termékkódból.** Egy raktár címkéin a kód így néz ki: `SKU-A113-HU`. Az elején a `SKU-`, a végén a `-HU` mindig ugyanaz, a program ezért levágja. Hónapokig jó volt, aztán a `SKU-USB12-HU` címkéből `B12` lett.

Keresd meg a hiba okát a [hivatalos leírásban](https://docs.python.org/3.12/library/stdtypes.html#str.lstrip), és javítsd ki a `kod` függvényt. Ha egy címkén nincs előtag vagy utótag, az a része maradjon változatlan.
:::

```python starter=gy-cimke
def kod(cimke):
    return cimke.lstrip("SKU-").rstrip("-HU")


for cimke in ["SKU-A113-HU", "SKU-USB12-HU"]:
    print(kod(cimke))
```

```python solves=gy-cimke
def kod(cimke):
    return cimke.removeprefix("SKU-").removesuffix("-HU")


for cimke in ["SKU-A113-HU", "SKU-USB12-HU"]:
    print(kod(cimke))
```

:::hint for=gy-cimke level=1
Az `lstrip` leírásában van egy mondat arról, hogy az argumentum **nem előtag**. A leírás meg is nevezi, melyik műveletet használd helyette.
:::

:::hint for=gy-cimke level=2
A `str.removeprefix` és a párja, a `str.removesuffix` közvetlenül egymás alatt van a dokumentációban. Próbálj ki olyan kódot is, amelynek a **vége** hasonlít az utótagra, például `SKU-CSUHU-HU`.
:::

:::solution for=gy-cimke
Az `lstrip("SKU-")` a bal oldalról minden `S`, `K`, `U` és `-` jelet levág, amíg mást nem talál. Az `USB12` elejéről így az `US` is eltűnik. Az `rstrip` a jobb oldalon ugyanezt teszi.

Két dolgot érdemes megjegyezni. A hiba azért maradt rejtve, mert a kódok többsége nem ezekkel a betűkkel kezdődött. És a megoldás neve ott állt a rosszul használt művelet leírásában.
:::

:::exercise id=gy-tabla objective="o2 o4" kind=program ladder=independent check=gy_tabla
**Kijelző kevés hellyel.** Egy buszmegálló kijelzőjén egy sorban legfeljebb `szelesseg` betű fér el. A hosszabb szöveget **szóhatáron** kell elvágni, és a végére `…` kerül, ahogy a Python `textwrap` moduljának `shorten` függvénye teszi.

Ezt a modult még nem használtuk, és a feladat szándékosan nem magyarázza el. Az ismerkedés menete viszont itt is ugyanaz. Nyisd meg a [leírását](https://docs.python.org/3.12/library/textwrap.html#textwrap.shorten), kísérletezz vele, és írj egy `kijelzo(szoveg, szelesseg)` függvényt:

- a sor végén szóköz nélkül álljon a `…` jel, például `"Leszállás a hátsó ajtónál"` 15 betűn: `"Leszállás a…"`;
- ha a szöveg elfér, változatlan maradjon, de a benne lévő többszörös szóközök egyre csökkenjenek;
- ha már az első szó sem fér el, a szó elejét kell kiírni, és utána a `…` jelet, pontosan `szelesseg` hosszban: `"Végállomás"` 6 betűn `"Végál…"`.

A leírás alapján döntsd el azt is, hogy a függvényt régebbi, 3.8-as Pythonnal is lehetne-e használni.
:::

```python starter=gy-tabla
import textwrap


def kijelzo(szoveg, szelesseg):
    return szoveg


print(kijelzo("Leszállás a hátsó ajtónál", 15))
print(kijelzo("Végállomás", 6))
```

```python solves=gy-tabla
import textwrap


def kijelzo(szoveg, szelesseg):
    rovid = textwrap.shorten(szoveg, szelesseg, placeholder="…")
    if rovid != "…":
        return rovid
    return szoveg.strip()[: szelesseg - 1] + "…"


print(kijelzo("Leszállás a hátsó ajtónál", 15))
print(kijelzo("Végállomás", 6))
```

:::hint for=gy-tabla level=1
A fejlécben a `placeholder` a `*` után áll. Mi az alapértéke, és hogyan adod meg a sajátodat?
:::

:::hint for=gy-tabla level=2
Próbáld ki, mit ad a függvény, ha az első szó sem fér el. Ezt az esetet fel lehet ismerni az eredményből, és ott a szeletelés segít.
:::

:::solution for=gy-tabla
A `placeholder="…"` név szerinti argumentum, mert a fejlécben a `*` után áll. Az alapértéke ` [...]`, szóközzel az elején; ezért kell a sajátunkat szóköz nélkül megadni.

Azt, hogy túl hosszú első szónál csak a helykitöltő marad, a leírás nem mondja ki külön. Ezt a kísérlet mutatja meg, ezért ott saját szabály kell.

A 3.8-as Python kérdésére a leírás felel: *Added in version 3.4*, tehát ott is megvan.
:::

:::exercise id=gy-probak objective=o3 kind=design ladder=independent check=gy_probak
**Melyik próba mit bizonyít?** Egy színház jegykódjaihoz ez a leírás tartozik. Mielőtt bármilyen kód készülne, válaszd ki a próbaeseteket.

> code = ALPHA 3DIGIT [ "-" 1DIGIT ]
> 1. The letter MUST be uppercase.
> 2. The three digits MUST NOT be "000".
> 3. A code SHOULD NOT end with "-0".

Hét kód áll rendelkezésre: `A123`, `A001`, `A000`, `a123`, `b000`, `A123-`, `A123-0`. Mindegyik kérdéshez azt az egyet írd be, amelyik a legtöbbet elárulja.
:::

```python starter=gy-probak
# Csak az 1. szabályt sérti, mást nem
nagybetu = "?"

# Csak a 2. szabályt sérti, mást nem
nullak = "?"

# Az alakja rossz: az elhagyható rész csak félig van ott
alak = "?"

# Elfogadható, de figyelmeztetés jár érte
figyelmeztetes = "?"

# Jó kód, és éppen a 2. szabály határa mellett áll
hatar = "?"
```

```python solves=gy-probak
nagybetu = "a123"
nullak = "A000"
alak = "A123-"
figyelmeztetes = "A123-0"
hatar = "A001"
```

:::hint for=gy-probak level=1
Írd fel mind a hét kód mellé, melyik szabályt sérti. Van, amelyik kettőt is.
:::

:::hint for=gy-probak level=2
A `b000` két okból hibás. Ha a program elutasítja, melyik szabályt ellenőrizte? A határ melletti jó kód azt mutatja meg, nem túl szigorú-e a program.
:::

:::solution for=gy-probak
Az `a123` csak a nagybetűs, az `A000` csak a nullás szabályt sérti. A `b000` azért gyenge próba, mert **két** okból rossz: egy olyan program is elutasítja, amely az egyik szabályt elfelejtette.

Az `A123-` a szögletes zárójelről szól: az elhagyható rész vagy egészben van ott, vagy sehogy. Az `A001` a határ jó oldala. Ha a program ezt elutasítja, valószínűleg a „nullával kezdődik” feltételt írta a „csupa nulla” helyett.

Ez a gondolat minden ellenőrző programnál ugyanaz: szabályonként egy eset, amely **csak azt** sérti, és egy jó eset közvetlenül a határ mellett.
:::

:::exercise id=gy-ido objective="o3" kind=program ladder=transfer check=gy_ido
**Időpont a szabvány szerint.** Az RFC 3339 5.6. szakasza az időt így írja le:

> time-hour = 2DIGIT ; 00-23
> time-minute = 2DIGIT ; 00-59
> time-second = 2DIGIT ; 00-58, 00-59, 00-60 based on leap second rules
> time-secfrac = "." 1*DIGIT
> partial-time = time-hour ":" time-minute ":" time-second [time-secfrac]

Készíts belőle követelménylistát, aztán írj egy `ido_hibak(szoveg)` függvényt, amely a hibák listáját adja vissza:

- `["alak"]`, ha a szöveg nem felel meg a nyelvtannak; ilyenkor más hibát nem keres;
- különben a rossz értékű részek neve ebben a sorrendben: `"óra"`, `"perc"`, `"másodperc"`;
- üres lista, ha minden jó. A 60 másodpercet fogadd el: a szökőmásodperc szabályait most nem vizsgáljuk.
:::

```python starter=gy-ido
def ido_hibak(szoveg):
    return []


for proba in ["10:15:00", "10:15", "24:61:00", "10:15:00.5", "10:15:00."]:
    print(proba, ido_hibak(proba))
```

```python solves=gy-ido
def szamjegyek(szoveg):
    return szoveg != "" and all(jel in "0123456789" for jel in szoveg)


def ketjegyu(szoveg):
    return len(szoveg) == 2 and szamjegyek(szoveg)


def ido_hibak(szoveg):
    egesz, pont, tort = szoveg.partition(".")
    if pont and not szamjegyek(tort):
        return ["alak"]
    reszek = egesz.split(":")
    if len(reszek) != 3 or not all(ketjegyu(resz) for resz in reszek):
        return ["alak"]
    hatarok = [("óra", 23), ("perc", 59), ("másodperc", 60)]
    hibak = []
    for (nev, legtobb), resz in zip(hatarok, reszek):
        if int(resz) > legtobb:
            hibak.append(nev)
    return hibak


for proba in ["10:15:00", "10:15", "24:61:00", "10:15:00.5", "10:15:00."]:
    print(proba, ido_hibak(proba))
```

:::hint for=gy-ido level=1
Kezdd az elhagyható résszel: vedd le a tizedespontot és ami utána van, és döntsd el, jó-e. Az `1*DIGIT` legalább egy számjegyet jelent.
:::

:::hint for=gy-ido level=2
Írj egy segédfüggvényt, amely megmondja, hogy egy nem üres szöveg csak `0`–`9` jegyekből áll-e. Ezt kétszer is használod. Az értékek határait tedd listába a nevükkel együtt.
:::

:::solution for=gy-ido
Előbb az alak, utána az érték. Az alakhoz a nyelvtan minden jele tartozik: három rész, pontosan két számjegy, elhagyható tizedesrész legalább egy számjeggyel.

Tipikus hibák: a `10:15:00.` elfogadása (az `1*` miatt hibás), a `9:15:00` elfogadása (`2DIGIT`), és a `-1` átengedése, mert az `int("-1")` működik. A betűnkénti ellenőrzés az utolsót is kizárja.

A program csak az időpontot nézi. A teljes időbélyeghez a dátum és az időzóna is kell; azt a [22. fejezet](chapter:D3) kész eszközökkel oldja meg.
:::

:::exercise id=gy-zona objective=o3 kind=modify follows=gy-ido ladder=transfer check=gy_zona
**A menetrend külföldre megy.** Az időpontokat mostantól más országokban is olvassák, ezért kell melléjük az eltolás a világidőtől. Ugyanannak a szabványnak a folytatása:

> time-numoffset = ("+" / "-") time-hour ":" time-minute
> time-offset = "Z" / time-numoffset
> full-time = partial-time time-offset

Írj a kész program mellé egy `teljes_hibak(szoveg)` függvényt. Az `ido_hibak` maradjon meg, és működjön úgy, mint eddig.

- `["alak"]`, ha a szöveg nem felel meg a `full-time` szabálynak; az eltolás elhagyása is ilyen;
- különben az időpont hibái a régi sorrendben, a végükön `"eltolás"`, ha az eltolás órája 23-nál vagy a perce 59-nél nagyobb.

Mielőtt írnál: melyik részhez tudod felhasználni azt, ami már megvan?
:::

```python starter=gy-zona
def szamjegyek(szoveg):
    return szoveg != "" and all(jel in "0123456789" for jel in szoveg)


def ketjegyu(szoveg):
    return len(szoveg) == 2 and szamjegyek(szoveg)


def ido_hibak(szoveg):
    egesz, pont, tort = szoveg.partition(".")
    if pont and not szamjegyek(tort):
        return ["alak"]
    reszek = egesz.split(":")
    if len(reszek) != 3 or not all(ketjegyu(resz) for resz in reszek):
        return ["alak"]
    hatarok = [("óra", 23), ("perc", 59), ("másodperc", 60)]
    hibak = []
    for (nev, legtobb), resz in zip(hatarok, reszek):
        if int(resz) > legtobb:
            hibak.append(nev)
    return hibak


def teljes_hibak(szoveg):
    return ["alak"]


for proba in ["10:15:00Z", "10:15:00+02:00", "10:15:00", "25:15:00-24:00"]:
    print(proba, teljes_hibak(proba))
```

```python solves=gy-zona
def szamjegyek(szoveg):
    return szoveg != "" and all(jel in "0123456789" for jel in szoveg)


def ketjegyu(szoveg):
    return len(szoveg) == 2 and szamjegyek(szoveg)


def ido_hibak(szoveg):
    egesz, pont, tort = szoveg.partition(".")
    if pont and not szamjegyek(tort):
        return ["alak"]
    reszek = egesz.split(":")
    if len(reszek) != 3 or not all(ketjegyu(resz) for resz in reszek):
        return ["alak"]
    hatarok = [("óra", 23), ("perc", 59), ("másodperc", 60)]
    hibak = []
    for (nev, legtobb), resz in zip(hatarok, reszek):
        if int(resz) > legtobb:
            hibak.append(nev)
    return hibak


def teljes_hibak(szoveg):
    if szoveg[-1:] in ("Z", "z"):
        return ido_hibak(szoveg[:-1])
    ido, eltolas = szoveg[:-6], szoveg[-6:]
    if eltolas[:1] not in ("+", "-"):
        return ["alak"]
    hibak = ido_hibak(ido)
    eltolas_hibai = ido_hibak(eltolas[1:] + ":00")
    if "alak" in hibak or "alak" in eltolas_hibai:
        return ["alak"]
    if eltolas_hibai:
        hibak.append("eltolás")
    return hibak


for proba in ["10:15:00Z", "10:15:00+02:00", "10:15:00", "25:15:00-24:00"]:
    print(proba, teljes_hibak(proba))
```

:::hint for=gy-zona level=1
A `full-time` két részből áll: egy időpontból, amelyet már tudsz ellenőrizni, és egy eltolásból. Az eltolás vagy egyetlen jel, vagy pontosan hat: számold meg a nyelvtanból.
:::

:::hint for=gy-zona level=2
Az eltolás `+` utáni része is `óra:perc`. Mit kellene hozzáfűzni, hogy a meglévő `ido_hibak` ezt is ellenőrizni tudja?
:::

:::solution for=gy-zona
A nyelvtan megmutatja, hol lehet vágni: a `Z` egy jel, a számos eltolás mindig hat, tehát hátulról mindkettő biztosan levehető. Az eltolás órája és perce ugyanaz a két szabály (`time-hour`, `time-minute`), mint az időpontban, ezért `":00"` hozzáfűzésével a régi függvény ezt is ellenőrzi.

Tipikus hibák: a kis `z` elutasítása, pedig az ABNF megengedi; az eltolás nélküli időpont elfogadása, mert „eddig is jó volt”; és az eltolás ellenőrzése a régi függvény lemásolásával. Az utóbbi működik, de két helyen kell majd javítani.

Hasonlítsd össze az első változattal: a kész függvényhez nem nyúltál, csak ráépítettél. Ezt az tette lehetővé, hogy az `ido_hibak` listát ad vissza, és nem maga írja ki a hibát.
:::

## Ellenőrző kérdések

:::check id=k-fejlec objective=o1
Egy leírás fejléce: `rajzol(alak, /, szin="fekete", *, vastag=1)`. Melyik hívás hibás?

- [ ] `rajzol("kör")`
  Jó: a másik kettőnek van alapértéke.
- [ ] `rajzol("kör", "piros")`
  Jó: a `szin` a `*` előtt áll, tehát hely szerint is megadható.
- [x] `rajzol("kör", "piros", 3)`
  A `vastag` a `*` után áll, ezért ki kell írni: `vastag=3`.
:::

:::solution for=k-fejlec
A harmadik.

A `*` utáni argumentumokat csak név szerint lehet megadni. A `/` előtti `alak` viszont csak hely szerint: az `alak="kör"` is hibás volna.
:::

:::check id=k-visszaad objective=o1
Egy leírásban ez áll: *Sort the list in place. Returns None.* Mi lesz a `rendezett` értéke ezután: `rendezett = lista.sort()`?

- [ ] A rendezett lista
  Ezt a `sorted` adná vissza.
- [x] `None`
  A `sort` a listát helyben rendezi, visszatérési értéke nincs.
- [ ] Az eredeti, rendezetlen lista
  A lista rendezett lesz, de nem ez kerül a `rendezett` névhez.
:::

:::solution for=k-visszaad
`None`.

Az *in place* azt jelenti: helyben, magát a listát módosítva. Az ilyen művelet eredményét nem értékadással, hanem a lista nevén éred el.
:::

:::check id=k-kiserlet objective=o2
Egy új függvény a szövegben megkeres egy szót, és visszaadja a helyét. Melyik kísérletből tudsz meg a legtöbbet a leírás elolvasása után?

- [ ] Ugyanazt a hívást háromszor lefuttatom.
  Ugyanazt az eredményt kapod háromszor.
- [ ] Három különböző szöveg, mindegyikben ott a szó.
  Mindhárom a szokásos eset. Jobb, mint az előző, de a kockázatos részt nem vizsgálja.
- [x] Egy szöveg, amelyben nincs benne a szó, és előtte leírom, mit várok.
  A „nem található” esetben térnek el leginkább a függvények: `-1`, `None`, hiba vagy üres eredmény.
:::

:::solution for=k-kiserlet
A „nem található” eset, előre kimondott várakozással.

A szokásos eset is kell, de a programok többnyire a különleges esetekben hibáznak. Ha előre leírod a várt eredményt, a félreértés azonnal látszik.
:::

:::check id=k-strip objective=o2
A leírás szerint a `strip(chars)` argumentuma a levágandó karakterek **halmaza**. Mit ad a `"abba".strip("ab")`?

- [ ] `"ba"`
  Ez akkor volna, ha az argumentum előtag lenne.
- [x] `""`
  Mindkét végéről minden `a` és `b` eltűnik, így semmi sem marad.
- [ ] `"abba"`
  A végein éppen a halmazban lévő betűk állnak.
:::

:::solution for=k-strip
Üres szöveget.

A halmaz sorrendje és ismétlődése nem számít: a `strip("ba")` ugyanezt adná.
:::

:::check id=k-should objective=o3
Egy szabvány szerint *„The file name SHOULD be lowercase.”* A programod kap egy `Kep.png` nevű fájlt. Mi a helyes viselkedés?

- [ ] Visszautasítja, mert megsértette a szabványt.
  Ez MUST esetén volna indokolt.
- [x] Elfogadja, és legfeljebb figyelmeztet.
  A SHOULD ajánlás, amelytől okkal el lehet térni.
- [ ] Megváltoztatja a fájl nevét, hogy megfeleljen.
  A szabvány ezt nem kéri, és a módosítás kárt okozhat.
:::

:::solution for=k-should
Elfogadja, figyelmeztetéssel.

A saját programod **kimeneténél** viszont tartsd be az ajánlást, hacsak nincs jó okod mást tenni.
:::

:::check id=k-nyelvtan objective=o3
Egy nyelvtan szerint `kod = 2ALPHA "-" 1*DIGIT [ "x" ]`, ahol az ALPHA egy latin betű. Melyik felel meg?

- [ ] `AB-`
  Az `1*DIGIT` legalább egy számjegyet kér.
- [x] `AB-7x`
  Két betű, kötőjel, egy számjegy, és az elhagyható `x`.
- [ ] `ABC-12`
  A `2ALPHA` pontosan kettőt jelent.
:::

:::solution for=k-nyelvtan
Az `AB-7x`.

A szám a név előtt pontos darabszám, az `1*` „egy vagy több”, a szögletes zárójel „nulla vagy egy”.
:::

:::check id=k-ellentmond objective=o4
Egy AI-asszisztens szerint a `lista.first()` adja vissza a lista első elemét. Mit teszel?

- [ ] Beírom a programba, az AI ismeri a Pythont.
  Magabiztos válasz is lehet téves; ilyen művelet a listán nincs.
- [x] Megkeresem a lista műveleteit a referenciában, és kipróbálom.
  Fél perc alatt kiderül, hogy nincs ilyen, és hogy a `lista[0]` a megoldás.
- [ ] Elvetem az egészet, AI-tól nem szabad kérdezni.
  Az ötletet lehet használni, csak bizonyíték kell mellé.
:::

:::solution for=k-ellentmond
Ellenőrzöm az elsődleges forrásban, és kipróbálom.

Más nyelvekben létezik ilyen művelet, ezért hihető a válasz. A hihetőség nem bizonyíték.
:::

:::check id=k-valtozat objective=o4
A leírásban ez áll egy függvénynél: *Added in version 3.11.* A programodnak egy 3.9-es Pythont futtató szerveren is működnie kell. Mit jelent ez?

- [ ] Semmit, a leírás csak érdekességként említi.
  A 3.9-es változatban a függvény nem létezik.
- [ ] A szerveren lassabban fog futni.
  Nem lassabban: hibával leáll.
- [x] Ott hibát kapok; más megoldás kell, vagy frissíteni kell a szervert.
  A függvény a 3.11-ben jelent meg.
:::

:::solution for=k-valtozat
A 3.9-es Python nem ismeri.

Ezért kell mindig a **használt** változat leírását olvasni, és nem a legfrissebbét.
:::

:::check id=k-valaszt-kesz objective="o2 o4" kind=choose
Hosszú üzeneteket kell legfeljebb 40 betűs sorokra tördelned, szóhatáron. Ciklussal meg tudnád írni. Mi legyen az első lépésed?

- [ ] Megírom a ciklust: amit én írtam, azt értem
  Lehet, hogy végül ez lesz, de a sorvégi szóközöket és a túl hosszú szavakat is neked kell kitalálnod.
- [ ] Bemásolok egy megoldást egy blogból, és ha az első üzenetre jó, kész
  Egyetlen szokásos eset semmit sem árul el a határokról.
- [x] Megnézem a szövegkezelő modulok listáját, és a jelöltet három kísérlettel kipróbálom
  Pár perc. Ha van kész, a különleges eseteit már mások végiggondolták; ha nincs, akkor is pontosabban tudod, mit kell írnod.
:::

:::solution for=k-valaszt-kesz
Előbb körülnézek, és kísérletezek.

A saját ciklus akkor jobb, ha a készen kapott függvény mást csinál, mint ami neked kell, vagy a gyakorlás a cél. A döntéshez viszont látni kell, mi van a polcon. Itt a `textwrap` modulban keresnéd.
:::

:::check id=k-valaszt-hallgat objective="o2 o3" kind=choose
Egy függvény leírása nem mondja meg, mi történik üres szövegnél. Kipróbáltad: `None` jött vissza. A programodban ez az eset elő fog fordulni. Mit teszel?

- [ ] A `None` eredményre építek, hiszen láttam
  Amit a leírás nem ígér, az a következő változatban megváltozhat.
- [x] Az üres szöveget a hívás előtt, saját feltétellel kezelem
  Így a program nem függ attól, amit senki sem ígért meg.
- [ ] Kihagyom az esetet, mert a leírás sem foglalkozik vele
  Attól még elő fog fordulni, és akkor derül ki, amikor nem vagy ott.
:::

:::solution for=k-valaszt-hallgat
Saját feltétel a hívás előtt.

A kísérlet megmutatta, hogy ez az eset létezik, és ez a fontos. A választ viszont te adod meg rá. Ugyanezt láttad a kijelzős feladatban, ahol a túl hosszú első szónak saját szabály kellett.
:::

## Vizsgafeladat

:::exam id=v-szekreny objective="o3" check=v_szekreny
**Program egy angol leírásból.** Egy uszoda szekrényeinek címkéit ez a rövid előírás szabályozza:

> **Locker Label Format, version 1.2**
> 1. A label MUST have three parts, separated by hyphens: building, floor and number.
> 2. The building MUST be one uppercase letter from A to F.
> 3. The floor MUST be exactly one digit.
> 4. The number MUST be one to three digits. It SHOULD NOT start with a zero.
> 5. A label MAY be followed by a space and a comment. Programs MUST ignore the comment.

Írj egy `minosit(cimke)` függvényt, amely ezek közül az egyiket adja vissza: `"hibás"`, ha egy MUST sérül; `"figyelmeztetés"`, ha csak a SHOULD NOT; különben `"rendben"`. A számjegyek a `0`–`9` jelek.

Írd meg szövegben is: melyik ponthoz milyen próbaesetet választanál, és miért nem elég pontonként egy **jó** címke.
:::

:::solution for=v-szekreny
Az 5. pontot érdemes elöl kezelni, mert a megjegyzésben bármi lehet, kötőjel is.

```python id=ex7 level=3
SZAMJEGY = "0123456789"

def minosit(cimke):
    """A Locker Label Format 1.2 szerint: rendben, figyelmeztetés vagy hibás."""
    torzs, _, _ = cimke.partition(" ")
    reszek = torzs.split("-")
    if len(reszek) != 3:
        return "hibás"
    epulet, emelet, szam = reszek
    if len(epulet) != 1 or epulet not in "ABCDEF":
        return "hibás"
    if len(emelet) != 1 or emelet not in SZAMJEGY:
        return "hibás"
    if not 1 <= len(szam) <= 3 or not all(jel in SZAMJEGY for jel in szam):
        return "hibás"
    if szam.startswith("0"):
        return "figyelmeztetés"
    return "rendben"

for cimke in ["B-2-17", "B-2-017", "b-2-17", "B-12-7", "B-2-", "B-2-17 rossz-zár"]:
    print(cimke, "|", minosit(cimke))
```

```output for=ex7
B-2-17 | rendben
B-2-017 | figyelmeztetés
b-2-17 | hibás
B-12-7 | hibás
B-2- | hibás
B-2-17 rossz-zár | rendben
```

**A szöveges kérdés.** Pontonként legalább egy olyan címke kell, amely **csak azt** a pontot sérti: `B-2` (1), `G-2-17` és `b-2-17` (2), `B-12-7` (3), `B-2-` és `B-2-1234` (4), `B-2-017` a SHOULD NOT miatt, és `B-2-17 rossz-zár` (5). Csupa jó címkével egy olyan program is átmenne, amely mindenre azt feleli: rendben.

**Értékelés.** A megoldás jó, ha a megjegyzés nem befolyásolja az eredményt, az üres rész is hibás, és a nullával kezdődő szám nem hibás, csak figyelmeztetés. A szöveges válasz akkor teljes, ha a határokat is megnevezi: egy és három számjegy még jó, a nulla és a négy már nem.
:::

:::explain for=ex7
- L1: Csak ezt a tíz jelet fogadjuk el számjegynek.
- L3-4: A leírás pontos változata bekerült a docstringbe: később ez alapján lehet összevetni a kettőt.
- L5: 5. pont: az első szóköz utáni rész nem számít. A két aláhúzás azt jelzi, hogy arra a két értékre nincs szükség.
- L6-9: 1. pont: kötőjelek mentén pontosan három rész kell. Ha megvannak, beszédes nevet kapnak.
- L10-11: 2. pont. A hossz vizsgálata azért kell, mert az üres szöveg és az `"AB"` is „benne van” az `"ABCDEF"` szövegben. Aki egy MUST mondatot megsért, annak a válasza `"hibás"`.
- L12-13: 3. pont: az emelet egy darab számjegy. Ez is MUST.
- L14-15: A 4. pont első mondata: hossz és jelek, szintén MUST.
- L16-17: A 4. pont második mondata csak ajánlás (SHOULD NOT), ezért itt más a válasz: a címke használható, de szólunk miatta.
- L18: Minden szabálynak megfelel.
- L20-21: Hat próba, mindegyik más okból érdekes. A `|` a kiírásban elválasztja a címkét a minősítéstől, mert az egyik címkében szóköz is van.
:::

## A saját programod

:::project id=pj-felfedezes builds_on="P7 D1" check=pj_felfedezes place=folder
**Felfedezőnapló.** Válassz a Python szabványos könyvtárából egy függvényt vagy modult, amelyet **még nem tanultunk**, és ami valamelyik saját programodban hasznos lehetne. Tanuld meg használni, kizárólag a hivatalos leírásból. Ötletek: `str.translate`, `itertools.pairwise`, `calendar`, `fractions`, `textwrap.wrap`, `random.choices`.

A projektmappában két fájl legyen:

- **`kiserlet.py`**: legalább négy kísérlet. Mindegyik egy sort ír ki, amelyben szerepel a `várt:` és a `kapott:` szó is, például `üres lista | várt: [] | kapott: []`. A várt értéket te írd be, futtatás **előtt**.
- **`jegyzet.md`**: négy cím alatt `## Forrás` (a pontos link a docs.python.org oldalon), `## Szignatúra` (a fejléc, és hogy mit jelentenek a részei), `## Mire jó` (saját szavaiddal), `## Ami meglepett`.

**Amit te döntesz el:** mit választasz, és melyik négy eset árul el róla a legtöbbet. Ha minden kísérleted a várt eredményt adta, keress egy nehezebbet.
:::

:::hint for=pj-felfedezes level=1
A könyvtári referencia tartalomjegyzékében a modulok téma szerint vannak rendezve. Nézz bele kettőbe-háromba, és azt válaszd, amelyiknek a leírását két perc alatt nagyjából megérted.
:::

:::hint for=pj-felfedezes level=2
Négy jó esettípus: szokásos, üres bemenet, „nincs találat” vagy szélső érték, és egy olyan hívás, amelyről a leírás alapján nem voltál biztos. Egy sor így készülhet: `print("üres | várt: [] | kapott:", list(pairwise([])))`.
:::

:::solution for=pj-felfedezes
Nincs egyetlen jó megoldás. Egy lehetséges napló az `itertools.pairwise` függvényről: a leírás szerint a szomszédos elemekből készít párokat. A négy kísérlet: `[1, 2, 3]`, üres lista, egyetlen elem, és egy szöveg. A meglepetés: egyetlen elemnél nincs pár, és nem hiba.

A napló haszna később jelenik meg: fél év múlva nem az egész leírást kell újraolvasnod, csak a saját öt mondatodat. Ha a „várt” és a „kapott” eltért, azt **ne javítsd ki** utólag. Az eltérés a legértékesebb sor az egészben.
:::

:::summary
- A dokumentáció több könyv: bevezető, útmutató, referencia. Előbb a kérdésedet nevezd meg, aztán nyiss ki egyet.
- A szignatúrából kiolvasható, mi kötelező, mi az alapérték, és mit kell név szerint megadni (`*` után).
- Ha a függvény nevét sem tudod: mondd ki, miből mi legyen, keresd meg, minek a művelete, és olvasd el a jelöltek első mondatát.
- Leírás és kísérlet együtt: előbb mondd ki, mit vársz, és próbáld ki a különleges eseteket is.
- Amire a program épül, azt az elsődleges forrásban nézd meg, a használt változathoz tartozó leírásban.
- Szabványból követelménylista lesz, a listából ellenőrzések. MUST: hiba, SHOULD: figyelmeztetés, MAY: el kell fogadni.
- Következik a [14. fejezet](chapter:I5a): az angol leírások visszatérő szavai és mondatai.
:::
