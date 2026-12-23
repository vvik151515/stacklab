---
id: M1
title: "Az első nyelvi modell: a következő szó megszámolva"
title_en: "A first language model: counting the next word"
standard: 2
status: complete
objectives:
  - {id: o1, text: "Egy szöveget egységes darabokra (tokenekre) bontasz, és megmondod, hogyan befolyásolja ez, mit tanul meg a modell.", competency: llm-fundamentals}
  - {id: o2, text: "Megszámolod, melyik szó után melyik következik, és a darabszámokból esélyt számolsz.", competency: llm-fundamentals}
  - {id: o3, text: "A gyakoriságok arányában, megismételhetően sorsolsz, és megmondod, mikor jobb ennél a leggyakoribb választása.", competency: llm-fundamentals}
  - {id: o4, text: "Elmagyarázod, miért írhat egy modell folyékony, mégis hamis mondatot, és programmal eldöntöd, szerepelt-e egy mondat a forrásban.", competency: llm-fundamentals}
  - {id: o5, text: "Hosszabb környezettel jósolsz, és félretett szövegen megméred, segített-e.", competency: llm-fundamentals}
terms: [nyelvi modell, token, tokenizálás, tanítószöveg, szópármodell, esély, mohó választás, súlyozott sorsolás, hallucináció, környezet, félretett szöveg, túltanulás]
exempt: {}
---

# Az első nyelvi modell: a következő szó megszámolva

Írj a telefonodon annyit, hogy „Holnap”, és a billentyűzet fölött megjelenik három javaslat: „reggel”, „délután”, „megyek”. A telefon nem tudja, mit tervezel. Annyit tud, hogy ezek a szavak szoktak ilyenkor következni.

Ebben a fejezetben megírod ugyanezt. A programod elolvas néhány mondatot, megszámolja, melyik szó után mi következett, és ebből új mondatokat ír. Nem kell hozzá letölteni semmit: egy szótár, egy ciklus és egy kis véletlen elég, és ezeket már ismered.

A nagy csevegőprogramok mögött sokkal bonyolultabb számítás van, de a külső ciklusuk ugyanez: megbecsülik, mi jöhet a következő helyre, választanak egyet, és kezdik elölről. Ezért látod majd a saját, átlátható programodon azt is, ami ott rejtélyesnek tűnik: hogyan lehet egy mondat hibátlan magyarsággal megírva, és közben hamis.

:::prereq chapter=P7
A [7. fejezetből](chapter:P7) ezekre lesz szükség:

- A szótár kulcshoz értéket rendel; az érték lehet egy másik szótár is.
- Számlálás: `d[k] = d.get(k, 0) + 1`.
- A `d.setdefault(k, {})` visszaadja a `k` kulcs értékét, és ha még nincs ilyen kulcs, előbb felveszi üres szótárral.
- Kulcs csak hashelhető érték lehet: szöveg, szám, vagy olyan tuple, amelynek az elemei is ilyenek. Lista nem.
:::

:::prereq chapter=F3
A [10. fejezetből](chapter:F3) ez kell:

- A gép két szöveget csak akkor lát azonosnak, ha minden kódpontjuk megegyezik. A `Leállt` és a `leállt`, vagy a `leállt` és a `leállt.` neki két különböző szöveg.
- Összehasonlítás előtt ezért egységes alakra hozzuk őket, például `lower()` segítségével.

Korábbról: `split`, `join`, `zip`, `max` a `key` argumentummal, valamint a `random` modul és a mag (`seed`) az [5. fejezetből](chapter:P5).
:::

## Mi jön a következő helyre?

Fejezd be ezt a mondatot, mielőtt továbbolvasol: *„A mentés hibával …”*

Valószínűleg „leállt” vagy „fejeződött be” jutott eszedbe, és biztosan nem „banán”. Nem néztél utána semmilyen mentésnek. Sok ilyen mondatot láttál már, és tudod, mi szokott következni.

Pontosan ezt csinálja a [[nyelvi modell]]: egy megkezdett szöveghez megmondja, **mi következhet, és mekkora eséllyel**. A kimenete tehát nem egy szó, hanem egy lista: `leállt` 70%, `fejeződött` 20%, minden más együtt 10%. Hogy ebből mi kerül a képernyőre, az már egy következő lépés, a választás.

:::figure id=f-kor src=kor.svg alt="Négy lépésből álló kör. Egy: az eddigi szöveg, a mentés hibával. Kettő: a modell megadja a folytatások esélyét, leállt 70 százalék, fejeződött 20, egyéb 10. Három: a program választ egyet, leállt. Négy: a választott darab a szöveg végére kerül. Innen nyíl vissza az első lépéshez, amíg a mondat véget nem ér."
A szövegírás köre. A modell munkája csak a második lépés; a többit egy közönséges program végzi. A százalékok itt kitalált értékek.
:::

:::concept id=fo-modell title="Nyelvi modell"
**Milyen problémát old meg?** Szabályokkal reménytelen leírni, milyen mondatok fordulnak elő egy nyelvben: túl sok a szó, a ragozás és a kivétel. Példákból viszont meg lehet becsülni, mi mi után szokott jönni.

**Hogyan működik?** Két szakasza van. A **tanítás** során a program végigolvassa a [[tanítószöveg|tanítószöveget]], és kigyűjt belőle valamilyen számokat; nálunk ez a szópárok darabszáma lesz. A **használat** során ezekből a számokból kiszámolja, mi következhet. Új szöveget ilyenkor már nem tanul meg.

**Mire használjuk?** Billentyűzet-javaslatokra, beszédfelismerésre, fordításra, csevegésre, kódkiegészítésre. Ugyanez a gondolat szöveg nélkül is működik: naplóesemények szokatlan sorrendjét is meg lehet vele találni.

**Mire figyelj?** A modell azt becsüli, mi **szokott** következni, és nem azt, mi **igaz**. Amit nem látott, arról semmit sem tud, de ezt magától nem jelzi.
:::

:::claim id=c-lm
A nyelvi modell annak a valószínűségét becsüli, hogy egy token vagy tokensorozat előfordul egy hosszabb tokensorozaton belül.
:::

## A szöveg darabokra bontása

Mielőtt szavakat számolnánk, el kell dönteni, mi számít egy szónak. A `split` kézenfekvőnek látszik, de nézd meg a végét:

```python id=ex1 level=1
mondat = "A mentés hibával leállt."
print(mondat.split())
print("leállt" in mondat.split())
print("a" in mondat.split())
```

```output for=ex1
['A', 'mentés', 'hibával', 'leállt.']
False
False
```

:::explain for=ex1
- L1: Egy naplóbejegyzés, ponttal a végén.
- L2: A `split` csak a szóközöknél vág. A pont a szóhoz ragadt.
- L3: A program szerint a `leállt` nem szerepel a mondatban, mert ott `leállt.` van.
- L4: A mondatkezdő `A` sem ugyanaz, mint az `a`.
:::

Ha így számolnánk, a `leállt`, a `Leállt` és a `leállt.` három külön szó volna, három külön számlálóval. Kevés adatból ez különösen fáj: ami együtt háromszor fordult elő, az külön-külön egyszer. Ezért előbb rendet teszünk. Írj be más mondatokat is:

```python id=ex2 level=1 vary="mondat:Kész? Igen! Elindult.|A mentés hibával leállt.|Jaj!!!|Indul 8.5 perc múlva"
mondat = "Kész? Igen! Elindult."

def darabol(mondat):
    """Kisbetűs szavak; az írásjelek külön darabok."""
    mondat = mondat.lower()
    for jel in ".,!?":
        mondat = mondat.replace(jel, f" {jel} ")
    return mondat.split()

print(darabol(mondat))
print(len(darabol(mondat)), "darab")
```

```output for=ex2
['kész', '?', 'igen', '!', 'elindult', '.']
6 darab
```

:::explain for=ex2
- L3: A bontás külön függvény, mert tanításkor és használatkor is **ugyanígy** kell bontani.
- L5: A kis- és nagybetű különbsége eltűnik: az „Igen” és az „igen” ugyanaz a szó lesz.
- L6-7: Mind a négy írásjel két oldalára szóköz kerül, így elválik a szótól.
- L8: A `split` több egymás utáni szóközt is egynek vesz, ezért a fölösleges szóköz nem okoz üres darabot.
- L10-11: Az írásjelek is önálló darabok, tehát a darabszám nagyobb, mint a szavak száma.
:::

Egy ilyen darab neve [[token]], a bontásé [[tokenizálás]]. Az írásjeleket szándékosan tartottuk meg: a pontból tanulja meg a modell, **hol szokott véget érni egy mondat**. A `lower` viszont információt dob el. A modellünk soha nem fog nagybetűt írni, mert soha nem látott olyat.

:::exercise id=pb-szeletel objective=o1 kind=predict ladder=try check=pb_szeletel
**Bonts fejben.** A fenti `darabol` függvényt hívjuk. Írd be, mit ad vissza a három kifejezés.
:::

```python starter=pb-szeletel
# len(darabol("Elég. Elég!"))
hossz = 0

# darabol("Nyitva? Zárva!")[2]
harmadik = "?"

# "zárva" in darabol("ZÁRVA!")
benne = None
```

```python solves=pb-szeletel
hossz = 4
harmadik = "zárva"
benne = True
```

:::hint for=pb-szeletel level=1
Írd fel papírra a darabokat egymás mellé. Az írásjel is külön darab, a sorszámozás pedig nullától indul.
:::

:::solution for=pb-szeletel
4, `"zárva"` és `True`.

Az első mondat darabjai: `elég`, `.`, `elég`, `!`. A másodiké: `nyitva`, `?`, `zárva`, `!`, ebből a 2-es indexű a harmadik. A harmadik kérdésnél a kisbetűsítés és a felkiáltójel leválasztása együtt teszi a választ igazzá.
:::

:::concept id=fo-token title="Token és tokenizálás"
**Milyen problémát old meg?** A számláláshoz egységek kellenek. Ha minden írásváltozat külön egység, az adat szétforgácsolódik; ha túl sokat mosunk össze, elvész, ami számított volna.

**Hogyan működik?** Egy rögzített szabály a szöveget darabok listájává alakítja. Nálunk a darab egy kisbetűs szó vagy egy írásjel. Lehetne egyetlen karakter is, vagy egy szó része.

**Miről ismered fel?** A program szerint két ugyanolyan szó különbözik, vagy egy biztosan ismert szóra azt mondja, hogy sosem látta. Ilyenkor írasd ki a darabokat mindkét oldalon, és hasonlítsd össze őket.

**Mire figyelj?** Tanításkor és használatkor ugyanazt a bontást alkalmazd. Ha a modell kisbetűs szavakat számolt, és te `Mentés` után kérdezed, azt fogja mondani, hogy ilyet még nem látott.
:::

:::claim id=c-token
A token lehet egy szó, egy szórész vagy akár egyetlen karakter; a mai nyelvi modellek többsége szórészekre bont.
:::

:::exercise id=pb-darabol objective="o1" kind=debug ladder=try check=pb_darabol
**A lemaradt kettőspont.** A naplóban `Figyelem: a lemez 95%-on áll.` alakú sorok is vannak. A bontó a `figyelem:` darabot adja, ezért ez külön szónak számít. Egészítsd ki úgy a függvényt, hogy a kettőspont és a pontosvessző is önálló darab legyen. A százalékjelhez és a kötőjelhez ne nyúlj.
:::

```python starter=pb-darabol
def darabol(mondat):
    mondat = mondat.lower()
    for jel in ".,!?":
        mondat = mondat.replace(jel, f" {jel} ")
    return mondat.split()


print(darabol("Figyelem: a lemez 95%-on áll."))
```

```python solves=pb-darabol
def darabol(mondat):
    mondat = mondat.lower()
    for jel in ".,!?:;":
        mondat = mondat.replace(jel, f" {jel} ")
    return mondat.split()


print(darabol("Figyelem: a lemez 95%-on áll."))
```

:::hint for=pb-darabol level=1
A ciklus egy szöveg karakterein megy végig, és mindegyik köré szóközt tesz. Hol van felsorolva, melyik karakterekről van szó?
:::

:::solution for=pb-darabol
A ciklus szövege `".,!?:;"` lesz; más nem változik.

Gondolj bele, mi történne a `8.5` számmal: `8`, `.`, `5` lesz belőle. A mi szövegeinkben ilyen nincs, de egy valódi naplónál ez már döntés kérdése. A bontás szabálya mindig a szövegtől függ.
:::

:::exercise id=pb-ketszer objective=o1 kind=debug ladder=try recalls="F3.o4" check=pb_ketszer
**Kétszer ugyanaz a szó?** Két gép naplóját tanítószöveggé másolták össze, és megszámolták, melyik darab hányszor fordul elő. A kiírt szótárban a `mentés` **kétszer** szerepel, pedig egy szótárban egy kulcs csak egyszer lehet. Mielőtt a kódhoz nyúlsz, találd ki, hogyan lehetséges ez, és igazold egy kiírással. Aztán javítsd ki a programot, hogy a két gép szavai együtt számítsanak.
:::

```python starter=pb-ketszer
NAPLO = ["mentés kész", "mente\u0301s kész", "mentés leállt", "me\u0301lyalva\u0301s kész"]


def szamol(mondatok):
    """Melyik darab hányszor fordul elő."""
    darabszam = {}
    for mondat in mondatok:
        for darab in mondat.lower().split():
            darabszam[darab] = darabszam.get(darab, 0) + 1
    return darabszam


print(szamol(NAPLO))
```

```python solves=pb-ketszer
import unicodedata

NAPLO = ["mentés kész", "mente\u0301s kész", "mentés leállt", "me\u0301lyalva\u0301s kész"]


def szamol(mondatok):
    """Melyik darab hányszor fordul elő."""
    darabszam = {}
    for mondat in mondatok:
        egyseges = unicodedata.normalize("NFC", mondat)
        for darab in egyseges.lower().split():
            darabszam[darab] = darabszam.get(darab, 0) + 1
    return darabszam


print(szamol(NAPLO))
```

:::hint for=pb-ketszer level=1
A képernyő azt mutatja, hogyan **látszik** a szó, a szótár viszont azt hasonlítja, miből **áll**. Írasd ki a két kulcs hosszát, vagy az egész szótárat az `ascii` függvénnyel. Ha a jelenség neve nem jut eszedbe, a [10. fejezet](chapter:F3) egyik szakasza éppen erről szól.
:::

:::solution for=pb-ketszer
Az egyik gép bontott ékezettel írta a szót: ott az `é` két kódpont, egy `e` és egy kombináló jel. A két kulcs hossza 6 és 7, tehát valóban különböznek.

A javítás helye a bontás **előtt** van, mert onnan minden további lépés már egységes szöveget kap. A modellnél ez nem szépséghiba. Ha a `mentés` két külön szó, a folytatásai is két sorba kerülnek, és mindkét sorban kevesebb az adat.
:::

## A szópárok megszámolása

A legegyszerűbb feltevés: a következő darab csak **az előző darabtól** függ. Ehhez a szomszédos párokat kell összegyűjteni. Egy lista és ugyanaz a lista egy hellyel eltolva, a `zip` függvénnyel összefogva, éppen ezt adja:

```python id=ex3 level=1
darabok = ["<", "a", "mentés", "hibával", "leállt", "."]
print(darabok[1:])
for elozo, kovetkezo in zip(darabok, darabok[1:]):
    print(elozo, "->", kovetkezo)
```

```output for=ex3
['a', 'mentés', 'hibával', 'leállt', '.']
< -> a
a -> mentés
mentés -> hibával
hibával -> leállt
leállt -> .
```

:::explain for=ex3
- L1: Egy mondat darabjai. Az elejére egy `<` jelet tettünk: ez a **kezdőjel**.
- L2: Ugyanaz a lista az első elem nélkül.
- L3: A `zip` az elsőt a másodikkal, a másodikat a harmadikkal párosítja, és megáll, amikor a rövidebb lista elfogy.
- L4: Hat darabból öt pár lesz. Az első pár azt mondja meg, mivel **kezdődhet** egy mondat; ezért kellett a kezdőjel.
:::

Hogyan tároljuk, melyik pár hányszor fordult elő? Az első ötlet egy szótár, amelyben a pár a kulcs, és a darabszám az érték. Három rövid mondattal:

```python id=ex15 level=1
mondatok = [["<", "a", "lift", "jár", "."], ["<", "a", "lift", "áll", "."], ["<", "a", "lépcső", "áll", "."]]
parok = {}
for darabok in mondatok:
    for par in zip(darabok, darabok[1:]):
        parok[par] = parok.get(par, 0) + 1
print(parok[("a", "lift")])

for par, hanyszor in parok.items():
    if par[0] == "lift":
        print("lift ->", par[1], hanyszor)
```

```output for=ex15
2
lift -> jár 1
lift -> áll 1
```

:::explain for=ex15
- L1: Három mondat, már felbontva: a lista elemei is listák.
- L3-5: A külső ciklus mondatról mondatra halad, a belső a mondat párjain. A `par` egy kételemű tuple, ezért lehet kulcs, és a számlálás a szokásos.
- L6: Egy adott pár számát rögtön megkapjuk.
- L8-10: Azt viszont, hogy **mi minden** jöhet a `lift` után, csak úgy tudjuk meg, ha az összes páron végigmegyünk.
:::

Működik, de rossz kérdésre gyors. Nekünk nem egy adott pár kell, hanem egy szó **összes folytatása**, és ezt minden új szónál megkérdezzük. A tárolás formáját mindig ahhoz a kérdéshez igazítsd, amelyet a legtöbbször teszel fel.

Tegyük tehát az előző szót kulcsnak, és az értéke legyen egy második, belső szótár: a folytatások a darabszámukkal. Lépésenként nézve jól látszik, mikor születik új belső szótár:

```python id=ex16 level=1
darabok = ["<", "a", "lift", "áll", "a", "lift", "jár"]
modell = {}
for elozo, kovetkezo in zip(darabok, darabok[1:]):
    if elozo not in modell:
        modell[elozo] = {}
    folytatasok = modell[elozo]
    folytatasok[kovetkezo] = folytatasok.get(kovetkezo, 0) + 1
print(modell["a"])
print(modell["lift"])
```

```output for=ex16
{'lift': 2}
{'áll': 1, 'jár': 1}
```

:::explain for=ex16
- L4-5: Ha ezt a szót most látjuk először, kap egy üres belső szótárat.
- L6: A `folytatasok` név **ugyanarra** a belső szótárra mutat, amely a `modell` szótárban van. Másolat nem készül.
- L7: Ezért ami ide bekerül, az a modellben is ott lesz.
- L8-9: Az `a` után kétszer jött `lift`. A `lift` után egyszer `áll`, egyszer `jár`.
:::

A negyedik, ötödik és hatodik sor együtt a [7. fejezetben](chapter:P7) megismert `setdefault`: `folytatasok = modell.setdefault(elozo, {})`. Innentől így írjuk.

Most jöhet a teljes tanítás: végigmegyünk minden mondaton, és minden párt feljegyzünk. Ez a hat mondat lesz a tanítószöveg, és végig ezzel dolgozunk:

```python id=ex4 level=2
NAPLO = [
    "A mentés sikeresen lefutott.",
    "A mentés hibával leállt.",
    "A webszerver sikeresen elindult.",
    "A webszerver hibával leállt.",
    "Az adatbázis sikeresen elindult.",
    "Az adatbázis lassan válaszol.",
]

def darabol(mondat):
    """Kezdőjel, kisbetűs szavak, pont."""
    tiszta = mondat.lower().replace(".", " .")
    return ["<", *tiszta.split()]

def tanit(mondatok):
    """Előző darab -> {következő darab: hányszor}."""
    modell = {}
    for mondat in mondatok:
        darabok = darabol(mondat)
        for elozo, kovetkezo in zip(darabok, darabok[1:]):
            folytatasok = modell.setdefault(elozo, {})
            folytatasok[kovetkezo] = folytatasok.get(kovetkezo, 0) + 1
    return modell

modell = tanit(NAPLO)
for elozo in ("<", "a", "mentés", "sikeresen", "hibával"):
    print(elozo, "->", modell[elozo])
print(len(modell), "darab után tudja, mi következhet")
```

```output for=ex4
< -> {'a': 4, 'az': 2}
a -> {'mentés': 2, 'webszerver': 2}
mentés -> {'sikeresen': 1, 'hibával': 1}
sikeresen -> {'lefutott': 1, 'elindult': 2}
hibával -> {'leállt': 2}
13 darab után tudja, mi következhet
```

:::explain for=ex4
- L1-8: A tanítószöveg: hat mondat egy műszaknaplóból.
- L10-13: Ebben a szövegben az egyetlen írásjel a pont, ezért a bontó rövidebb lehet. A kezdőjel a lista elejére kerül, a csillag utána kicsomagolja a darabokat.
- L15-17: A tanítás eredménye szótár, amelynek az értékei is szótárak. Kezdetben üres: a modell semmit sem tud.
- L18-20: Mondatonként haladunk, felbontjuk a mondatot, és végigmegyünk a szomszédos párokon. A két ciklus miatt az egyik mondat vége nem kapcsolódik a következő elejéhez.
- L21-22: Előkeressük az előző darabhoz tartozó belső szótárt (ha még nincs, most jön létre), és abban számolunk.
- L23: Ez a szótár **a modell**. Nincs mögötte semmi más.
- L25-27: Betanítjuk, és megnézzük öt darab folytatásait. A `<` sora: négy mondat kezdődött `a`-val, kettő `az`-zal. A `sikeresen` után kétszer jött `elindult`, egyszer `lefutott`.
- L28: Tizenhárom különböző darab után van feljegyzés. A pont nincs köztük, mert utána véget ér a mondat.
:::

:::exercise id=pb-parok objective="o2" kind=program ladder=try check=pb_parok
**Mi következik a riasztás után?** Egy szolgáltatás eseményei sorban állnak a listában. Számold meg, hogy a `riasztás` után melyik esemény hányszor következett, és írd ki a szótárt. A ciklus feje kész, a törzse hiányzik.
:::

```python starter=pb-parok
esemenyek = ["indul", "riasztás", "újraindul", "fut", "riasztás", "leáll", "indul", "riasztás", "újraindul"]
utana = {}
for elozo, kovetkezo in zip(esemenyek, esemenyek[1:]):
    pass
print(utana)
```

```python solves=pb-parok
esemenyek = ["indul", "riasztás", "újraindul", "fut", "riasztás", "leáll", "indul", "riasztás", "újraindul"]
utana = {}
for elozo, kovetkezo in zip(esemenyek, esemenyek[1:]):
    if elozo == "riasztás":
        utana[kovetkezo] = utana.get(kovetkezo, 0) + 1
print(utana)
```

:::hint for=pb-parok level=1
Két dolog kell a törzsbe: egy feltétel, hogy csak azok a párok számítsanak, amelyeknek az első fele `riasztás`, és benne a szokásos számlálás a `kovetkezo` kulcsra.
:::

:::solution for=pb-parok
`{'újraindul': 2, 'leáll': 1}`: három riasztásból kettő után újraindulás jött.

Ha az utolsó esemény éppen riasztás volna, az kimaradna, mert nincs utána semmi. Ez így helyes: még nem tudjuk, mi következik.
:::

:::exercise id=pb-parancsok objective=o2 kind=program ladder=try recalls="P6.o4" check=pb_parancsok
**Mit írsz be mindig egymás után?** Aki sokat dolgozik terminálban, gyakran ugyanazt a két parancsot adja ki egymás után. Ezekből érdemes egyetlen parancsfájlt készíteni. Írj egy `gyakori_parok(parancsok, hany)` függvényt: az eredmény a `hany` leggyakoribb szomszédos pár listája, `((első, második), darab)` alakban.

A leggyakoribb pár álljon elöl. Egyenlő darabszámnál az ábécérend döntsön, hogy a lista minden futásnál ugyanaz legyen.
:::

```python starter=pb-parancsok
ELOZMENYEK = ["cd", "ls", "cd", "ls", "git status", "git pull", "ls", "git status", "git pull", "cd", "ls"]
print(gyakori_parok(ELOZMENYEK, 2))
```

```python solves=pb-parancsok
def gyakori_parok(parancsok, hany):
    """A leggyakoribb szomszédos párok, darabszámmal."""
    darabszam = {}
    for par in zip(parancsok, parancsok[1:]):
        darabszam[par] = darabszam.get(par, 0) + 1
    rangsor = sorted(darabszam.items(), key=lambda elem: (-elem[1], elem[0]))
    return rangsor[:hany]


ELOZMENYEK = ["cd", "ls", "cd", "ls", "git status", "git pull", "ls", "git status", "git pull", "cd", "ls"]
print(gyakori_parok(ELOZMENYEK, 2))
```

:::hint for=pb-parancsok level=1
Melyik tárolási forma illik ide? Most a párok a fontosak, nem egy parancs összes folytatása. A számlálás után egy rendezés marad, két szemponttal: az egyik csökkenő, a másik növekvő. Ilyet a [6. fejezetben](chapter:P6) láttál.
:::

:::solution for=pb-parancsok
Az eredmény: `[(('cd', 'ls'), 3), (('git status', 'git pull'), 2)]`.

A `key` függvény minden elemből egy párt készít: elöl a darabszám mínusz jellel, mögötte maga a parancspár. Így a nagyobb darabszám kerül előre, egyenlőségnél pedig az ábécé dönt. A `reverse=True` mindkét szempontot megfordítaná.

Itt az első, egyszerűbb tárolás volt a jó, ahol a pár a kulcs. A következő szakaszokban megint a folytatások kellenek, ezért ott a belső szótáras forma marad.
:::

## Darabszámból esély

A darabszámból úgy lesz [[esély]], hogy elosztod az összessel. A `sikeresen` háromszor fordult elő, ebből kétszer `elindult` követte: 2/3, vagyis 67%.

```python id=ex5 level=2
modell = {"<": {"a": 4, "az": 2}, "sikeresen": {"lefutott": 1, "elindult": 2}, "hibával": {"leállt": 2}}

def esely(modell, elozo, kovetkezo):
    """Mekkora eséllyel jön a következő darab az előző után? 0 és 1 közötti szám."""
    folytatasok = modell.get(elozo, {})
    if not folytatasok:
        return 0
    osszes = sum(folytatasok.values())
    return folytatasok.get(kovetkezo, 0) / osszes

print(f"{esely(modell, 'sikeresen', 'elindult'):.2f}")
print(f"{esely(modell, 'hibával', 'leállt'):.2f}")
print(f"{esely(modell, 'hibával', 'lefutott'):.2f}")
print(f"{esely(modell, 'banán', 'leállt'):.2f}")
```

```output for=ex5
0.67
1.00
0.00
0.00
```

:::explain for=ex5
- L1: Az előző modell három sora.
- L5: Ismeretlen előző darabnál üres szótárt kapunk, nem hibaüzenetet.
- L6-7: Ha nincs feljegyzés, nincs mit elosztani; a nullával osztást így kerüljük el.
- L8-9: Hányszor jött ez, osztva azzal, hányszor jött bármi **ugyanezután a szó után**.
- L11: Kettő a háromból.
- L12: Kettő a kettőből: a modell szerint ez **biztos**. Két mondatból ez merész következtetés.
- L13: Ilyen párt nem látott, tehát 0. Ez nem azt jelenti, hogy lehetetlen.
- L14: A `banán` ismeretlen. Itt a 0 mást jelent: egyáltalán nincs miből becsülni.
:::

:::concept id=fo-szopar title="Szópármodell"
**Milyen problémát old meg?** Egy egész mondatot szinte soha nem látunk kétszer szóról szóra, ezért a teljes mondatok számlálása semmire sem jó. A szópárok viszont ismétlődnek, így már kevés szövegből is van mit számolni.

**Hogyan működik?** A [[szópármodell]] minden darabhoz feljegyzi, mi követte, és hányszor. Az esély a pár darabszáma osztva az előző darab összes folytatásával. Egy sorban az esélyek összege ezért mindig 1.

**Miről ismered fel?** A feladat sorban álló dolgokról szól, és az a kérdés, mi szokott mi után jönni. A „szó” lehet betű, esemény, megálló vagy egy nap időjárása is.

**Mire figyelj?** Az esély csak annyira jó, amennyi adat van mögötte. A 2-ből 2 és a 2000-ből 2000 egyaránt 100%, de az egyiknek alig van súlya. A kiírt százalék mellé ezért érdemes odatenni a darabszámot is.
:::

:::claim id=c-bigram
Az n-gram szavak rendezett sorozata, amelyből nyelvi modellt lehet építeni; az N a sorozat szavainak száma. Ha N értéke 2, a neve bigram.
:::

:::exercise id=pb-esely objective=o2 kind=program ladder=try check=pb_esely
**A százalék mögé nézve.** Írj `leiras(folytatasok, szo)` függvényt, amely az esélyt és a mögötte álló adatot együtt mutatja. A `{"lefutott": 1, "elindult": 2}` szótárra:

- `elindult` esetén `"67% (3 esetből 2)"`;
- `leállt` esetén, amely nincs a szótárban, `"0% (3 esetből 0)"`;
- üres szótárra `"nincs adat"`.
:::

```python starter=pb-esely
def leiras(folytatasok, szo):
    return "?"


sor = {"lefutott": 1, "elindult": 2}
print(leiras(sor, "elindult"))
print(leiras(sor, "leállt"))
print(leiras({}, "leállt"))
```

```python solves=pb-esely
def leiras(folytatasok, szo):
    if not folytatasok:
        return "nincs adat"
    osszes = sum(folytatasok.values())
    ennyi = folytatasok.get(szo, 0)
    return f"{ennyi / osszes:.0%} ({osszes} esetből {ennyi})"


sor = {"lefutott": 1, "elindult": 2}
print(leiras(sor, "elindult"))
print(leiras(sor, "leállt"))
print(leiras({}, "leállt"))
```

:::hint for=pb-esely level=1
Előbb számold ki külön változóba az összes esetet és a keresett szó darabszámát. A százalékot az f-szöveg `:.0%` formája is meg tudja csinálni.
:::

:::solution for=pb-esely
Két szám kell: a szó darabszáma és a sor összege. Mindkettő bekerül a szövegbe, ezért érdemes nevet adni nekik.

A „0%” és a „nincs adat” két külön válasz. Az elsőnél három esetet láttunk, és egyik sem ilyen volt; a másodiknál semmit sem láttunk.
:::

## Legyél te a választó

A modell készen van, és mindenre esélyeket mond. Hogy ebből mondat legyen, valakinek választania kell. Most te leszel az:

:::viz id=v-valassz kind=nextword
```json
{"title": "Írj mondatot a modellel", "sentences": ["A mentés sikeresen lefutott.", "A mentés hibával leállt.", "A webszerver sikeresen elindult.", "A webszerver hibával leállt.", "Az adatbázis sikeresen elindult.", "Az adatbázis lassan válaszol."]}
```
Kattints egy folytatásra, és ismételd, amíg véget nem ér a mondat. A kiválasztott szavak alatt az áll, melyik tanítómondatokban következett ez a szó az előző után.

Próbáld ki sorban:

1. Írd meg pontosan a 2. mondatot.
2. Írj olyat, amely **nincs** a hat között.
3. Nyomkodd végig „A leggyakoribb” gombot, és nézd meg, melyik fajta lett.
:::

:::exercise id=pb-bejar objective=o4 kind=predict ladder=try check=pb_bejar
**Mit tud ez a modell leírni?** Döntsd el mindegyik mondatról, kijöhet-e a hat naplómondatból tanult modellből, ha szerencsések a választások. `True` vagy `False` legyen a válasz.
:::

```python starter=pb-bejar
# a webszerver hibával leállt .
elso = None

# az adatbázis hibával leállt .
masodik = None

# a mentés sikeresen elindult .
harmadik = None

# a webszerver lassan válaszol .
negyedik = None
```

```python solves=pb-bejar
elso = True
masodik = False
harmadik = True
negyedik = False
```

:::hint for=pb-bejar level=1
Menj végig a mondaton párról párra. Elég egyetlen olyan pár, amely egyik naplómondatban sem fordult elő, és a mondat nem születhet meg.
:::

:::solution for=pb-bejar
Az első és a harmadik kijöhet, a második és a negyedik nem.

Az `adatbázis` után csak `sikeresen` és `lassan` állt, a `webszerver` után csak `sikeresen` és `hibával`. A harmadik mondat minden párja szerepelt valahol, ezért a modell leírhatja, pedig **ilyen mondat a naplóban nincs**. A modell nem mondatokat ismer, csak lépéseket.
:::

## Választás a folytatások közül

A programban a választás is egy függvény lesz. Kézenfekvő mindig a legesélyesebbet venni; ennek a neve [[mohó választás]].

```python id=ex6 level=2
modell = {
    "<": {"a": 4, "az": 2},
    "a": {"mentés": 2, "webszerver": 2},
    "mentés": {"sikeresen": 1, "hibával": 1},
    "sikeresen": {"lefutott": 1, "elindult": 2},
    "elindult": {".": 2},
}

def legeselyesebb(folytatasok):
    """A leggyakoribb folytatás; egyenlőségnél az elsőként látott."""
    return max(folytatasok, key=lambda szo: folytatasok[szo])

darab = "<"
mondat = []
while darab != ".":
    darab = legeselyesebb(modell[darab])
    mondat.append(darab)
print(" ".join(mondat))
```

:::prediction id=j-moho for=ex6 objective="o3"
Kövesd végig a szótáron ujjal: mindig a legnagyobb számhoz tartozó szóra lépj, egyenlőségnél az elsőre. Milyen mondat jön ki? Utána keresd meg a hat naplómondat között.
:::

```output for=ex6
a mentés sikeresen elindult .
```

:::explain for=ex6
- L1-7: Az eddigi modellnek az a része, amelyen ez a mondat végigmegy.
- L9-11: A választás külön függvény, hogy később kicserélhessük. A `max` a kulcsokon megy végig, de a darabszámuk alapján hasonlít. Egyenlőségnél az elsőt tartja meg.
- L13-15: A kezdőjelről indulunk, és addig megyünk, amíg pont nem jön: az a mondat vége.
- L16-17: Az előző darab folytatásai közül egyet választunk, és feljegyezzük. Ez lesz a következő körben az „előző”.
- L18: A darabokból szóközökkel összefűzve lesz mondat.
:::

A program **mindig ugyanezt** a mondatot írja, akárhányszor futtatod. És ez éppen az a mondat, amely nincs a naplóban: a mentés lefutott vagy leállt, de sehol nem „indult el”. Erre hamarosan visszatérünk.

Ha változatos szöveget szeretnénk, véletlen kell, de nem akármilyen. Az `elindult` kétszer annyiszor fordult elő, mint a `lefutott`, tehát kétszer akkora eséllyel is kell választani. Ez a [[súlyozott sorsolás]]. Hogyan csinálnád meg azzal, amit eddig tudsz? Képzelj el egy kalapot, amelyben minden előfordulás egy cédula:

```python id=ex17 level=2
import random

folytatasok = {"lefutott": 1, "elindult": 2}
cedulak = []
for szo, hanyszor in folytatasok.items():
    cedulak += [szo] * hanyszor
print(cedulak)

random.seed(3)
huzasok = []
for _ in range(3000):
    huzasok.append(random.choice(cedulak))
print(huzasok[:5])
print("elindult:", huzasok.count("elindult") / 3000)
```

```output for=ex17
['lefutott', 'elindult', 'elindult']
['lefutott', 'elindult', 'elindult', 'lefutott', 'elindult']
elindult: 0.6693333333333333
```

:::explain for=ex17
- L6: A lista szorzása ismétlés: a `["elindult"] * 2` kétszer tartalmazza a szót. A `+=` ezt a kalapba önti.
- L9: A mag rögzíti a véletlen sorozatot, ezért nálad is ugyanez jön ki.
- L11-12: Háromezer húzás. Az `_` név azt jelzi, hogy a ciklusváltozóra nincs szükség.
- L13-14: Az első öt húzásból még nem látszik szabály, a háromezerből már igen: az `elindult` aránya kétharmad közelében van.
:::

Ez teljesen jó megoldás, amíg kevés a cédula. Egy nagy szövegben viszont egy szó folytatásaiból milliónyi is lehet, és a kalapot minden lépésnél újra meg kellene tölteni. A cédulákat valójában nem is kell kiírni: elég tudni, melyik szóhoz **hányadik cédulák** tartoznak.

:::figure id=f-szakasz src=szakasz.svg alt="Egy háromegységnyi csík. Az első egység a lefutott szakasza, az egyes sorszámmal. A második és a harmadik egység az elindult szakasza, a kettes és a hármas sorszámmal. A kisorsolt kettes szám nyila az elindult szakaszára mutat."
Minden folytatás annyi egymás utáni sorszámot kap, ahányszor előfordult. A sorsolt szám eldönti, melyik nyer.
:::

A gép kisorsol egy sorszámot, és megnézi, kinek a szakaszába esik. Hogy követhető legyen, itt a sorszám rögzített:

```python id=ex18 level=2 vary="sorszam:1:7"
folytatasok = {"lefutott": 1, "elindult": 4, "leállt": 2}
sorszam = 6
for szo, hanyszor in folytatasok.items():
    sorszam -= hanyszor
    print(szo, hanyszor, "marad:", sorszam)
    if sorszam <= 0:
        print("nyert:", szo)
        break
```

```output for=ex18
lefutott 1 marad: 5
elindult 4 marad: 1
leállt 2 marad: -1
nyert: leállt
```

:::explain for=ex18
- L2: Hét cédula van, a hatodikat húztuk ki. A program ehelyett 1 és 7 között sorsolna.
- L4: Átlépjük ennek a szónak a céduláit: ennyivel kell kevesebbet továbbszámolni.
- L6-8: Ha elfogyott a szám, a kihúzott cédula ennél a szónál volt. A `<=` azért kell, mert a szó **utolsó** cédulájánál éppen nulla marad.
:::

:::trace id=kt-sorszam for=ex18 watch="szo, sorszam" line=4 first="lefutott | 5"
Most te keresd meg a nyertest, az eredeti 6-os sorszámmal. Mit ér a két változó minden alkalommal, amikor a `sorszam -= hanyszor` sor lefutott?
:::

Ezt a munkát a `random.choices` készen tudja. Két listát kér, a szavakat és velük azonos sorrendben a súlyokat:

```python id=ex7 level=2
import random

folytatasok = {"lefutott": 1, "elindult": 2}
szavak = list(folytatasok)
sulyok = list(folytatasok.values())

random.seed(3)
print(random.choices(szavak, weights=sulyok))

huzasok = random.choices(szavak, weights=sulyok, k=3000)
print("súlyokkal:", round(huzasok.count("elindult") / 3000, 3))

huzasok = random.choices(szavak, k=3000)
print("súlyok nélkül:", round(huzasok.count("elindult") / 3000, 3))
```

```output for=ex7
['lefutott']
súlyokkal: 0.666
súlyok nélkül: 0.481
```

:::explain for=ex7
- L4-5: A szótár kulcsai és értékei ugyanabban a sorrendben jönnek, ezért a két lista összeillik.
- L8: Egyetlen húzásnál is **listát** kapunk. A szó maga a `[0]` elem.
- L10-11: A `k` a húzások száma. Az arány kétharmad körül van, ahogy a cédulákkal.
- L13-14: Súlyok nélkül mindkét szó fele-fele eséllyel jön: a gyakoriság elveszett, és a program erről nem szól.
:::

:::concept id=fo-sorsolas title="Mohó választás és súlyozott sorsolás"
**Milyen problémát old meg?** Az esélyek listájából egyetlen darabot kell kiválasztani. A mohó választás mindig ugyanazt adja; az egyenletes sorsolás a ritkát ugyanolyan gyakran, mint a megszokottat. A súlyozott sorsolás a kettő között van: változatos, de az arányokat megtartja.

**Hogyan működik?** Minden folytatás akkora szakaszt kap, ahányszor előfordult, és egy véletlen szám kijelöl egy szakaszt. A `random.choices(szavak, weights=sulyok)` ezt teszi, és **listát** ad vissza; egyetlen húzásnál a `[0]` elem kell belőle.

**Mire használjuk?** Mohó választást ott, ahol egy helyes válasz van: adatkinyerésnél, besorolásnál, javaslatlistánál. Sorsolást ott, ahol több jó válasz létezik: szövegírásnál, ötletelésnél, tesztadatok gyártásánál.

**Mire figyelj?** A véletlen nehezíti a hibakeresést. Rögzíts magot (`random.seed(3)`), és írd is ki, mert ezzel egy furcsa eredmény pontosan megismételhető. Egy-egy nulla súly nem baj (az a szó soha nem jön), de ha **minden** súly nulla, a `random.choices` hibát ad.
:::

:::claim id=c-choices
Ha a `random.choices` megkapja a `weights` sorozatot, a kiválasztás a súlyok arányában történik.
:::

:::claim id=c-seed
Ugyanazzal a maggal a véletlen sorozat futásról futásra megismételhető, amíg nem fut egyszerre több szál.
:::

:::exercise id=pb-sorsol objective="o3" kind=debug ladder=try check=pb_sorsol
**Túl sok jégeső.** Egy játék az időjárást egy valódi hónap napjai alapján sorsolja: 20 napos, 9 esős, 1 jégesős nap volt. A játékosok szerint minden harmadik nap jég esik. Javítsd ki az `idojaras` függvényt, hogy az arányok a valódi hónapot kövessék.
:::

```python starter=pb-sorsol
import random

NAPOK = {"napos": 20, "esős": 9, "jégeső": 1}


def idojaras():
    return random.choice(list(NAPOK))


random.seed(1)
print([idojaras() for _ in range(6)])
```

```python solves=pb-sorsol
import random

NAPOK = {"napos": 20, "esős": 9, "jégeső": 1}


def idojaras():
    return random.choices(list(NAPOK), weights=list(NAPOK.values()))[0]


random.seed(1)
print([idojaras() for _ in range(6)])
```

:::hint for=pb-sorsol level=1
A `list(NAPOK)` csak a kulcsokat adja, a darabszámok sehol nem jutnak el a sorsolásig. Melyik függvény fogad súlyokat is? Figyelj rá, hogy az listát ad vissza.
:::

:::solution for=pb-sorsol
`random.choices(list(NAPOK), weights=list(NAPOK.values()))[0]`. A kulcsok és az értékek sorrendje ugyanabban a szótárban mindig megegyezik, ezért tartoznak össze.

A `[0]` nélkül egyelemű listát kapnál (`['napos']`), és minden `idojaras() == "napos"` összehasonlítás hamis volna.
:::

## Szöveg írása darabonként

Minden rész megvan: bontás, számolás, választás. Az íróprogram ugyanazt a kört járja, amelyet az ábrán te jártál. Előbb csak a kör, egy apró modellel:

```python id=ex19 level=2
import random

modell = {"<": {"a": 1}, "a": {"lift": 2, "lépcső": 1}, "lift": {"jár": 1, "áll": 1}, "lépcső": {"áll": 1}}

random.seed(2)
darabok = ["<"]
while darabok[-1] in modell:
    utolso = darabok[-1]
    folytatasok = modell[utolso]
    szavak = list(folytatasok)
    sulyok = list(folytatasok.values())
    kovetkezo = random.choices(szavak, weights=sulyok)[0]
    darabok.append(kovetkezo)
    print(utolso, "->", kovetkezo)
print(darabok)
```

```output for=ex19
< -> a
a -> lépcső
lépcső -> áll
['<', 'a', 'lépcső', 'áll']
```

:::explain for=ex19
- L7: Addig írunk, amíg az utolsó darabnak van folytatása. Itt a `jár` és az `áll` után nincs mit választani.
- L8-9: A döntéshez **csak az utolsó darabot** használjuk. Ami előtte áll, azt a modell nem nézi.
- L10-12: Súlyozott sorsolás, és a kapott listából a `[0]` elem.
- L13: Az új darab a lista végére kerül, a következő körben tehát ez lesz az utolsó.
:::

:::exercise id=pb-lanc objective=o3 kind=program ladder=try check=pb_lanc
**Soha véget nem érő mondat.** Egy modellben az „és” után „az”, az „az” után megint „és” a leggyakoribb. Írj `lanc(modell, kezdo, leghosszabb)` függvényt: a `kezdo` szóval induló listát ad, mindig a **leggyakoribb** folytatással (egyenlőségnél az első nyer). Akkor áll meg, ha az utolsó szónak nincs folytatása, vagy ha a lista elérte a `leghosszabb` hosszt.
:::

```python starter=pb-lanc
def lanc(modell, kezdo, leghosszabb):
    szavak = [kezdo]
    return szavak


modell = {"és": {"az": 3, "egy": 1}, "az": {"és": 2, "ember": 1}, "egy": {"nap": 1}}
print(lanc(modell, "és", 5))
print(lanc(modell, "egy", 5))
```

```python solves=pb-lanc
def lanc(modell, kezdo, leghosszabb):
    szavak = [kezdo]
    while szavak[-1] in modell and len(szavak) < leghosszabb:
        folytatasok = modell[szavak[-1]]
        kovetkezo = max(folytatasok, key=lambda szo: folytatasok[szo])
        szavak.append(kovetkezo)
    return szavak


modell = {"és": {"az": 3, "egy": 1}, "az": {"és": 2, "ember": 1}, "egy": {"nap": 1}}
print(lanc(modell, "és", 5))
print(lanc(modell, "egy", 5))
```

:::hint for=pb-lanc level=1
Két oka lehet a megállásnak, ezért a `while` feltétele is kettőből áll. A választás a [8. példában](example:ex6) van.
:::

:::solution for=pb-lanc
`['és', 'az', 'és', 'az', 'és']` és `['egy', 'nap']`.

A két feltétel két különböző veszély ellen véd. Folytatás nélkül `KeyError` jönne, hosszkorlát nélkül pedig soha nem érne véget a ciklus. A mohó választás különösen könnyen kerül körbe, mert ugyanott mindig ugyanazt lépi.
:::

Tegyük össze az egészet. A program nyolc mondatot ír, és mindegyikről megmondja, szó szerint szerepelt-e a naplóban:

```python id=ex8 level=2
import random

NAPLO = [
    "A mentés sikeresen lefutott.",
    "A mentés hibával leállt.",
    "A webszerver sikeresen elindult.",
    "A webszerver hibával leállt.",
    "Az adatbázis sikeresen elindult.",
    "Az adatbázis lassan válaszol.",
]

def darabol(mondat):
    tiszta = mondat.lower().replace(".", " .")
    return ["<", *tiszta.split()]

def tanit(mondatok):
    modell = {}
    for mondat in mondatok:
        darabok = darabol(mondat)
        for elozo, kovetkezo in zip(darabok, darabok[1:]):
            folytatasok = modell.setdefault(elozo, {})
            folytatasok[kovetkezo] = folytatasok.get(kovetkezo, 0) + 1
    return modell

def ir(modell, leghosszabb=20):
    """Egy új mondat, a kezdőjeltől a pontig."""
    darabok = ["<"]
    while darabok[-1] != "." and len(darabok) <= leghosszabb:
        folytatasok = modell[darabok[-1]]
        szavak = list(folytatasok)
        sulyok = list(folytatasok.values())
        darabok.append(random.choices(szavak, weights=sulyok)[0])
    return darabok

modell = tanit(NAPLO)
eredetiek = [darabol(mondat) for mondat in NAPLO]
random.seed(1)
for _ in range(8):
    darabok = ir(modell)
    jelzes = "másolat" if darabok in eredetiek else "ÚJ     "
    print(jelzes, " ".join(darabok[1:]))
```

```output for=ex8
másolat a webszerver hibával leállt .
másolat a webszerver hibával leállt .
másolat az adatbázis lassan válaszol .
másolat az adatbázis lassan válaszol .
másolat a webszerver hibával leállt .
ÚJ      a mentés sikeresen elindult .
ÚJ      a mentés sikeresen elindult .
másolat a webszerver hibával leállt .
```

:::explain for=ex8
- L12-23: A bontó és a tanítás a [6. példából](example:ex4), változatlanul.
- L25-28: Az írás két okból állhat meg: vége a mondatnak, vagy elértük a korlátot.
- L29-32: Ugyanaz a kör, mint az előző példában.
- L36: Az eredeti mondatokat is ugyanolyan alakra hozzuk, hogy össze lehessen hasonlítani őket a megírtakkal.
- L38-41: Rögzített maggal nyolc mondat. A `darabok[1:]` a kiírásból elhagyja a kezdőjelet.
:::

Mennyit számít, hogyan választunk? Csak **egy szempontból** nézzük meg: hány különböző mondat jön ki ezer próbából. A modell és az íróciklus mindkét esetben ugyanaz, egyedül a választó függvény más:

```python id=ex22 level=2
import random

modell = {
    "<": {"a": 4, "az": 2},
    "a": {"mentés": 2, "webszerver": 2},
    "az": {"adatbázis": 2},
    "mentés": {"sikeresen": 1, "hibával": 1},
    "webszerver": {"sikeresen": 1, "hibával": 1},
    "adatbázis": {"sikeresen": 1, "lassan": 1},
    "sikeresen": {"lefutott": 1, "elindult": 2},
    "hibával": {"leállt": 2},
    "lassan": {"válaszol": 1},
}

def moho(folytatasok):
    return max(folytatasok, key=lambda szo: folytatasok[szo])

def sorsolt(folytatasok):
    return random.choices(list(folytatasok), weights=list(folytatasok.values()))[0]

def ir(valaszt):
    darabok = ["<"]
    while darabok[-1] in modell:
        darabok.append(valaszt(modell[darabok[-1]]))
    return " ".join(darabok[1:])

random.seed(1)
for nev, valaszt in [("mohó", moho), ("sorsolt", sorsolt)]:
    mondatok = [ir(valaszt) for _ in range(1000)]
    print(nev, "- különböző mondatok:", len(set(mondatok)))
    print("   leggyakoribb:", max(set(mondatok), key=lambda mondat: mondatok.count(mondat)))
```

:::prediction id=j-valasztok for=ex22 objective="o3"
Tippelj a két számra, mielőtt futtatod. Az egyiket a program ismerete nélkül is meg lehet mondani. A másikhoz számold össze a szótárból, hányféle úton lehet a végére érni.
:::

```output for=ex22
mohó - különböző mondatok: 1
   leggyakoribb: a mentés sikeresen elindult
sorsolt - különböző mondatok: 9
   leggyakoribb: a webszerver hibával leállt
```

:::explain for=ex22
- L3-13: Az eddigi modell, a pontok nélkül: egy mondat ott ér véget, ahol nincs folytatás.
- L15-19: A két választó. Ugyanazt kapják, és mindkettő egyetlen szót ad vissza, ezért kicserélhetők.
- L21-25: Az íróciklus a választó **függvényt** kapja meg, zárójel nélkül. A `valaszt(…)` azt hívja meg, amelyik éppen a név mögött van.
- L28-31: Mindkettővel ezer mondat. A halmaz az ismétlődéseket kiejti, a hossza tehát a különböző mondatok száma.
:::

Ebből a szempontból a sorsolás a jobb. Ez viszont csak egy szempont. A mohó választó ezerszer ugyanazt a hamis mondatot írta, egyformán; ha egy program kimenetét holnap is ugyanúgy szeretnéd látni, éppen ez az előnye.

:::concept id=fo-iras title="Szövegírás darabonként"
**Milyen problémát old meg?** A modell egyszerre csak a következő darabról tud nyilatkozni. Egész mondathoz az kell, hogy a saját válaszát visszakapja bemenetként.

**Hogyan működik?** Kör: esélyek az utolsó darab után, választás, hozzáfűzés, majd újra. A modell közben nem változik, és **nem lát előre**: amikor a `sikeresen` szót választja, még nincs terve arra, mi lesz a mondat vége.

**Mire használjuk?** Minden mai csevegőprogram így ír. Ezért jelenik meg a válasz fokozatosan a képernyőn: a szavak valóban egymás után készülnek.

**Mire figyelj?** A körnek biztos vége kell legyen. Ha a tanítószövegben szerepel az „és az és az” fordulat, a modell akármeddig körözhet, ezért mindig szabj hosszkorlátot. Egy rossz választás pedig a mondat végéig hat, mert minden további darab rá épül.
:::

## Miért ír folyékonyan hamisat?

A két `ÚJ` sor mindkétszer ugyanaz: *a mentés sikeresen elindult*. Ezt az ábrán te is leírhattad. Nyelvtanilag hibátlan, a naplóban mégsem történt ilyen. Keressük meg, hol rontotta el a program! Lépésenként ellenőrizzük: látta-e már ezt a párt?

```python id=ex9 level=2
NAPLO = [
    "a mentés sikeresen lefutott .",
    "a mentés hibával leállt .",
    "a webszerver sikeresen elindult .",
]
parok = set()
for mondat in NAPLO:
    darabok = mondat.split()
    parok.update(zip(darabok, darabok[1:]))

allitas = "a mentés sikeresen elindult ."
darabok = allitas.split()
for par in zip(darabok, darabok[1:]):
    print(par, "látta" if par in parok else "nem látta")
print("Szerepel a naplóban:", allitas in NAPLO)
```

```output for=ex9
('a', 'mentés') látta
('mentés', 'sikeresen') látta
('sikeresen', 'elindult') látta
('elindult', '.') látta
Szerepel a naplóban: False
```

:::explain for=ex9
- L1-5: Három mondat, már felbontva.
- L6: Itt csak az számít, előfordult-e egy pár, ezért halmaz is elég.
- L7-9: Minden mondatból darabok lesznek, a szomszédos párok pedig a halmazba kerülnek. A `zip` párjai tuple-ök, tehát lehetnek halmaz elemei.
- L11-12: A gyanús mondatot ugyanúgy bontjuk fel.
- L13-14: Páronként megkérdezzük: látta-e ezt a tanításkor.
- L15: A teljes mondatot viszont nem látta, pedig minden párja ismerős. Így keletkezik hihető, de hamis állítás.
:::

**Sehol nem hibázott.** Minden egyes lépése valódi mintát követ: a mentés tényleg sikeres volt, és a „sikeresen” után tényleg „elindult” szokott jönni. A két fél két különböző mondatból való, és a modell nem tudja, hogy nem tartoznak össze. Csak az esélyeket őrzi, a **mondatokat nem**: a szótárában sehol nincs feljegyezve, hogy a mentéssel mi történt.

Ezt a jelenséget [[hallucináció|hallucinációnak]] nevezik. A szó félrevezető, mert azt sugallja, hogy a modell ilyenkor másképp működik. Nem: ugyanazt teszi, mint amikor igazat ír. A `másolat` és az `ÚJ` mondatok ugyanabból a körből jöttek ki.

:::claim id=c-hallu
Hallucinációnak azt nevezik, amikor egy generatív modell hihetőnek látszó, de ténybelileg helytelen állítást ad a valós világról.
:::

:::concept id=fo-hamis title="Folyékony és igaz: két külön dolog"
**Milyen problémát old meg?** A gördülékeny szövegről ösztönösen azt gondoljuk, hogy aki írta, az érti és tudja, miről beszél. Egy modellnél ez a következtetés nem működik, ezért a két tulajdonságot külön kell vizsgálni.

**Hogyan működik?** A folyékonyság abból jön, hogy minden lépés gyakori mintát követ. Az igazsághoz a világgal vagy egy forrással kellene összevetni az állítást, és ilyen lépés nincs a körben. Amit a modell nem látott, arra sem azt mondja, hogy „nem tudom”: a mi programunk leáll, egy nagy modell pedig könnyen valami valószínűnek hangzót ír.

**Mire használjuk?** Ebből következik, hogyan építs modellre programot: az állítást egy **másik**, megbízható lépés ellenőrzi. Van ilyen sor a naplóban? Létezik ez a fájl? Lefut ez a kód? Ez a gondolat a [18. fejezettől](chapter:E2a) végigkíséri a könyvet.

**Mire figyelj?** A magas esély sem bizonyíték. A mohó választás a legvalószínűbb mondatot adta, és éppen az volt hamis.
:::

:::exercise id=pb-uj objective="o4" kind=program ladder=try check=pb_uj
**Volt ilyen, vagy sem?** Írd meg az `allapot(naplo, allitas)` függvényt. A visszatérési érték `"igazolt"`, ha az állítás szó szerint szerepel a napló mondatai között, különben `"nincs rá forrás"`. A kis- és nagybetű különbsége és a szélső szóközök ne számítsanak.
:::

```python starter=pb-uj
def allapot(naplo, allitas):
    return "igazolt"


naplo = ["A mentés hibával leállt.", "A webszerver elindult."]
print(allapot(naplo, "a webszerver elindult. "))
print(allapot(naplo, "A mentés elindult."))
```

```python solves=pb-uj
def allapot(naplo, allitas):
    ismert = {mondat.strip().lower() for mondat in naplo}
    return "igazolt" if allitas.strip().lower() in ismert else "nincs rá forrás"


naplo = ["A mentés hibával leállt.", "A webszerver elindult."]
print(allapot(naplo, "a webszerver elindult. "))
print(allapot(naplo, "A mentés elindult."))
```

:::hint for=pb-uj level=1
Hozd a napló mondatait és az állítást is ugyanarra az alakra (`strip`, `lower`), és csak utána hasonlíts.
:::

:::solution for=pb-uj
A `nincs rá forrás` pontosabb válasz, mint a `hamis`. Abból, hogy a naplóban nincs benne, még nem következik, hogy nem történt meg; csak az, hogy **ebből a forrásból** nem igazolható.

Aki két állapotra egyszerűsít (igaz vagy hamis), az éppen azt a különbséget dobja el, amelyen a megbízhatósága múlik.
:::

:::exercise id=pb-forras objective=o4 kind=design ladder=try check=pb_forras
**Ki tudja ezt megmondani?** Egy program modellel írat napi összefoglalót egy kis cég informatikájáról. Az összefoglaló öt állítását ellenőrizni kell. Válaszd ki mindegyikhez a legmegbízhatóbb ellenőrzést: `"napló"`, `"fájlrendszer"`, `"futtatás"` vagy `"ember"`.
:::

```python starter=pb-forras
mentes = "?"       # „A mentés hajnali kettőkor befejeződött.”
fajl = "?"         # „A mentés fájlja megvan, és 4,2 GB.”
program = "?"      # „Az új riasztóprogram hibátlanul lefut az üres listára is.”
hangulat = "?"     # „A tegnapi leállás kellemetlen volt az ügyfeleknek.”
indulas = "?"      # „A webszerver tegnap kétszer indult újra.”
```

```python solves=pb-forras
mentes = "napló"
fajl = "fájlrendszer"
program = "futtatás"
hangulat = "ember"
indulas = "napló"
```

:::hint for=pb-forras level=1
Kérdezd meg minden állításnál: hol keletkezett ez a tény, és ott most is meg lehet-e nézni?
:::

:::solution for=pb-forras
Ami **megtörtént**, annak a napló a forrása; ami **most megvan**, azt a fájlrendszer mutatja; ami egy programról szól, azt futtatással lehet kipróbálni. Az ügyfelek véleményéhez nincs mérés, azt embernek kell megítélnie.

A mentés fájlja a naplóban is szerepelhet, de a napló csak annyit mond, hogy hajnalban elkészült. Hogy reggel is megvan-e, azt ott kell megnézni, ahol van.
:::

## Hosszabb környezet

Azt, amit a modell a jósláskor figyelembe vesz, [[környezet|környezetnek]] hívják. Nálunk ez eddig egyetlen szó volt. Ha kettőt nézne, a „mentés sikeresen” után csak „lefutott” jöhetne, mert ez a két szó együtt mindig így folytatódott.

A változtatás kicsi: a kulcs egy szó helyett a megelőző szavak tuple-je lesz. Ehhez minden helyen ki kell vágni a listából az előző `n` darabot. Nézzük meg ezt magában:

```python id=ex20 level=2 vary="n:1:3"
n = 2
darabok = ["<"] * n + ["a", "mentés", "sikeresen", "lefutott", "."]
for hely in range(n, len(darabok)):
    kulcs = tuple(darabok[hely - n : hely])
    print(kulcs, "->", darabok[hely])
```

```output for=ex20
('<', '<') -> a
('<', 'a') -> mentés
('a', 'mentés') -> sikeresen
('mentés', 'sikeresen') -> lefutott
('sikeresen', 'lefutott') -> .
```

:::explain for=ex20
- L1: Az `n` a környezet hossza: ennyi előző darabot nézünk.
- L2: Annyi kezdőjel kell, amennyi előzményt nézünk: így az első szónak is van teljes környezete.
- L3: Az első **valódi** darabtól indulunk, az pedig az `n` indexű.
- L4: A szelet a `hely` előtti `n` darab; maga a `hely` már nincs benne. Lista nem lehetne kulcs, ezért kell a `tuple`.
:::

:::exercise id=pb-kulcsok objective=o5 kind=predict ladder=try check=pb_kulcsok
**Melyik szelet?** Számolj ujjal a listán, futtatás nélkül. A tuple-t zárójellel írd, például `("a", "b")`.
:::

```python starter=pb-kulcsok
# darabok = ["<", "<", "a", "lift", "megint", "áll", "."]

# tuple(darabok[4 - 2 : 4])
kulcs = None

# darabok[4]
kovetkezo = "?"

# Hány (kulcs, következő) pár lesz ebből a mondatból, ha n = 2?
parok = 0
```

```python solves=pb-kulcsok
kulcs = ("a", "lift")
kovetkezo = "megint"
parok = 5
```

:::hint for=pb-kulcsok level=1
A szelet eleje a 2-es index, a vége a 4-es, de az már nincs benne. A párok számához azt nézd, hány olyan darab van, amelyik nem kezdőjel.
:::

:::solution for=pb-kulcsok
`("a", "lift")`, `"megint"` és 5.

A szelet a 2-es és a 3-as indexű darab. Mögöttük a 4-es indexű áll, ez a folytatás. Pár annyi van, ahány valódi darab: a hét elemből kettő kezdőjel.
:::

A számlálás ugyanaz marad, csak ez a tuple a kulcs:

```python id=ex10 level=2
NAPLO = [
    "a mentés sikeresen lefutott .",
    "a mentés hibával leállt .",
    "a webszerver sikeresen elindult .",
]

def tanit(mondatok, n):
    """Az előző n darab tuple-je -> {következő darab: hányszor}."""
    modell = {}
    for mondat in mondatok:
        darabok = ["<"] * n + mondat.split()
        for hely in range(n, len(darabok)):
            kulcs = tuple(darabok[hely - n : hely])
            kovetkezo = darabok[hely]
            folytatasok = modell.setdefault(kulcs, {})
            folytatasok[kovetkezo] = folytatasok.get(kovetkezo, 0) + 1
    return modell

print(tanit(NAPLO, 1)[("sikeresen",)])
ketto = tanit(NAPLO, 2)
print(ketto[("mentés", "sikeresen")])
print(ketto[("webszerver", "sikeresen")])
print(("adatbázis", "sikeresen") in ketto)
```

```output for=ex10
{'lefutott': 1, 'elindult': 1}
{'lefutott': 1}
{'elindult': 1}
False
```

:::explain for=ex10
- L7: Ugyanez a függvény bármilyen hosszú környezettel tud tanítani; ezért paraméter az `n`.
- L13-16: A kulcs kivágása az előző példából, a számlálás a [6. példából](example:ex4).
- L19: Egy szóból kétféle folytatás látszik. Az egyelemű tuple jele a vessző: `("sikeresen",)`.
- L20-22: Kétszavas környezettel a mentés után már csak a `lefutott` jöhet, a webszerver után csak az `elindult`.
- L23: Ezt a két szót együtt viszont még nem látta, tehát **semmit** sem tud mondani róluk.
:::

:::viz id=v-kornyezet kind=nextword
```json
{"title": "Hány szót nézzen vissza?", "choose": true, "context": 2, "sentences": ["A mentés sikeresen lefutott.", "A mentés hibával leállt.", "A webszerver sikeresen elindult.", "A webszerver hibával leállt.", "Az adatbázis sikeresen elindult.", "Az adatbázis lassan válaszol."]}
```
Az aláhúzott szavakat veszi figyelembe a modell. Írd meg a hamis mondatot egyszavas környezettel, aztán próbáld meg ugyanezt kettővel. Hol akad el? Végül állítsd háromra, és számold meg, hány olyan pont maradt a mondatban, ahol egyáltalán választhatsz.
:::

## Melyik a jobb? Mérd meg

Két szóval eltűnt a hamis mondat, de a [17. példa](example:ex10) utolsó sorában a modell egy értelmes kérdésre nem tudott mit mondani. Akkor most jobb a hosszabb környezet, vagy rosszabb? Ezt nem érdemes megérzésből eldönteni, mert **mérhető**. Kell hozzá néhány mondat, amelyet a modell a tanításkor nem látott; ez a [[félretett szöveg]]. Minden helyen megkérdezzük a legesélyesebb folytatást, és összevetjük azzal, ami ott valóban állt. Egyetlen mondaton így néz ki:

```python id=ex21 level=2
modell = {
    "<": {"a": 4, "az": 2},
    "a": {"mentés": 3, "webszerver": 2},
    "mentés": {"sikeresen": 1, "hibával": 2},
    "webszerver": {"sikeresen": 1, "hibával": 1},
    "sikeresen": {"lefutott": 1, "elindult": 2},
    "elindult": {".": 2},
}
felretett = ["<", "a", "levelező", "sikeresen", "elindult", "."]
talalat = 0
for elozo, valodi in zip(felretett, felretett[1:]):
    folytatasok = modell.get(elozo, {})
    if not folytatasok:
        print(elozo, "-> nem tudom; valójában:", valodi)
        continue
    joslat = max(folytatasok, key=lambda szo: folytatasok[szo])
    talalat += joslat == valodi
    print(elozo, "->", joslat, "| valójában:", valodi)
print("találat:", talalat, "/", len(felretett) - 1)
```

```output for=ex21
< -> a | valójában: a
a -> mentés | valójában: levelező
levelező -> nem tudom; valójában: sikeresen
sikeresen -> elindult | valójában: elindult
elindult -> . | valójában: .
találat: 3 / 5
```

:::explain for=ex21
- L9: Egy mondat, amelyet a modell tanításkor nem látott, és van benne egy ismeretlen gép is.
- L11: Minden helyen csak az előző szót adjuk oda a modellnek. A `valodi` a megfejtés, azt nem láthatja.
- L12-15: Ismeretlen szónál nincs jóslat. Ez nem találat, de a mérésben ennek is helye van.
- L16-17: A legesélyesebb darab, és hogy egyezik-e a valódival. Az igaz 1-et ér, a hamis 0-t.
- L19: Ötből három. Az `a` után `mentés` volt a tipp; egy ismeretlen gépet nem is találhatott ki.
:::

Most ugyanezt a mérést végezzük el egy-, két- és háromszavas környezettel, négy félretett mondaton. Azt is megszámoljuk, hány **új** mondatot tud írni a modell:

```python id=ex11 level=3
import random

TANITO = [
    "a mentés sikeresen lefutott .", "a mentés hibával leállt .", "a webszerver sikeresen elindult .",
    "a webszerver hibával leállt .", "az adatbázis sikeresen elindult .", "az adatbázis lassan válaszol .",
    "éjjel az adatbázis sikeresen elindult .", "ma a webszerver hibával leállt .", "ma a mentés hibával leállt .",
]
FELRETETT = [
    "éjjel a mentés sikeresen lefutott .", "ma a webszerver sikeresen elindult .",
    "a levelező sikeresen elindult .", "éjjel a levelező hibával leállt .",
]

def tanit(mondatok, n):
    modell = {}
    for mondat in mondatok:
        darabok = ["<"] * n + mondat.split()
        for hely in range(n, len(darabok)):
            kulcs = tuple(darabok[hely - n : hely])
            folytatasok = modell.setdefault(kulcs, {})
            folytatasok[darabok[hely]] = folytatasok.get(darabok[hely], 0) + 1
    return modell

def meres(modell, n, mondatok):
    """(összes hely, ismert környezet, eltalált darab)"""
    osszes = ismert = talalat = 0
    for mondat in mondatok:
        darabok = ["<"] * n + mondat.split()
        for hely in range(n, len(darabok)):
            osszes += 1
            folytatasok = modell.get(tuple(darabok[hely - n : hely]), {})
            if not folytatasok:
                continue
            ismert += 1
            joslat = max(folytatasok, key=lambda szo: folytatasok[szo])
            talalat += joslat == darabok[hely]
    return osszes, ismert, talalat

def ir(modell, n):
    darabok = ["<"] * n
    while darabok[-1] != ".":
        folytatasok = modell[tuple(darabok[-n:])]
        szavak = list(folytatasok)
        sulyok = list(folytatasok.values())
        darabok.append(random.choices(szavak, weights=sulyok)[0])
    return " ".join(darabok[n:])

random.seed(5)
for n in (1, 2, 3):
    modell = tanit(TANITO, n)
    osszes, ismert, talalat = meres(modell, n, FELRETETT)
    ujak = 0
    for _ in range(1000):
        ujak += ir(modell, n) not in TANITO
    print(f"környezet: {n}  ismert: {ismert}/{osszes}  találat: {talalat}  új mondat 1000-ből: {ujak}")
```

```output for=ex11
környezet: 1  ismert: 21/23  találat: 10  új mondat 1000-ből: 264
környezet: 2  ismert: 17/23  találat: 9  új mondat 1000-ből: 124
környezet: 3  ismert: 14/23  találat: 7  új mondat 1000-ből: 0
```

:::explain for=ex11
- L8-11: Négy mondat, amelyet a modell nem lát tanításkor. Kettőben ismeretlen gép szerepel, a levelező.
- L23-25: A mérés három számot ad vissza, ezért három számláló kell. Az `osszes = ismert = talalat = 0` mindháromnak nullát ad.
- L29-35: Ugyanaz a menet, mint az előző példában, csak a kérdés most az utolsó `n` darab.
- L38-45: A mondatírás tetszőleges környezettel. Ebben a szövegben nincs kör, ezért hosszkorlát nélkül is véget ér.
- L47-50: Három modell készül ugyanabból a szövegből. Mindet **ugyanazon** a félretett szövegen mérjük, különben az eredmények nem volnának összehasonlíthatók.
- L51-53: Ezer mondatból hány olyan van, amely nem szerepelt a tanítószövegben?
:::

Az eredmény elsőre meglepő: **a hosszabb környezet itt rosszabb**. Két dolog történt egyszerre.

- A hosszabb kulcsok ritkábban ismétlődnek. A „levelező sikeresen” párt a modell nem ismerte, pedig egyetlen szóból, a „sikeresen”-ből el tudta volna találni a folytatást.
- Három szónál új mondat már nem születik. Az előző három szó ennyi adatnál már kijelöli, melyik tanítómondatban járunk, ezért a modell csak azt tudja végigmondani. Ez a [[túltanulás]]: a látott szövegen hibátlan, az újon gyenge.

A tanulság nem az, hogy a hosszú környezet rossz. Az, hogy **több adat kell hozzá**, és hogy a döntést mérés alapján kell meghozni, olyan szövegen, amelyet a modell nem látott. Ha a tanítómondatokon mérnél, éppen fordítva látnád: ott az egyszavas modell teljesít a leggyengébben, a két hosszabb pedig jobbnak tűnik. Rossz következtetésre jutnál.

:::claim id=c-hosszu
A hosszabb n-gram több környezetet ad, mint a rövidebb, de az N növelésével csökken az egyes n-gramok előfordulásainak száma.
:::

:::claim id=c-overfit
A túltanulás azt jelenti, hogy a modell annyira a tanítóadatokhoz igazodik, hogy új adatokon már nem jósol helyesen.
:::

:::concept id=fo-kornyezet title="Környezet"
**Milyen problémát old meg?** Egyetlen megelőző szóból sokszor nem derül ki, miről van szó. A „sikeresen” önmagában nem mondja meg, hogy mentés vagy szerver a téma.

**Hogyan működik?** A modell a megelőző `n` darabot együtt használja kulcsnak. Minél nagyobb az `n`, annál pontosabban illik a folytatás, és annál ritkábban találkozunk pontosan ugyanazzal a kulccsal.

**Miről ismered fel?** Ha a modell olyat ír, ami az előző szóhoz illik, de a mondat elejéhez nem, rövid a környezet. Ha a legtöbb kérdésre nincs válasza, vagy csak a tanítómondatokat mondja vissza, az adathoz képest hosszú.

**Mire figyelj?** A lehetséges kulcsok száma robbanásszerűen nő: 10 000 szónál a párok lehetséges száma már 100 millió. Ezt a táblázatot nem lehet sem tárolni, sem adattal megtölteni.
:::

:::concept id=fo-meres title="Félretett szöveg"
**Milyen problémát old meg?** Honnan tudod, hogy a modell tanult, vagy csak bemagolt? Azon a szövegen, amelyből tanult, mindkettő jól teljesít.

**Hogyan működik?** Tanítás előtt az adat egy részét félreteszed, és a modell soha nem tanul belőle. A végén ezen mérsz: hány helyen volt egyáltalán jóslata, és hányszor talált.

**Mire használjuk?** Két változat összehasonlítására: hosszabb környezet, más bontás, több adat. Mindkettőt ugyanazon a félretett szövegen méred, és csak egy dolgot változtatsz egyszerre.

**Mire figyelj?** Négy mondat nagyon kevés, és a mondatokat úgy válogattuk össze, hogy a jelenség kis számokon is látsszon. Valódi döntéshez sok száz mondat kell. Arra is vigyázz, hogy ugyanaz a mondat ne szerepeljen mindkét részben, mert akkor a mérés megint a bemagolást jutalmazza. És amit mérsz, az a **találat aránya**, nem az, hogy igaz-e, amit a modell mond.
:::

:::exercise id=pb-szetvalaszt objective=o5 kind=debug ladder=try check=pb_szetvalaszt
**Túl szép eredmény.** Egy program minden harmadik mondatot félretesz a méréshez, a többiből tanít. A mérés 98%-ot mutat, élesben mégis gyenge a modell. A napló ugyanis tele van ismétlődő sorokkal, és így ugyanaz a mondat mindkét részbe bekerül. Javítsd ki a `szetvalaszt` függvényt: ami a félretett részben van, az a tanítóból maradjon ki. A félretett részen és a sorrenden ne változtass.
:::

```python starter=pb-szetvalaszt
def szetvalaszt(mondatok):
    """(tanító, félretett): minden harmadik mondat félre."""
    felretett = mondatok[2::3]
    tanito = []
    for hely, mondat in enumerate(mondatok):
        if hely % 3 != 2:
            tanito.append(mondat)
    return tanito, felretett


naplo = ["mentés kész", "lemez rendben", "mentés kész", "hálózat rendben", "lemez megtelt", "napló törölve"]
tanito, felretett = szetvalaszt(naplo)
print("tanító:", tanito)
print("félretett:", felretett)
```

```python solves=pb-szetvalaszt
def szetvalaszt(mondatok):
    """(tanító, félretett): minden harmadik mondat félre."""
    felretett = mondatok[2::3]
    tanito = []
    for mondat in mondatok:
        if mondat not in felretett:
            tanito.append(mondat)
    return tanito, felretett


naplo = ["mentés kész", "lemez rendben", "mentés kész", "hálózat rendben", "lemez megtelt", "napló törölve"]
tanito, felretett = szetvalaszt(naplo)
print("tanító:", tanito)
print("félretett:", felretett)
```

:::hint for=pb-szetvalaszt level=1
A mostani feltétel a mondat **helyét** nézi. A modell viszont a szövegét jegyzi meg. Melyik mondat szerepel most mindkét listában?
:::

:::solution for=pb-szetvalaszt
A feltétel `mondat not in felretett` lesz: nem a hely számít, hanem a tartalom.

A `mentés kész` eddig az első helyről a tanítóba, a harmadikról a félretettbe került, tehát a modell a vizsgakérdést előre látta. Ez a hiba valódi méréseknél is gyakori, és mindig ugyanaz a jele: az eredmény gyanúsan jó.
:::

## Miben más egy nagy nyelvi modell?

| | A te modelled | Egy nagy nyelvi modell |
| --- | --- | --- |
| Egység | kisbetűs szó és írásjel | többnyire szórész |
| Környezet | egy vagy két szó | több ezer vagy több százezer token |
| Mit őriz? | darabszámokat egy szótárban | tanult számokat, paramétereket; milliárdnyit |
| Honnan az esély? | kikeresi és elosztja | kiszámolja, a sosem látott környezetre is |
| Hogyan ír? | darabonként, választással | **ugyanígy** |
| Ellenőrzi, igaz-e? | nem | magától **nem** |

A lényegi különbség a negyedik sorban van. A mi modellünk egy új környezetnél tehetetlen, mert csak kikeresni tud. A nagy modell **kiszámolja** a folytatást, ezért a „levelező sikeresen” után is értelmesen folytatná: felismeri, hogy a levelező a webszerverhez hasonló dolog. Azt, hogy ez milyen számítás, a 11. szakaszban követed végig, kis számokkal. Az utolsó két sor miatt viszont, amit itt a hamis mondatokról megtanultál, ott is érvényes.

:::claim id=c-llm
A nagy nyelvi modellek egy vagy több tokent jósolnak, és sokkal több paramétert, valamint sokkal nagyobb környezetet használnak, mint a korábbi modellek.
:::

## A gyakorlatban

:::practice id=pr-sorrend kind=sysadmin
**Furcsa sorrendű indulás.** Egy szolgáltatás minden indulásnál ugyanazokat a lépéseket naplózza, nagyjából ugyanabban a sorrendben. Egyik éjjel hibaüzenet nélkül indult el, reggelre mégis hibás adatokat adott. A naplóban minden sor ismerős volt, ezért senkinek nem tűnt fel semmi. A **sorrend** volt szokatlan. Szópármodellel ezt pár sorból meg lehet találni: itt a „szavak” az események.
:::

```python id=ex12 level=3
REGIEK = [
    "indul beállítás adatbázis gyorsítótár fut leáll",
    "indul beállítás adatbázis gyorsítótár fut leáll",
    "indul beállítás adatbázis újrapróbálás adatbázis gyorsítótár fut leáll",
    "indul beállítás adatbázis gyorsítótár fut leáll",
]
parok = {}
for sor in REGIEK:
    esemenyek = sor.split()
    for par in zip(esemenyek, esemenyek[1:]):
        parok[par] = parok.get(par, 0) + 1

def szokatlan(sor, legalabb=2):
    """Azok az egymás utáni párok, amelyek ennél ritkábban fordultak elő: (pár, hányszor)."""
    esemenyek = sor.split()
    ritkak = []
    for par in zip(esemenyek, esemenyek[1:]):
        hanyszor = parok.get(par, 0)
        if hanyszor < legalabb:
            ritkak.append((par, hanyszor))
    return ritkak

print(szokatlan("indul beállítás adatbázis gyorsítótár fut leáll"))
print(szokatlan("indul beállítás gyorsítótár fut leáll"))
print(szokatlan("indul beállítás adatbázis újrapróbálás adatbázis gyorsítótár fut"))
```

```output for=ex12
[]
[(('beállítás', 'gyorsítótár'), 0)]
[(('adatbázis', 'újrapróbálás'), 1), (('újrapróbálás', 'adatbázis'), 1)]
```

:::explain for=ex12
- L1-6: Négy korábbi, hibátlan indulás.
- L7-11: A szomszédos párok számlálása, a pár a kulcs. Itt ez a jobb forma, mert egy **adott** párra kérdezünk rá, nem egy szó folytatásaira.
- L13: A küszöb paraméter, hogy a napló méretéhez lehessen igazítani.
- L17-20: A ritka és a sosem látott párok, a darabszámukkal együtt. A dupla zárójel azért kell, mert a listába egyetlen elemet teszünk, egy tuple-t.
- L23: A megszokott indulásban nincs semmi szokatlan.
- L24: Itt kimaradt az adatbázis: a szolgáltatás kapcsolat nélkül töltötte fel a gyorsítótárat. Ezt a párt soha nem láttuk.
- L25: Ez a sorrend egyszer már előfordult. Nem biztos, hogy baj, de érdemes ránézni; ezért írjuk ki a darabszámot is.
:::

A program itt sem mondja, hogy **hiba** történt. Azt mondja, hogy ilyen még nem volt, vagy ritka. Hogy ez baj-e, azt annak kell eldöntenie, aki ismeri a szolgáltatást.

:::practice id=pr-valasz kind=enterprise
**Válaszjavaslat az ügyfélszolgálaton.** Egy cég levelezőprogramja a régi válaszok alapján kiegészíti, amit a munkatárs ír. A „csomagja” szó után sokszor a „holnap megérkezik” jön, mert ez volt a leggyakoribb válasz. Az egyik ügyfél csomagja viszont elveszett. A javaslat folyékony, udvarias és hamis. A jó megoldásnál a program a javaslatot **vázlatként** mutatja, a szállítás állapotát a nyilvántartásból kéri le, és elküldeni csak ember tudja. A modell a fogalmazásban segít, a tény a nyilvántartásból jön.
:::

### Melyiket mikor?

:::alternatives id=alt-szoveg
| Megoldás | Előny | Hátrány | Mikor válaszd |
| --- | --- | --- | --- |
| Rögzített sablon: `f"A {gep} leállt."` | mindig pontosan azt írja, amit kell | minden mondatfajtát előre meg kell írni | riasztás, jelentés, számla: ahol a tény számít |
| Szópármodell | pár sor kód, átlátható, kevés adatból is működik | rövid memória, könnyen értelmetlen | gépelési javaslat, szokatlan sorrend jelzése, nyelvfelismerés |
| Két- vagy háromszavas modell visszalépéssel | jobb szövegkövetés | sokkal több adat kell; kevés adatnál bemagol | nagyobb, egyforma jellegű szöveggyűjtemény |
| Nagy nyelvi modell | új helyzetre is értelmes szöveget ad | nagy gép vagy külső szolgáltatás kell; folyékonyan téved | fogalmazás, összefoglalás, átalakítás, ellenőrzéssel együtt |
:::

:::misconception id=m-szandek
**Tévhit:** A modell akkor ír hamisat, amikor elromlik. **Valójában:** ugyanaz a lépéssor adja az igaz és a hamis mondatot is, és a program semmit sem vesz észre. **Miért fontos:** a hibás mondatot nem lehet a modell működéséből kiszűrni, csak külső ellenőrzéssel.
:::

:::misconception id=m-legesely
**Tévhit:** Ha mindig a legesélyesebb szót választjuk, a mondat is igaz lesz. **Valójában:** a mohó választás a tanítószöveg legszokásosabb útját követi. A [8. példa](example:ex6) éppen ezzel írta le a mentést, amely „elindult”. **Miért fontos:** a véletlen kikapcsolása megismételhetővé teszi a hibát, de nem szünteti meg.
:::

:::misconception id=m-tobbkornyezet
**Tévhit:** Minél hosszabb a környezet, annál jobb a modell. **Valójában:** számláló modellnél a hosszú környezetet ritkán látjuk újra; kevés adatnál a modell csak visszamondja, amit látott. **Miért fontos:** a beállításokat félretett szövegen mért eredmény alapján válaszd, ne a tanítószövegen.
:::

## Feladatok

Előbb egy kidolgozott feladat: figyeld meg, hogyan lesz a követelményből terv, és csak utána kód.

:::worked id=mo-javaslat
**A feladat** Egy csevegőprogram mezője fölött legfeljebb három javaslat jelenik meg. Amikor a felhasználó elkezd egy szót, a javaslatok a megkezdett betűkhöz igazodnak. Bemenet: az előző szó és az eddig beírt betűk. Példa: `jó` után, `r` betűvel: `reggelt`.

**Terv**

1. A korábbi üzenetekből szópármodell készül.
2. Az előző szó folytatásaiból csak azok maradnak, amelyek a beírt betűkkel kezdődnek.
3. Ezeket gyakoriság szerint sorba rakjuk, és az első hármat adjuk vissza.
4. Ha az előző szó ismeretlen, üres lista lesz. Sorsolás **nem** kell: a felhasználó azt szokja meg, hogy ugyanott ugyanaz a javaslat jelenik meg.

**Megvalósítás** A rendezéshez a `sorted` `key` argumentuma a darabszám mínusz jellel, így a legnagyobb kerül előre. Egyenlőségnél a `sorted` megtartja az eredeti sorrendet.

```python id=ex13 level=3
UZENETEK = [
    "jó reggelt", "jó reggelt mindenkinek", "jó éjszakát", "jó ötlet", "jó reggelt", "jó éjszakát",
    "ma később érek haza", "ma később indulok", "ma korán érek haza",
]
modell = {}
for uzenet in UZENETEK:
    szavak = uzenet.split()
    for elozo, kovetkezo in zip(szavak, szavak[1:]):
        folytatasok = modell.setdefault(elozo, {})
        folytatasok[kovetkezo] = folytatasok.get(kovetkezo, 0) + 1

def javaslatok(elozo, betuk="", legfeljebb=3):
    """Az előző szó leggyakoribb folytatásai, amelyek így kezdődnek."""
    folytatasok = modell.get(elozo.lower(), {})
    illik = [szo for szo in folytatasok if szo.startswith(betuk.lower())]
    return sorted(illik, key=lambda szo: -folytatasok[szo])[:legfeljebb]

print(javaslatok("jó"))
print(javaslatok("jó", "é"))
print(javaslatok("Ma", "k"))
print(javaslatok("jó", "x"), javaslatok("banán"))
```

```output for=ex13
['reggelt', 'éjszakát', 'ötlet']
['éjszakát']
['később', 'korán']
[] []
```

**Ellenőrzés** A `jó` után a sorrend `reggelt` (3), `éjszakát` (2), `ötlet` (1), ahogy a kézi számolás adja. A két üres eset (nincs ilyen kezdet, ismeretlen szó) üres listát ad, nem hibát; ezt külön ki kellett próbálni, mert a felhasználó a legtöbbször éppen ilyen helyzetben gépel. A tanulság: a modell ugyanaz, mint a szövegírónál, de a **választás** más, mert más a cél. Itt a megszokott, kiszámítható sorrend a jó.
:::

:::explain for=ex13
- L1-5: Kilenc korábbi üzenet, és az üres modell.
- L6-7: Üzenetenként szavakra bontunk. Kezdőjel most nem kell, mert mindig van előző szó.
- L8-10: A tanítás ugyanaz, mint eddig: a szomszédos párokat számoljuk, belső szótárakban.
- L12-14: A beírt betűk elhagyhatók; ilyenkor minden folytatás szóba jön. Ismeretlen szónál üres szótárt kapunk, ezért a többi sor is üres eredményt ad.
- L15: Az üres szöveggel minden szó „kezdődik”, tehát `betuk` nélkül mind marad.
- L16: Csökkenő darabszám szerint, legfeljebb három.
- L18-19: Előbb mindhárom folytatás, aztán csak az `é` betűsek.
- L20: A mobil nagybetűt ír a mondat elejére; a `lower` miatt ez nem zavar.
- L21: Nincs `x` kezdetű folytatás, és a `banán` után sem láttunk semmit.
:::

:::exercise id=gy-idojaras objective="o2" kind=program ladder=guided check=gy_idojaras
**Milyen idő lesz holnap?** Egy kiránduló egy éven át minden nap egy szóval feljegyezte az időjárást. Azt szeretné tudni, egy esős nap után mire számíthat. Itt a napok a „szavak”.

1. A `tanit(napok)` a napok listájából elkészíti a szótárat: `{nap: {következő nap: hányszor}}`.
2. Az `esely(modell, ma, holnap)` a holnapi idő esélyét adja, 0 és 1 között. Ha a mai idő ismeretlen, vagy sosem követte ilyen nap, az eredmény 0.
3. A `varhato(modell, ma, legalabb)` azoknak a holnapi időknek a listája, amelyeknek az esélye legalább ennyi; a legesélyesebb áll elöl, egyenlőségnél az, amelyik előbb került a szótárba. Ismeretlen mai időre üres lista.

Minden lépés után futtasd a programot, és csak akkor menj tovább, ha a kiírt érték megegyezik azzal, amit a listán kézzel számoltál.
:::

```python starter=gy-idojaras
# 1. A szomszédos napok megszámolása.
def tanit(napok):
    modell = {}
    return modell


# 2. Egy pár esélye.
def esely(modell, ma, holnap):
    return 0


# 3. A valószínű folytatások.
def varhato(modell, ma, legalabb):
    return []


napok = ["napos", "napos", "esős", "esős", "napos", "esős", "felhős", "napos", "napos", "esős", "esős"]
modell = tanit(napok)
print(modell)
print(esely(modell, "esős", "napos"))
print(varhato(modell, "esős", 0.25))
```

```python solves=gy-idojaras
def tanit(napok):
    """Nap -> {következő nap: hányszor}."""
    modell = {}
    for ma, holnap in zip(napok, napok[1:]):
        folytatasok = modell.setdefault(ma, {})
        folytatasok[holnap] = folytatasok.get(holnap, 0) + 1
    return modell


def esely(modell, ma, holnap):
    """A holnapi idő esélye 0 és 1 között."""
    folytatasok = modell.get(ma, {})
    if holnap not in folytatasok:
        return 0
    return folytatasok[holnap] / sum(folytatasok.values())


def varhato(modell, ma, legalabb):
    """A legalább ilyen esélyű folytatások, a legesélyesebb elöl."""
    jelolt = [nap for nap in modell.get(ma, {}) if esely(modell, ma, nap) >= legalabb]
    return sorted(jelolt, key=lambda nap: -esely(modell, ma, nap))


napok = ["napos", "napos", "esős", "esős", "napos", "esős", "felhős", "napos", "napos", "esős", "esős"]
modell = tanit(napok)
print(modell)
print(esely(modell, "esős", "napos"))
print(varhato(modell, "esős", 0.25))
```

:::hint for=gy-idojaras level=1
Az első rész a [6. példa](example:ex4) belseje, egyetlen listával, kezdőjel nélkül. A második az [7. példa](example:ex5). A harmadikhoz ne számolj újra semmit: hívd meg az `esely` függvényt minden szóba jövő napra.
:::

:::hint for=gy-idojaras level=2
Az `esős` sora a példában: `{'esős': 2, 'napos': 1, 'felhős': 1}`, tehát négy eset. A `varhato` két lépés: egy listaértelmezés `>=` feltétellel, majd `sorted(jelolt, key=lambda nap: -esely(modell, ma, nap))`.
:::

:::solution for=gy-idojaras
A három függvény egymásra épül, ezért külön is ki lehet próbálni őket. Az utolsó nap után nincs feljegyzés, mert nem ismerjük a folytatást: a `zip` ezt magától megoldja.

Tipikus hibák:

- az osztó a **holnapi** idő összes előfordulása, vagy a teljes lista hossza a mai idő folytatásai helyett;
- `>` a `>=` helyett, és a pontosan 25%-os nap kimarad;
- ismeretlen mai időnél `KeyError` vagy nullával osztás.

Egy meteorológus persze légnyomást és széladatot is néz. Ez a modell csak annyit tud, hogy az ilyen napokat mi szokta követni, és ennek itt is van haszna: ez az a mérce, amelynél egy komolyabb előrejelzésnek jobbnak kell lennie.
:::

:::exercise id=gy-kevesadat objective=o2 kind=modify follows=gy-idojaras ladder=independent check=gy_kevesadat
**Két napból nem jóslunk.** A kiránduló a februári jégesőnél pórul járt: a program 100%-ot mondott a napsütésre, mert jégeső után addig egyetlen nap következett. Új kérés: a `varhato` kapjon egy negyedik paramétert, `legkevesebb` néven, amelynek az alapértéke 5.

- Ha a mai idő után ennél **kevesebb** feljegyzés van, az eredmény `None`: nincs elég adat. Az ismeretlen idő is ide tartozik.
- Ha van elég adat, minden marad a régiben. Az üres lista ezután azt jelenti: van adat, de semmi sem éri el a kért esélyt.
:::

```python starter=gy-kevesadat
def tanit(napok):
    """Nap -> {következő nap: hányszor}."""
    modell = {}
    for ma, holnap in zip(napok, napok[1:]):
        folytatasok = modell.setdefault(ma, {})
        folytatasok[holnap] = folytatasok.get(holnap, 0) + 1
    return modell


def esely(modell, ma, holnap):
    """A holnapi idő esélye 0 és 1 között."""
    folytatasok = modell.get(ma, {})
    if holnap not in folytatasok:
        return 0
    return folytatasok[holnap] / sum(folytatasok.values())


def varhato(modell, ma, legalabb):
    """A legalább ilyen esélyű folytatások, a legesélyesebb elöl."""
    jelolt = [nap for nap in modell.get(ma, {}) if esely(modell, ma, nap) >= legalabb]
    return sorted(jelolt, key=lambda nap: -esely(modell, ma, nap))


napok = ["napos", "napos", "esős", "esős", "napos", "esős", "felhős", "napos", "napos", "esős", "esős", "jégeső", "napos"]
modell = tanit(napok)
print(varhato(modell, "esős", 0.25))
print(varhato(modell, "jégeső", 0.25))
```

```python solves=gy-kevesadat
def tanit(napok):
    """Nap -> {következő nap: hányszor}."""
    modell = {}
    for ma, holnap in zip(napok, napok[1:]):
        folytatasok = modell.setdefault(ma, {})
        folytatasok[holnap] = folytatasok.get(holnap, 0) + 1
    return modell


def esely(modell, ma, holnap):
    """A holnapi idő esélye 0 és 1 között."""
    folytatasok = modell.get(ma, {})
    if holnap not in folytatasok:
        return 0
    return folytatasok[holnap] / sum(folytatasok.values())


def varhato(modell, ma, legalabb, legkevesebb=5):
    """A legalább ilyen esélyű folytatások, a legesélyesebb elöl; None, ha kevés az adat."""
    folytatasok = modell.get(ma, {})
    if sum(folytatasok.values()) < legkevesebb:
        return None
    jelolt = [nap for nap in folytatasok if esely(modell, ma, nap) >= legalabb]
    return sorted(jelolt, key=lambda nap: -esely(modell, ma, nap))


napok = ["napos", "napos", "esős", "esős", "napos", "esős", "felhős", "napos", "napos", "esős", "esős", "jégeső", "napos"]
modell = tanit(napok)
print(varhato(modell, "esős", 0.25))
print(varhato(modell, "jégeső", 0.25))
```

:::hint for=gy-kevesadat level=1
Hány feljegyzés van egy nap után? Ez a szám már szerepel a programban: az `esely` ezzel oszt.
:::

:::hint for=gy-kevesadat level=2
Az ellenőrzést tedd a `varhato` elejére, a jelöltek összegyűjtése elé: `if sum(folytatasok.values()) < legkevesebb: return None`. Ismeretlen időnél az üres szótár összege 0, ezért nem kell külön feltétel.
:::

:::solution for=gy-kevesadat
Az összeg a feljegyzések száma, nem a különböző folytatásoké: öt esős napot követhet öt egyforma nap is, az is öt adat. Aki `len(folytatasok)`-ot ír, az mást számol.

Miért `None`, és miért nem üres lista? Mert a két eset mást jelent, és a hívónak mást kell kiírnia: „ezt még nem tudom” vagy „bármi jöhet”. Az 5 csak kiindulás; hogy mennyi az elég, azt a feladat dönti el, ezért lett paraméter.
:::

:::exercise id=gy-iro objective="o3" kind=debug ladder=independent check=gy_iro
**Az étlapíró.** Egy menza játékból a régi étlapokból írat új fogásneveket. Két panasz érkezett. A gyerekek szerint a ritka „spenótos” ugyanolyan gyakran jön ki, mint a megszokott „rántott”. A konyhavezető szerint pedig néha akkora név születik, hogy nem fér ki az étlapra, pedig a program kap hosszkorlátot. Függvényenként egy hiba van. A `nev` eredménye a kezdőjel nélküli lista legyen: vagy a pontig tart, vagy pontosan `leghosszabb` darabból áll.
:::

```python starter=gy-iro
import random

ETLAP = {
    "<": {"rántott": 8, "spenótos": 1},
    "rántott": {"sajt": 4, "hús": 4},
    "spenótos": {"tészta": 1},
    "sajt": {"és": 3, ".": 1},
    "hús": {"és": 3, ".": 1},
    "tészta": {".": 1},
    "és": {"rántott": 1},
}


def valaszt(folytatasok):
    """Egy folytatás, a gyakoriságok arányában."""
    return random.choice(list(folytatasok))


def nev(modell, leghosszabb):
    """Egy fogás darabjai a pontig, legfeljebb ennyi darab."""
    darabok = []
    elozo = "<"
    while elozo != ".":
        elozo = valaszt(modell[elozo])
        darabok.append(elozo)
    return darabok


random.seed(4)
for _ in range(4):
    print(" ".join(nev(ETLAP, 6)))
```

```python solves=gy-iro
import random

ETLAP = {
    "<": {"rántott": 8, "spenótos": 1},
    "rántott": {"sajt": 4, "hús": 4},
    "spenótos": {"tészta": 1},
    "sajt": {"és": 3, ".": 1},
    "hús": {"és": 3, ".": 1},
    "tészta": {".": 1},
    "és": {"rántott": 1},
}


def valaszt(folytatasok):
    """Egy folytatás, a gyakoriságok arányában."""
    return random.choices(list(folytatasok), weights=list(folytatasok.values()))[0]


def nev(modell, leghosszabb):
    """Egy fogás darabjai a pontig, legfeljebb ennyi darab."""
    darabok = []
    elozo = "<"
    while elozo != "." and len(darabok) < leghosszabb:
        elozo = valaszt(modell[elozo])
        darabok.append(elozo)
    return darabok


random.seed(4)
for _ in range(4):
    print(" ".join(nev(ETLAP, 6)))
```

:::hint for=gy-iro level=1
Az első panasznál hívd meg a `valaszt` függvényt ezerszer a `<` sorával, és számold meg a `spenótos` szót. Mennyi jön ki, és mennyinek kellene? A másodiknál keresd meg, hol használja a program a `leghosszabb` paramétert.
:::

:::hint for=gy-iro level=2
A `random.choice` nem ismeri a darabszámokat; `random.choices(..., weights=...)[0]` kell. A `leghosszabb` sehol nem szerepel a törzsben, ezért hiányzik a ciklus második feltétele: `len(darabok) < leghosszabb`.
:::

:::solution for=gy-iro
**Miért jön ki annyiszor a spenótos?** Mert a sorsolás egyenletes, a darabszámok el sem jutnak hozzá. Ezer próbából kb. 500 lesz `spenótos`, pedig 9-ből 1, tehát kb. 111 volna a helyes. Súlyozott sorsolás kell.

**Miért nem számít a hosszkorlát?** A függvény megkapja a `leghosszabb` értéket, de sehol nem használja, így a `rántott sajt és rántott hús és…` kör bármeddig tarthat. A ciklusnak második feltétel kell. A `<` és a `<=` között itt egy darab a különbség; ezt a legkisebb korláttal, például `nev(ETLAP, 1)` hívással a legkönnyebb ellenőrizni.

Mindkét hibát nehéz észrevenni néhány futtatásból, mert a program mindig ad **valami** hihető eredményt. A véletlent használó kódot ezért sok ismétléssel és számlálással kell vizsgálni.
:::

:::exercise id=gy-terv objective="o2 o3 o5" kind=design ladder=independent check=gy_terv
**Mit üzenjen a busz?** Egy város az utasoknak felszálláskor megmutatná a legvalószínűbb leszállóhelyüket, hogy egy gombnyomással megvehessék a jegyet. Megvan minden utas eddigi útjainak listája: felszálló megálló, leszálló megálló, időpont. Van, aki reggel a munkahelyére, délután haza indul ugyanarról a megállóról. Kód még nem kell: a tervet rakd össze. Mindegyik sornál a megadott lehetőségek egyikét írd be.
:::

```python starter=gy-terv
# Mi a „szó”, amelyet jósolunk?  "leszálló megálló" / "utas neve" / "időpont"
joslat = "?"

# Mi legyen a kulcs?  "felszálló megálló" / "felszálló megálló és napszak" / "felszálló megálló és pontos időpont"
kulcs = "?"

# Hogyan válasszon a program?  "a leggyakoribbat" / "súlyozott sorsolással"
valasztas = "?"

# Mit mutasson, ha az utas erről a megállóról még nem utazott?  "semmit" / "a legnagyobb megállót"
ismeretlen = "?"

# Min mérjük, jó-e a jóslás?  "a tanításhoz használt utakon" / "az utolsó, félretett héten"
meres = "?"
```

```python solves=gy-terv
joslat = "leszálló megálló"
kulcs = "felszálló megálló és napszak"
valasztas = "a leggyakoribbat"
ismeretlen = "semmit"
meres = "az utolsó, félretett héten"
```

:::hint for=gy-terv level=1
Képzelj magad elé egyetlen utast két hét adataival. Melyik kulcsnál lesz egy sorban több feljegyzés, és melyiknél keveredik össze a reggel a délutánnal?
:::

:::hint for=gy-terv level=2
A pontos időpont szinte soha nem ismétlődik, ezért minden sorban egyetlen adat állna. A választásnál gondolj az utasra: örülne neki, ha ugyanazon a megállón minden nap mást ajánlana a gép?
:::

:::solution for=gy-terv
A kulcs a legfontosabb döntés. Csak a megállóval a reggeli és a délutáni út összemosódik; a pontos időponttal minden út egyedi, tehát nincs mit számolni. A napszak a kettő között van: ez ugyanaz a mérlegelés, mint a környezet hosszánál.

Egy jó válasz kell, ezért a leggyakoribbat ajánljuk. Ismeretlen megállónál a semmi a becsületes: egy rossz ajánlatot az utas megszokásból is megnyomhat, és rossz jegyet vesz. A mérésnél az **utolsó** hetet érdemes félretenni, mert élesben is a múltból jósolunk a jövőre.

Próbáld ki a tervet: hogyan változna, ha a buszok között átszállás is volna?
:::

:::exercise id=gy-nyelv objective="o2 o4" kind=program ladder=transfer check=gy_nyelv
**Milyen nyelvű a cetli?** Egy múzeum régi leltárcédulákat rendez, és mindegyikről el kell dönteni, milyen nyelvű. A cédulákon gyakran csak egy-két szó áll, ezért szavakat keresni reménytelen. A **betűpárok** viszont jellemzőek: a `gy` és a `sz` magyar, a `th` angol szövegben gyakori.

Írj három függvényt:

- A `betuparok(szoveg)` a szomszédos betűpárok listáját adja, szavanként, kisbetűvel. Minden szó elejére és végére kerüljön egy `_`, hogy a szókezdet és a szóvég is számítson: `"Egy só"` → `["_e", "eg", "gy", "y_", "_s", "só", "ó_"]`. A szavakat szóköz választja el; írásjel a cédulákon nincs.
- Az `arany(minta, szoveg)` azt adja meg, a szöveg betűpárjainak hányad része fordul elő a mintaszövegben (0 és 1 között). Ha egy pár a szövegben kétszer szerepel, kétszer számít. Üres szövegre 0.
- A `nyelv(mintak, szoveg)` a legnagyobb arányú nyelv neve. A `mintak` szótár: nyelv → mintaszöveg. Egyenlőségnél az első nyelv nyer; ha minden arány 0, az eredmény `"ismeretlen"`.
:::

```python starter=gy-nyelv
MINTAK = {
    "magyar": "egy régi fából készült szék és egy kis agyag edény a gyűjteményből szép állapotban",
    "angol": "a small wooden chair and an old clay pot from the collection in the best condition",
}


def betuparok(szoveg):
    return []


def arany(minta, szoveg):
    return 0


def nyelv(mintak, szoveg):
    return "ismeretlen"


print(betuparok("Egy só"))
for cedula in ("kék edény", "the lost coin", "12"):
    print(cedula, "->", nyelv(MINTAK, cedula))
```

```python solves=gy-nyelv
MINTAK = {
    "magyar": "egy régi fából készült szék és egy kis agyag edény a gyűjteményből szép állapotban",
    "angol": "a small wooden chair and an old clay pot from the collection in the best condition",
}


def betuparok(szoveg):
    """A szavak szomszédos betűpárjai, szóhatárt jelölő aláhúzással."""
    parok = []
    for szo in szoveg.lower().split():
        jelolt = f"_{szo}_"
        parok.extend([a + b for a, b in zip(jelolt, jelolt[1:])])
    return parok


def arany(minta, szoveg):
    """A szöveg betűpárjainak mekkora része fordul elő a mintában?"""
    parok = betuparok(szoveg)
    if not parok:
        return 0
    ismert = set(betuparok(minta))
    return sum([par in ismert for par in parok]) / len(parok)


def nyelv(mintak, szoveg):
    """A legjobban illő nyelv neve, vagy ismeretlen."""
    legjobb = max(mintak, key=lambda nev: arany(mintak[nev], szoveg))
    return legjobb if arany(mintak[legjobb], szoveg) > 0 else "ismeretlen"


print(betuparok("Egy só"))
for cedula in ("kék edény", "the lost coin", "12"):
    print(cedula, "->", nyelv(MINTAK, cedula))
```

:::hint for=gy-nyelv level=1
Ugyanaz a gondolat, mint a szópároknál, csak a darab most egy betű, a mondat pedig egy szó. A `zip` szövegekkel is működik. Az aláhúzás a kezdőjel és a pont szerepét játssza.
:::

:::hint for=gy-nyelv level=2
Egy szóra: `jelolt = f"_{szo}_"`, majd `a + b` minden `zip(jelolt, jelolt[1:])` párra. Az arány: hány pár van benne a minta párjainak halmazában, osztva az összes párral. A nyelvet a `max(mintak, key=...)` adja, de a végén nézd meg, hogy a győztes aránya nagyobb-e nullánál.
:::

```python solves=gy-nyelv alt="csupa egyszerű ciklussal"
MINTAK = {
    "magyar": "egy régi fából készült szék és egy kis agyag edény a gyűjteményből szép állapotban",
    "angol": "a small wooden chair and an old clay pot from the collection in the best condition",
}


def betuparok(szoveg):
    parok = []
    for szo in szoveg.lower().split():
        elozo = "_"
        for betu in szo + "_":
            parok.append(elozo + betu)
            elozo = betu
    return parok


def arany(minta, szoveg):
    parok = betuparok(szoveg)
    ismert = betuparok(minta)
    talalat = 0
    for par in parok:
        if par in ismert:
            talalat += 1
    return talalat / len(parok) if parok else 0


def nyelv(mintak, szoveg):
    legjobb, legjobb_arany = "ismeretlen", 0
    for nev, minta in mintak.items():
        most = arany(minta, szoveg)
        if most > legjobb_arany:
            legjobb, legjobb_arany = nev, most
    return legjobb


print(betuparok("Egy só"))
for cedula in ("kék edény", "the lost coin", "12"):
    print(cedula, "->", nyelv(MINTAK, cedula))
```

:::solution for=gy-nyelv
Itt nem írunk új szöveget, hanem **megmérjük, mennyire illik** egy szöveg egy modellhez. Ugyanaz a számlálás így felismerésre is használható.

Az `"ismeretlen"` a legfontosabb rész. Nélküle a program a `12` cédulára is magabiztosan rámondana egy nyelvet, mert a `max` mindig választ valakit. Egy modell sokszor azért ad rossz választ, mert senki nem adott neki lehetőséget a „nem tudom”-ra.

**A két megoldás.** A második végig egyszerű ciklusokból áll. A `nyelv` ott ügyesebb: az „ismeretlen” a kezdőérték, és csak nullánál nagyobb arány válthatja le, ezért a végén nem kell külön ellenőrizni semmit. Az elsőnek a halmaza hasznos: hosszú mintánál a halmazban keresés gyors, a listában végig kell nézni az elemeket.

Tipikus hibák:

- a szóköz is bekerül a párokba, mert a teljes szöveget párosítja;
- a halmaz miatt az ismétlődő pár egyszer számít;
- üres szövegre nullával oszt.
:::

## Ellenőrző kérdések

:::check id=k-bontas objective=o1
Miért jegyezzük fel a pontot külön darabként, ahelyett hogy eldobnánk?

- [ ] Mert a `split` másképp nem működne.
  A `split` a szóközöknél vág, a pont ehhez nem kell.
- [x] Mert ebből tanulja meg a modell, mely szavak után ér véget egy mondat.
  Pont nélkül az íróciklusnak sem volna természetes vége.
- [ ] Mert a pont a leggyakoribb szó.
  Gyakori, de nem ez az ok; a gyakoriság magában nem indok.
:::

:::solution for=k-bontas
A mondat vége is információ.

Ha a pontot eldobod, a modell soha nem tanulja meg, hol szokás megállni, és a mondatíró csak a hosszkorlátnál áll meg.
:::

:::check id=k-kisbetu objective=o1
A tanításkor minden szó kisbetűs lett. Használatkor a program a `Mentés` szó folytatását kérdezi, és üres választ kap. Mi a jó javítás?

- [ ] A modellt nagybetűs szavakkal is meg kell tanítani.
  Ettől az adat két részre szakad, és minden darabszám kisebb lesz.
- [x] A kérdezett szót is ugyanazzal a bontóval kell előkészíteni.
  A tanítás és a használat csak így beszél ugyanarról a darabról.
- [ ] A `get` helyett szögletes zárójel kell.
  Akkor `KeyError` jönne, de a szó továbbra sem lenne meg.
:::

:::solution for=k-kisbetu
Ugyanaz a bontás kell mindkét helyen.

Ezért érdemes a bontást egyetlen függvénybe tenni: ha változik, mindkét helyen egyszerre változik.
:::

:::check id=k-esely objective=o2
A modellben ez áll: `"lemez": {"megtelt": 3, "lassú": 1}`. Mekkora a `megtelt` esélye a `lemez` után?

- [ ] 3
  Ez a darabszám, nem az esély.
- [x] 75%
  Négy esetből három.
- [ ] 33%
  Ez az egy a háromhoz arány; az osztó az összes eset, vagyis 3 + 1.
:::

:::solution for=k-esely
3 / (3 + 1) = 0,75.

Az osztó mindig annak a sornak az összege, amelyikből kérdezel, és nem a teljes szöveg szavainak száma.
:::

:::check id=k-nulla objective=o2
A modell szerint a `lemez` után a `javítva` esélye 0. Mit jelent ez?

- [ ] Azt, hogy lemezt nem lehet javítani.
  A modell a szövegről tud, nem a világról.
- [x] Azt, hogy a tanítószövegben ez a két szó sosem állt így egymás után.
  A következő mondatban akár elő is fordulhat.
- [ ] Azt, hogy hibás a számlálás.
  A 0 szabályos eredmény.
:::

:::solution for=k-nulla
A tanítószövegben nem volt ilyen pár.

A „sosem láttam” és a „lehetetlen” két külön dolog. Kevés adatnál a legtöbb értelmes szópár esélye 0.
:::

:::check id=k-egybol objective=o2
A `hibával` szó egyszer fordult elő, és `leállt` követte. A modell szerint a `leállt` esélye 100%. Mit érdemes még kiírni mellé?

- [ ] A szó hosszát
  Ennek nincs köze a becslés megbízhatóságához.
- [x] A darabszámot: 1 esetből 1
  Ebből látszik, hogy a 100% mögött egyetlen példa áll.
- [ ] Semmit, a 100% egyértelmű.
  Egyetlen esetből minden folytatás 100%-osnak látszik.
:::

:::solution for=k-egybol
A darabszámot.

Ugyanaz a százalék nagyon különböző mennyiségű adatból jöhet. Ez minden mérésnél igaz, nem csak nyelvi modelleknél.
:::

:::check id=k-valaszto objective=o3
Egy `{"igen": 9, "nem": 1}` sorból ezerszer húzol. Melyik eredmény illik a súlyozott sorsoláshoz?

- [ ] 1000 `igen`
  Ez a mohó választás.
- [ ] 503 `igen`, 497 `nem`
  Ez az egyenletes sorsolás, a darabszámok nélkül.
- [x] 896 `igen`, 104 `nem`
  Közel van a 900–100 arányhoz, kis eltéréssel.
:::

:::solution for=k-valaszto
896 és 104.

A véletlen miatt az arány nem pontos, de sok húzásnál közel van hozzá. Ez jó próba arra, hogy a sorsolás tényleg súlyoz-e.
:::

:::check id=k-mikor objective=o3
Melyik feladathoz jobb a mohó választás?

- [ ] Tíz különböző születésnapi köszöntő írásához
  Mind a tíz ugyanaz lenne.
- [x] Egy levél besorolásához: „számla”, „panasz” vagy „egyéb”
  Itt egy legjobb válasz kell, és ugyanarra a levélre mindig ugyanaz.
- [ ] Játékbeli időjárás sorsolásához
  Mindig a leggyakoribb idő volna.
:::

:::solution for=k-mikor
A besoroláshoz.

A kérdés mindig az, hány jó válasz van. Ha egy, a változatosság csak zavar; ha sok, a mohó választás egyformaságot ad.
:::

:::check id=k-mag objective=o3
Egy sorsolással író program egyszer nagyon furcsa mondatot adott. Mi kell ahhoz, hogy pontosan ezt még egyszer előállítsd?

- [ ] Ugyanaz a mondat a tanítószövegben
  A furcsa mondat éppen azért furcsa, mert ott nem szerepel.
- [x] Ugyanaz a tanítószöveg, program és kezdő mag
  Ezek együtt meghatározzák az összes húzást.
- [ ] Elég sokszor újra kell futtatni
  Lehet, hogy sikerül, de nem tudhatod, mikor.
:::

:::solution for=k-mag
A mag, a program és a szöveg.

Ezért érdemes a magot kiírni a kimenetbe. Ugyanez a szokás a nagy modellekkel végzett kísérleteknél is, bár ott más dolgok is befolyásolják, pontosan megismétlődik-e a válasz.
:::

:::check id=k-miert objective=o4
A modell ezt írta: „a mentés sikeresen elindult”. Ilyen nem történt. Melyik lépésben hibázott a program?

- [ ] A számlálásban, mert olyan párt jegyzett fel, amely nem volt.
  Minden pár valódi mondatból származik.
- [ ] A sorsolásban, mert ritka szót választott.
  A „sikeresen” után az „elindult” a gyakoribb.
- [x] Egyikben sem: valódi párokat fűzött össze, és az igazságot egyik lépés sem vizsgálja.
  A két fél két különböző mondatból való.
:::

:::solution for=k-miert
Egyikben sem.

Ezért nem segít, ha „pontosabban” futtatod a programot. Külön lépés kell, amely az állítást a forrással veti össze.
:::

:::check id=k-vedelem objective=o4
Egy program modellel írat összefoglalót a napi mentésekről. Melyik lépés véd meg legjobban a hamis állítástól?

- [ ] A modellt megkérni, hogy csak igazat írjon
  A kérés is csak szöveg; ellenőrzést nem végez.
- [ ] Mindig a legesélyesebb szót választani
  A hamis mondat is lehet a legesélyesebb.
- [x] A mentések állapotát a naplóból kiolvasni, és az összefoglaló állításait ezzel összevetni
  A tény a forrásból jön, az ellenőrzést másik program végzi.
:::

:::solution for=k-vedelem
Összevetni a forrással.

Még jobb, ha a számokat és az állapotokat eleve a program írja be, és a modell csak a köréjük írt mondatokat fogalmazza.
:::

:::check id=k-felretett objective=o5
Miért nem a tanítószövegen mérjük, melyik modell a jobb?

- [ ] Mert az túl hosszú.
  A hossz nem akadály, és itt a tanítószöveg is rövid.
- [x] Mert ott az nyer, amelyik jobban bemagolta, és nem az, amelyik új mondatnál jobb.
  Használatkor mindig új szöveggel találkozik.
- [ ] Mert a tanítószövegben hibák lehetnek.
  A félretett szövegben is lehetnek; az elkülönítésnek más az oka.
:::

:::solution for=k-felretett
A bemagolást jutalmaznánk.

Olyan ez, mint egy vizsga, amelyen szóról szóra a gyakorló feladatokat adják fel: a jó eredményből nem derül ki, érti-e a vizsgázó az anyagot.
:::

:::check id=k-hosszu objective=o5
Kilenc mondatból kétszavas és háromszavas környezetű modellt is készítesz. A háromszavas csupa olyan mondatot ír, amely szerepel a kilenc között. Miért?

- [ ] Mert a háromszavas modell jobban érti a szöveget.
  Nem értésről van szó, hanem visszamondásról.
- [x] Mert szinte minden háromszavas környezetet csak egyféleképpen látott folytatódni.
  Így szinte sosem tud egyik mondatból a másikba átlépni.
- [ ] Mert elromlott a sorsolás.
  Egyetlen lehetőség közül a sorsolás is mindig azt választja.
:::

:::solution for=k-hosszu
Alig van miből választania.

Több szövegnél a háromszavas környezetek is ismétlődnének, többféle folytatással. A környezet hossza és az adat mennyisége összetartozik.
:::

:::check id=k-valaszt-eszkoz objective="o3 o4" kind=choose
Egy kórház SMS-ben értesíti a betegeket: „Kedves Kovács Anna! A vizsgálata március 4-én 10:30-kor lesz.” Mivel készüljön a szöveg?

- [x] Rögzített sablonnal, amelybe a program a nyilvántartásból írja be az adatokat
  Minden mondat ugyanolyan, és minden adatnak igaznak kell lennie.
- [ ] Szópármodellel, a korábbi SMS-ekből tanítva
  Folyékony üzenetet írna, valaki más időpontjával.
- [ ] Szópármodellel, mohó választással, hogy ne legyen benne véletlen
  Mindenki a leggyakoribb időpontot kapná.
:::

:::solution for=k-valaszt-eszkoz
Sablonnal.

Modell oda való, ahol a megfogalmazás a nehéz. Itt a mondat kész, csak az adat változik, az pedig megvan a nyilvántartásban.
:::

:::check id=k-valaszt-kornyezet objective=o5 kind=choose
Három hétnyi eseménynaplód van, naponta húsz sorral. A következő eseményt szeretnéd megjósolni. Mivel kezdesz?

- [ ] Ötszavas környezettel, mert az látja a legtöbbet
  Ennyi adatból szinte minden ötös egyedi: a legtöbb kérdésre nem volna válasz.
- [ ] Egyszavas környezettel, és ezzel kész is
  Kiindulásnak jó, de nem derül ki, hogy kettővel jobb lett volna-e.
- [x] Egy- és kétszavas modellel, mindkettőt az utolsó, félretett napokon mérve
  Kevés adathoz rövid környezet való, a döntést pedig a mérés hozza meg.
:::

:::solution for=k-valaszt-kornyezet
Két rövid környezet, közös mérés.

A „melyik a jobb” kérdésre mérés felel, a „mivel érdemes próbálkozni” kérdésre az adat mennyisége.
:::

## Vizsgafeladat

:::exam id=v-visszalepes objective="o5 o4" check=v_visszalepes
**Két szó, és ha nem megy, egy.** A [19. példa](example:ex11) mérésében az egyszavas modell 10, a kétszavas 9 darabot talált el. Mindkettő tud olyat, amit a másik nem. Írj olyan jóslást, amely mindkettőt használja:

1. A `tanit(mondatok, n)` a megszokott modellt adja; a mondatok már felbontott, szóközzel tagolt szövegek, a kulcs az előző `n` darab tuple-je, az elején `"<"` jelekkel.
2. A `josol(ketto, egy, elozmeny)` a következő darabot adja. Az `elozmeny` az eddigi darabok listája, legalább két elemmel. Előbb a kétszavas modellt kérdezd; ha azt a környezetet nem ismeri, az egyszavasat; ha azt sem, az eredmény `None`. Mindig a leggyakoribb folytatás nyer, egyenlőségnél az elsőként látott.
3. A `talalatok(ketto, egy, mondatok)` megszámolja, hány darabot talál el a `josol` a megadott mondatokban, a pontot is beleértve.

Szövegben válaszolj: ha a közös modell többet talál el, következik-e ebből, hogy kevesebb hamis mondatot ír?
:::

:::solution for=v-visszalepes
A két modell ugyanazzal a függvénnyel készül, csak az `n` más. A jóslás sorrendje a lényeg: a pontosabb, de hiányosabb forrás az első, a biztosabban válaszoló a második.

```python id=ex14 level=3
def tanit(mondatok, n):
    """Az előző n darab tuple-je -> {következő darab: hányszor}."""
    modell = {}
    for mondat in mondatok:
        darabok = ["<"] * n + mondat.split()
        for hely in range(n, len(darabok)):
            kulcs = tuple(darabok[hely - n : hely])
            folytatasok = modell.setdefault(kulcs, {})
            folytatasok[darabok[hely]] = folytatasok.get(darabok[hely], 0) + 1
    return modell

def josol(ketto, egy, elozmeny):
    """Két szóból; ha az ismeretlen, egyből; ha az is, None."""
    folytatasok = ketto.get(tuple(elozmeny[-2:]))
    if folytatasok is None:
        folytatasok = egy.get(tuple(elozmeny[-1:]))
    if folytatasok is None:
        return None
    return max(folytatasok, key=lambda szo: folytatasok[szo])

def talalatok(ketto, egy, mondatok):
    """Hány darabot talál el a jóslás?"""
    db = 0
    for mondat in mondatok:
        darabok = ["<", "<", *mondat.split()]
        for hely in range(2, len(darabok)):
            db += josol(ketto, egy, darabok[:hely]) == darabok[hely]
    return db

TANITO = [
    "a mentés sikeresen lefutott .", "a mentés hibával leállt .", "a webszerver sikeresen elindult .",
    "a webszerver hibával leállt .", "az adatbázis sikeresen elindult .", "az adatbázis lassan válaszol .",
    "éjjel az adatbázis sikeresen elindult .", "ma a webszerver hibával leállt .", "ma a mentés hibával leállt .",
]
FELRETETT = [
    "éjjel a mentés sikeresen lefutott .", "ma a webszerver sikeresen elindult .",
    "a levelező sikeresen elindult .", "éjjel a levelező hibával leállt .",
]
ketto, egy = tanit(TANITO, 2), tanit(TANITO, 1)
print("közösen:", talalatok(ketto, egy, FELRETETT))
print(josol(ketto, egy, ["a", "mentés", "sikeresen"]))
print(josol(ketto, egy, ["a", "levelező", "sikeresen"]))
print(josol(ketto, egy, ["a", "levelező"]))
```

```output for=ex14
közösen: 12
lefutott
elindult
None
```

**A szöveges kérdés.** Nem következik. A találat azt méri, hányszor írta ugyanazt a darabot, mint a félretett szöveg. Egy mondat akkor is lehet hamis, ha minden darabja a legvalószínűbb volt. A jobb jóslás általában értelmesebb szöveget ad, de az igazságot ezután is a forrással kell összevetni.

**Értékelés.** A megoldás jó, ha a sorrend helyes, az ismeretlen környezet nem hiba, hanem visszalépés, és a félretett mondatok sehol nem kerülnek a tanításba. A szöveges válasz akkor teljes, ha megnevezi, mit mér a találat, és mit nem.
:::

:::explain for=ex14
- L1-10: A tanítás a [17. példa](example:ex10) függvénye.
- L14: Először a két utolsó darabbal kérdezünk. Ha ez a kulcs nincs meg, a `get` eredménye `None`.
- L15-16: Csak ilyenkor lépünk vissza egyetlen szóra. A sorrend számít: a pontosabb forrás az első.
- L17-18: Ha egyik sem ismeri a környezetet, nincs jóslat, és ezt meg is mondjuk.
- L25: Két kezdőjel kell, mert a kétszavas modellhez ennyi előzmény tartozik.
- L26-27: Minden helyen csak az addigi darabokat kapja meg a jóslás, a valódi folytatást nem. Különben puskázna.
- L40: Két modell ugyanabból a szövegből.
- L41: Közösen többet találnak el, mint bármelyik külön.
- L42-43: A mentésnél a két szó dönt; a levelezőnél a kétszavas környezet ismeretlen, ezért az egyszavas segít.
- L44: A `levelező` szót egyik modell sem ismeri: ezt a program be is vallja.
:::

## A saját programod

:::project id=pj-modell builds_on="P5 P7 F3" thread=model check=pj_modell
**A nyelvi modelled, 1. változat.** Új program indul, amely végigkísér a könyvön: később szórészekkel, valószínűségszámítással és egy kis neurális hálóval bővül. Most a szópármodell a feladat, tetszőleges szövegen.

**Mit tudjon a program?** Két szakasza van.

**Tanítás.** Soronként egy mondatot olvas, üres sorig. A darabok kisbetűs szavak; a `.`, a `,`, az `!` és a `?` önálló darab. Ha egy mondat végén nincs `.`, `!` vagy `?`, a program egy pontot tesz hozzá. Az üres sor után ezt írja ki:

| Sor | Jelentése |
| --- | --- |
| `Mondatok: 6` | a tanítómondatok száma |
| `Szókincs: 13` | hány különböző darab van, az írásjelekkel együtt |
| `Szópárok: 19` | hány **különböző** szomszédos pár van; a mondatkezdés is pár |

**Kérdések.** Utána soronként egy kérést olvas, megint üres sorig:

- `írj 3 7` (vagy `irj 3 7`): három mondatot ír, a 7-es maggal. Egy sor alakja: `1. a mentés sikeresen elindult . [új]`. A végén `[másolat]` áll, ha a mondat szerepelt a tanítószövegben. Egy mondat mondatzáró jelig tart, de legfeljebb 30 darab. Ugyanaz a kérés mindig ugyanazt írja ki.
- Bármi más: a beírt szöveg **utolsó** darabjának folytatásai, csökkenő gyakoriság szerint, egyenlőségnél az elsőként látott elöl: `sikeresen -> elindult 67% (2), lefutott 33% (1)`. Ha ilyen darabot nem látott, vagy sosem követte semmi: `Nem tudom: banán`.

**Amit te döntesz el:** milyen függvényekre bontod, és milyen alakban tárolod a mondatokat ahhoz, hogy a `[másolat]` jelzés pontos legyen. Tervezd meg, hogyan próbálod ki a sorsolást, ha a pontos mondatot nem tudod előre.
:::

:::hint for=pj-modell level=1
A bontás, a tanítás és a mondatírás a [2. példa](example:ex2), a [6. példa](example:ex4) és a [13. példa](example:ex8) továbbfejlesztése. A kérdésfeldolgozást hagyd a végére; addig egy rögzített mondatlistával próbáld a függvényeket. A sorsolást úgy ellenőrizd, hogy a kiírt mondat **minden párját** megkeresed a modellben.
:::

:::hint for=pj-modell level=2
A mondatokat felbontva, kezdőjellel tárold egy listában: így a `[másolat]` egyetlen `in`. A különböző párok száma a belső szótárak hosszának összege. Az `írj` kérés akkor felismerhető, ha a sor három részből áll, az első `írj` vagy `irj`, a másik kettő pedig `isdecimal()`. A `random.seed` hívása a kérés feldolgozásának elején legyen.
:::

:::solution for=pj-modell
A program négy függvényre épül: bontás, tanítás, mondatírás és folytatások kiírása. A főprogram csak beolvas és kiválasztja, melyiket hívja. Így egyenként is kipróbálhatók, billentyűzet nélkül.

A magot minden `írj` kérés elején beállítjuk. Ha csak a program indulásakor tennénk, a harmadik kérés eredménye attól függne, hány mondatot írt előtte a program, és nem lehetne egyetlen sorral megismételni.

Próbáld ki a saját szövegeiddel: húsz sor egy régi csevegésből, egy vers, receptek. Melyiknél ír értelmesebbet? Miért segít, ha a mondatok hasonlítanak egymásra? A következő változat a [27. fejezetben](chapter:A2a) készül, ahol már nem egész szavakkal, hanem szórészekkel dolgozik.
:::

### Önálló program

Ez a program zárja a szakaszt. Nincs hozzá kiinduló kód és hasonló példa. Olvasd el a leírást, írd meg a tervedet, és csak utána kezdj kódot írni.

:::project id=pj-rejtjel builds_on="P4 P7 F3 M1" check=pj_rejtjel
**A rejtjeles képeslapok.** Egy padláson talált dobozban száz éves képeslapok vannak. Az írójuk minden betűt ugyanannyival tolt el az ábécében: 3-as eltolásnál az `a` helyett `d`, a `b` helyett `e`, a `z` helyett `c` áll. Az eltolás laponként más, és sehol nincs feljegyezve. Van viszont néhány **olvasható** levél ugyanattól az embertől, tehát tudható, milyen szavakat használt.

A program előbb az olvasható leveleket kapja meg, soronként, üres sorig; aztán a rejtjeles lapokat, soronként egyet, szintén üres sorig. Minden laphoz ezt írja ki:

| Eset | Kimenet |
| --- | --- |
| megfejthető | `Eltolás: 3` és a következő sorban `Üzenet: Kedves Anna! …` |
| nem fejthető meg | `Eltolás: ismeretlen` |

A végén egyetlen sor: `Megfejtve: 2/3`.

A szabályok:

- Csak az angol ábécé 26 betűje tolódott el. Az ékezetes betűk, a számok, a szóközök és az írásjelek változatlanok. A nagybetű nagybetű maradt.
- Az eltolás 0 és 25 közötti szám; a 0 is előfordul, az olvasható lap.
- Egy eltolás akkor fogadható el, ha a visszafejtett lapnak legalább **három különböző** szava szerepel az olvasható levelekben. A kis- és nagybetű, valamint a szóhoz tapadó `.`, `,`, `!` és `?` nem számít.
- Ha több eltolás is elfogadható, a legtöbb ismert szót adó nyer.

**Amit te döntesz el:** minden mást. Hogyan tolsz vissza egy betűt úgy, hogy az ábécé elején ne lógjon ki? Hogyan méred meg, mennyire jó egy próbálkozás? A tervhez fejts meg kézzel egy rövid szót, például ezt, 3-as eltolással: `Dqqd`.
:::

:::hint for=pj-rejtjel level=1
Kezdd egyetlen betű visszatolásával, és próbáld ki a határon: `a`, `c`, `z`, `A`. Utána egy teljes lap jön, adott eltolással. A kulcskérdés csak ezután: mivel csak 26 lehetőség van, mindet kipróbálhatod. Honnan tudja a program, hogy egy visszafejtett szöveg „magyarul van”?
:::

:::hint for=pj-rejtjel level=2
Egy kisbetűre: `chr((ord(k) - ord("a") - eltolas) % 26 + ord("a"))`; a `%` gondoskodik a körbefordulásról, negatív számnál is. Az ismert szavak egy halmazba kerülnek, a mérce pedig a két szóhalmaz közös elemeinek száma. A `max(range(26), key=...)` egyenlőségnél az elsőt adja; a végén nézd meg, elérte-e a hármat.
:::

:::solution for=pj-rejtjel
A titkosírás attól feltörhető, hogy a megfejtő **tud valamit a szövegről**. Az olvasható levelek ugyanazt a szerepet töltik be, mint a modellnél a tanítószöveg: ezek mondják meg, mi szokott előfordulni.

A „nem fejthető meg” itt teljes értékű válasz. A legjobb eltolás mindig létezik, hiszen 26 közül valamelyik a legtöbb pontot kapja; attól még lehet értelmetlen. A háromszavas küszöb választja el a jó megfejtést a véletlen egyezéstől.

Kérdések a saját megoldásodhoz. Mi történne, ha a szavak helyett azt néznéd, mely **betűpárok** gyakoriak, ahogy az [5. feladatban](task:gy-nyelv)? Mikor jobb az egyik, mikor a másik? Mennyire nőne a munka, ha nem 26, hanem egymillió lehetőség volna? A mai titkosítások részben azért biztonságosak, mert a lehetőségek száma felfoghatatlanul nagyobb ennél.
:::

```python solves=pj-rejtjel
ELFOGADHATO = 3


def visszatol(szoveg, eltolas):
    """A szöveg az eltolás visszafordítása után; csak a 26 angol betű változik."""
    kesz = ""
    for betu in szoveg:
        if "a" <= betu <= "z":
            betu = chr((ord(betu) - ord("a") - eltolas) % 26 + ord("a"))
        elif "A" <= betu <= "Z":
            betu = chr((ord(betu) - ord("A") - eltolas) % 26 + ord("A"))
        kesz += betu
    return kesz


def szavak(szoveg):
    """A különböző szavak, kisbetűvel, írásjelek nélkül."""
    return {szo.strip(".,!?") for szo in szoveg.lower().split()} - {""}


ismert = set()
sor = input("Olvasható levél (üres: vége): ")
while sor.strip():
    ismert |= szavak(sor)
    sor = input("Olvasható levél (üres: vége): ")

lapok = 0
megfejtve = 0
lap = input("Rejtjeles lap (üres: vége): ")
while lap.strip():
    lapok += 1
    pontok = [len(szavak(visszatol(lap, eltolas)) & ismert) for eltolas in range(26)]
    legjobb = pontok.index(max(pontok))
    print()
    if pontok[legjobb] >= ELFOGADHATO:
        megfejtve += 1
        print("Eltolás:", legjobb)
        print("Üzenet:", visszatol(lap, legjobb))
    else:
        print("Eltolás: ismeretlen")
    lap = input("Rejtjeles lap (üres: vége): ")

print()
print(f"Megfejtve: {megfejtve}/{lapok}")
```

:::summary
- A nyelvi modell egy megkezdett szöveghez megadja, mi következhet, és mekkora eséllyel. A legegyszerűbb a szópármodell: egy szótár, amely darabszámokat őriz.
- A szöveget előbb darabokra (tokenekre) bontjuk. Tanításkor és használatkor ugyanaz a bontás kell.
- Az esély a pár darabszáma osztva a sor összegével. A 0 azt jelenti: nem láttam. A 100% egyetlen példából is kijöhet.
- A mohó választás mindig a leggyakoribbat adja, a súlyozott sorsolás az arányok szerint húz. A mag miatt az eredmény megismételhető.
- A szöveg körben készül: esélyek, választás, hozzáfűzés. Igazságot egyik lépés sem vizsgál, ezért a folyékony mondat lehet hamis. Az ellenőrzés külön lépés, a forrás alapján.
- A hosszabb környezethez több adat kell, különben a modell bemagol. Döntés előtt félretett szövegen mérj.
- Következik a [12. fejezet](chapter:D1): a programjaid kilépnek a StackLabból, a saját szerkesztődbe és terminálodba.
:::
