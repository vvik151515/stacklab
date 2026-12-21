---
id: P1
title: Értékek és változók
title_en: Values and variables
standard: 1
status: complete
objectives:
  - {id: o1, text: "Értéket adsz egy változónak, és megmondod a típusát.", competency: python}
  - {id: o2, text: "Megmagyarázod, miért nem csordul túl egy nagy egész szám.", competency: python}
terms: [változó, típus]
---

# Értékek és változók

## Mi az érték?

A program adatokkal dolgozik. Minden adatnak van [[típus|típusa]].

:::claim id=c-int
A Python egész számai tetszőleges pontosságúak.
:::

:::figure id=f1 src=nev-ertek.svg alt="A név egy nyíllal mutat az értékre"
A név és az érték kapcsolata.
:::

## Változók

A [[változó]] egy név, amely egy értékre mutat.

```python id=ex1 level=1
x = 5
print(type(x))
```

```output for=ex1
<class 'int'>
```

:::explain for=ex1
- L1: az `x` név az 5 értékre mutat.
- L2: kiírja az érték típusát.
:::

```python id=ex2 level=1
print(2**100)
```

```output for=ex2
1267650600228229401496703205376
```

:::explain for=ex2
- L1: a hatványozás eredménye nem csordul túl.
:::

```python id=ex3 level=2
a = 10
b = a
a = 20
print(b)
```

```output for=ex3
10
```

:::explain for=ex3
- L1-2: két név ugyanarra az értékre mutat.
- L3: az `a` új értékre mutat, a `b` nem változik.
- L4: kiírja: 10.
:::

## A gyakorlatban

:::practice id=pr1 kind=sysadmin
Egy naplófájl bájtméretét egész számként tároljuk; terabájtos fájlnál sem csordul túl.
:::

:::alternatives id=alt1
| Megoldás | Előny | Hátrány |
| --- | --- | --- |
| `int` | pontos | lassabb nagy számoknál |
| `float` | gyors | kerekít |
:::

:::misconception id=m1
**Tévhit:** a változó egy doboz. **Valójában:** egy név, amely értékre mutat.
:::

:::misconception id=m2
**Tévhit:** az `int` 64 bites. **Valójában:** tetszőleges pontosságú.
:::

## Feladatok

:::exercise id=gy1 kind=program
Írj programot, amely kiírja a `2 ** 64` értékét.
:::

:::hint for=gy1 level=1
A hatványozás operátora a `**`.
:::

:::solution for=gy1
A megoldás egyetlen sor: `print(2 ** 64)`.

Az eredmény 18446744073709551616, pontosan, kerekítés nélkül.
:::

:::exercise id=gy2 kind=debug
A `print(Type(5))` hibát ad. Javítsd.
:::

:::hint for=gy2 level=1
Nézd meg a beépített függvény nevének betűit.
:::

:::solution for=gy2
A hibaüzenet `NameError: name 'Type' is not defined`.

A Python megkülönbözteti a kis- és nagybetűt; a helyes név `type`.
:::

## Ellenőrző kérdések

:::check id=k1
Mit ír ki a `print(type(5))`?
:::

:::solution for=k1
`<class 'int'>`.

Az 5 egész szám, ezért a típusa `int`.
:::

:::check id=k2
Túlcsordulhat-e egy `int`?
:::

:::solution for=k2
Nem.

A memória az egyetlen korlát.
:::

:::check id=k3
Mi a különbség a név és az érték között?
:::

:::solution for=k3
A név hivatkozás.

Az érték maga az adat.
:::

:::check id=k4
Mit ír ki az ex3 példa?
:::

:::solution for=k4
10.

A `b` a régi értékre mutat.
:::

:::check id=k5
Melyik típus kerekít: `int` vagy `float`?
:::

:::solution for=k5
A `float`.

Lebegőpontos ábrázolást használ.
:::

## Vizsgafeladat

:::exam id=v1
Írj programot, amely két változót cserél meg.
:::

:::solution for=v1
`a, b = b, a`.

A jobb oldal előbb kiértékelődik, utána történik a kötés.
:::

:::project id=pj1 builds_on="P1"
Egységátváltó program bájtról gigabájtra.
:::

:::summary
Az érték az adat, a változó egy név, amely rá mutat.
:::
