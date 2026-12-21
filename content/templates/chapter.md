---
# Chapter standard 1 template (docs/chapter-standard.md). Copy to <pack>/<ID>/chapter.md.
id: X0
title: <a fejezet címe magyarul>
title_en: <chapter title in English>
standard: 1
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
<Mit mutat a Tanoda vagy az ügynök-esettanulmány saját megoldása; :::code-ref a valódi kódra.>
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

:::exercise id=gy1 kind=program
<Önálló programozási feladat, elfogadási feltételekkel.>
:::

:::hint for=gy1 level=1
<Első, enyhe segítség.>
:::

:::solution for=gy1
<Részletes megoldás lépésenként, a döntések indoklásával.>

<A teljes, futtatható kód és a tipikus hibás próbálkozások.>
:::

:::exercise id=gy2 kind=debug
<Hibás program, tünettel; a feladat a hiba megtalálása és javítása.>
:::

:::hint for=gy2 level=1
<Segítség.>
:::

:::solution for=gy2
<A hibakeresés menete: tünet, hipotézis, ellenőrzés, javítás.>

<A javított kód.>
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

:::project id=pj1 builds_on="<korábbi fejezetek>"
<Korábbi ismeretekre épülő projekt (a v0.10-től kötelező).>
:::

:::summary
<A fejezet lényege néhány pontban, és mi következik.>
:::
