---
id: F7
title: "Önálló tanulás: dokumentáció, szabványok, RFC-k olvasása"
title_en: "Learning on your own: reading documentation, standards and RFCs"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Egy függvény hivatalos leírásából megmondod, mit vár, mi az alapértelmezés, és melyik hívás lesz hibás.", competency: self-directed-learning}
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

**Mire használjuk?** Ha elakadsz, előbb nevezd meg, melyik kérdésed van. „Hogyan kezdjek hozzá?” esetén a referencia elriaszt. „Mi történik, ha üres a szöveg?” esetén a bevezető nem segít.

**Mire figyelj?** A referenciát nem elejétől végéig olvassuk. Megkeresed a függvényt, és négy dolgot nézel meg: a fejlécét, mit ad vissza, mit csinál különleges esetben, és melyik változattól létezik. A Python referenciája modulonként halad; a modulok téma szerint állnak. A szövegkezelők között van például a `textwrap`, amely hosszú szövegeket tördel és rövidít. Később a leírásából kell majd megtanulnod.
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
- L4: Név nélkül hibás. Az üzenet azt mondja: hely szerint egyetlen argumentumot vár, de kettőt kapott.
:::

:::claim id=c-kulcsszo
A `sorted` két elhagyható argumentumát csak név szerint lehet megadni.
:::

:::concept id=fo-szignatura covers="bi:help bi:divmod" title="Szignatúra: a fejléc olvasása"
**Milyen problémát old meg?** Egy függvényt meghívni csak akkor tudsz, ha tudod, mit vár, milyen sorrendben, és mi hagyható el. Ezt egyetlen sorban, félreérthetetlenül kell leírni.

**Hogyan működik?** Balról jobbra olvasod. Az egyenlőségjel nélküli nevek kötelezők. Az egyenlőségjelesek elhagyhatók. A `*` utániakat ki kell írni névvel: az ilyen [[kulcsszavas argumentum]] azért jó, mert a hívásnál is látszik, mit jelent. A `sorted(pontok, True)` olvasójának fogalma sem volna, mire vonatkozik a `True`.

**Mire használjuk?** Ez az első, amit megnézel egy új függvénynél. A `help(divmod)` a gépeden lévő változat leírását írja ki, a weboldal ugyanezt példákkal.

**Mire figyelj?** A fejléc azt mondja meg, **hogyan** hívd, azt nem, hogy **mit** csinál. A `Return …` kezdetű mondatot mindig olvasd el: abból derül ki, hogy új értéket kapsz-e, vagy a függvény a kapott listát alakítja át, és `None` jön vissza.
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

Az ilyen hiba azért veszélyes, mert a legtöbb címnél **jó** az eredmény: a `www.python.org` hibátlanul átmegy. Csak a `w` betűvel kezdődőnél romlik el.

:::claim id=c-lstrip
Az `lstrip` argumentuma nem előtag, hanem a levágandó karakterek halmaza.
:::

:::concept id=fo-kiserlet covers="meth:lstrip meth:rstrip meth:removeprefix meth:removesuffix meth:partition meth:rpartition meth:zfill" title="Kísérlet a leírás mellé"
**Milyen problémát old meg?** Az olvasás után **azt hiszed**, hogy érted. A saját programodban viszont nem a hit számít, hanem az, hogy a függvény mit csinál a te eseteidben.

**Hogyan működik?** Egy [[kísérlet]] három részből áll: mit vársz, mit futtatsz, mit kaptál. A várakozást **előbb** kell kimondani, különben utólag bármilyen eredményt természetesnek látsz. Három esetet mindig érdemes kipróbálni: egy szokásosat, egy üreset, és azt, amikor nem található, amit keresel.

**Mire használjuk?** Minden új függvénynél, még mielőtt a programodba kerül. Külön fájlban vagy a `python -c` paranccsal, hogy csak egy dolgot vizsgálj egyszerre.

**Mire figyelj?** A kísérlet csak arra az esetre felel, amelyet kipróbáltál. A leírás minden esetre vonatkozik, de félreérthető. A kettő **együtt** ad biztos tudást.
:::

:::worked id=mo-partition
**A feladat** Beállításfájlok sorait kell kettévágni névre és értékre: `nyelv: hu`. Az érték maga is tartalmazhat kettőspontot, például `cim: http://gep:8080`. Olyan sor is van, amelyben nincs kettőspont.

**Terv** (1) Megnevezem, mi kell: vágás az **első** kettőspontnál. (2) Megnézem, elég-e, amit ismerek: a `split(":")` minden kettőspontnál vág. (3) A szövegek műveleteinek listájában végigfutom a neveket; a *partition* felosztást jelent. (4) Elolvasom a leírását. (5) Három kísérlet: szokásos, több kettőspont, nincs kettőspont. (6) Csak ezután írom meg a függvényt.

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

## Kinek higgyek?

Ha beírsz egy kérdést a keresőbe, blogbejegyzést, fórumválaszt, videót és ma már AI-választ is kapsz. Ezek hasznosak lehetnek, de nem egyenrangúak.

:::concept id=fo-forras title="Elsődleges forrás és változat"
**Milyen problémát old meg?** Két leírás ellentmond egymásnak. Mindkettő magabiztos. Melyik szerint írd meg a programot?

**Hogyan működik?** Az [[elsődleges forrás]] az, amelyet a dolog készítője ír és tart karban: a Python dokumentációja, egy eszköz kézikönyve, egy szabvány szövege. Minden más ennek a magyarázata, és az eredeti változását nem feltétlenül követi. A második szempont a **változat**: a leírás arról a kiadásról szól-e, amelyet te használsz. A Python-oldalak bal felső sarkában kiválasztható a verzió, a függvényeknél pedig ott áll: *Added in version 3.9*, vagyis korábbi Pythonban nincs ilyen.

**Mire használjuk?** Magyarázatért nyugodtan olvass blogot, kérdezz fórumot vagy AI-t. Amire viszont a program épül, azt az elsődleges forrásban nézd meg: az ötlet jöhet bárhonnan, a bizonyíték onnan.

**Mire figyelj?** Az elsődleges forrás is tévedhet, és a program is eltérhet tőle. Ezért kell mellé kísérlet. Amire nincs leírás, csak megfigyelésed, arra ne építs: a következő kiadásban megváltozhat.
:::

```python id=ex5 level=2
FORRASOK = [
    ("blogbejegyzés", "másodlagos", (3, 6)),
    ("fórumválasz", "másodlagos", (3, 12)),
    ("hivatalos leírás", "elsődleges", (3, 8)),
    ("hivatalos leírás", "elsődleges", (3, 12)),
]

def rangsor(forrasok, verzio):
    """A legjobb forrás elöl: előbb az elsődleges, azon belül a pontos változat."""
    return sorted(forrasok, key=lambda f: (f[1] != "elsődleges", f[2] != verzio))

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
- L10: A rendezés kulcsa egy pár: elsődleges-e, és a mi változatunkról szól-e. A `False` kisebb, mint a `True`, ezért ami **megfelel**, az kerül előre.
- L12-13: A 3.12-es változathoz keresünk, és a pontos változatú hivatalos leírás lesz az első.
:::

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
    return [nev for nev, ettol in fuggvenyek.items() if ettol > verzio]


print(hianyzik({"removeprefix": (3, 9), "zfill": (2, 2)}, (3, 8)))
```

:::hint for=pb-azota level=1
Egy függvény akkor hiányzik, ha a megjelenése **későbbi**, mint a mi változatunk. Mi legyen, ha pontosan egyenlő?
:::

:::solution for=pb-azota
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

**Mire használjuk?** Olvasás közben minden ilyen mondatból egy [[követelmény]] lesz, és minden követelményből egy ellenőrzés. A MUST megsértése hiba, a SHOULD megsértése figyelmeztetés, a MAY pedig egy olyan eset, amelyet a programnak el kell fogadnia.

**Mire figyelj?** Ezeket a szavakat csak akkor kell így érteni, ha a dokumentum ezt kimondja, és nagybetűvel írja őket. A saját leírásaidban is használhatod őket, de akkor következetesen.
:::

:::claim id=c-must
Az RFC 2119 szerint a MUST a leírás feltétlen követelményét jelöli.
:::

:::claim id=c-should
A SHOULD ajánlás: különleges körülmények között lehet érvényes ok arra, hogy valaki eltérjen tőle.
:::

A szabványok az alakot gyakran nem mondatokkal, hanem **nyelvtannal** írják le. Ez az RFC 3339-ben a dátum:

> date-fullyear = 4DIGIT
> date-month = 2DIGIT ; 01-12
> date-mday = 2DIGIT ; 01-28, 01-29, 01-30, 01-31 based on month/year
> full-date = date-fullyear "-" date-month "-" date-mday

:::concept id=fo-nyelvtan title="Nyelvtan olvasása"
**Milyen problémát old meg?** „Az évszám, a hónap és a nap kötőjellel elválasztva”: jó így a `2027-3-5`? A mondatból nem derül ki. Egy [[nyelvtan]] minden ilyen kérdést eldönt.

**Hogyan működik?** Minden sor egy nevet határoz meg: bal oldalon a név, jobb oldalon az, miből áll. A `4DIGIT` pontosan négy számjegy. Az idézőjelben álló jelet szó szerint kell leírni. A `;` utáni rész megjegyzés. A `/` választást jelent, a szögletes zárójel elhagyható részt, az `1*DIGIT` egy vagy több számjegyet.

**Mire használjuk?** Bemenetek ellenőrzésére és próbaesetek gyűjtésére. Alulról felfelé érdemes olvasni: előbb a legkisebb részeket, aztán azt, hogyan állnak össze.

**Mire figyelj?** A nyelvtan az **alakot** írja le, az értelmet nem mindig. A `2027-02-31` minden részének jó az alakja, mégsem létező nap. Ezért áll a sor mellett a megjegyzés, és ezért van a szabványban külön fejezet a megkötésekről.
:::

Alakítsuk át követelménylistává, és írjuk meg:

| # | Követelmény | Honnan? |
| --- | --- | --- |
| 1 | három rész, kötőjellel elválasztva | full-date |
| 2 | 4, 2 és 2 jel hosszú részek | 4DIGIT, 2DIGIT |
| 3 | minden jel `0` és `9` közötti számjegy | DIGIT |
| 4 | a hónap 1 és 12 közötti | megjegyzés |
| 5 | a nap a hónapnak megfelelő, szökőévvel | megjegyzés, 5.7. szakasz |

```python id=ex6 level=3
def szokoev(ev):
    return ev % 4 == 0 and (ev % 100 != 0 or ev % 400 == 0)

def datum_hiba(szoveg):
    """Az első megsértett követelmény, vagy None (RFC 3339, full-date)."""
    reszek = szoveg.split("-")
    if len(reszek) != 3:
        return "1: három rész kell"
    if [len(resz) for resz in reszek] != [4, 2, 2]:
        return "2: rossz hosszúságú rész"
    if not all(jel in "0123456789" for resz in reszek for jel in resz):
        return "3: nem számjegy"
    ev, honap, nap = [int(resz) for resz in reszek]
    if not 1 <= honap <= 12:
        return "4: nincs ilyen hónap"
    napok = [31, 29 if szokoev(ev) else 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]
    if not 1 <= nap <= napok[honap - 1]:
        return "5: nincs ilyen nap"
    return None

for proba in ["2027-03-05", "2027-3-5", "2027/03/05", "2027-13-05", "2027-02-29", "2028-02-29", "1900-02-29"]:
    print(proba, datum_hiba(proba))
```

```output for=ex6
2027-03-05 None
2027-3-5 2: rossz hosszúságú rész
2027/03/05 1: három rész kell
2027-13-05 4: nincs ilyen hónap
2027-02-29 5: nincs ilyen nap
2028-02-29 None
1900-02-29 5: nincs ilyen nap
```

:::explain for=ex6
- L1-2: A szökőév külön szabály, ezért külön függvény. Néggyel osztható, de a százasok közül csak a 400-zal oszthatók. Ez az RFC meghatározása is.
- L4-5: A függvény az első megsértett követelményt adja vissza, és a leírása megnevezi, melyik szabályt ellenőrzi.
- L6-8: Az első követelmény szerint a szövegnek három részre kell esnie. Az üzenet sorszáma visszavezet a táblázathoz.
- L9-10: A második követelmény a részek pontos hossza. A `2027-3-5` itt bukik el.
- L11-12: A harmadik: minden jel a tíz ASCII-számjegy egyike. Az `isdecimal` más írások számjegyeit is elfogadná, ezért itt nem elég.
- L13: Innentől a részek biztosan számmá alakíthatók. Ezért kellett a jeleket előbb ellenőrizni.
- L14-15: A negyedik követelmény a hónap határai.
- L16-18: Az ötödik a napé, és ez az évtől is függ, mert a február hossza változik. A lista 0-tól számoz, a hónapok 1-től, ezért kell a `- 1`.
- L19: Ide csak akkor jut el a program, ha egyik követelmény sem sérült.
- L21-22: Hét próba: egy jó, és minden szabályhoz legalább egy. A `None` azt jelenti, nincs hiba. 1900 nem szökőév, 2028 igen.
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
def jo_alak(szoveg):
    torzs = szoveg.removesuffix("!")
    ora, jel, perc = torzs.partition(":")
    return jel == ":" and all(len(r) == 2 and all(j in "0123456789" for j in r) for r in [ora, perc])


for proba in ["06:30", "06:30!", "6:30", "06:30!!"]:
    print(proba, jo_alak(proba))
```

:::hint for=pb-nyelvtan level=1
A szögletes zárójel elhagyható részt jelöl, legfeljebb egyszer. Vedd le előbb a felkiáltójelet, ha van (`removesuffix`), és utána csak a fennmaradó részt vizsgáld.
:::

:::solution for=pb-nyelvtan
A `removesuffix` legfeljebb **egy** felkiáltójelet vesz le, ezért a `06:30!!` helyesen bukik el.

Az `rstrip("!")` mindkettőt levágná, és átengedné.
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

A leírás, amelyre szükséged lesz:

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

:::hint for=gy-fajlnev level=1
Az egyik különbség: az **utolsó** előfordulásnál vág. A másik a „nem található” eset: itt a teljes szöveg a tuple **végére** kerül, nem az elejére.
:::

:::hint for=gy-fajlnev level=2
A `"README"` és a `".gitignore"` esetében is üres a tuple első eleme. Mindkettőnél a teljes fájlnév a jó név, üres kiterjesztéssel, tehát egyetlen feltétel elég.
:::

:::solution for=gy-fajlnev
Az első rész akkor üres, ha nincs pont, vagy ha az egyetlen pont a név elején van. Mindkét esetben ugyanaz a válasz.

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

Ezt a modult még nem használtuk, és a feladat szándékosan nem magyarázza el. Nyisd meg a [leírását](https://docs.python.org/3.12/library/textwrap.html#textwrap.shorten), kísérletezz vele, és írj egy `kijelzo(szoveg, szelesseg)` függvényt:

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


def ido_hibak(szoveg):
    egesz, pont, tort = szoveg.partition(".")
    if pont and not szamjegyek(tort):
        return ["alak"]
    reszek = egesz.split(":")
    if len(reszek) != 3 or not all(len(resz) == 2 and szamjegyek(resz) for resz in reszek):
        return ["alak"]
    hatarok = [("óra", 23), ("perc", 59), ("másodperc", 60)]
    return [nev for (nev, legtobb), resz in zip(hatarok, reszek) if int(resz) > legtobb]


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
- Leírás és kísérlet együtt: előbb mondd ki, mit vársz, és próbáld ki a különleges eseteket is.
- Amire a program épül, azt az elsődleges forrásban nézd meg, a használt változathoz tartozó leírásban.
- Szabványból követelménylista lesz, a listából ellenőrzések. MUST: hiba, SHOULD: figyelmeztetés, MAY: el kell fogadni.
- Következik a [14. fejezet](chapter:I5a): az angol leírások visszatérő szavai és mondatai.
:::
