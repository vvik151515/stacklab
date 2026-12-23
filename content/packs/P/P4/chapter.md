---
id: P4
title: "Ismétlés: ciklusok"
title_en: "Repetition: loops"
standard: 2
status: complete
objectives:
  - {id: o1, text: "A while ciklussal addig ismételsz egy lépést, amíg egy feltétel igaz, és felismered, mitől lesz egy ciklus végtelen.", competency: python}
  - {id: o2, text: "Tetszőleges számú bemeneti sort feldolgozol egy záró jelig (üres sorig), és közben számolsz, összegzel, legnagyobbat keresel.", competency: python}
  - {id: o3, text: "A break és a continue utasítással kilépsz a ciklusból, illetve átugrod egy elem feldolgozását, például a hibás bemenetet.", competency: python}
  - {id: o4, text: "A for ciklussal és a range függvénnyel adott számú ismétlést írsz, és egy szöveg karakterein végighaladsz.", competency: python}
  - {id: o5, text: "A ciklus else ágával megkülönbözteted a sikeres keresést a sikertelentől, és egy ciklust nyomkövető táblázattal kézzel is végigkövetsz.", competency: python}
terms: [ciklus, ciklusmag, ciklusváltozó, végtelen ciklus, záró jel, gyűjtőváltozó, iteráció, újrapróbálás]
exempt: {}
---

# Ismétlés: ciklusok

A [3. fejezet](chapter:P3) szervermonitora már dönt: riaszt, ha baj van. De egyetlen szervert néz, egyszer. Ha tíz szerver van, tízszer kell elindítani; ha a felhasználó elgépel egy számot, a program leáll, és kezdheti elölről. Egy naplófájl ezer sorából pedig egyetlen sort sem tud feldolgozni. Ehhez **ismétlés** kell:

- addig kérdezni, amíg érvényes választ nem kapunk;
- annyi sort feldolgozni, amennyi jön, és közben számolni (hány hiba, mennyi az összeg, mi a legnagyobb);
- egy szöveg minden karakterét megvizsgálni;
- pontosan adott számú lépést megtenni, például ötször újrapróbálni.

A ciklus nyelvtana néhány sor. A nehezebb kérdés az, hogyan jut el valaki egy feladattól a ciklusig: mi ismétlődik, meddig, és mit kell közben megjegyezni. Erről külön rész szól.

A fejezet végén a szervermonitor egymás után több szervert ellenőriz, minden adatot addig kér, amíg érvényes nem lesz, és a végén összesítést ír.

:::prereq chapter=P3
A [3. fejezetből](chapter:P3) ezekre lesz szükség:

- Az összehasonlítás (`<`, `>=`, `==`, `!=`) logikai értéket ad: `True` vagy `False`.
- Az `if`–`elif`–`else` az első igaz feltétel ágát hajtja végre. A kódblokkot a négy szóközös behúzás jelöli, és az `if` sora kettősponttal végződik.
- Az `and`, az `or` és a `not` feltételeket köt össze; a kiértékelés rövidzáras.
- Hamis a `False`, a nulla és az üres szöveg (`if not sor:`).
- Az `in` részszöveget keres: `" ERROR " in sor`.
- A bemenetet előbb ellenőrizzük (`isdecimal`), és csak utána alakítjuk számmá.
:::

## Ismétlés feltétellel: while

A [[ciklus]] egy programrészt ismétel. A `while` („amíg”) ciklus addig hajtja végre a [[ciklusmag]]ot, amíg a feltétele igaz. Olyan, mint egy `if`, amely a blokkja végén visszaugrik, és újra megvizsgálja a feltételt.

Egy lemezen most 365 GB foglalt, és ez naponta 20 GB-tal nő. Hányadik napon éri el a 450 GB-os figyelmeztetési szintet? Számold végig előbb kézzel, és közben figyeld, mit csinálsz:

- 365 még 450 alatt van. Hozzáadok 20-at: 385. Ez az 1. nap.
- 385 még 450 alatt van. Hozzáadok 20-at: 405. Ez a 2. nap.
- 405 még 450 alatt van. Hozzáadok 20-at: 425. Ez a 3. nap.

Ugyanaz a három lépés jön újra és újra: megnézed, alatta van-e még; hozzáadsz 20-at; számolsz egy napot. A program pontosan ezt írja le, de csak egyszer:

```python id=ex1 level=1 vary="foglalt:300:470:5" flow=open
foglalt = 365
nap = 0
while foglalt < 450:
    foglalt += 20
    nap += 1
    print(f"{nap}. nap: {foglalt} GB")
print(f"A 450 GB-os küszöb elérése: {nap}. nap")
```

```output for=ex1
1. nap: 385 GB
2. nap: 405 GB
3. nap: 425 GB
4. nap: 445 GB
5. nap: 465 GB
A 450 GB-os küszöb elérése: 5. nap
```

:::explain for=ex1
- L1-2: A kiinduló állapot: ennyi a foglalt hely, és még egy nap sem telt el. Mindkettő a ciklus előtt áll, mert csak egyszer kell beállítani.
- L3: Az első lépés, a kérdés. Amíg igaz, a behúzott sorok lefutnak, és a program visszatér ide.
- L4-6: A másik két lépés és a kiírás. A `foglalt += 20` gondoskodik arról, hogy a válasz egyszer „nem” legyen.
- L7: Nincs behúzva, ezért csak a ciklus után, egyszer fut le.
:::

Állítsd a kezdőértéket 450-re vagy fölé. A kérdésre már elsőre „nem” a válasz, ezért a ciklusmag **egyszer sem** fut le, és a 0. nap jön ki. Ez helyes: a lemez már ma a küszöbön van.

:::figure id=f-nyomkovetes src=ciklus-nyomkovetes.svg alt="Táblázat négy oszloppal: mikor, nap, foglalt, a feltétel. Kezdet: 0, 365, 365 < 450 igaz. 1. kör után: 1, 385, igaz. 2. kör után: 2, 405, igaz. 3. kör után: 3, 425, igaz. 4. kör után: 4, 445, igaz. 5. kör után: 5, 465, 465 < 450 hamis, piros kiemeléssel. Alatta: a feltétel minden kör elején kiértékelődik; az 5. kör után hamis, ezért a ciklus véget ér."
Nyomkövető táblázat. Egy ciklust papíron úgy követsz végig, hogy soronként felírod a változók értékét és a feltételt. A StackLab **Lépésenként** gombja ugyanezt mutatja.
:::

:::concept id=fo-while covers="while" title="Ismétlés feltétellel: while"
**Milyen problémát old meg?** Sok feladatnál előre nem tudni, hányszor kell valamit megismételni: hány nap múlva telik meg a lemez, hányszor gépel rosszul a felhasználó, hány sor van egy naplóban. A `while` addig ismétel, amíg a helyzet ezt kívánja.

**Hogyan működik?** A `while feltétel:` után a behúzott sorok a ciklusmag. A Python megvizsgálja a feltételt; ha igaz, végrehajtja a ciklusmagot, majd visszatér a feltételhez. Ha a feltétel hamis (akár már az első vizsgálatkor), a ciklusmag kimarad, és a program a ciklus utáni sorral folytatódik. Egy kör (egy [[iteráció]]) a ciklusmag egyszeri végrehajtása.

**Miről ismered fel?** A feladatban „amíg”, „addig, míg”, „hányadik”, „mikor éri el” szerepel, és a lépések számát te sem tudod előre megmondani. Ha kézzel számolva ugyanazt a mondatot ismétled, a mondat a ciklusmag, az pedig, amikor abbahagyod, a feltétel ellentéte.

**Mire figyelj?** A ciklusmagnak meg kell változtatnia valamit, amitől a feltétel egyszer hamis lesz; ha nem teszi, a ciklus soha nem áll meg: ez a [[végtelen ciklus]]. A StackLab egy idő után leállítja a futást; egy terminálban a Ctrl+C szakítja meg. A számlálókat és az összegeket a ciklus **előtt** kell kezdőértékre állítani, különben minden körben újraindulnak.
:::

:::claim id=c-while
A `while` ciklus ismételten kiértékeli a feltételt, és amíg igaz, végrehajtja a ciklusmagot; ha a feltétel hamis (akár már az első vizsgálatkor), a ciklus véget ér.
:::

:::exercise id=pb-hetek objective=o1 kind=program ladder=try check=pb_hetek
**Mikorra jön össze?** Egy 96 000 forintos eszközre hetente 15 000 forintot teszel félre. Hány hét múlva van meg az ára? Hetente add hozzá az összeget, és a végén ezt írd ki: `7 hét`. Az ellenőrzés más árral és más heti összeggel is kipróbálja.
:::

```python starter=pb-hetek
ar = 96000
heti = 15000
```

```python solves=pb-hetek
ar = 96000
heti = 15000
van = 0
het = 0
while van < ar:
    van += heti
    het += 1
print(het, "hét")
```

:::hint for=pb-hetek level=1
Számold végig kézzel az első három hetet. Két dolgot írsz fel közben: mennyi van már, és hányadik hét ez. Abbahagyod, amikor megvan az ár, tehát addig folytatod, **amíg** kevesebb van.
:::

:::solution for=pb-hetek
A feltétel `van < ar`. Nézd meg azt az esetet is, amikor pont kijön: 60 000 forint, heti 15 000. A 4. hét után `60000 < 60000` hamis, a ciklus megáll. A `<=` jellel lenne egy fölösleges ötödik hét.

Osztással és fölfelé kerekítéssel is kiszámolható. A ciklus akkor válik nélkülözhetetlenné, ha a lépések nem egyformák, például minden hónapban többet teszel félre.
:::

:::exercise id=pb-nemall objective=o1 kind=debug endless=true ladder=try check=pb_nemall
**Nem áll meg.** Egy akkumulátor 20 százalékról indul, és negyedóránként 15 százalékot töltődik. A program azt írja ki, hány negyedóra múlva lesz tele. Ha futtatod, nem jön eredmény, és egy idő után a StackLab leállítja. Írd fel papíron a `toltes` egymás utáni értékeit, keresd meg, miért nem lesz a feltétel soha hamis, és javítsd ki.
:::

```python starter=pb-nemall
toltes = 20
negyedora = 0
while toltes != 100:
    toltes += 15
    negyedora += 1
print(negyedora, "negyedóra")
```

```python solves=pb-nemall
toltes = 20
negyedora = 0
while toltes < 100:
    toltes += 15
    negyedora += 1
print(negyedora, "negyedóra")
```

:::hint for=pb-nemall level=1
20, 35, 50, 65, 80, 95, és utána? Van olyan kör, amikor a `toltes` pontosan 100?
:::

:::solution for=pb-nemall
A 95 után 110 jön, a 100 kimarad. A `toltes != 100` ezért mindig igaz. A `toltes < 100` már a 110-nél hamis.

A tanulság nem csak erre a programra szól: ha egy érték lépésekben változik, a megálláshoz ne pontos egyezést várj, hanem azt nézd, **elérte vagy túllépte-e** a határt.
:::

## Addig olvas, amíg jön: a záró jel

Egy naplórészletet a felhasználó soronként másol be. A program nem tudja előre, hány sor jön, ezért egy megállapodás kell: az **üres sor** jelzi a végét. Ez a [[záró jel]]. A minta: olvass be egy sort a ciklus előtt, és a ciklusmag végén mindig a következőt.

```python id=ex2 level=2
darab = 0
sor = input("Naplósor (üres sor: vége): ")
while sor != "":
    darab += 1
    sor = input("Naplósor (üres sor: vége): ")
print()
print(f"Beolvasott sorok: {darab}")
```

```stdin for=ex2
2026-12-22 03:14:07 ERROR disk full
2026-12-22 03:15:00 INFO backup started

```

```output for=ex2
Naplósor (üres sor: vége): Naplósor (üres sor: vége): Naplósor (üres sor: vége): 
Beolvasott sorok: 2
```

:::explain for=ex2
- L2: Az első sort még a ciklus előtt olvassuk be, hogy a feltételnek legyen mit megvizsgálnia.
- L3-4: Amíg a sor nem üres, feldolgozzuk. A feldolgozás itt csak számolás.
- L5: A következő sor beolvasása. Ha ez hiányozna, a `sor` értéke soha nem változna, és a ciklus az első sort számolná a végtelenségig.
- L6: Az üres `print()` azért kell, hogy az összesítés ne a kérdések végére kerüljön.
:::

## Kilépés és átugrás: break és continue

Az előző minta a beolvasást kétszer írja le. Gyakran egyszerűbb a „mindig ismételj, és lépj ki, ha kell” szerkezet: a `while True:` feltétele mindig igaz, a kilépésről a `break` gondoskodik. A `continue` pedig egy kört szakít meg: a hibás bemenetet átugorja, és a következővel folytatja.

```python id=ex3 level=2
osszeg = 0
while True:
    szoveg = input("Lemezméret GB-ban (üres: vége): ").strip()
    if szoveg == "":
        break
    if not szoveg.isdecimal():
        print(f"  kihagyva: {szoveg!r} nem egész szám")
        continue
    osszeg += int(szoveg)
print(f"Összesen: {osszeg} GB")
```

```stdin for=ex3
500
1TB
250

```

```output for=ex3
Lemezméret GB-ban (üres: vége): Lemezméret GB-ban (üres: vége):   kihagyva: '1TB' nem egész szám
Lemezméret GB-ban (üres: vége): Lemezméret GB-ban (üres: vége): Összesen: 750 GB
```

:::explain for=ex3
- L2: A feltétel mindig igaz, a ciklus csak a `break`-kel ér véget. A beolvasás így elég egyszer, a kör elején.
- L4-5: Üres sor: vége. A `break` után a program rögtön a ciklus utáni sorral folytatja.
- L6-8: Ha a szöveg nem csak számjegyekből áll, jelezzük, és a `continue` kihagyja a kör maradékát. A `!r` idézőjelekkel írja ki a szöveget, ahogy a `repr`.
- L9: Ide már csak érvényes szám juthat el, ezért nem kell `else`.
:::

:::figure id=f-break src=break-continue.svg alt="Egy szaggatott keretben a while True ciklus négy lépése egymás alatt: szoveg = input, if szoveg == üres: break, if not szoveg.isdecimal(): continue, osszeg += int(szoveg). A break dobozából piros nyíl vezet ki a keretből a ciklus utáni print sorhoz. A continue dobozából narancs nyíl vezet vissza a ciklus elejére, az utolsó dobozból kék nyíl szintén. Mellette: a break kilép a ciklusból; a continue a kör hátralévő részét kihagyja és a következő kör elejére ugrik; a while True magától soha nem áll meg."
A `break` és a `continue` útja. A `break` a ciklus utáni sorra, a `continue` a ciklus elejére visz.
:::

:::concept id=fo-break covers="break-continue" title="Kilépés és átugrás: break és continue"
**Milyen problémát old meg?** A ciklus feltételét csak a kör elején vizsgálja a Python, de a kilépés oka gyakran a kör közepén derül ki: a beolvasott sor üres, megvan a keresett elem. Ugyanígy egy hibás bemenetet nem kell feldolgozni, de a ciklust sem kell miatta leállítani. A `break` és a `continue` ezt a két helyzetet kezeli.

**Hogyan működik?** A `break` azonnal befejezi a legbelső ciklust, amelyben áll; a program a ciklus utáni első sorral folytatódik. A `continue` a ciklusmag hátralévő részét kihagyja, és a következő körrel folytatja (a `while`-nál a feltétel újbóli vizsgálatával). Mindkettő csak cikluson belül állhat, és jellemzően egy `if` ágában.

**Miről ismered fel?** A kilépés oka a kör **közepén** derül ki: beolvastad, és üres; megnézted, és megvan. Erre való a `break`. A `continue` akkor kell, ha a feladat azt mondja: „hagyd ki”, „ne számítson bele”, de a többivel menj tovább.

**Mire figyelj?** A `while True:` ciklusban minden útnak el kell jutnia egy `break`-hez, különben a ciklus végtelen. A `continue` előtt a ciklusnak már tovább kell lépnie (a következő sort beolvasnia), különben ugyanazt az elemet dolgozza fel újra és újra. Egymásba ágyazott ciklusoknál a `break` csak a belsőből lép ki.
:::

:::claim id=c-break
A `break` a legbelső körülvevő ciklust fejezi be, a `continue` pedig a legbelső körülvevő ciklus következő körével folytatja.
:::

:::exercise id=pb-beallitasok objective=o3 kind=modify ladder=try check=pb_beallitasok
**Ami nem beállítás.** Egy beállításfájl sorait másolod be, üres sorral a végén. A program megszámolja a sorokat, de a `#` jellel kezdődőeket is, pedig azok csak megjegyzések. Írd át úgy, hogy ezeket hagyja ki.
:::

```python starter=pb-beallitasok
darab = 0
while True:
    sor = input("> ").strip()
    if sor == "":
        break
    darab += 1
print("Beállítások:", darab)
```

```python solves=pb-beallitasok
darab = 0
while True:
    sor = input("> ").strip()
    if sor == "":
        break
    if sor.startswith("#"):
        continue
    darab += 1
print("Beállítások:", darab)
```

```python solves=pb-beallitasok alt="Csak akkor számol, ha kell"
darab = 0
while True:
    sor = input("> ").strip()
    if sor == "":
        break
    if not sor.startswith("#"):
        darab += 1
print("Beállítások:", darab)
```

:::hint for=pb-beallitasok level=1
Hol dől el, hogy a sor számít-e: a beolvasás előtt, közte és a számolás között, vagy a számolás után? Melyik szó mondja azt, hogy „ezzel ne foglalkozz, jöjjön a következő”?
:::

:::solution for=pb-beallitasok
A vizsgálat helye a kilépés után és a számolás előtt van: a `#`-os sornál a `darab` növelése kimarad, de a ciklus megy tovább.

**A két megoldás összevetése.** Itt mindkettő jó, mert a feldolgozás egyetlen sor. Ha tíz sor volna, a második változatban mind a tízet be kellene húzni egy `if` alá. A `continue` előre kiszűri, ami nem kell, és a lényeg egy szinttel kijjebb marad.
:::

## Amit közben meg kell jegyezni: a gyűjtőváltozó

A ciklusmag minden körben új adatot kap, és az előző elveszik. Ha a végén az **összes** adatról akarsz mondani valamit, menet közben kell feljegyezned. Az a változó, amelyikben gyűjtöd, a [[gyűjtőváltozó]].

Képzeld el, hogy valaki számokat olvas fel neked, és csak egyetlen kis cetlire írhatsz. Mi áll a cetlin az elején, és mit teszel vele minden új számnál?

| Mit kérdeznek a végén? | A cetlin az elején | Minden új számnál |
| --- | --- | --- |
| Hány szám volt? | 0 | eggyel növeled |
| Mennyi az összegük? | 0 | hozzáadod |
| Mennyi az átlaguk? | két cetli: darab és összeg | mindkettőt vezeted, a végén osztasz |
| Melyik a legkisebb? | még semmi | az elsőt felírod, utána csak kisebbre cseréled |
| Volt-e köztük 100 fölötti? | „nem” | ha találsz, átírod „igen”-re, és többé nem írod vissza |

Egy program négy cetlivel, amely válaszidőket olvas:

```python id=ex12 level=2
darab = 0
osszeg = 0
legkisebb = 0
volt_lassu = False
while True:
    szoveg = input("Válaszidő (ms, üres: vége): ").strip()
    if szoveg == "":
        break
    ido = int(szoveg)
    darab += 1
    osszeg += ido
    if darab == 1 or ido < legkisebb:
        legkisebb = ido
    if ido > 100:
        volt_lassu = True
print()
if darab > 0:
    print(f"{darab} mérés, átlag {osszeg / darab:.1f} ms")
    print(f"Leggyorsabb: {legkisebb} ms, volt 100 ms fölötti: {volt_lassu}")
```

```stdin for=ex12
48
130
12
20

```

```output for=ex12
Válaszidő (ms, üres: vége): Válaszidő (ms, üres: vége): Válaszidő (ms, üres: vége): Válaszidő (ms, üres: vége): Válaszidő (ms, üres: vége): 
4 mérés, átlag 52.5 ms
Leggyorsabb: 12 ms, volt 100 ms fölötti: True
```

:::explain for=ex12
- L1-4: A négy cetli, mind a ciklus előtt. Ha bármelyik a ciklusba kerül, minden körben üresen kezdi.
- L12-13: Az első mérést mindig felírjuk, akármekkora. Enélkül a 0 kezdőérték maradna a legkisebb, és olyan időt írnánk ki, amelyet senki nem mért.
- L14-15: Csak egy irányba változik. Ha egy `else` ág visszaírná `False`-ra, a végén csak az utolsó mérésről tudnánk.
- L17-19: Az átlag osztás, ezért csak akkor számoljuk, ha volt mit mérni. Üres bemenetnél nullával osztanánk.
:::

:::concept id=fo-gyujto title="Gyűjtőváltozó"
**Milyen problémát old meg?** Egy ciklus egyszerre csak egy elemet lát. Ahhoz, hogy a végén az egészről tudj valamit, az addig látottakból meg kell őrizni egy keveset: egy darabszámot, egy összeget, az eddigi legkisebbet.

**Hogyan működik?** Három helyen szerepel. A ciklus **előtt** kezdőértéket kap; a ciklus**magban** minden elem után frissül; a ciklus **után** felhasználjuk. A jó kezdőérték az, ami akkor igaz, amikor még egyetlen elemet sem láttál.

**Miről ismered fel?** A kérdés az összes elemre vonatkozik: hány, mennyi összesen, melyik a legnagyobb, melyik az első, volt-e köztük olyan.

**Mire figyelj?** A legkisebbnél és a legnagyobbnál a 0 csak akkor jó kezdőérték, ha tudod, hogy az adatok nem lehetnek alatta, illetve fölötte. Ha nem tudod, az első elemből indulj.
:::

:::exercise id=pb-hideg objective=o2 kind=program ladder=try check=pb_hideg
**A leghidegebb éjszaka.** A program egész fokokat olvas üres sorig, a beolvasás kész. Egészítsd ki úgy, hogy a végén kiírja a legkisebbet: `Leghidegebb: -7 fok`. Legalább egy szám biztosan jön, de lehet, hogy mind fagypont fölötti, és az is, hogy mind alatta van.
:::

```python starter=pb-hideg
while True:
    szoveg = input("Fok (üres: vége): ").strip()
    if szoveg == "":
        break
    fok = int(szoveg)
```

```python solves=pb-hideg
darab = 0
legkisebb = 0
while True:
    szoveg = input("Fok (üres: vége): ").strip()
    if szoveg == "":
        break
    fok = int(szoveg)
    darab += 1
    if darab == 1 or fok < legkisebb:
        legkisebb = fok
print(f"Leghidegebb: {legkisebb} fok")
```

:::hint for=pb-hideg level=1
Játszd végig ezt: 5, 3, 8. Mi áll a cetlin az első szám előtt, és mi az első szám után? Ha 0-val kezdtél, rossz válasz jön ki.
:::

:::solution for=pb-hideg
A megjegyzendő érték az első számból indul: `if darab == 1 or fok < legkisebb`.

A nehézség a kezdőérték. A 0 akkor bukik el, ha minden éjszaka fagypont fölött volt: 5, 3, 8 közül egyik sem kisebb nullánál, és a program 0 fokot ír ki. Egy „jó nagy szám”, például 1000, itt működne, de mindig marad benne egy feltételezés. Az első elemből indulni feltételezés nélkül jó.
:::

## Adott számú ismétlés: for és range

Ha előre tudod, hányszor kell ismételni (ötször újrapróbálni, 2024-től 2026-ig minden évre jelentést készíteni), a `for` ciklus az egyszerűbb. A `range` számok sorozatát adja, a `for` pedig végigmegy rajta, és minden körben a következő számot teszi a [[ciklusváltozó]]ba.

```python id=ex4 level=2
for i in range(3):
    print("range(3):", i)
for ev in range(2024, 2027):
    print("év:", ev)
for x in range(10, 0, -4):
    print("visszafelé:", x)
print(len("web01"), "karakter, indexek:", end=" ")
for i in range(len("web01")):
    print(i, end=" ")
print()
```

:::prediction id=pred-range objective=o4 for=ex4 lines=3
Mielőtt futtatod: mit ír ki az első három sor? Figyelj arra, hogy a `range(3)` honnan indul, és benne van-e a 3.
:::

```output for=ex4
range(3): 0
range(3): 1
range(3): 2
év: 2024
év: 2025
év: 2026
visszafelé: 10
visszafelé: 6
visszafelé: 2
5 karakter, indexek: 0 1 2 3 4 
```

:::explain for=ex4
- L1: Egy argumentummal 0-tól indul, és a megadott szám előtt megáll. A `for` minden körben a következő számot teszi az `i` változóba.
- L3: Két argumentummal: a kezdő érték benne van, a záró nincs.
- L5: A harmadik argumentum a lépésköz. Negatív lépésközzel visszafelé halad, és a záró érték (0) most sincs benne.
- L8: A `range(len(s))` egy szöveg minden indexét adja, itt 0-tól 4-ig.
- L10: Az üres `print()` lezárja a sort, mert az `end=" "` nem tette meg.
:::

A három érték hatását próbáld ki. A program minden számot a saját helye alá ír:

```python id=ex13 level=2 vary="eleje:0:9:1, vege:0:9:1, lepes:1:5:1"
eleje = 1
vege = 9
lepes = 3
print("0123456789")
for i in range(eleje, vege, lepes):
    print(" " * i + str(i))
```

```output for=ex13
0123456789
 1
    4
       7
```

:::explain for=ex13
- L5-6: Minden kör egy sort ír: annyi szóközt, amennyi a szám, és utána magát a számot. Ezért kerül mindegyik a saját helyére. A körök számát csak a `range` három értéke dönti el.
:::

Keresd meg, mikor nem jelenik meg semmi. Utána próbáld elérni, hogy maga a `vege` is ott legyen a lépcsőn: nem fog sikerülni, mert a záró érték akkor sincs benne, ha a lépésköz pont rálépne.

### Mit vesz le a válladról a for?

Ugyanaz a három kör kétféleképpen:

```python id=ex14 level=2
i = 0
while i < 3:
    print("while:", i)
    i += 1

for i in range(3):
    print("for:", i)
```

```output for=ex14
while: 0
while: 1
while: 2
for: 0
for: 1
for: 2
```

:::explain for=ex14
- L1-4: A számlálót te hozod létre, te hasonlítod, és te növeled.
- L6-7: Ugyanez a három lépés, de a `range` és a `for` végzi el.
:::

A `while` változatban három dolgot kell fejben tartanod, három különböző sorban: honnan indul (`i = 0`), meddig tart (`i < 3`), és hogyan lép tovább (`i += 1`). Ha a harmadik kimarad, végtelen ciklus lesz. A `range(3)` mindhármat elintézi egy helyen, ezért ha előre tudod a körök számát, a `for` a biztosabb.

:::concept id=fo-for covers="for bi:range" title="Végighaladás: for és range"
**Milyen problémát old meg?** Sok ismétlés hossza előre ismert: öt újrapróbálás, a hét napjai, egy szöveg minden karaktere. Ezt `while`-lal is meg lehet írni számlálóval, de a számlálót kézzel kell kezelni (kezdőérték, növelés, feltétel), és bármelyik elrontható. A `for` mindezt egy sorban elvégzi.

**Hogyan működik?** A `for valtozo in sorozat:` végigmegy a sorozat elemein, és minden körben a következő elemet teszi a ciklusváltozóba, majd végrehajtja a ciklusmagot. A sorozat lehet egy `range` vagy egy szöveg (karakterenként; a [6. fejezettől](chapter:P6) listák is). A `range(stop)` a 0-tól a `stop` előttiig, a `range(start, stop)` a `start`-tól a `stop` előttiig, a `range(start, stop, lépés)` adott lépésközzel adja az egész számokat. A záró érték soha nincs benne, ugyanúgy, mint a szeletnél.

**Miről ismered fel?** A feladat megmondja, hányszor („ötször”, „1-től 12-ig”, „negyedóránként egy órán át”), vagy azt mondja, „minden egyes” karakterre, elemre. Ha azt mondja, „amíg”, akkor inkább `while`.

**Mire figyelj?** A `range(1, 10)` a 9-cel ér véget; ha a 10 is kell, `range(1, 11)`. A ciklusváltozó módosítása a ciklusmagban nem változtat a következő kör értékén: azt a `for` mindig a sorozatból veszi. Ha az ismétlések száma nem ismert előre (amíg jön adat, amíg nem érvényes), a `while` a jó eszköz.
:::

:::claim id=c-range
A `range(start, stop, step)` egész számok sorozatát adja a `start`-tól (benne van) a `stop`-ig (nincs benne), `step` lépésközzel; a `range(4)` a 0, 1, 2, 3 számokat adja.
:::

:::claim id=c-for
A `for` utasítás egy sorozat (például egy szöveg) elemein halad végig, és minden elemre végrehajtja a ciklusmagot.
:::

:::exercise id=pb-negyedora objective=o4 kind=program ladder=try check=pb_negyedora
**Menetrend.** Egy busz reggel 8 és 9 óra között 15 percenként indul. Írd ki az indulásokat egymás alá: `08:00`, `08:15`, `08:30`, `08:45`. A 9 órai már a következő órához tartozik. Az ellenőrzés más órával és más járatközzel is kipróbálja.
:::

```python starter=pb-negyedora
ora = 8
koz = 15
```

```python solves=pb-negyedora
ora = 8
koz = 15
for perc in range(0, 60, koz):
    print(f"{ora:02d}:{perc:02d}")
```

:::hint for=pb-negyedora level=1
Csak a percek változnak: 0, 15, 30, 45. Honnan indul, mi előtt áll meg, és mennyivel lép? A két számjegyre kiegészítés a [2. fejezetből](chapter:P2) `:02d`.
:::

:::solution for=pb-negyedora
A `range(0, 60, koz)` a perceket adja, és mivel a záró érték nincs benne, a 60 magától kimarad.

Beszédes ciklusváltozóval (`perc`) a kiírás szinte magyarul olvasható.
:::

:::exercise id=pb-teendok objective=o4 kind=program ladder=try recalls="P3.o2" check=pb_teendok
**Melyik napon mi a dolog?** Egy szerveren minden harmadik napon frissítés van, minden ötödiken naplótörlés. Írd ki az 1. naptól a `napok`-adikig azokat a napokat, amelyeken van teendő, naponként egy sorban:

- `3. nap: frissítés`
- `5. nap: naplótörlés`
- ha a kettő egybeesik, egyetlen sorban mindkettő: `15. nap: frissítés, naplótörlés`

Amelyik napon nincs dolog, arról ne írj semmit.
:::

```python starter=pb-teendok
napok = 15
```

```python solves=pb-teendok
napok = 15
for nap in range(1, napok + 1):
    if nap % 3 == 0 and nap % 5 == 0:
        print(f"{nap}. nap: frissítés, naplótörlés")
    elif nap % 3 == 0:
        print(f"{nap}. nap: frissítés")
    elif nap % 5 == 0:
        print(f"{nap}. nap: naplótörlés")
```

```python solves=pb-teendok alt="Összegyűjti a nap teendőit"
napok = 15
for nap in range(1, napok + 1):
    teendo = ""
    if nap % 3 == 0:
        teendo += ", frissítés"
    if nap % 5 == 0:
        teendo += ", naplótörlés"
    if teendo:
        print(f"{nap}. nap: {teendo[2:]}")
```

:::hint for=pb-teendok level=1
Írd meg előbb egyetlen napra, ciklus nélkül, és próbáld ki 3-mal, 5-tel, 15-tel és 4-gyel. A 15 a nehéz: több kérdésre is igen a válasz. Hogy ilyenkor melyik ág fut le, arról a [3. fejezet](chapter:P3) „Elágazás” része szól.
:::

:::solution for=pb-teendok
A ciklus az egyszerűbb fele: `range(1, napok + 1)`, mert az utolsó nap is kell. A döntés a nehezebb. A 15 hárommal és öttel is osztható, ezért a legszigorúbb kérdésnek („mindkettő?”) elöl kell állnia. Ha a `nap % 3 == 0` van elöl, a 15. napról lemarad a naplótörlés.

**A két megoldás összevetése.** Két teendőnél a lánc könnyebben olvasható. Ha jön egy harmadik, minden hetedik napra, a láncban már hét eset kell, mert mindegyik mindegyikkel egybeeshet. A második megoldásban ez két új sor: ott minden teendőről külön kérdés dönt, és a szöveg menet közben gyűlik. A `teendo[2:]` az első vesszőt és szóközt vágja le.
:::

## Végig egy szövegen

A `for` közvetlenül egy szövegen is végigmehet: ekkor minden körben a következő karaktert kapja. Így vizsgálható meg egy név vagy egy azonosító minden karaktere. A számlálás itt is gyűjtőváltozóval történik.

```python id=ex5 level=2 vary="nev:db-02.corp|web01|r2d2.lan.hu"
nev = "db-02.corp"
szamjegy = 0
for karakter in nev:
    if karakter.isdecimal():
        szamjegy += 1
print(f"A {nev!r} névben {szamjegy} számjegy van.")
rovid = ""
for karakter in nev:
    if karakter == ".":
        break
    rovid += karakter
print("Rövid név:", rovid)
```

```output for=ex5
A 'db-02.corp' névben 2 számjegy van.
Rövid név: db-02
```

:::explain for=ex5
- L3: Minden körben a következő karakter kerül a változóba: `d`, `b`, `-`, `0`, `2`, `.` és így tovább. Index nem kell hozzá.
- L4-5: Számlálás feltétellel, a már ismert gyűjtőváltozóval.
- L7: Szöveget is lehet gyűjteni. A kezdőérték ilyenkor az üres szöveg.
- L9-10: Az első pontnál kilépünk, így a pont és ami utána jön, nem kerül a rövid névbe.
- L11: A `+=` szövegnél a végére fűz. Lépésenként nézve látszik, ahogy a név karakterenként nő.
:::

:::trace id=kt-rovid for=ex5 watch="karakter, rovid" line=11 first="d | d"
**Játszd el te a gépet.** A követőtáblában egy sor egy kör: azt írod bele, mennyi az értéke a változóknak, amikor az adott sor éppen lefutott. A programozók is így keresik a hibát papíron, ha a futtatásból nem derül ki, mi történt közben.

A második ciklust kövesd, az eredeti `db-02.corp` névvel. Mit ér a két változó minden egyes alkalommal, amikor a `rovid += karakter` sor lefutott? Az első sort megadtuk. Annyi sort írj, ahányszor ez a sor lefut; a szövegekhez nem kell idézőjel.
:::

A rövid nevet a [2. fejezetben](chapter:P2) a `find` és egy szelet adta meg, egyetlen sorban. Az ottani a jobb megoldás; ez azt mutatja meg, mi történik közben a gépben. Karakterenként akkor érdemes haladni, ha minden karakterről külön kell dönteni:

:::exercise id=pb-takaras objective=o4 kind=program ladder=try check=pb_takaras
**Számok kitakarása.** Egy képernyőképen nem látszhatnak a számlaszám számjegyei. Írd ki a szöveget úgy, hogy minden számjegy helyén `*` álljon, a többi karakter maradjon: `HU42-1177` helyett `HU**-****`.
:::

```python starter=pb-takaras
szoveg = "HU42-1177"
```

```python solves=pb-takaras
szoveg = "HU42-1177"
takart = ""
for karakter in szoveg:
    if karakter.isdecimal():
        takart += "*"
    else:
        takart += karakter
print(takart)
```

:::hint for=pb-takaras level=1
A kész szöveg karakterenként épül, üresről indulva. Minden körben pontosan egy karaktert teszel a végére. Mi dönti el, melyiket?
:::

:::solution for=pb-takaras
Minden karakterről külön döntés születik, de mindkét ágban hozzá kell fűzni valamit: a számjegynél csillagot, különben magát a karaktert.

Ha az `else` kimarad, a betűk és a kötőjelek eltűnnek, és az eredmény rövidebb lesz az eredetinél. Ellenőrzésnek elég a hosszakat összehasonlítani: `len(takart) == len(szoveg)`.
:::

## Keresés: a ciklus else ága

Egy keresésnél két kimenetel van: megvan, amit keresünk, vagy végigértünk, és nincs meg. Az elsőnél a `break` rögtön kilép. A másodikat eddig egy jelzőváltozóval tudod megoldani:

```python id=ex15 level=2 vary="nev:web_01|web-01|db 1"
nev = "web_01"
engedelyezett = "abcdefghijklmnopqrstuvwxyz0123456789-"
van_tiltott = False
for karakter in nev:
    if karakter not in engedelyezett:
        print(f"Tiltott karakter: {karakter!r}")
        van_tiltott = True
        break
if not van_tiltott:
    print("Minden karakter engedélyezett.")
```

```output for=ex15
Tiltott karakter: '_'
```

:::explain for=ex15
- L3: Az induló feltevés: nincs tiltott karakter. A ciklus csak akkor írja át, ha talál egyet.
- L9-10: A ciklus után ebből tudjuk meg, hogyan ért véget. Válaszd ki a `web-01` nevet, és ez az ág fut le.
:::

A `van_tiltott` három helyen szerepel, és csak arra jó, hogy a ciklus után tudjuk, `break`-kel lett-e vége. Ezt a Python magától is tudja. A ciklusnak is lehet `else` ága, amely akkor fut le, ha a ciklus **nem** `break`-kel ért véget:

```python id=ex6 level=3 vary="nev:web_01|web-01|db 1"
nev = "web_01"
engedelyezett = "abcdefghijklmnopqrstuvwxyz0123456789-"
for karakter in nev:
    if karakter not in engedelyezett:
        print(f"Tiltott karakter: {karakter!r}")
        break
else:
    print("Minden karakter engedélyezett.")
```

```output for=ex6
Tiltott karakter: '_'
```

:::explain for=ex6
- L3-6: Végigmegyünk a karaktereken. Elég egyetlen tiltott karakter, ezért az elsőnél kilépünk.
- L7: Az `else` a `for`-ral van egy vonalban, tehát a ciklushoz tartozik, nem az `if`-hez.
- L8: Az aláhúzásjel miatt most nem fut le. Válaszd ki a `web-01` nevet: a ciklus végigér, és ez a sor jelenik meg.
:::

**Melyiket írd?** Mindkettő helyes. A második rövidebb, de sokan ritkán találkoznak vele, és félreértik. Ha úgy érzed, a jelzőváltozós változat jobban olvasható, használd azt; idegen kódban viszont mindkettőt fel kell ismerned.

:::concept id=fo-loopelse covers="loop-else" title="A ciklus else ága"
**Milyen problémát old meg?** Egy keresés végén tudni kell, hogy volt-e találat. Enélkül egy jelzőváltozó kell (`talalt = False` a ciklus előtt, `talalt = True` a találatnál, és egy `if` a ciklus után). A ciklus `else` ága ezt a három lépést egy szerkezetbe sűríti.

**Hogyan működik?** A `for` és a `while` után álló, a ciklussal egy szintre behúzott `else:` ága akkor fut le, ha a ciklus rendesen ért véget: a `for` elfogyott az elemekből, vagy a `while` feltétele hamis lett. Ha a ciklust `break` szakította meg, az `else` ága kimarad.

**Miről ismered fel?** Valamit keresel, és a „nincs meg” esetben is mondanod kell valamit, vagy „legfeljebb háromszor” próbálkozol, és a sikertelen végről külön kell szólni.

**Mire figyelj?** A név félrevezető: az `else` nem azt jelenti, hogy „ha a ciklus egyszer sem futott le”, hanem azt, hogy „ha nem volt `break`”. Egy üres szövegen végigmenő `for` után is lefut. A behúzás dönti el, hogy az `else` a ciklushoz vagy egy `if`-hez tartozik; ha rossz helyen áll, a program csendben mást csinál.
:::

:::claim id=c-loop-else
A `for` ciklus `else` ága akkor fut le, ha az elemek elfogytak; a ciklusmagban végrehajtott `break` úgy fejezi be a ciklust, hogy az `else` ág nem fut le.
:::

## Ciklus a ciklusban

A ciklusmagban újabb ciklus is állhat. A belső ciklus a külső minden körében teljesen lefut. Egy ellenőrzési ütemterv például napokból és azon belül időpontokból áll.

```python id=ex7 level=3
for nap in range(1, 4):
    for ora in range(0, 24, 8):
        print(f"{nap}. nap {ora:02d}:00", end="  ")
    print()
```

```output for=ex7
1. nap 00:00  1. nap 08:00  1. nap 16:00  
2. nap 00:00  2. nap 08:00  2. nap 16:00  
3. nap 00:00  3. nap 08:00  3. nap 16:00  
```

:::explain for=ex7
- L1: A külső ciklus köre egy egész nap.
- L2-3: A belső ciklus minden napon elölről kezdi: 0, 8, 16 óra. Az `end` miatt az időpontok egy sorban maradnak.
- L4: A belső ciklus után, de még a külső magjában áll, ezért naponta egyszer fut le, és lezárja a sort.
:::

### Mi történik körről körre?

Gondolj egy mutatós órára. Amíg a kismutató egyet lép, a nagymutató teljesen körbeér, és a következő óránál megint elölről kezdi. A külső ciklus a kismutató, a belső a nagymutató. Az ütemterv eleje így fut le:

| `nap` | `ora` | Melyik sor következik, és mi történik? |
| --- | --- | --- |
| 1 | – | a külső ciklus elindul az 1. nappal |
| 1 | 0 | a belső ciklus az elejéről indul, kiírja: `1. nap 00:00` |
| 1 | 8 | kiírja: `1. nap 08:00` |
| 1 | 16 | kiírja: `1. nap 16:00` |
| 1 | 16 | a belső ciklusnak nincs több száma; a `print()` lezárja a sort |
| 2 | 16 | vissza a külső ciklus elejére: a `nap` lép, az `ora` még a régi |
| 2 | 0 | a belső ciklus **újra az elejéről** indul |

Az utolsó két sort érdemes kétszer elolvasni. A belső ciklus nem ott folytatja, ahol az előző napon abbahagyta. A Python megint a `for ora in range(0, 24, 8):` sorhoz ér, és ott új sorozatot kap, amely nullával kezdődik.

:::trace id=kt-utemterv for=ex7 watch="nap, ora" line=3 first="1 | 0"
**Mikor melyik lép?** Írd fel a két változó értékét minden alkalommal, amikor a kiíró sor lefutott. Az elsőt megadtuk. Hány sor lesz összesen, és melyik oszlop változik gyorsabban?
:::

### Hányszor történjen meg?

Egymásba ágyazott ciklusnál a behúzás mondja meg, mi milyen gyakran történik. A három mélység itt három gyakoriság: behúzás nélkül egyszer, egy szinttel beljebb naponta, két szinttel beljebb naponta háromszor. Írás előtt érdemes minden sorról megkérdezni: **ez hányszor történjen?**

Próbáld ki a 4. soron. Húzd be a `print()` sort egy szinttel beljebb, a belső ciklusba, aztán tedd a sor legelejére, behúzás nélkül. Mielőtt futtatod, mondd meg, hány sorból áll majd a kiírás. (Beljebb húzva kilenc sor lesz, mert minden időpont után új sor kezdődik. Behúzás nélkül egyetlen hosszú sor, mert csak a legvégén zárjuk le.)

### Amikor a belső ciklus a külsőtől függ

Négy gép között minden kapcsolatot ki kell próbálni, de mindegyiket csak egyszer. Írd fel papíron a párokat, mielőtt továbbolvasol. Valószínűleg így haladtál: az 1-est párosítottad mindenkivel, aki utána jön, aztán a 2-est, de az 1-gyel már nem, mert az a pár megvolt. Vagyis a belső felsorolás **minden körben máshonnan indul**:

```python id=ex17 level=3 vary="gepek:2:7:1"
gepek = 4
for egyik in range(1, gepek):
    for masik in range(egyik + 1, gepek + 1):
        print(f"{egyik}-{masik}", end="  ")
    print()
```

```output for=ex17
1-2  1-3  1-4  
2-3  2-4  
3-4  
```

:::explain for=ex17
- L2: Az utolsó gépnek már nincs új párja, ezért itt elég az utolsó előttiig menni: a `range` a 4-et kihagyja.
- L3: A belső ciklus kezdete a külső változóból számolódik: eggyel az éppen vizsgált gép után. Így nem lesz `2-1`, ami ugyanaz, mint az `1-2`, és `2-2` sem. A végére a `+ 1` azért kell, hogy a 4-es gép benne legyen.
- L4-5: Egy sorba az azonos gép párjai kerülnek, és minden sor eggyel rövidebb.
:::

A párok száma 3 + 2 + 1 = 6. Állítsd át a gépek számát 5-re, és mondd meg előre, hány pár jön ki. Ez a minta sokszor visszatér: minden csapat minden csapattal játszik, minden fájlt minden másikkal össze kell vetni.

:::exercise id=pb-ulohely objective=o4 kind=program ladder=try check=pb_ulohely
**Ülőhelyek.** Egy teremben soronként betűvel jelölik a székeket. Írd ki a helyeket, minden sort külön sorba, szóközzel elválasztva: 3 sornál és `ABCD` székeknél az első sor `1A 1B 1C 1D`, a második `2A 2B 2C 2D`, a harmadik `3A 3B 3C 3D`.
:::

```python starter=pb-ulohely
sorok = 3
szekek = "ABCD"
```

```python solves=pb-ulohely
sorok = 3
szekek = "ABCD"
for sor in range(1, sorok + 1):
    for szek in szekek:
        print(f"{sor}{szek}", end=" ")
    print()
```

:::hint for=pb-ulohely level=1
Előbb csak az első sort írd meg, egyetlen ciklussal a székek betűin. Ha jó, tedd egy másik ciklus alá, amely a sorokat számolja. Hányszor kell új sort kezdeni?
:::

:::solution for=pb-ulohely
A külső ciklus a sorokon megy, a belső a székeken. A `range(1, sorok + 1)` azért kell, mert 1-től számozunk, és az utolsó sor is kell.

A sorvégi `print()` a külső ciklus magjában áll: ha a belsőbe kerül, minden szék külön sorba megy; ha behúzás nélkül marad, az egész terem egyetlen sor lesz.
:::

## A feladattól a ciklusig

Egy feladat ritkán mondja ki, hogy ciklus kell. Ezt neked kell észrevenned. Nézzük végig egy példán:

> Egy kézikocsi 120 kg-ot bír. A csomagok tömegét sorban begépeled. Az elsőnél, amelyik már nem fér rá, a program szól, és megáll. Ha elfogytak a csomagok, vagy betelt a kocsi, írja ki, mennyi van rajta.

**1. Játszd el kézzel, konkrét számokkal.** Jön egy 50 kg-os: ráfér, 50 kg van a kocsin. Jön egy 40-es: 90. Jön egy 35-ös: 125 volna, nem fér rá, vége.

**2. Válaszolj négy kérdésre.** Mindegyik válasznak megvan a helye a programban:

| Kérdés | Itt a válasz | Hová kerül? |
| --- | --- | --- |
| Mi ismétlődik? | jön egy csomag, megnézem, ráfér-e, és felteszem | a ciklusmagba |
| Meddig? | amíg jön csomag, és ráfér: két ok is megállíthatja | feltételbe vagy `break`-be |
| Mit kell megjegyezni két csomag között? | mennyi van már a kocsin | a ciklus elé, kezdőértékkel |
| Mi történik csak egyszer, a végén? | kiírom, mennyi van rajta | a ciklus után, behúzás nélkül |

**3. Írd le a lépéseket magyarul.**

```plan
a kocsin 0 kg van
ismételd:
    kérd be a következő csomag tömegét
    ha üres a válasz:
        kilépés
    ha már nem fér rá:
        írd ki: nem fér rá
        kilépés
    tedd fel a kocsira
írd ki, mennyi van rajta
```

**4. Próbáld ki a tervet, mielőtt kódot írsz.** Ne csak azzal, amelyikből készült. Mi történik, ha rögtön üres sor jön? Ha már az első csomag túl nehéz? Ha **pontosan** 120 kg jön össze: 50, 40, 30? Az utolsó dönti el, hogy a „nem fér rá” `>` vagy `>=` lesz.

**5. Fordítsd le.** Soronként megy:

```python id=ex16 level=3 vary="teherbiras:80:200:5"
teherbiras = 120
kocsin = 0
while True:
    szoveg = input("Csomag (kg, üres: vége): ").strip()
    if szoveg == "":
        break
    tomeg = int(szoveg)
    if kocsin + tomeg > teherbiras:
        print(f"A {tomeg} kg-os már nem fér rá.")
        break
    kocsin += tomeg
print(f"A kocsin {kocsin} kg van.")
```

```stdin for=ex16
50
40
35

```

```output for=ex16
Csomag (kg, üres: vége): Csomag (kg, üres: vége): Csomag (kg, üres: vége): A 35 kg-os már nem fér rá.
A kocsin 90 kg van.
```

:::explain for=ex16
- L5-6: Az első megállási ok: elfogytak a csomagok.
- L8-10: A második ok. A feltétel azt nézi, mi **lenne**, ha feltennénk; a kocsira csak utána kerülhet.
- L11: Ide csak akkor jutunk, ha egyik `break` sem futott le, vagyis a csomag ráfér.
:::

**Ha ötleted sincs, hogyan kezdd,** hagyd ki a ciklust. Írd meg a programot **egyetlen** csomagra: olvassa be, nézze meg, ráfér-e, írja ki az eredményt. Ha ez működik, húzd be ezeket a sorokat egy `while True:` alá, és kérdezd meg minden sorról, hogy hányszor kell történnie. Ami csak egyszer, az előre vagy hátra kerül.

**Melyik ciklus legyen?** Az dönt, mit mondtál a „meddig?” kérdésre:

| Amit mondtál | Eszköz |
| --- | --- |
| „ötször”, „1-től 12-ig” | `for` és `range` |
| „minden karakterre” | `for` a szövegen |
| „amíg el nem éri a határt” | `while` feltétellel |
| „amíg jön adat”, vagy több ok is megállíthatja | `while True` és `break` |
| „az elsőig, amelyik…” | `for`, benne `break`; ha a „nincs” is számít, `else` |

:::exercise id=pb-hova objective="o2 o5" kind=design ladder=try check=pb_hova
**Mi hová kerül?** Egy könyvtár minden visszahozott könyvnél beírja, hány napot késett. Üres sorra a program kiírja a könyvek számát, az átlagos késést és a legnagyobbat. Program még nincs, csak öt teendő. Írd mindegyikhez, hová kerül: `"előtte"`, `"benne"` vagy `"utána"`.
:::

```python starter=pb-hova
szamlalo_nullazasa = "?"      # a könyvek száma nulláról indul
kesesi_nap_bekerese = "?"     # megkérdezi a következő könyv késését
atlag_kiszamitasa = "?"       # elosztja az összes napot a könyvek számával
legnagyobb_frissitese = "?"   # megnézi, nagyobb-e a mostani az eddigi legnagyobbnál
ures_sor_vizsgalata = "?"     # megnézi, hogy vége van-e
```

```python solves=pb-hova
szamlalo_nullazasa = "előtte"
kesesi_nap_bekerese = "benne"
atlag_kiszamitasa = "utána"
legnagyobb_frissitese = "benne"
ures_sor_vizsgalata = "benne"
```

:::hint for=pb-hova level=1
Mindegyikről kérdezd meg, hányszor kell történnie, ha száz könyvet hoznak vissza. Ha százszor, akkor `"benne"`. Ha egyszer, akkor az a kérdés, kell-e hozzá már az összes adat.
:::

:::solution for=pb-hova
A számláló nullázása előtte; a bekérés, az üres sor vizsgálata és a legnagyobb frissítése benne; az átlag utána.

Az átlaggal érdemes elidőzni. A ciklusban is ki lehetne számolni, minden könyv után újra, és az utolsó érték jó volna. Csakhogy száz osztásból kilencvenkilenc fölösleges, és a feladat egyetlen átlagot kér. Ami az összes adatra vonatkozik, az a ciklus után a helyén van.
:::

### Ha más jön ki, mint vártad: nyomkövető táblázat

Ciklusnál ritkán segít, ha a programot csak nézed. Vezesd végig papíron: minden kör egy sor, minden változó egy oszlop. Ahol a táblázat eltér attól, amit vártál, ott a hiba.

:::exercise id=pb-kovetes objective=o5 kind=predict ladder=try check=pb_kovetes
**Vezesd végig!** Futtatás nélkül töltsd ki, mennyi az `osszeg` az egyes körök **végén**. Írd be azt is, hány kör van összesen.

```python runnable=false
osszeg = 0
for szam in range(2, 14, 3):
    if szam == 8:
        continue
    osszeg += szam
```
:::

```python starter=pb-kovetes
korok = "?"
elso = "?"
masodik = "?"
harmadik = "?"
negyedik = "?"
```

```python solves=pb-kovetes
korok = 4
elso = 2
masodik = 7
harmadik = 7
negyedik = 18
```

:::hint for=pb-kovetes level=1
Először csak a `range` számait írd fel egymás alá, ez a táblázat első oszlopa. Melyik az utolsó, amelyik még 14 alatt van? Utána haladj soronként; a 8-nál állj meg, és nézd meg, mi marad ki.
:::

:::solution for=pb-kovetes
Négy kör van, mert a számok: 2, 5, 8, 11.

Az összeg 2, majd 7. A harmadik körben a `continue` kihagyja a hozzáadást, ezért marad 7; a kör ettől még kör, és beleszámít a négybe. A végén 7 + 11 = 18.
:::

## A gyakorlatban

:::practice id=pr-backoff kind=sysadmin
**Újrapróbálás növekvő várakozással.** Ha egy szolgáltatás átmenetileg nem érhető el (újraindul, túlterhelt), a kliens nem adja fel azonnal, hanem újrapróbálja. Ha minden kliens azonnal és folyamatosan újrapróbálna, a magához térő szolgáltatást rögtön újra túlterhelnék. Ezért a várakozás minden próbálkozás után nő, jellemzően duplázódik, és egy felső határnál (plafon) megáll. Ez az exponenciális visszalépés (exponential backoff). Az alábbi program kiszámolja a várakozási időket; a tényleges várakozást (`time.sleep`) a [37. fejezet](chapter:P13b) mutatja be.
:::

```python id=ex8 level=3 vary="alap:2:4:1, plafon:10:120:5"
alap = 2
plafon = 60
osszesen = 0
for kiserlet in range(1, 7):
    varakozas = alap ** kiserlet
    if varakozas > plafon:
        varakozas = plafon
    osszesen += varakozas
    print(f"{kiserlet}. újrapróbálás előtt: {varakozas:>2} s várakozás")
print(f"Összesen legfeljebb {osszesen} s, mielőtt hibát jelez.")
```

```output for=ex8
1. újrapróbálás előtt:  2 s várakozás
2. újrapróbálás előtt:  4 s várakozás
3. újrapróbálás előtt:  8 s várakozás
4. újrapróbálás előtt: 16 s várakozás
5. újrapróbálás előtt: 32 s várakozás
6. újrapróbálás előtt: 60 s várakozás
Összesen legfeljebb 122 s, mielőtt hibát jelez.
```

:::explain for=ex8
- L4: Hat [[újrapróbálás]], a sorszámuk 1-től 6-ig megy.
- L5-7: A várakozás 2, 4, 8, 16, 32, 64 volna. Az utolsó több a plafonnál, ezért 60 lesz belőle.
- L9: A `:>2` két karakter szélesen, jobbra igazít, hogy a számok egymás alá kerüljenek.
:::

:::trace id=kt-varakozas for=ex8 watch="kiserlet, varakozas, osszesen" line=8
Az `osszesen` értékét a program csak a legvégén írja ki. Kövesd végig, hogyan gyűlik: mennyi a három változó minden kör végén, a kiinduló értékekkel (`alap = 2`, `plafon = 60`)? Figyelj az utolsó körre.
:::

:::practice id=pr-felhasznalonev kind=enterprise
**Egyedi felhasználónév ütközéskor.** A [2. fejezetben](chapter:P2) a felhasználónév a teljes névből készült (`kovacs.anna`). Ha ez már foglalt, a szokásos megoldás egy sorszám a végén: `kovacs.anna2`, `kovacs.anna3`, és így tovább, amíg szabad nevet nem találunk. Hogy hány próbálkozás kell, előre nem tudni, ezért ez `while` feladat. A foglalt neveket itt egy szóközökkel elválasztott szöveg tartalmazza; a [6. fejezettől](chapter:P6) erre listát és halmazt használ, egy valódi rendszer pedig a címtárban keres.
:::

```python id=ex9 level=3
foglalt = " kovacs.anna kovacs.anna2 nagy.peter "
alap = "kovacs.anna"
jelolt = alap
sorszam = 1
while f" {jelolt} " in foglalt:
    sorszam += 1
    jelolt = f"{alap}{sorszam}"
print("Az új felhasználónév:", jelolt)
```

```output for=ex9
Az új felhasználónév: kovacs.anna3
```

:::explain for=ex9
- L1: A neveket szóközök választják el, és a szöveg elején meg végén is áll egy.
- L5: Szóközökkel körülvéve keresünk. Enélkül a `kovacs.anna` a `kovacs.anna2` belsejében is „megvolna”, és a keresés tévedne.
- L6-7: Minden körben új jelölt készül. Ha a jelölt nem változna, a ciklus nem érne véget.
:::

:::alternatives id=alt-ciklus
| Megoldás | Példa | Előny | Hátrány | Mikor válaszd |
| --- | --- | --- | --- | --- |
| `for` + `range` | `for kiserlet in range(1, 7):` | a lépésszám rögzített, nem lehet végtelen | előre ismert hossz kell | adott számú ismétlés, indexek |
| `for` egy szövegen | `for karakter in nev:` | nincs index, nincs elcsúszás | az indexet nem adja (ahhoz `range(len(s))`) | minden elem vizsgálata |
| `while` feltétellel | `while foglalt < 450:` | a feltétel a ciklus elején, jól látható | a ciklusmagnak kell a feltételt hamissá tennie | ismeretlen számú lépés egy számított értékig |
| `while True` + `break` | bemenetolvasás | a kilépés ott van, ahol kiderül; a beolvasás egyszer szerepel | a kilépési feltétel a ciklusmagban rejtőzik | bemenet, újrapróbálás |
| Beépített függvények ([6. fejezet](chapter:P6)) | `sum(...)`, `max(...)`, `any(...)` | rövid, gyors | listát vagy más gyűjteményt kíván | ha az adatok már gyűjteményben vannak |
:::

:::misconception id=m-vegtelen
**Tévhit:** A `while` ciklus magától abbamarad, ha „elég” volt. **Valójában:** addig fut, amíg a feltétele igaz. Ha a ciklusmag nem változtat semmin, ami a feltételt érinti (elmarad a `nap += 1` vagy a következő sor beolvasása), a ciklus soha nem ér véget. **Miért fontos:** a végtelen ciklus nem ad hibaüzenetet, csak „lefagy” a program, és a processzort is terheli.
:::

:::misconception id=m-range-vege
**Tévhit:** A `range(1, 10)` az 1-től 10-ig adja a számokat. **Valójában:** a záró érték nincs benne: 1-től 9-ig. Ugyanaz a szabály, mint a szeletnél. **Miért fontos:** az eggyel kevesebb (vagy több) ismétlés a leggyakoribb ciklushiba; a határon próbáld ki.
:::

:::misconception id=m-loop-else
**Tévhit:** A ciklus `else` ága akkor fut le, ha a ciklus egyszer sem futott le. **Valójában:** akkor fut le, ha a ciklust nem `break` szakította meg; egy rendesen végigfutó ciklus után mindig lefut. **Miért fontos:** a keresésnél éppen ez kell („nem találtuk meg”), de ha félreérted, a „nincs találat” üzenet akkor is megjelenik, amikor volt találat, vagy fordítva.
:::

:::misconception id=m-behuzas-ciklus
**Tévhit:** Mindegy, hogy az összesítő `print` a ciklusban vagy utána áll. **Valójában:** ha be van húzva, a ciklusmag része, és minden körben lefut; ha nincs, csak egyszer, a ciklus után. **Miért fontos:** erről nem kapsz üzenetet: a program részeredményeket ír ki minden körben, vagy csak az utolsó elemet dolgozza fel.
:::

## Feladatok

:::worked id=mo-hibaszamlalo
**A feladat** Egy ügyeletes a hajnali naplórészletet soronként bemásolja a programba, és üres sorral jelzi a végét. A program számolja meg, hány `ERROR` és hány `WARN` szintű sor volt, és ha volt hiba, írja ki az első hiba idejét. A sorok `ÉÉÉÉ-HH-NN ÓÓ:PP:MM SZINT üzenet` alakúak. Bemenet: tetszőleges számú sor, a végén egy üres sor. Kimenet: a két szám, és ha volt hiba, az első hiba ideje.

**Terv** Ismeretlen számú sor jön, ezért `while` kell, záró jellel. Három gyűjtőváltozó, mind a ciklus előtt: a hibák száma, a figyelmeztetések száma és az első hiba ideje (üres szöveg, amíg nincs hiba). A ciklusmagban: beolvasás, üres sornál kilépés, majd a szint vizsgálata. Az első hiba idejét csak akkor írjuk be, ha még üres; így a későbbi hibák nem írják felül. A próbaadat: két hiba, köztük egy figyelmeztetés, és egy INFO sor; a határeset: egy olyan részlet, amelyben nincs hiba.

**Megvalósítás** Az első változat a `while` feltételébe teszi a megállást, ahogy a záró jeles példa tette:

```python runnable=false
hibak = 0
sor = input("Naplósor: ").strip()
while sor != "":
    if " ERROR " in sor:
        hibak += 1
print(hibak)
```

Ezt **ne futtasd**: az első nem üres sor után a ciklus soha nem áll meg. A `sor` értéke a ciklusmagban nem változik, ezért a `sor != ""` feltétel mindig igaz marad. Kézzel végigkövetve: 1. kör, `hibak` = 1; 2. kör, ugyanaz a sor, `hibak` = 2; és így tovább. A javítás: a beolvasás a ciklusmagba kerül. A `while True:` szerkezettel a beolvasást csak egyszer kell leírni:

```python id=ex10 level=3
hibak = 0
figyelmeztetesek = 0
elso_hiba = ""
while True:
    sor = input("Naplósor: ").strip()
    if not sor:
        break
    if " ERROR " in sor:
        hibak += 1
        if elso_hiba == "":
            elso_hiba = sor[11:19]
    elif " WARN " in sor:
        figyelmeztetesek += 1
print()
print(f"Hibák: {hibak}, figyelmeztetések: {figyelmeztetesek}")
if hibak > 0:
    print(f"Az első hiba ideje: {elso_hiba}")
```

```stdin for=ex10
2026-12-22 03:14:07 ERROR disk full on /var
2026-12-22 03:14:30 WARN retrying write
2026-12-22 03:15:00 INFO cleanup started
2026-12-22 03:16:12 ERROR write failed

```

```output for=ex10
Naplósor: Naplósor: Naplósor: Naplósor: Naplósor: 
Hibák: 2, figyelmeztetések: 1
Az első hiba ideje: 03:14:07
```

**Ellenőrzés** Vezessük végig a négy sort és az üreset. A táblázat azt mutatja, mennyi a három változó az egyes körök végén:

| Kör | A sor szintje | `hibak` | `figyelmeztetesek` | `elso_hiba` |
| --- | --- | --- | --- | --- |
| 1. | ERROR | 1 | 0 | `"03:14:07"` |
| 2. | WARN | 1 | 1 | `"03:14:07"` |
| 3. | INFO | 1 | 1 | `"03:14:07"` |
| 4. | ERROR | 2 | 1 | `"03:14:07"` |
| 5. | üres sor | 2 | 1 | `"03:14:07"` |

A 4. sor a fontos: a hibák száma nő, az első hiba ideje mégsem változik, mert az `elso_hiba == ""` már hamis. Az 5. körben a `break` a számolás előtt kilép.

Két határeset maradt. Ha egyetlen hiba sincs, a `hibak` 0 marad, és az utolsó `if` miatt nem jelenik meg üres időpont. Ha rögtön üres sor jön, mindkét szám 0.

Három dolgot érdemes innen elvinni. A ciklusmagnak tovább kell lépnie a következő elemre. A gyűjtőváltozók a ciklus előtt kapnak kezdőértéket. Az „első” értéket pedig egy feltétel védi meg attól, hogy a későbbiek felülírják.
:::

:::explain for=ex10
- L3: Az üres szöveg azt jelzi, hogy még nem volt hiba.
- L4-7: A ciklus minden körben új sort olvas, és üres sornál kilép. A `not sor` ugyanaz, mint a `sor == ""`.
- L10-11: Csak az első hibánál írjuk be az időt. A feltétel védi meg a későbbi hibáktól, amelyek felülírnák.
- L16-17: Ha nem volt hiba, nincs mit kiírni.
:::

:::exercise id=gy-osszeg objective="o2 o3" kind=program ladder=guided check=gy_osszeg
**Lemezek összesítése.** A program kérje be soronként a lemezek foglalt helyét GB-ban, üres sorig. A nem egész számot (például `1TB`) hagyja ki egy üzenettel. A végén írja ki, hány lemezt kapott, mennyi az összes foglalt hely, és mekkora a legnagyobb: `3 lemez, összesen 1350 GB, a legnagyobb 600 GB`. Ha egyetlen érvényes szám sem jött, ezt írja ki: `Nem adtál meg lemezt.`

A lépések:

1. a három gyűjtőváltozó (`darab`, `osszeg`, `legnagyobb`) kezdőértéke a ciklus előtt: mindhárom 0;
2. a ciklus `while True:` legyen; a beolvasás kész a kiinduló kódban;
3. üres sornál `break`; nem szám esetén üzenet és `continue`;
4. érvényes számnál: a `darab` nő, a szám hozzáadódik az `osszeg`-hez, és ha nagyobb a `legnagyobb`-nál, ő lesz a `legnagyobb`;
5. a ciklus után a kiírás: egy `if` dönti el, melyik üzenet jelenik meg.

Az ellenőrzés más bemenetekkel is lefuttatja a programot.
:::

```python starter=gy-osszeg
# 1. A gyűjtőváltozók kezdőértéke.
darab = 0
osszeg = 0
legnagyobb = 0

# 2-4. A ciklus.
szoveg = input("Foglalt hely GB-ban (üres: vége): ").strip()

# 5. A kiírás.
print(f"{darab} lemez, összesen {osszeg} GB, a legnagyobb {legnagyobb} GB")
```

```python solves=gy-osszeg
darab = 0
osszeg = 0
legnagyobb = 0
while True:
    szoveg = input("Foglalt hely GB-ban (üres: vége): ").strip()
    if szoveg == "":
        break
    if not szoveg.isdecimal():
        print(f"  kihagyva: {szoveg}")
        continue
    szam = int(szoveg)
    darab += 1
    osszeg += szam
    if szam > legnagyobb:
        legnagyobb = szam
if darab == 0:
    print("Nem adtál meg lemezt.")
else:
    print(f"{darab} lemez, összesen {osszeg} GB, a legnagyobb {legnagyobb} GB")
```

:::hint for=gy-osszeg level=1
A beolvasás sora kerüljön a `while True:` alá, behúzva. Utána két `if`: `if szoveg == "": break`, majd `if not szoveg.isdecimal():` egy üzenettel és `continue`-val. Csak ezek után jöhet az `int`.
:::

:::hint for=gy-osszeg level=2
A legnagyobb érték keresése: `if szam > legnagyobb: legnagyobb = szam`. Mivel a foglalt hely nem negatív, a 0 jó kezdőérték. A végén: `if darab == 0:` az egyik üzenet, `else:` a másik; mindkettő a ciklus után, behúzás nélkül.
:::

:::solution for=gy-osszeg
Kövesd végig az `500`, `600`, `abc`, `250` és üres sor bemenetet. A változók a körök végén:

| A bemenet | `darab` | `osszeg` | `legnagyobb` | Mi történt? |
| --- | --- | --- | --- | --- |
| `500` | 1 | 500 | 500 | az első szám nagyobb a 0 kezdőértéknél |
| `600` | 2 | 1100 | 600 | új legnagyobb |
| `abc` | 2 | 1100 | 600 | nem szám, a `continue` átugorja |
| `250` | 3 | 1350 | 600 | nem nagyobb, a `legnagyobb` marad |
| üres sor | 3 | 1350 | 600 | `break` |

Tipikus hibák, és amiről felismered őket:

- a gyűjtőváltozók nullázása a ciklusban áll: a végén csak az utolsó szám látszik;
- a `continue` hiányzik: az `abc` után `ValueError` állítja le a programot;
- a `legnagyobb = szam` feltétel nélkül szerepel: az utolsó szám lesz a „legnagyobb”;
- a kiírás be van húzva a ciklusba: minden sor után megjelenik egy részösszesítés.

Egy korlát: a foglalt hely nem lehet negatív, ezért jó a 0 kezdőértéknek. Ha negatív számok is előfordulhatnának, az első érvényes számból kellene indulni.
:::

:::exercise id=gy-probalkozas objective="o3 o5" kind=debug ladder=independent check=gy_probalkozas
**Hibás újrapróbálás.** Ennek a programnak legfeljebb háromszor kellene portszámot kérnie (1 és 65535 között):

- ha érvényes számot kap, elfogadja, és kilép;
- ha háromszor sem kap érvényeset, a `port` értéke 0 lesz, és a végén **egyszer** kiírja: `Túl sok hibás próbálkozás, kilépés.`

Nem ezt teszi. Futtasd le két bemenettel, és írd fel, mit látsz és mit vártál: először `abc`, `70000`, `443` (a harmadikat el kellene fogadnia), aztán három rossz válasszal. Két külön hiba van benne; egyszerre csak az egyiket javítsd. A változónevek és a kiírt szövegek maradjanak.
:::

```python starter=gy-probalkozas
for proba in range(1, 3):
    szoveg = input(f"Port ({proba}. próba): ").strip()
    if szoveg.isdecimal() and 1 <= int(szoveg) <= 65535:
        port = int(szoveg)
        print(f"Elfogadva: {port}")
        break
    else:
        port = 0
        print("Túl sok hibás próbálkozás, kilépés.")
```

```python solves=gy-probalkozas
for proba in range(1, 4):
    szoveg = input(f"Port ({proba}. próba): ").strip()
    if szoveg.isdecimal() and 1 <= int(szoveg) <= 65535:
        port = int(szoveg)
        print(f"Elfogadva: {port}")
        break
else:
    port = 0
    print("Túl sok hibás próbálkozás, kilépés.")
```

:::hint for=gy-probalkozas level=1
Hány számot ad a `range(1, 3)`? A második hibához: melyik utasításhoz tartozik most az `else`, és mikor fut le az ága? Mit szeretnél valójában: „ha ez a próba rossz”, vagy „ha egyik próba sem volt jó”?
:::

:::hint for=gy-probalkozas level=2
A `range` záró értéke nincs benne a sorozatban, ezért három próbához `range(1, 4)` kell. Az `else`-t tedd a `for`-ral azonos behúzásra: így csak akkor fut le, ha a ciklus `break` nélkül ért véget.
:::

:::solution for=gy-probalkozas
A két hiba külön tünetet ad, ezért külön érdemes végigmenni rajtuk.

**A 443-at már meg sem kérdezi.** Feltevés: kevés a próbálkozás. Ellenőrzés: a `range(1, 3)` az 1-et és a 2-t adja, a 3 nincs benne. Javítás: `range(1, 4)`.

**Az üzenet minden rossz próba után megjelenik.** Feltevés: az `else` rossz helyen áll. Ellenőrzés: egy szintre van behúzva az `if`-fel, tehát hozzá tartozik, és minden körben lefut, amelyben a próba rossz. Javítás: a `for`-ral azonos behúzás kell. Így akkor fut le, ha a ciklus `break` nélkül ért véget, vagyis egyik próba sem volt jó.

Ha a program elsőre jó portot kap, mindkét hibával együtt is helyesen működik. A bajok csak rossz próbákkal jönnek elő, és azzal az esettel, amikor éppen az **utolsó** próba jó. Ezért kellett két különböző bemenet.
:::

:::exercise id=gy-futas objective="o2" kind=program ladder=independent recalls="P1.o2 P2.o3" check=gy_futas
**Mennyi volt a futás?** Egy futó minden kilométer idejét beírja `perc:másodperc` alakban, egymás alá, üres sorig. A program írja ki, hány kilométer volt, és mennyi az összes idő `óra:perc:másodperc` alakban, a percet és a másodpercet mindig két számjeggyel.

Az `5:40`, `6:05` és `5:35` bemenetre a válasz `3 km, összesen 0:17:20`. Minden sor jó alakú, de egy gyalogos kilométer percei egyjegyűek és kétjegyűek is lehetnek, és egy hosszú túránál az összeg több óra is lehet. Ha rögtön üres sor jön, a válasz `0 km, összesen 0:00:00`.

Számold ki kézzel a három idő összegét. Mit csináltál, amikor a másodpercekből több lett hatvannál? A programnak is ezt kell tennie.
:::

```python solves=gy-futas
darab = 0
osszes = 0
while True:
    sor = input("Kilométer ideje (üres: vége): ")
    if sor == "":
        break
    jel = sor.find(":")
    osszes += int(sor[:jel]) * 60 + int(sor[jel + 1:])
    darab += 1
ora = osszes // 3600
perc = osszes % 3600 // 60
mp = osszes % 60
print(f"{darab} km, összesen {ora}:{perc:02d}:{mp:02d}")
```

```python solves=gy-futas alt="Külön perc és másodperc, átvitellel"
darab = 0
percek = 0
masodpercek = 0
while True:
    sor = input("Kilométer ideje (üres: vége): ")
    if sor == "":
        break
    jel = sor.find(":")
    percek += int(sor[:jel])
    masodpercek += int(sor[jel + 1:])
    darab += 1
percek += masodpercek // 60
masodpercek = masodpercek % 60
print(f"{darab} km, összesen {percek // 60}:{percek % 60:02d}:{masodpercek:02d}")
```

:::hint for=gy-futas level=1
Két kisebb feladat van benne. Az egyik: egy sorból két számot kapni, a kettőspont előttit és utánit. Ha elakadsz, a [2. fejezet](chapter:P2) gépnévbontója ugyanezt teszi a ponttal. A másik: sok másodpercből óra, perc és másodperc. Ezt az [1. fejezet](chapter:P1) két művelete, az egész osztás és a maradék oldja meg.
:::

:::hint for=gy-futas level=2
Válassz egyetlen egységet, és mindent abban gyűjts: a sor ideje másodpercben `perc * 60 + mp`. A ciklusban csak egy összeg nő. A felbontás a ciklus után jön, egyszer: `// 3600`, a maradékból `// 60`, végül `% 60`.
:::

:::solution for=gy-futas
Az `5:40`, `6:05` és `5:35` percei összesen 16, a másodpercei 80. A 80 másodperc 1 perc és 20 másodperc, tehát 17 perc 20 másodperc. Ezt a váltást egyszer elég elvégezni, a végén.

A feladat nem mondta, milyen eszköz kell hozzá, csak azt, hogy egy jel két részre osztja a sort, és hogy hatvan egységenként lépünk tovább. Az elsőre a `find` és két szelet való, a másodikra az egész osztás és a maradék. Az üres bemenetnél nem kell külön ág: 0 másodpercből is `0:00:00` lesz.

**A két megoldás összevetése.** Az első mindent egyetlen egységre vált, és abban számol. Így egy gyűjtőváltozó elég, és ha később átlag is kell, csak osztani kell a darabszámmal. A második két gyűjtőt vezet, és az átvitelről külön kell gondoskodnia: ha a `percek += masodpercek // 60` kimarad, `0:16:20` jön ki, és semmi nem jelzi a hibát.

Tipikus hibák: a `:02d` elmarad, és `0:7:5` jelenik meg; a perceknél `osszes // 60` áll a maradék nélkül, ezért egy órán túl `1:75:10` lesz belőle.
:::

:::exercise id=gy-leghosszabb objective="o2 o3" kind=program ladder=independent check=gy_leghosszabb
**A leghosszabb sor.** Egy régi jegynyomtatóhoz tudni kell, milyen hosszúak a kinyomtatandó sorok. A program olvasson be sorokat üres sorig, és írja ki, hány volt, hányadik a leghosszabb, és hány karakter: `4 sor, a leghosszabb a 3., 27 karakter`. Ha több egyforma hosszú van, az első számít. A szóközök is helyet foglalnak a papíron, tehát beletartoznak a hosszba. Ha rögtön üres sor jön, ezt írja ki: `Nincs szöveg.`

Írás előtt válaszolj a négy kérdésre: mi ismétlődik, meddig, mit kell megjegyezni, és mi történik a végén.
:::

```python solves=gy-leghosszabb
darab = 0
hossz = 0
hanyadik = 0
while True:
    sor = input("> ")
    if sor == "":
        break
    darab += 1
    if len(sor) > hossz:
        hossz = len(sor)
        hanyadik = darab
if darab == 0:
    print("Nincs szöveg.")
else:
    print(f"{darab} sor, a leghosszabb a {hanyadik}., {hossz} karakter")
```

```python solves=gy-leghosszabb alt="Beolvasás a feltétel előtt"
darab = 0
hanyadik = 0
leghosszabb = ""
sor = input("> ")
while sor != "":
    darab += 1
    if len(sor) > len(leghosszabb):
        leghosszabb = sor
        hanyadik = darab
    sor = input("> ")
if leghosszabb == "":
    print("Nincs szöveg.")
else:
    print(f"{darab} sor, a leghosszabb a {hanyadik}., {len(leghosszabb)} karakter")
```

:::hint for=gy-leghosszabb level=1
Három dolog kell a cetlire: hány sor volt, mekkora az eddigi leghosszabb, és hányadik volt az. A két utóbbi mindig **együtt** változik.
:::

:::hint for=gy-leghosszabb level=2
Előbb írd meg úgy, hogy csak a sorokat számolja. Aztán jöjjön a hossz, a „legnagyobb” mintájával. A sorszám nem új adat: abban a pillanatban, amikor új leghosszabbat találsz, éppen annyi a `darab`.
:::

:::solution for=gy-leghosszabb
A 0 itt jó kezdőérték a leghosszabbhoz, mert üres sor nem kerülhet a ciklusba, tehát minden sor legalább egy karakter. A `>` jel miatt egyenlő hossznál az első marad.

**A két megoldás összevetése.** Az első csak a hosszt jegyzi meg, a második magát a sort. Ha később a leghosszabb sort ki is kell írni, a másodikban már kéznél van. Az első viszont egyetlen helyen olvas be, ezért nehezebb elrontani. Mindkettő jó: az dönt, mire lesz még szükség.

Tipikus hiba a `strip()` megszokásból: levágja a sor eleji szóközöket, és rövidebbnek méri a sort, mint amennyi a papíron.
:::

:::exercise id=gy-nyomtato objective="o2 o3" kind=modify ladder=transfer follows=gy-leghosszabb check=gy_nyomtato
**Megváltozott a kérés: bekezdések és széles sorok.** A jegynyomtatót hosszabb szövegekhez is használni fogják, ezért a programodnak három dolgot másképp kell csinálnia:

- A szövegben lehetnek üres sorok, ezek is sornak számítanak. A végét ezért egy olyan sor jelzi, amelyben egyetlen pont áll: `.`
- A papírra 32 karakter fér. Ha egy sor hosszabb, a program azonnal szóljon, hányadik az, és mennyi lóg le belőle: `3. sor: 5 karakter lelóg`.
- A végén ezt írja ki: `6 sor, ebből 1 túl széles`. Ha a szöveg egyetlen sort sem tartalmaz, ugyanez jöjjön nullákkal; külön üzenet nem kell.

Döntsd el, mely sorok maradhatnak a programodból, és melyik cetlire nincs többé szükség.
:::

```python solves=gy-nyomtato
SZELESSEG = 32
darab = 0
szeles = 0
while True:
    sor = input("> ")
    if sor == ".":
        break
    darab += 1
    if len(sor) > SZELESSEG:
        szeles += 1
        print(f"{darab}. sor: {len(sor) - SZELESSEG} karakter lelóg")
print(f"{darab} sor, ebből {szeles} túl széles")
```

:::hint for=gy-nyomtato level=1
Vedd sorra a négy kérdést újra. Ami ismétlődik, majdnem ugyanaz. A „meddig?” válasza megváltozott. A megjegyzendők közül az egyik marad, kettő fölösleges, és jön egy új.
:::

:::hint for=gy-nyomtato level=2
A lelógó rész hossza `len(sor)` és a 32 különbsége. A szélességnek érdemes nevet adni a program elején, mert kétszer is szerepel. A `darab` a kiíráskor már ennek a sornak a sorszáma, ha előtte növeled.
:::

:::solution for=gy-nyomtato
A szerkezet marad: `while True:`, beolvasás, kilépés, számolás, feltétel. A záró jel egyetlen összehasonlítás, a „leghosszabb” két változója helyett pedig egy számláló kell.

Az üres szöveg külön ága eltűnt, mert a `0 sor, ebből 0 túl széles` értelmes válasz. Előbb azért kellett, mert nulla sornál nincs „leghosszabb”.

Figyeld meg, mitől volt könnyű a módosítás: a megállás, a számolás és a kiírás külön sorokban volt, ezért külön lehetett őket cserélni.
:::

:::exercise id=gy-hostnev objective=o4 kind=program ladder=transfer check=gy_hostnev
**Gépnév-címke ellenőrzése.** Egy gépnév pontokkal elválasztott részekből, címkékből áll (`web01.example.com`: `web01`, `example`, `com`). Egy címke a szabványok szerint (RFC 1123 és RFC 1035) legfeljebb 63 karakter, csak betűt, számjegyet és kötőjelet tartalmazhat, betűvel vagy számjeggyel kezdődik, és nem végződhet kötőjellel. 

A program kérjen be **egy** címkét, alakítsa kisbetűssé, és döntse el, érvényes-e:

- az eredmény az `ervenyes` logikai változóba kerüljön;
- jó címkénél ezt írja ki: `Érvényes címke.`
- rossznál ezt: `Érvénytelen címke: <ok>`, ahol az ok `üres`, `túl hosszú`, `tiltott karakter: '_'` vagy `kötőjellel kezdődik vagy végződik`.

Ilyen feladatot a fejezet nem mutatott meg. Előbb válogasd szét a szabályokat: melyik szól a címke egészéről, és melyik minden egyes karakterről? Az ellenőrzés sok névvel, a határesetekkel együtt is lefuttatja a programot.
:::

```python starter=gy-hostnev
cimke = input("Címke: ").strip().lower()
```

```python solves=gy-hostnev
cimke = input("Címke: ").strip().lower()
engedelyezett = "abcdefghijklmnopqrstuvwxyz0123456789-"
ervenyes = False
if cimke == "":
    print("Érvénytelen címke: üres")
elif len(cimke) > 63:
    print("Érvénytelen címke: túl hosszú")
elif cimke.startswith("-") or cimke.endswith("-"):
    print("Érvénytelen címke: kötőjellel kezdődik vagy végződik")
else:
    for karakter in cimke:
        if karakter not in engedelyezett:
            print(f"Érvénytelen címke: tiltott karakter: {karakter!r}")
            break
    else:
        ervenyes = True
        print("Érvényes címke.")
```

:::hint for=gy-hostnev level=1
Melyik ismert minta hasonlít rá? Előbb a gyors ellenőrzések jönnek `if`–`elif` láncban (üres, hossz, kötőjel az elején vagy a végén), mint a [3. fejezet](chapter:P3) bemenet-ellenőrzésénél. A karakterek vizsgálata a fejezet `web_01` példája: egy `for` a karaktereken, `break` az első tiltottnál, és a ciklus `else` ága az „ez rendben van” eset.
:::

:::hint for=gy-hostnev level=2
Kezdd `ervenyes = False` értékkel, és csak a ciklus `else` ágában legyen `True`. A kezdő és a záró kötőjelet a `startswith("-")` és az `endswith("-")` vizsgálja. A megengedett karakterek: `"abcdefghijklmnopqrstuvwxyz0123456789-"`.
:::

:::solution for=gy-hostnev
A szabályok két csoportba esnek. Három a címke egészéről szól (üres, túl hosszú, kötőjel a szélén), ezekhez elég egy `if`–`elif` lánc. A negyedik minden egyes karakterről, ahhoz ciklus kell: az első tiltottnál `break`, és ha a ciklus végigért, a címke érvényes.

A sorrend sem mindegy. Az üres címkén a ciklus egyszer sem futna le, `break` sem volna, ezért az `else` ága érvényesnek mondaná. Az ürességet tehát előbb kell megnézni. Az `ervenyes` kezdőértéke `False`, így csak egyetlen helyen kell átírni, ott, ahol minden vizsgálat sikerült.

| Próba | Várt válasz | Mit ellenőriz? |
| --- | --- | --- |
| `web01`, `Web-01` | érvényes | a rendes eset és a kisbetűsítés |
| `01web` | érvényes | az RFC 1123 óta számjeggyel is kezdődhet |
| 63 és 64 karakter | érvényes, illetve túl hosszú | a határ két oldala |
| `-web`, `web-` | érvénytelen | kötőjel a két szélen |
| `web_01`, `web.01` | érvénytelen | tiltott karakter; egy címkében pont sem lehet |
| üres | érvénytelen | a ciklus el sem indulna |

Tipikus hibák:

- kimarad az üres címke vizsgálata, és az üres szöveg „érvényes” lesz;
- az `else` az `if`-hez kerül a `for` helyett, és már az első jó karakter után megjelenik, hogy érvényes;
- `len(cimke) >= 63` áll a `> 63` helyett, és a pontosan 63 karakteres, szabályos címkét elutasítja.

A szabványok az egész névre is adnak korlátot (legfeljebb 255 karakter); a teljes név pontok mentén szétbontva, címkénként ellenőrizhető, ehhez a [6. fejezet](chapter:P6) `split` metódusa kényelmes.
:::

:::claim id=c-hostname
Az RFC 1035 szerint a címkék betűvel kezdődnek, betűre vagy számjegyre végződnek, belül csak betűt, számjegyet és kötőjelet tartalmaznak, és legfeljebb 63 karakteresek; az RFC 1123 megengedi, hogy az első karakter számjegy is legyen.
:::

## Ellenőrző kérdések

:::check id=k-range objective=o4
Milyen számokat ad a `range(2, 6)`?

- [ ] 2, 3, 4, 5, 6
  A záró érték nincs benne.
- [x] 2, 3, 4, 5
  A kezdő érték benne van, a záró nincs.
- [ ] 3, 4, 5, 6
  A kezdő érték benne van.
:::

:::solution for=k-range
2, 3, 4, 5.

A `range(start, stop)` a `start`-tól a `stop` előttiig ad számokat, ugyanúgy, mint a szelet a `[i:j]` indexeknél.
:::

:::check id=k-while-db objective=o1
Hányszor fut le a ciklusmag?

```python runnable=false
n = 10
while n > 0:
    n -= 3
```

- [ ] 3
  A harmadik kör után az `n` értéke 1, ami még nagyobb 0-nál.
- [x] 4
  10 → 7 → 4 → 1 → −2; a negyedik kör után lesz a feltétel hamis.
- [ ] Végtelenszer.
  Az `n` minden körben csökken, ezért egyszer 0 alá kerül.
:::

:::solution for=k-while-db
4.

A nyomkövetés: a feltétel 10 > 0, 7 > 0, 4 > 0 és 1 > 0 esetén igaz, négy kör; a −2 > 0 hamis.
:::

:::check id=k-vegtelen objective=o1
Mi a hiba ebben a programban?

```python runnable=false
i = 0
while i < 5:
    print(i)
i += 1
```

- [x] Végtelen ciklus: az `i += 1` nincs behúzva, ezért nem része a ciklusmagnak.
  A ciklusmagban az `i` soha nem változik, a feltétel mindig igaz.
- [ ] Csak a 0-tól 3-ig írja ki a számokat.
  A behúzás miatt egyetlen számig sem jut tovább: végtelenszer a 0-t írja.
- [ ] Szintaktikai hiba.
  Szabályos program, a hiba logikai.
:::

:::solution for=k-vegtelen
Végtelen ciklus.

Az `i += 1` nincs behúzva, ezért csak a ciklus után futna le, de a ciklus soha nem ér véget: a `print(i)` mindig 0-t ír ki. A javítás: az `i += 1` behúzása a ciklusmagba. Erre a feladatra a `for i in range(5):` a jobb eszköz.
:::

:::check id=k-atugras objective=o3
Mi történik, ha ezt a programot elindítod?

```python runnable=false
i = 0
while i < 4:
    if i == 2:
        continue
    print(i)
    i += 1
```

- [ ] Kiírja: 0, 1, 3.
  Ehhez az `i`-nek a `continue` előtt is növekednie kellene.
- [x] Kiírja a 0-t és az 1-et, aztán soha nem áll meg.
  A 2-nél a `continue` az `i += 1` sort is átugorja, ezért az `i` 2 marad.
- [ ] Kiírja a 0-t és az 1-et, aztán véget ér.
  Ezt a `break` csinálná.
:::

:::solution for=k-atugras
Kiírja a 0-t és az 1-et, aztán soha nem áll meg.

A `continue` mindent kihagy, ami utána jön, a továbblépést is. A `for` ciklusnál ez nem fordulhat elő, mert ott a következő elemet a Python veszi elő. A `while`-nál a továbblépésnek a `continue` elé kell kerülnie.
:::

:::check id=k-break-continue objective=o3
Mit ír ki ez a program?

```python runnable=false
for k in "ab-cd":
    if k == "-":
        continue
    print(k, end="")
```

- [ ] `ab`
  Ez a `break` eredménye volna.
- [x] `abcd`
  A `continue` csak a kötőjelet ugorja át.
- [ ] `ab-cd`
  A kötőjelnél a `continue` miatt a `print` kimarad.
:::

:::solution for=k-break-continue
`abcd`.

A `continue` a kötőjelnél a kör hátralévő részét (a `print`-et) kihagyja, és a következő karakterrel folytatja. A `break` itt kilépne, és csak az `ab` jelenne meg.
:::

:::check id=k-loop-else objective=o5
Mikor fut le egy `for` ciklus `else` ága?

- [ ] Ha a ciklusmag egyszer sem futott le.
  Akkor is lefut, de nem csak akkor: minden rendes befejezés után.
- [x] Ha a ciklus nem `break`-kel ért véget.
  A `break` kihagyja az `else` ágat; minden más befejezés után lefut.
- [ ] Ha a ciklusmagban valamelyik `if` feltétele hamis volt.
  A ciklus `else` ága nem az `if`-hez tartozik.
:::

:::solution for=k-loop-else
Ha a ciklus nem `break`-kel ért véget.

Ezért keresésre jó: a `break` a találatot jelzi, az `else` a „végigértünk, nincs találat” esetet.
:::

:::check id=k-valaszt-kilepes objective="o3 o5" kind=choose
Egy program legfeljebb öt kapcsolatot próbál ki sorban. Az első működőnél megáll. Ha egyik sem működik, egyszer kiírja, hogy `Nincs kapcsolat`. Melyik szerkezet illik hozzá?

- [ ] `while True`, benne `break` az első működőnél
  Ha egyik sem működik, soha nem áll meg.
- [ ] `for`, benne `if`–`else`, az `else` ágban a `Nincs kapcsolat`
  Az üzenet minden sikertelen próbánál megjelenne.
- [x] `for` öt körrel, benne `break` az első működőnél, és a ciklus `else` ágában a `Nincs kapcsolat`
  Az üzenet csak akkor jön, ha a ciklus `break` nélkül végigért.
- [ ] `for` öt körrel, benne `continue` az első működőnél
  A `continue` nem áll meg, kipróbálná a többit is.
:::

:::solution for=k-valaszt-kilepes
`for`, `break`, és a ciklus `else` ága.

Az „öt” megadja a körök számát, ezért `for`. A „megáll” a `break`. A „ha egyik sem” az egész sorozatra vonatkozik, ezért nem kerülhet a ciklusmagba. Jelzőváltozóval is jó.
:::

:::check id=k-gyujto objective=o2
Mit ír ki ez a program?

```python runnable=false
for szam in range(1, 4):
    osszeg = 0
    osszeg += szam
print(osszeg)
```

- [ ] `6`
  Ehhez az `osszeg = 0` a ciklus előtt kellene álljon.
- [x] `3`
  Az `osszeg` minden körben nullázódik, ezért csak az utolsó szám marad.
- [ ] `0`
  A nullázás után minden körben hozzáadódik a szám.
:::

:::solution for=k-gyujto
`3`.

A gyűjtőváltozó kezdőértéke a ciklusmagban áll, ezért minden kör újraindítja. Az utolsó körben 0 + 3 = 3. Helyesen az `osszeg = 0` a ciklus előtt áll, és akkor az eredmény 1 + 2 + 3 = 6.
:::

:::check id=k-legkisebb objective=o2
A programnak a legkisebb számot kell megtalálnia. A bemenet 5, 3, 8. Mit ír ki?

```python runnable=false
legkisebb = 0
while True:
    szoveg = input()
    if szoveg == "":
        break
    if int(szoveg) < legkisebb:
        legkisebb = int(szoveg)
print(legkisebb)
```

- [ ] `3`
  Ez volna a jó válasz, de egyik szám sem kisebb a 0 kezdőértéknél.
- [x] `0`
  Egyik szám sem kisebb nullánál, ezért a kezdőérték marad.
- [ ] `8`
  Az utolsó szám akkor maradna, ha feltétel nélkül írná felül.
:::

:::solution for=k-legkisebb
`0`.

A program olyan számot ír ki, amely nem is szerepelt a bemenetben. A legkisebb keresésénél az első elem legyen a kezdőérték, például egy `darab == 1 or …` feltétellel.
:::

:::check id=k-valaszt-ciklus objective="o1 o4" kind=choose
Egy program addig felezi egy kép szélességét, amíg az legfeljebb 800 képpont nem lesz, és kiírja, hány felezés kellett. Melyik ciklus illik hozzá?

- [ ] `for i in range(800):`
  A 800 határ, nem darabszám. A felezések számát épp keressük.
- [x] `while szelesseg > 800:`
  Addig kell folytatni, amíg túl széles. Hogy hány kör lesz, az a kiinduló szélességtől függ.
- [ ] `for karakter in szelesseg:`
  A szélesség szám, azon nem lehet végighaladni.
- [ ] `while szelesseg == 800:`
  Ez csak akkor futna le, ha a kép már pontosan 800 képpont széles.
:::

:::solution for=k-valaszt-ciklus
`while szelesseg > 800:`.

Két lépés kell hozzá. Előbb: tudom-e előre, hányszor? Nem, ezért `while`. Utána: a feladat azt mondja meg, mikor **hagyja abba** (legfeljebb 800), a feltétel viszont azt, meddig **folytassa**: ennek az ellentétét kell leírni, vagyis `> 800`.
:::

:::check id=k-for-szoveg objective=o4
Hányszor fut le a ciklusmag: `for k in "web01":`?

- [ ] 4
  A szöveg öt karakterből áll.
- [x] 5
  A `for` minden karakterre egyszer fut le.
- [ ] 1
  A `for` a szöveget karakterenként járja be, nem egyben.
:::

:::solution for=k-for-szoveg
5.

A `for` egy szövegen karakterenként halad végig: `w`, `e`, `b`, `0`, `1`.
:::

:::check id=k-beagyazott objective="o4 o5"
Hányszor fut le a `print` ebben a programban?

```python runnable=false
for i in range(3):
    for j in range(4):
        print(i, j)
```

- [ ] 7
  A két szám összege; a belső ciklus azonban a külső minden körében teljesen lefut.
- [x] 12
  3 külső kör, mindegyikben 4 belső: 3 · 4 = 12.
- [ ] 4
  Ennyi a belső ciklus egyetlen lefutása.
:::

:::solution for=k-beagyazott
12.

A belső ciklus a külső ciklus mindhárom körében négyszer fut le.
:::

## Vizsgafeladat

:::exam id=v-elorejelzes objective="o1 o2" check=v_elorejelzes
**Lemezelőrejelzés.** Egy lemez foglaltsága naponta egy adott százalékkal nő (a növekedés halmozódik: a második napon a már megnőtt értékhez képest). Írj programot, amely bekéri a lemez méretét (GB, egész szám), a foglalt helyet (GB, egész szám) és a napi növekedést (egész százalék), és kiírja:

1. hányadik napon éri el a foglaltság a 90%-ot;
2. hányadik napon telik meg a lemez (a foglalt hely eléri a méretet).

Négy esetben más a válasz. Ha több is igaz, a felsorolásban előbb álló számít:

- ha a lemez már tele van: `A lemez már tele van.`
- ha a növekedés nem pozitív: `A foglaltság nem nő, a lemez nem telik meg.`
- ha a foglaltság már most legalább 90%: `A foglaltság már most legalább 90%.` és alatta a 2. pont napja;
- ha tíz éven (3650 napon) belül sem telik meg: `Tíz éven belül nem telik meg.`

A két napot `A 90% elérése: 11. nap` és `A lemez megtelik: 16. nap` alakban írja ki. Az 500 GB-os lemezre 365 GB foglalt hellyel és 2%-os napi növekedéssel a 90% a 11., a megtelés a 16. napon következik be. Ellenőrizd a programot legalább három bemenettel, köztük egy 0%-os növekedéssel.
:::

:::solution for=v-elorejelzes
A két esetet, amelyben nincs mit számolni, előbb kezeljük (`if`–`elif`). A sorrend itt is számít: a tele lemez kerül előre, különben egy tele lemezre, amelyik nem nő, azt írná a program, hogy „nem telik meg”.

A ciklus addig fut, amíg a lemez nincs tele **és** nem telt el 3650 nap. A második feltétel miatt nagyon kicsi növekedésnél is véget ér. A 90%-os napot egy gyűjtőváltozó jegyzi fel, csak az első alkalommal.

```python id=ex11 level=3
meret = int(input("Lemez mérete (GB): "))
foglalt = int(input("Foglalt hely (GB): "))
novekedes = int(input("Napi növekedés (%): "))
if foglalt >= meret:
    print("A lemez már tele van.")
elif novekedes <= 0:
    print("A foglaltság nem nő, a lemez nem telik meg.")
else:
    nap = 0
    kuszob_nap = 0
    mar_most = foglalt >= meret * 0.9
    while foglalt < meret and nap < 3650:
        foglalt = foglalt * (1 + novekedes / 100)
        nap += 1
        if kuszob_nap == 0 and foglalt >= meret * 0.9:
            kuszob_nap = nap
    if mar_most:
        print("A foglaltság már most legalább 90%.")
    if foglalt >= meret:
        if not mar_most:
            print(f"A 90% elérése: {kuszob_nap}. nap")
        print(f"A lemez megtelik: {nap}. nap")
    else:
        print("Tíz éven belül nem telik meg.")
```

```stdin for=ex11
500
365
2
```

```output for=ex11
Lemez mérete (GB): Foglalt hely (GB): Napi növekedés (%): A 90% elérése: 11. nap
A lemez megtelik: 16. nap
```

Értékelési szempontok: (1) a végtelen ciklus elkerülése: a nem pozitív növekedés külön ága és a napok felső korlátja; a már tele lemez az első vizsgálat; (2) halmozódó növekedés a ciklusban (`foglalt * (1 + novekedes / 100)`), nem egyszerű osztás; (3) a 90%-os nap egyszeri feljegyzése; (4) kipróbálás legalább három bemenettel, köztük a 0%-kal, egy már 90% fölötti és egy tele lemezzel.
:::

:::explain for=ex11
- L4-7: Két eset, amelyben nincs mit kiszámolni. A tele lemez van elöl, hogy a nem növekvő, de tele lemezről is jót mondjunk.
- L10: A 0 azt jelzi, hogy a 90%-ot még nem érte el.
- L11: A kérdést előre kell feltenni, mert a ciklus átírja a `foglalt` értékét, és utána már nem tudnánk megválaszolni.
- L12: Két ok állíthatja meg: megtelt, vagy letelt tíz év. A második nélkül egy nagyon lassú növekedésnél milliónyi kör is lehetne.
- L15-16: Csak az első alkalommal írjuk be a napot, ahogy az első hiba idejénél.
- L19-22: Ha megtelt, a megtelés napja mindig kell; a 90%-é csak akkor, ha nem volt már az elején is fölötte.
:::

## A saját programod

:::project id=pj-monitor builds_on="P3" thread=monitor check=pj_monitor
**A szervermonitor, 4. változat.** Eddig minden szerverhez újra kellett indítani a programot, és egy elgépelt szám leállította. Mindkettőn a ciklusok segítenek.

**Mit tudjon a program?**

- Egymás után több szervert ellenőrizzen. Minden kör a szerver nevével kezdődik; üres névnél a bekérés véget ér.
- Szerverenként négy számot kérjen, ebben a sorrendben: lemezméret és foglalt hely (GB), memória és foglalt memória (MiB). Az üzemidő kimarad. A nulla és a pozitív egész számok jók; minden más válasznál kérdezze meg újra ugyanazt. A válasz körüli szóközök továbbra sem számítanak. A 0 méret foglaltsága továbbra is 0.0.
- Minden szerverről egy sort írjon: név, lemez- és memóriafoglaltság, állapot.
- A végén összesítsen `OK: 2, FIGYELEM: 1, KRITIKUS: 0` alakban, és írja ki, melyik szerveré a `legtelibb` lemez.
- Ha egyetlen szervert sem adtak meg, akkor se álljon le hibával.

**Amit te döntesz el:** hány ciklus kell, melyik van a másikban, és mit kell a ciklus előtt létrehozni. A tervben rajzold vagy írd le, mi ismétlődik szerverenként, mi ismétlődik kérdésenként, és mi fut le csak egyszer.
:::

:::hint for=pj-monitor level=1
Ne egyszerre írd meg. Első lépés: a külső ciklus, amely csak nevet kér, és üres névre megáll. Második: egyetlen szám bekérése addig, amíg jó nem lesz. Ha ez működik, jöhet belőle a többi, majd a számlálók. Az összesítés a külső ciklus után áll, behúzás nélkül.
:::

:::hint for=pj-monitor level=2
Külső ciklus: `while True:`, benne a név és `if not szerver: break`. Egy szám: belső `while True:`, `szoveg = input(...).strip()`, `if szoveg.isdecimal():` átalakítás és `break`, különben üzenet. A számlálók (`ok_db = 0`, …) és a legtelibb lemez változói a külső ciklus előtt kapnak kezdőértéket, a kör végén nőnek.
:::

:::solution for=pj-monitor
Két egymásba ágyazott ismétlés van: a külső a szervereké, a belső egy-egy kérdésé. Ami minden szerverre külön igaz (százalék, állapot), az a külső cikluson belül számolódik; ami az összesre vonatkozik (számlálók, legtelibb), az előtte jön létre, és utána jelenik meg.

A számok bekérése négyszer ugyanaz a néhány sor, csak más kérdéssel. Ha ez zavart írás közben, jó helyen jár a gondolkodásod: az [5. fejezetben](chapter:P5) pontosan ezt az ismétlést szünteted meg.
:::

## Önálló program: létszámfigyelő

Ezzel a fejezettel lezárul a tanulási út első szakasza. Eddig minden programhoz kaptál kiindulópontot: egy példát, egy vázat vagy a saját korábbi változatodat. Most semmi nincs, csak a feladat. Minden, ami kell hozzá, az első négy fejezetben megvan; a nehézség az, hogy neked kell kitalálnod, melyik darab hová való.

:::project id=pj-letszam builds_on="P1 P2 P3" check=pj_letszam
**Hányan vannak bent?** Egy kiállítóterembe egyszerre csak megadott számú ember léphet be. Az ajtónál álló munkatárs beírja, hányan jönnek és mennek, a program pedig számol, és szól, ha gond van.

A program először a befogadóképességet kérdezi meg. Ha a válasz nem legalább 1 értékű egész szám, újra kérdez. Utána soronként egy mozgást olvas, és üres sorra befejezi:

| Bemenet | Mikor? | Mit ír ki? |
| --- | --- | --- |
| `+3` | hárman jönnek, és mind beférnek | `Bent: 3` |
| `+3` | nem fér be mindhárom | `MEGTELT, szabad hely: 2`; ilyenkor senki nem lép be |
| `-2` | ketten kimennek | `Bent: 1` |
| `-2` | kettőnél kevesebben vannak bent | `HIBÁS ADAT, bent: 1`; a létszám nem változik |
| bármi más, `+0` is | | olyan sor, amelyben szerepel: `Nem értem` |

A végén három sor következik: `Legtöbben egyszerre: 18`, `Elutasítva: 4 fő` és `Bent maradt: 0`. Az elutasítottaknál az emberek számítanak, nem a csoportok.

**Amit te döntesz el:** minden mást. A tervhez játszd végig papíron ezt a bemenetet: 10, `+8`, `+3`, `-2`, `+3`, üres sor. Írd fel minden sor után, mit kell a programnak **megjegyeznie**. Amit felírtál, azokból lesznek a változók.
:::

:::hint for=pj-letszam level=1
Kezdd a legkisebb működő programmal: végtelen ciklus, amely beolvas egy sort, üresre megáll, minden másra kiírja, hogy `Nem értem`. Futtasd. Utána csak a `+` kerüljön bele, ellenőrzés nélkül; aztán a `-`; aztán a két hibás eset. A befogadóképesség bekérése külön ciklus, a legelején, olyan, mint a szervermonitor számainak bekérése. A három összesítő adat mindegyikéhez egy gyűjtőváltozó kell.
:::

:::hint for=pj-letszam level=2
A sort két részre bonthatod: `sor[0]` az előjel, `sor[1:]` a szám szövege. Az értelmetlen eseteket szűrd ki elsőként, `continue`-val; utána már biztosan szám van a kezedben. A sorrend ezután: belépne, de nem fér be; kimenne, de nincsenek annyian; minden más rendben. A legnagyobb létszámot minden sikeres mozgás után hasonlítsd a mostanihoz: `if bent > legtobb: legtobb = bent`.
:::

:::solution for=pj-letszam
Négy dolgot kell megjegyezni: hányan férnek be, hányan vannak bent, mennyi volt eddig a legtöbb, és hány embert küldtek el. Ezek a ciklus előtt kapnak kezdőértéket. Minden más egy-egy sorra vonatkozik, és a ciklusban újra kiszámolódik.

A döntések sorrendje tartja rendben a programot: előbb az, **értem-e**, aztán az, **lehet-e**, és csak a végén változik a létszám. Ha előbb módosítanál, a hibás esetben vissza kellene csinálni.

Hasonlítsd össze a sajátoddal: hány helyen változik nálad a `bent`? Mi történik `+` jelre szám nélkül? Mennyit változott a terved, amíg elkészült? Ha sokat, az is rendben van; a következőnél már tudni fogod, mire kérdezz rá előre.
:::

```python solves=pj-letszam
while True:
    szoveg = input("Hány fő fér be? ").strip()
    if szoveg.isdecimal() and int(szoveg) >= 1:
        ferohely = int(szoveg)
        break
    print("Legalább 1 legyen, számmal.")

bent = 0
legtobb = 0
elutasitva = 0

while True:
    sor = input("> ").strip()
    if not sor:
        break
    jel = sor[0]
    szam = sor[1:]
    if (jel != "+" and jel != "-") or not szam.isdecimal() or int(szam) == 0:
        print("Nem értem:", sor)
        continue
    letszam = int(szam)
    if jel == "+" and bent + letszam > ferohely:
        elutasitva += letszam
        print(f"MEGTELT, szabad hely: {ferohely - bent}")
    elif jel == "-" and letszam > bent:
        print(f"HIBÁS ADAT, bent: {bent}")
    else:
        if jel == "+":
            bent += letszam
        else:
            bent -= letszam
        if bent > legtobb:
            legtobb = bent
        print(f"Bent: {bent}")

print("Legtöbben egyszerre:", legtobb)
print(f"Elutasítva: {elutasitva} fő")
print("Bent maradt:", bent)
```

:::summary
- A `while feltétel:` addig ismétli a ciklusmagot, amíg a feltétel igaz. A ciklusmagnak meg kell változtatnia valamit, amitől a feltétel egyszer hamis lesz; különben végtelen ciklus lesz belőle.
- Az ismeretlen számú bemenet szokásos mintája a záró jel (üres sor) és a `while True:` + `break`.
- A `break` kilép a legbelső ciklusból, a `continue` a következő körrel folytatja; a hibás bemenetet `continue`-val ugorjuk át.
- A gyűjtőváltozók (számláló, összeg, legnagyobb, első találat) a ciklus előtt kapnak kezdőértéket, és a ciklusmagban frissülnek. A legkisebbnél és a legnagyobbnál az első elemből indulni mindig biztonságos.
- Ciklus tervezéséhez négy kérdés kell: mi ismétlődik, meddig, mit kell megjegyezni két kör között, és mi történik egyszer, a végén. Ha elakadsz, írd meg egyetlen elemre, ciklus nélkül.
- A `for valtozo in sorozat:` egy `range` számain vagy egy szöveg karakterein halad végig. A `range(start, stop, lépés)` záró értéke nincs benne.
- A ciklus `else` ága akkor fut le, ha nem volt `break`: keresésnél ez a „nincs találat” eset. A behúzás dönti el, hogy az `else` a ciklushoz vagy egy `if`-hez tartozik.
- Egy ciklust nyomkövető táblázattal ellenőrzöl: körönként felírod a változók értékét és a feltételt. A határesetek: üres bemenet, egyetlen elem, az utolsó próbálkozás.
- Következik az [5. fejezet](chapter:P5): függvények. A monitor ismétlődő bekérő kódja egyetlen, többször meghívható függvény lesz.
:::
