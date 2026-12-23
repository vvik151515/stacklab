---
id: P1
title: Értékek és változók
title_en: Values and variables
standard: 2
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
print(x * 2)
```

```output for=ex1
10
```

:::explain for=ex1
- L1: az `x` név az 5 értékre mutat.
- L2: kiírja a kétszeresét.
:::

:::concept id=fo-ertek covers="int float str bi:print bi:round arith floordiv-mod pow"
**Milyen problémát old meg?** A programnak számolnia kell, és meg kell mutatnia az eredményt.

**Hogyan működik?** A Python kiértékeli a kifejezést, és a `print()` kiírja az értéket.

**Mire használjuk?** Méretek, arányok és üzenetek kiszámolására.

**Miről ismered fel?** A feladat egy mennyiséget kér, amely más mennyiségekből következik.

**Mire figyelj?** A `/` mindig lebegőpontos számot ad.
:::

:::concept id=fo-valtozo covers="assign augassign"
**Milyen problémát old meg?** Egy értéket többször is fel akarunk használni.

**Hogyan működik?** Az értékadás egy nevet köt az értékhez.

**Mire használjuk?** Részeredmények tárolására.

**Miről ismered fel?** Ugyanaz az adat a feladatban többször is előkerül.

**Mire figyelj?** Az `=` nem egyenlőség, hanem kötés.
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
- L4: a `b` még mindig a régi értéket adja.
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

:::worked id=mo1
**A feladat** Hány százalékon áll egy 500 GB-os lemez, ha 365 GB foglalt?

**Terv** Osztás, szorzás százzal, kerekítés.

**Megvalósítás** `print(round(365 / 500 * 100, 1))`

**Ellenőrzés** 365 / 500 = 0,73, tehát 73,0 a várt érték.
:::

:::exercise id=gy1 objective=o2 kind=program ladder=guided
Írj programot, amely kiírja a `2 ** 64` értékét.

1. Írd le a hatványt.
2. Tedd a `print()` zárójelébe.
:::

:::hint for=gy1 level=1
A hatványozás operátora a `**`.
:::

:::hint for=gy1 level=2
A második, konkrétabb lépés.
:::

:::solution for=gy1
A megoldás egyetlen sor: `print(2 ** 64)`.

Az eredmény 18446744073709551616, pontosan, kerekítés nélkül.
:::

:::exercise id=gy2 objective=o1 kind=debug ladder=independent
A `print(Type(5))` hibát ad. Javítsd.
:::

:::hint for=gy2 level=1
Nézd meg a beépített függvény nevének betűit.
:::

:::hint for=gy2 level=2
A második, konkrétabb lépés.
:::

:::solution for=gy2
A hibaüzenet `NameError: name 'Type' is not defined`.

A Python megkülönbözteti a kis- és nagybetűt; a helyes név `type`.
:::

:::exercise id=gy3 objective=o1 kind=program ladder=transfer
Egy 2 TB-os lemez 1,5 TB-ja foglalt. Írd ki a szabad helyet gigabájtban.
:::

:::hint for=gy3 level=1
1 TB = 1000 GB.
:::

:::hint for=gy3 level=2
A második, konkrétabb lépés.
:::

:::solution for=gy3
`print((2 - 1.5) * 1000)`.

A szabad hely 0,5 TB, ami 500 GB.
:::

## Ellenőrző kérdések

:::check id=k1 objective=o1
Mit ír ki a `print(type(5))`?

- [x] `<class 'int'>`
  Az 5 egész szám.
- [ ] `<class 'str'>`
  Nincs idézőjel, ez nem szöveg.
:::

:::solution for=k1
`<class 'int'>`.

Az 5 egész szám, ezért a típusa `int`.
:::

:::check id=k2 objective=o2
Túlcsordulhat-e egy `int`?
:::

:::solution for=k2
Nem.

A memória az egyetlen korlát.
:::

:::check id=k3 objective=o1
Mi a különbség a név és az érték között?
:::

:::solution for=k3
A név hivatkozás.

Az érték maga az adat.
:::

:::check id=k4 objective=o1
Mit ír ki az ex3 példa?
:::

:::solution for=k4
10.

A `b` a régi értékre mutat.
:::

:::check id=k5 objective=o1
Melyik típus kerekít: `int` vagy `float`?
:::

:::solution for=k5
A `float`.

Lebegőpontos ábrázolást használ.
:::

## Vizsgafeladat

:::exam id=v1 objective=o1 check=v1
Írj programot, amely két változót cserél meg.
:::

:::solution for=v1
```python runnable=false
a = 1
b = 2
regi = a
a = b
b = regi
print(a, b)
```

A harmadik név nélkül az első érték elveszne.
:::

:::project id=pj1 thread=monitor check=pj1
Egységátváltó program bájtról gigabájtra.
:::

:::hint for=pj1 level=1
Milyen adat kell hozzá?
:::

:::hint for=pj1 level=2
Egy változó, egy osztás, egy kiírás.
:::

:::solution for=pj1
Az adat, a számítás és a kiírás három külön sor.
:::

:::summary
Az érték az adat, a változó egy név, amely rá mutat.
:::
