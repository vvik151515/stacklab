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

Egy lemez foglaltsága naponta 20 GB-tal nő. Hányadik napon éri el a 450 GB-os figyelmeztetési szintet?

```python id=ex1 level=1
foglalt = 365
nap = 0
while foglalt < 450:
    foglalt += 20
    nap += 1
    print(f"{nap}. nap: {foglalt} GB")
print(f"A 450 GB-os küszöböt a(z) {nap}. napon éri el.")
```

```output for=ex1
1. nap: 385 GB
2. nap: 405 GB
3. nap: 425 GB
4. nap: 445 GB
5. nap: 465 GB
A 450 GB-os küszöböt a(z) 5. napon éri el.
```

:::explain for=ex1
- L1: A kiinduló foglaltság.
- L2: A napok számlálója; a ciklus előtt nullázzuk.
- L3: A ciklus feltétele: amíg a foglaltság 450 alatt van, a behúzott sorok újra és újra lefutnak.
- L4: Egy nap növekedése. Ez a sor gondoskodik arról, hogy a feltétel egyszer hamis legyen.
- L5: A számláló eggyel nő.
- L6: A napi állapot kiírása; ez is a ciklusmag része, ezért minden körben lefut.
- L7: Nincs behúzva, ezért csak a ciklus után, egyszer fut le. A 445 GB még a küszöb alatt van, a 465 már nem, ezért az 5. nap a válasz.
:::

:::figure id=f-nyomkovetes src=ciklus-nyomkovetes.svg alt="Táblázat négy oszloppal: mikor, nap, foglalt, a feltétel. Kezdet: 0, 365, 365 < 450 igaz. 1. kör után: 1, 385, igaz. 2. kör után: 2, 405, igaz. 3. kör után: 3, 425, igaz. 4. kör után: 4, 445, igaz. 5. kör után: 5, 465, 465 < 450 hamis, piros kiemeléssel. Alatta: a feltétel minden kör elején kiértékelődik; az 5. kör után hamis, ezért a ciklus véget ér."
Nyomkövető táblázat. Egy ciklust papíron úgy követsz végig, hogy soronként felírod a változók értékét és a feltételt. A StackLab **Lépésenként** gombja ugyanezt mutatja.
:::

:::concept id=fo-while covers="while" title="Ismétlés feltétellel: while"
**Milyen problémát old meg?** Sok feladatnál előre nem tudni, hányszor kell valamit megismételni: hány nap múlva telik meg a lemez, hányszor gépel rosszul a felhasználó, hány sor van egy naplóban. A `while` addig ismétel, amíg a helyzet ezt kívánja.

**Hogyan működik?** A `while feltétel:` után a behúzott sorok a ciklusmag. A Python megvizsgálja a feltételt; ha igaz, végrehajtja a ciklusmagot, majd visszatér a feltételhez. Ha a feltétel hamis (akár már az első vizsgálatkor), a ciklusmag kimarad, és a program a ciklus utáni sorral folytatódik. Egy kör (egy [[iteráció]]) a ciklusmag egyszeri végrehajtása.

**Mire használjuk?** Előrejelzésre (hány nap múlva éri el a küszöböt), bemenet ismételt bekérésére (amíg érvényes nem lesz), és változó hosszúságú adatsorok feldolgozására (amíg jön újabb sor).

**Mire figyelj?** A ciklusmagnak meg kell változtatnia valamit, amitől a feltétel egyszer hamis lesz; ha nem teszi, a ciklus soha nem áll meg: ez a [[végtelen ciklus]]. A StackLab egy idő után leállítja a futást; egy terminálban a Ctrl+C szakítja meg. A számlálókat és az összegeket a ciklus **előtt** kell kezdőértékre állítani, különben minden körben újraindulnak.
:::

:::claim id=c-while
A `while` ciklus ismételten kiértékeli a feltételt, és amíg igaz, végrehajtja a ciklusmagot; ha a feltétel hamis (akár már az első vizsgálatkor), a ciklus véget ér.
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
- L1: A számláló kezdőértéke, a ciklus előtt.
- L2: Az első sor beolvasása, szintén a ciklus előtt, hogy a feltételnek legyen mit vizsgálnia.
- L3: Amíg a sor nem üres, feldolgozzuk.
- L4: A feldolgozás itt csak számolás.
- L5: A következő sor beolvasása a ciklusmag végén. Ha ez a sor hiányozna, a `sor` értéke soha nem változna, és a ciklus végtelen lenne.
- L6: Egy üres sor, hogy az összesítés elváljon a kérdésektől.
- L7: Az eredmény: két sor jött az üres sor előtt.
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
- L1: Az összeg [[gyűjtőváltozó]]ja, a ciklus előtt nullázva.
- L2: A feltétel mindig igaz: a ciklus csak a `break`-kel ér véget.
- L3: Egy sor beolvasása, levágva a széleit.
- L4: Üres sor a záró jel.
- L5: A `break` azonnal kilép a ciklusból; a program a ciklus utáni `print`-tel folytatódik.
- L6: Ha a szöveg nem csak számjegyekből áll,
- L7: jelezzük (a `!r` a szöveget idézőjelekkel írja ki, ahogy a `repr`),
- L8: és a `continue` átugorja a kör hátralévő részét: a hibás érték nem kerül az összegbe, és jön a következő sor.
- L9: Ide csak érvényes szám jut: hozzáadjuk az összeghez.
- L10: A ciklus után az eredmény: 500 + 250 = 750.
:::

:::figure id=f-break src=break-continue.svg alt="Egy szaggatott keretben a while True ciklus négy lépése egymás alatt: szoveg = input, if szoveg == üres: break, if not szoveg.isdecimal(): continue, osszeg += int(szoveg). A break dobozából piros nyíl vezet ki a keretből a ciklus utáni print sorhoz. A continue dobozából narancs nyíl vezet vissza a ciklus elejére, az utolsó dobozból kék nyíl szintén. Mellette: a break kilép a ciklusból; a continue a kör hátralévő részét kihagyja és a következő kör elejére ugrik; a while True magától soha nem áll meg."
A `break` és a `continue` útja. A `break` a ciklus utáni sorra, a `continue` a ciklus elejére visz.
:::

:::concept id=fo-break covers="break-continue" title="Kilépés és átugrás: break és continue"
**Milyen problémát old meg?** A ciklus feltételét csak a kör elején vizsgálja a Python, de a kilépés oka gyakran a kör közepén derül ki: a beolvasott sor üres, megvan a keresett elem. Ugyanígy egy hibás bemenetet nem kell feldolgozni, de a ciklust sem kell miatta leállítani. A `break` és a `continue` ezt a két helyzetet kezeli.

**Hogyan működik?** A `break` azonnal befejezi a legbelső ciklust, amelyben áll; a program a ciklus utáni első sorral folytatódik. A `continue` a ciklusmag hátralévő részét kihagyja, és a következő körrel folytatja (a `while`-nál a feltétel újbóli vizsgálatával). Mindkettő csak cikluson belül állhat, és jellemzően egy `if` ágában.

**Mire használjuk?** A `while True:` + `break` a bemenetolvasás és az újrapróbálás szokásos szerkezete: „kérdezz, és ha jó a válasz, lépj ki”. A `continue` a szűrésre való: az érvénytelen, üres vagy érdektelen elemeket átugorja (például a megjegyzéssorokat egy konfigurációs fájlban).

**Mire figyelj?** A `while True:` ciklusban minden útnak el kell jutnia egy `break`-hez, különben a ciklus végtelen. A `continue` előtt a ciklusnak már tovább kell lépnie (a következő sort beolvasnia), különben ugyanazt az elemet dolgozza fel újra és újra. Egymásba ágyazott ciklusoknál a `break` csak a belsőből lép ki.
:::

:::claim id=c-break
A `break` a legbelső körülvevő ciklust fejezi be, a `continue` pedig a legbelső körülvevő ciklus következő körével folytatja.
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
- L1: A `range(3)` a 0, 1, 2 számokat adja: 0-tól indul, és a 3 már nincs benne. A `for` minden körben a következő számot teszi az `i` változóba.
- L2: A ciklusmag háromszor fut le.
- L3: Két argumentummal: a kezdő érték benne van, a záró nincs: 2024, 2025, 2026.
- L4: A ciklusváltozónak beszédes nevet adunk: `ev`.
- L5: Három argumentummal a harmadik a lépésköz; negatív lépésközzel visszafelé számol: 10, 6, 2. A 0 már nincs benne.
- L6: Az aktuális szám.
- L7: Az `end=" "` miatt a sor nem zárul le (a [2. fejezetből](chapter:P2)).
- L8: A `range(len(s))` egy szöveg minden indexét adja: 0-tól 4-ig.
- L9: Egymás mellé írva.
- L10: Egy üres `print()` lezárja a sort.
:::

:::concept id=fo-for covers="for bi:range" title="Végighaladás: for és range"
**Milyen problémát old meg?** Sok ismétlés hossza előre ismert: öt újrapróbálás, a hét napjai, egy szöveg minden karaktere. Ezt `while`-lal is meg lehet írni számlálóval, de a számlálót kézzel kell kezelni (kezdőérték, növelés, feltétel), és bármelyik elrontható. A `for` mindezt egy sorban elvégzi.

**Hogyan működik?** A `for valtozo in sorozat:` végigmegy a sorozat elemein, és minden körben a következő elemet teszi a ciklusváltozóba, majd végrehajtja a ciklusmagot. A sorozat lehet egy `range` vagy egy szöveg (karakterenként; a [6. fejezettől](chapter:P6) listák is). A `range(stop)` a 0-tól a `stop` előttiig, a `range(start, stop)` a `start`-tól a `stop` előttiig, a `range(start, stop, lépés)` adott lépésközzel adja az egész számokat. A záró érték soha nincs benne, ugyanúgy, mint a szeletnél.

**Mire használjuk?** Adott számú ismétlésre (újrapróbálások, napok, órák), indexek bejárására, és szövegek karakterenkénti vizsgálatára: tiltott karakter keresése, számjegyek számolása, egy név érvényességének ellenőrzése.

**Mire figyelj?** A `range(1, 10)` a 9-cel ér véget; ha a 10 is kell, `range(1, 11)`. A ciklusváltozó módosítása a ciklusmagban nem változtat a következő kör értékén: azt a `for` mindig a sorozatból veszi. Ha az ismétlések száma nem ismert előre (amíg jön adat, amíg nem érvényes), a `while` a jó eszköz.
:::

:::claim id=c-range
A `range(start, stop, step)` egész számok sorozatát adja a `start`-tól (benne van) a `stop`-ig (nincs benne), `step` lépésközzel; a `range(4)` a 0, 1, 2, 3 számokat adja.
:::

:::claim id=c-for
A `for` utasítás egy sorozat (például egy szöveg) elemein halad végig, és minden elemre végrehajtja a ciklusmagot.
:::

## Végig egy szövegen

A `for` közvetlenül egy szövegen is végigmehet: ekkor minden körben a következő karaktert kapja. Így vizsgálható meg egy név vagy egy azonosító minden karaktere. A számlálás itt is gyűjtőváltozóval történik.

```python id=ex5 level=2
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
- L1: Egy gépnév.
- L2: A számjegyek számlálója.
- L3: A `for` a szöveg minden karakterén végigmegy: `d`, `b`, `-`, `0`, `2`, `.` és így tovább.
- L4: Ha az aktuális karakter számjegy,
- L5: a számláló nő.
- L6: A ciklus után: a `0` és a `2`, összesen kettő.
- L7: Egy üres szöveg, amelyhez karakterenként hozzáfűzünk.
- L8: Újra végig a karaktereken.
- L9: Az első pontnál
- L10: kilépünk; a pont és utána semmi nem kerül a rövid névbe.
- L11: Minden más karaktert hozzáfűzünk. A `+=` szövegnél összefűz.
- L12: Az eredmény ugyanaz, mint a [2. fejezetben](chapter:P2) a `find` és a szelet adta, csak itt lépésenként látszik, hogyan jön létre.
:::

## Keresés: a ciklus else ága

Egy keresésnél két kimenetel van: megvan, amit keresünk (és akkor a `break` kilép), vagy végigértünk, és nincs meg. A ciklusnak is lehet `else` ága: ez akkor fut le, ha a ciklus **nem** `break`-kel ért véget. Így nem kell külön változóban jegyezni, hogy volt-e találat.

```python id=ex6 level=3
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
- L1: Egy gépnév aláhúzásjellel. A gépnevekben az aláhúzásjel nem megengedett.
- L2: A megengedett karakterek egy szövegben: kisbetűk, számjegyek és a kötőjel.
- L3: Végig a név karakterein.
- L4: Ha a karakter nincs a megengedettek között (`not in`),
- L5: kiírjuk,
- L6: és a keresés véget ér: elég egy tiltott karakter.
- L7: Az `else` a `for`-hoz tartozik (ugyanannyira van behúzva), nem az `if`-hez. Csak akkor fut le, ha a ciklus végigért, `break` nélkül.
- L8: Most nem fut le, mert az `_` miatt `break` volt. A `web-01` névre ez a sor jelenne meg.
:::

:::concept id=fo-loopelse covers="loop-else" title="A ciklus else ága"
**Milyen problémát old meg?** Egy keresés végén tudni kell, hogy volt-e találat. Enélkül egy jelzőváltozó kell (`talalt = False` a ciklus előtt, `talalt = True` a találatnál, és egy `if` a ciklus után). A ciklus `else` ága ezt a három lépést egy szerkezetbe sűríti.

**Hogyan működik?** A `for` és a `while` után álló, a ciklussal egy szintre behúzott `else:` ága akkor fut le, ha a ciklus rendesen ért véget: a `for` elfogyott az elemekből, vagy a `while` feltétele hamis lett. Ha a ciklust `break` szakította meg, az `else` ága kimarad.

**Mire használjuk?** Keresésre (van-e tiltott karakter, van-e hibasor), és a korlátozott számú próbálkozásra: „legfeljebb háromszor kérdezz; ha egyszer sem jött jó válasz, jelezz hibát” (a fejezet egyik feladata).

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
- L1: A külső ciklus: az 1., 2. és 3. nap.
- L2: A belső ciklus minden napon újraindul: 0, 8 és 16 óra (8 órás lépésköz).
- L3: Egy időpont, két jegyre kiegészített órával, sortörés nélkül.
- L4: A belső ciklus után, de még a külső ciklusmagban: sortörés minden nap végén. Összesen 3 · 3 = 9 időpont.
:::

## A gyakorlatban

:::practice id=pr-backoff kind=sysadmin
**Újrapróbálás növekvő várakozással.** Ha egy szolgáltatás átmenetileg nem érhető el (újraindul, túlterhelt), a kliens nem adja fel azonnal, hanem újrapróbálja. Ha minden kliens azonnal és folyamatosan újrapróbálna, a magához térő szolgáltatást rögtön újra túlterhelnék. Ezért a várakozás minden próbálkozás után nő, jellemzően duplázódik, és egy felső határnál (plafon) megáll. Ez az exponenciális visszalépés (exponential backoff). Az alábbi program kiszámolja a várakozási időket; a tényleges várakozást (`time.sleep`) a [37. fejezet](chapter:P13b) mutatja be.
:::

```python id=ex8 level=3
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
- L1: Az alap: minden próbálkozás után kétszeres várakozás.
- L2: A felső határ másodpercben.
- L3: A teljes várakozás gyűjtőváltozója.
- L4: Hat [[újrapróbálás]]: a `range(1, 7)` az 1-től 6-ig adja a sorszámot.
- L5: A várakozás 2, 4, 8, 16, 32, 64 másodperc lenne.
- L6: A 64 több a plafonnál,
- L7: ezért 60-ra vágjuk.
- L8: Az összegzés.
- L9: Soronként egy próbálkozás; a `:>2` két karakter szélesen, jobbra igazít.
- L10: 2 + 4 + 8 + 16 + 32 + 60 = 122 másodperc.
:::

:::practice id=pr-felhasznalonev kind=enterprise
**Egyedi felhasználónév ütközéskor.** A [2. fejezetben](chapter:P2) a felhasználónév a teljes névből készült (`kovacs.anna`). Ha ez már foglalt, a szokásos megoldás egy sorszám a végén: `kovacs.anna2`, `kovacs.anna3`, és így tovább, amíg szabad nevet nem találunk. Hogy hány próbálkozás kell, előre nem tudni, ezért ez `while` feladat. A foglalt neveket itt egy szóközökkel elválasztott szöveg tartalmazza; a 6. és a [7. fejezet](chapter:P7) erre listát és halmazt használ, egy valódi rendszer pedig a címtárban keres.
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
- L1: A foglalt nevek, szóközzel elválasztva, a szöveg elején és végén is szóközzel.
- L2: Az alapnév.
- L3: Az első jelölt maga az alapnév.
- L4: A sorszám kezdőértéke.
- L5: Amíg a jelölt foglalt: a szóközökkel körülvett keresés miatt a `kovacs.anna` nem találja meg magát a `kovacs.anna2` belsejében.
- L6: A következő sorszám,
- L7: és belőle az új jelölt.
- L8: A `kovacs.anna` és a `kovacs.anna2` foglalt, a `kovacs.anna3` szabad.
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
**Tévhit:** Mindegy, hogy az összesítő `print` a ciklusban vagy utána áll. **Valójában:** ha be van húzva, a ciklusmag része, és minden körben lefut; ha nincs, csak egyszer, a ciklus után. **Miért fontos:** a hiba nem ad hibaüzenetet: a program helyes részeredményeket ír ki minden körben, vagy csak az utolsó elemet dolgozza fel.
:::

## Feladatok

:::worked id=mo-hibaszamlalo
**A feladat** Egy ügyeletes a hajnali naplórészletet soronként bemásolja a programba, és üres sorral jelzi a végét. A program számolja meg, hány `ERROR` és hány `WARN` szintű sor volt, és ha volt hiba, írja ki az első hiba idejét. A sorok `ÉÉÉÉ-HH-NN ÓÓ:PP:MM SZINT üzenet` alakúak. Bemenet: tetszőleges számú sor, a végén egy üres sor. Kimenet: a két szám, és ha volt hiba, az első hiba ideje.

**Terv** Ismeretlen számú sor jön, ezért `while` kell, záró jellel. Három gyűjtőváltozó, mind a ciklus előtt: a hibák száma, a figyelmeztetések száma és az első hiba ideje (üres szöveg, amíg nincs hiba). A ciklusmagban: beolvasás, üres sornál kilépés, majd a szint vizsgálata. Az első hiba idejét csak akkor írjuk be, ha még üres; így a későbbi hibák nem írják felül. A próbaadat: két hiba, köztük egy figyelmeztetés, és egy INFO sor; a határeset: egy olyan részlet, amelyben nincs hiba.

**Megvalósítás** Az első változat a [3. fejezet](chapter:P3) szerint egy `while` feltétellel dolgozik:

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

**Ellenőrzés** A négy sorból kettő hiba, egy figyelmeztetés, és az első hiba ideje 03:14:07, nem a későbbi 03:16:12: az `elso_hiba == ""` feltétel csak az első hibánál igaz. A határeset kézzel: ha egyetlen hiba sincs, a `hibak` 0 marad, és az utolsó `if` miatt nem jelenik meg üres időpont. Ha rögtön üres sort kap, mindkét szám 0. A nyomkövetés: az 1. körben `hibak` = 1 és `elso_hiba` = `"03:14:07"`; a 2. körben `figyelmeztetesek` = 1; a 3. körben nem változik semmi; a 4. körben `hibak` = 2, az `elso_hiba` marad; az 5. körben üres sor, `break`. A tanulság: (1) a ciklusmagnak tovább kell lépnie a következő elemre; (2) a gyűjtőváltozók a ciklus előtt kapnak kezdőértéket; (3) az „első” értéket egy feltétel védi a felülírástól.
:::

:::explain for=ex10
- L1: A hibák számlálója, a ciklus előtt.
- L2: A figyelmeztetések számlálója.
- L3: Az első hiba ideje; az üres szöveg jelzi, hogy még nem volt hiba.
- L4: A ciklus csak `break`-kel ér véget.
- L5: Egy sor beolvasása minden kör elején: ez viszi tovább a ciklust.
- L6: Üres sor (a `strip` után üres szöveg hamis):
- L7: kilépés.
- L8: Hibasor, a szint szóközökkel határolva:
- L9: a számláló nő;
- L10: ha még nem jegyeztünk fel hibát,
- L11: ez az első: az idő a 11. és a 19. index között.
- L12: Különben, ha figyelmeztetés:
- L13: annak a számlálója nő.
- L14: Egy üres sor az összesítés előtt.
- L15: Az összesítés a ciklus után, egyszer.
- L16: Csak ha volt hiba,
- L17: az első hiba ideje.
:::

:::exercise id=gy-osszeg objective="o2 o3" kind=program ladder=guided check=gy_osszeg
**Lemezek összesítése.** A program kérje be soronként a lemezek foglalt helyét GB-ban, üres sorig. A nem egész számot (például `1TB`) hagyja ki egy üzenettel. A végén írja ki, hány lemezt kapott, mennyi az összes foglalt hely, és mekkora a legnagyobb: `3 lemez, összesen 1350 GB, a legnagyobb 600 GB`. Ha egyetlen érvényes szám sem jött, ezt írja ki: `Nem adtál meg lemezt.` A lépések:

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
Az `500`, `600`, `abc`, `250` és üres sor bemenetre: az első körben `darab` = 1, `osszeg` = 500, `legnagyobb` = 500; a másodikban 2, 1100, 600; a harmadikban az `abc` nem szám, a `continue` átugorja; a negyedikben 3, 1350, és a 250 nem nagyobb a 600-nál, ezért a `legnagyobb` marad; az ötödikben üres sor, `break`. Az eredmény: `3 lemez, összesen 1350 GB, a legnagyobb 600 GB`. Ha rögtön üres sor jön, a `darab` 0, és a `Nem adtál meg lemezt.` jelenik meg.

Tipikus hibák: (1) a gyűjtőváltozók nullázása a ciklusban, ekkor minden körben újraindulnak, és csak az utolsó szám marad; (2) a `continue` helyett nincs semmi, ekkor az `int("abc")` `ValueError` hibát ad; (3) a `legnagyobb = szam` feltétel nélkül, ekkor az utolsó szám lesz a „legnagyobb”; (4) a kiírás behúzva a ciklusba, ekkor minden sor után megjelenik egy részösszesítés. Egy korlát: ha negatív számok is előfordulhatnának, a 0 nem jó kezdőérték a legnagyobbhoz; ilyenkor az első érvényes szám legyen az.
:::

:::exercise id=gy-probalkozas objective="o3 o5" kind=debug ladder=independent check=gy_probalkozas
**Hibás újrapróbálás.** Az alábbi program legfeljebb háromszor kér egy portszámot (1 és 65535 között). Ha érvényes számot kap, elfogadja és kilép; ha háromszor sem kap érvényeset, a `port` 0 lesz, és egyszer kiírja: `Túl sok hibás próbálkozás, kilépés.` A program hibás: csak két próbát enged, és a hibaüzenet minden rossz próba után megjelenik, nem csak a végén. Keresd meg és javítsd mindkét hibát. A változónevek és a kiírt szövegek maradjanak. Próbáld ki ezekkel: `abc`, `70000`, `443` (a harmadik próbára elfogadja); és három rossz válasszal.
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
**Tünet 1:** az `abc`, `70000`, `443` bemenetre a program a 443-at már meg sem kérdezi. **Hipotézis:** kevés a próbálkozás. **Ellenőrzés:** a `range(1, 3)` az 1-et és a 2-t adja, a 3 már nincs benne. **Javítás:** `range(1, 4)`.

**Tünet 2:** a hibaüzenet minden rossz próba után megjelenik, és a második rossz próba után is a program kilépés nélkül tovább kérdezne. **Hipotézis:** az `else` rossz helyen áll. **Ellenőrzés:** az `else` az `if`-fel egy szintre van behúzva, tehát az `if`-hez tartozik: minden olyan körben lefut, amelyben a próba rossz. **Javítás:** az `else` a `for`-hoz kell, a `for`-ral azonos behúzással: akkor fut le, ha a ciklus `break` nélkül ért véget, vagyis egyik próba sem volt jó. A rossz próbákhoz egy külön `print("Érvénytelen port.")` kerülhet a ciklusmag végére.

A tanulság: a két hibás változat egyaránt helyesen fogadja el az első próbára adott érvényes portot; a hibák csak a rossz próbákkal és a „pont az utolsó próba jó” esettel jönnek elő.
:::

:::exercise id=gy-hostnev objective=o4 kind=program ladder=transfer check=gy_hostnev
**Gépnév-címke ellenőrzése.** Egy gépnév pontokkal elválasztott részekből, címkékből áll (`web01.example.com`: `web01`, `example`, `com`). Egy címke a szabványok szerint (RFC 1123 és RFC 1035) legfeljebb 63 karakter, csak betűt, számjegyet és kötőjelet tartalmazhat, betűvel vagy számjeggyel kezdődik, és nem végződhet kötőjellel. A program kérjen be **egy** címkét, alakítsa kisbetűssé, és döntse el, érvényes-e. Az eredmény a `ervenyes` logikai változóba kerüljön, és a program írja ki: `Érvényes címke.` vagy `Érvénytelen címke: <ok>`. Az ok lehet `üres`, `túl hosszú`, `tiltott karakter: '_'` vagy `kötőjellel kezdődik vagy végződik`. A fejezet ezt a feladatot így nem mutatta meg; a karakterenkénti vizsgálatot (a ciklus `else` ágával) kell összekötnöd a [3. fejezet](chapter:P3) döntéseivel. Az ellenőrzés sok névvel, a határesetekkel együtt lefuttatja a programot.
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
A gondolatmenet: a címkét először egészében ellenőrizzük, mert ezek az esetek egyszerűek, és az üres címkén a karakterenkénti ciklus nem is futna le (ekkor a ciklus `else` ága tévesen érvényesnek mondaná). Utána a karakterek: az első tiltott karakternél `break`, és ha a ciklus végigért, a címke érvényes. Az `ervenyes` kezdőértéke `False`, így minden hibaágban helyes marad. Ellenőrzés: `web01`, `Web-01` (kisbetűsítve), `01web` (az RFC 1123 óta számjeggyel is kezdődhet) és egy 63 karakteres címke érvényes; az üres, a 64 karakteres, a `-web`, a `web-`, a `web_01` és a `web.01` érvénytelen (egy címkében nem lehet pont).

Tipikus hibák: (1) az üres címke ellenőrzése kimarad, ekkor a ciklus egyszer sem fut, az `else` lefut, és az üres címke „érvényes”; (2) az `else` az `if`-hez kerül a `for` helyett, ekkor az első rendben lévő karakter után már „érvényes” lesz; (3) `len(cimke) >= 63` a `> 63` helyett, ekkor a pontosan 63 karakteres, szabályos címkét elutasítja. A szabványok az egész névre is adnak korlátot (legfeljebb 255 karakter); a teljes név pontok mentén szétbontva, címkénként ellenőrizhető, ehhez a [6. fejezet](chapter:P6) `split` metódusa kényelmes.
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

A két napot `A 90%-ot a(z) 11. napon éri el.` és `A lemez a(z) 16. napon telik meg.` alakban írja ki. Az 500 GB-os lemezre 365 GB foglalt hellyel és 2%-os napi növekedéssel a 90% a 11., a megtelés a 16. napon következik be. Ellenőrizd a programot legalább három bemenettel, köztük egy 0%-os növekedéssel.
:::

:::solution for=v-elorejelzes
A lépések: a két esetet, amelyben nincs mit számolni, előbb kezeljük (`if`–`elif`). A sorrend számít: a tele lemez kerül előre, különben a 100 GB-ból 100 GB foglalt, nem növekvő lemezre azt írná a program, hogy „nem telik meg”. A 0%-os növekedésnél pedig a ciklus csak a napok korlátján állna meg. A ciklus addig fut, amíg a lemez nincs tele **és** nem telt el 3650 nap; a második feltétel biztosítja, hogy a ciklus nagyon kicsi növekedésnél is véget érjen. A 90%-os napot egy gyűjtőváltozó jegyzi fel, csak az első alkalommal.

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
            print(f"A 90%-ot a(z) {kuszob_nap}. napon éri el.")
        print(f"A lemez a(z) {nap}. napon telik meg.")
    else:
        print("Tíz éven belül nem telik meg.")
```

```stdin for=ex11
500
365
2
```

```output for=ex11
Lemez mérete (GB): Foglalt hely (GB): Napi növekedés (%): A 90%-ot a(z) 11. napon éri el.
A lemez a(z) 16. napon telik meg.
```

Értékelési szempontok: (1) a végtelen ciklus elkerülése: a nem pozitív növekedés külön ága és a napok felső korlátja; a már tele lemez az első vizsgálat; (2) halmozódó növekedés a ciklusban (`foglalt * (1 + novekedes / 100)`), nem egyszerű osztás; (3) a 90%-os nap egyszeri feljegyzése; (4) kipróbálás legalább három bemenettel, köztük a 0%-kal, egy már 90% fölötti és egy tele lemezzel.
:::

:::explain for=ex11
- L1: A lemez mérete.
- L2: A foglalt hely; a ciklusban tört szám lesz belőle.
- L3: A napi növekedés százalékban.
- L4: Az első kérdés: tele van-e már?
- L5: Ha igen, nincs mit előre jelezni.
- L6: Nem pozitív növekedésnél a lemez soha nem telik meg.
- L7: Az üzenet.
- L8: Különben jön az előrejelzés.
- L9: A napok számlálója.
- L10: A 90%-os nap; a 0 jelzi, hogy még nem érte el.
- L11: Megjegyezzük, hogy a 90% már az elején megvolt-e, mert a ciklus átírja a `foglalt` értékét.
- L12: Amíg nincs tele, és nem telt el tíz év: két feltétel `and`-del.
- L13: Egy nap halmozódó növekedése: 2%-nál 1,02-szeres.
- L14: A nap számlálója.
- L15: Ha még nem jegyeztük fel, és most érte el a 90%-ot,
- L16: feljegyezzük.
- L17: Ha már az elején 90% fölött volt,
- L18: ezt írjuk ki a 90%-os nap helyett.
- L19: A ciklus után: ha a lemez megtelt,
- L20: és a 90% nem az elejétől állt fenn,
- L21: a 90%-os nap,
- L22: és mindkét esetben a megtelés napja.
- L23: Különben a tízéves korlát állította meg a ciklust:
- L24: az üzenet.
:::

## A saját programod

:::project id=pj-monitor builds_on="P3" thread=monitor check=pj_monitor
**A szervermonitor, 4. változat.** Eddig minden szerverhez újra kellett indítani a programot, és egy elgépelt szám leállította. Mindkettőn a ciklusok segítenek.

**Mit tudjon a program?**

- Egymás után több szervert ellenőrizzen. Minden kör a szerver nevével kezdődik; üres névnél a bekérés véget ér.
- Szerverenként négy számot kérjen, ebben a sorrendben: lemezméret és foglalt hely (GB), memória és foglalt memória (MiB). Az üzemidő kimarad. A nulla és a pozitív egész számok jók; minden más válasznál kérdezze meg újra ugyanazt. A 0 méret foglaltsága továbbra is 0.0.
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
- A gyűjtőváltozók (számláló, összeg, legnagyobb, első találat) a ciklus előtt kapnak kezdőértéket, és a ciklusmagban frissülnek.
- A `for valtozo in sorozat:` egy `range` számain vagy egy szöveg karakterein halad végig. A `range(start, stop, lépés)` záró értéke nincs benne.
- A ciklus `else` ága akkor fut le, ha nem volt `break`: keresésnél ez a „nincs találat” eset. A behúzás dönti el, hogy az `else` a ciklushoz vagy egy `if`-hez tartozik.
- Egy ciklust nyomkövető táblázattal ellenőrzöl: körönként felírod a változók értékét és a feltételt. A határesetek: üres bemenet, egyetlen elem, az utolsó próbálkozás.
- Következik az [5. fejezet](chapter:P5): függvények. A monitor ismétlődő bekérő kódja egyetlen, többször meghívható függvény lesz.
:::
