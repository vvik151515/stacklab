---
# Chapter standard 2 template (docs/authoring/chapter-standard.md). Copy to <pack>/<ID>/chapter.md.
id: X0
title: <a fejezet címe magyarul>
title_en: <chapter title in English>
standard: 2
status: draft              # draft: a hiányok figyelmeztetések; complete: hibák
objectives:                # mérhető célok: "A fejezet után képes leszel ..."
  - {id: o1, text: "<cél>", competency: python}
  - {id: o2, text: "<cél>", competency: python}
terms: [<fogalom>]         # a fejezetben bevezetett fogalmak; mind a pack glossary.yaml-jában (hu, en, definition)
exempt: {}                 # pl. figures: "<indoklás>"
---

# <Cím>

:::prereq chapter=<előfeltétel-id>
<Az előfeltétel rövid, önálló összefoglalója, hogy a fejezet magában is tanulható legyen.>
:::

## <1. szakasz: a probléma és a fogalmak az alapoktól>

<Tankönyvi magyarázat. Új fogalom első előfordulása: [[<fogalom>]].>

:::concept id=fo1 covers="<a syllabus.yaml-ban ehhez a fejezethez rendelt elemek, pl. for bi:range>"
**Milyen problémát old meg?** <Miért létezik: a probléma, amely nélküle megoldatlan vagy nehézkes.>

**Hogyan működik?** <A működés lépésről lépésre, egy kis példán.>

**Mire használjuk?** <Valós felhasználás: naplóelemzés, monitorozás, fájlfeldolgozás, automatizálás.>

**Miről ismered fel?** <Mi utal rá egy feladat szövegében, és miben más, mint a szomszédos eszköz.>

**Mire figyelj?** <Korlátok, gyakori hiba, mikor nem ez a jó eszköz.>
:::

:::claim id=c1
<Ellenőrizhető szakmai állítás; bizonyítéka a claims.yaml-ban (ADR 0006).>
:::

:::figure id=f1 src=<ábra.svg> alt="<az ábra szöveges leírása>"
<Képaláírás.>
:::

:::exercise id=pb-<név> objective="o1" kind=predict ladder=try check=pb_<név>
<Rövid próba rögtön a magyarázat után: egy-két perc, egyetlen cél. Előbb megértés (predict), aztán átírás (modify),
végül írás (program). Két fogalom után mindig jön egy.>
:::

:::hint for=pb-<név> level=1
<Egy segítség elég, a magyarázat ott van felette.>
:::

:::solution for=pb-<név>
<A gondolat, amely a megoldáshoz vezet.>

<Mi történne, ha valaki a tipikus hibát követi el?>
:::

## <2. szakasz: kódpéldák fokozatosan>

```python id=ex1 level=1
<futtatható példa>
```

:::trace id=kt-<név> for=ex1 watch="<név>, <név>" line=<sor> first="<érték> | <érték>"
<Ahol a kimenetből nem látszik, mi történt közben: a tanuló írja le a változók értékét körről körre.>
:::

:::viz id=v-<név> kind=<a témához illő ábra, docs/authoring/content-format.md>
<```json blokk a paraméterekkel, utána a képaláírás: mit próbáljon ki, és mit figyeljen meg.>
:::

:::explain for=ex1
- L1: <egész mondat: mi a sor szerepe, és miért van rá szükség; ne a kód fordítása>
:::

## <3. szakasz: a gyakorlatban>

:::practice id=pr1 kind=sysadmin
<Valós rendszergazdai vagy vállalati helyzet.>
:::

:::case id=C001
<Mit mutat a StackLab vagy az ügynök-esettanulmány saját megoldása; :::code-ref a valódi kódra.>
:::

:::alternatives id=alt1
| Megoldás | Előny | Hátrány | Mikor válaszd |
| --- | --- | --- | --- |
| <A> | | | |
| <B> | | | |
:::

<A 20. fejezettől, ha a téma ad rá okot: két működő példa, ugyanaz a kimenet, legalább három szempont.>

:::compare id=ke-<név> of="ex1 ex2" names="<A program> | <B program>"
<Mielőtt választasz: mit érdemes kipróbálni mindkettőn?>

- **Átlátható** <A, B vagy egyforma>: <bizonyíték a kódból>
- **Karbantartható** <A, B vagy egyforma>: <melyik változásnál hány sort kell átírni>
- **Megbízható** <A, B vagy egyforma>: <melyik bemenetre ad csendben rosszat>

<Mikor volna mégis a másik a jobb?>
:::

:::misconception id=m1
**Tévhit:** <...> **Valójában:** <...> **Miért fontos:** <...>
:::

:::misconception id=m2
**Tévhit:** <...> **Valójában:** <...>
:::

## Feladatok

:::worked id=mo1
**A feladat** <A probléma a saját szavaiddal; bemenet, kimenet, egy kis példa.>

**Terv** <A lépések szóban vagy pszeudokóddal, mielőtt kód születik.>

**Megvalósítás** <A kód lépésenként, minden döntés indoklásával.>

**Ellenőrzés** <Kipróbálás a példán és egy határesetre; mi a tanulság.>
:::

:::exercise id=gy1 kind=program ladder=guided
<Vezetett feladat: számozott lépések vagy kiinduló kód (starter), a példák mintájára.>

<Önálló programozási feladat, elfogadási feltételekkel.>
:::

:::hint for=gy1 level=1
<Első, enyhe segítség.>
:::

:::solution for=gy1
<A gondolatmenet: mit ad a feladat, mit kér, melyik része dönti el a módszert; utána a megoldás lépésenként.>

<A teljes, futtatható kód és a tipikus hibás próbálkozások.>
:::

:::exercise id=gy1b kind=modify ladder=guided follows=gy1 check=gy1b
<Megváltozott követelmény: a tanuló a saját, kész megoldásából indul. Mi maradhat, és mit kell átírni?>
:::

:::hint for=gy1b level=1
<Melyik döntést érinti a változás?>
:::

:::solution for=gy1b
<Mi maradt érintetlen, és miért; mi változott.>

<A két megoldás összevetése: melyik mikor jobb (python solves=gy1b alt="<a másik út neve>").>
:::

:::exercise id=gy2 kind=debug ladder=independent
<Hibás program, tünettel; a feladat a hiba megtalálása és javítása.>
:::

:::hint for=gy2 level=1
<Segítség.>
:::

:::solution for=gy2
<A hibakeresés menete: tünet, hipotézis, ellenőrzés, javítás.>

<A javított kód.>
:::

:::exercise id=gy3 kind=program ladder=transfer
<Új helyzet: olyan probléma, amelyet a fejezet nem mutatott meg, de a tanultakkal megoldható.>
:::

:::hint for=gy3 level=1
<Melyik korábbi minta hasonlít rá?>
:::

:::solution for=gy3
<A gondolatmenet: mi hasonlít egy ismert mintára, és mi új.>

<A kód.>
:::

:::exercise id=gy-terv kind=design ladder=independent check=gy_terv
<Döntések kód nélkül: melyik eset, melyik eszköz, mi az első lépés. A válasz egy-egy érték.>
:::

:::hint for=gy-terv level=1
<Kérdés, amely a döntéshez vezet.>
:::

:::solution for=gy-terv
<Miért ezek a döntések.>

<Mi történne a másik választással.>
:::

## Ellenőrző kérdések

:::check id=k1
<Kérdés.>
:::

:::solution for=k1
<Válasz.>

<Indoklás: miért ez, és miért nem a többi.>
:::

:::check id=k2 kind=choose
<Egy igény a saját szavaival, az eszköz megnevezése nélkül: mivel oldanád meg? A rossz válaszok majdnem jó eszközök.>
:::

:::solution for=k2
<A döntő szó vagy feltétel a leírásban.>

<Miért nem elég a többi eszköz.>
:::

## Vizsgafeladat

:::exam id=v1
<Összetett feladat a fejezet céljaihoz.>
:::

:::solution for=v1
<Részletes megoldás.>

<Értékelési szempontok.>
:::

:::project id=pj1 builds_on="<az előző fejezet a szálban>" thread=<szál, pl. monitor>
<A fejezeteken átívelő program következő változata. Az előző fejezet programjából indul;
a fejezet végi változata a projects/<szál>.py fájl.>
:::

:::summary
<A fejezet lényege néhány pontban, és mi következik.>
:::
