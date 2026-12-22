---
# Chapter standard 2 template (docs/chapter-standard.md). Copy to <pack>/<ID>/chapter.md.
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

**Mire figyelj?** <Korlátok, gyakori hiba, mikor nem ez a jó eszköz.>
:::

:::claim id=c1
<Ellenőrizhető szakmai állítás; bizonyítéka a claims.yaml-ban (ADR 0006).>
:::

:::figure id=f1 src=<ábra.svg> alt="<az ábra szöveges leírása>"
<Képaláírás.>
:::

## <2. szakasz: kódpéldák fokozatosan>

```python id=ex1 level=1
<futtatható példa>
```

:::explain for=ex1
- L1: <mit csinál ez a sor, és miért>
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
<Részletes megoldás lépésenként, a döntések indoklásával.>

<A teljes, futtatható kód és a tipikus hibás próbálkozások.>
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

## Ellenőrző kérdések

:::check id=k1
<Kérdés.>
:::

:::solution for=k1
<Válasz.>

<Indoklás: miért ez, és miért nem a többi.>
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
