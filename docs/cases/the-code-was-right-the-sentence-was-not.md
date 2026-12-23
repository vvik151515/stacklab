# A kód jó volt, a mondat nem

[English](the-code-was-right-the-sentence-was-not.en.md)

**Tünet.** Két hiba minden gépi ellenőrzésen átjutott:

- A 2. fejezetben a megoldás helyesen osztott az `1024 ** 3` értékkel. Az alatta
  lévő mondat szerint viszont az eredmény az érték `1024 ** 3`-*szorosa* volt.
- A 3. fejezetben a mintamegoldás a `" ERROR " in sor` feltétellel kereste a hibákat
  egy naplóban. Erre a sorra is riasztott:

```text
2026-12-22 03:14:07 INFO previous ERROR resolved
```

**Ok.** Az elsőt semmilyen futtatás nem zárja ki: a program nem tudja, mit írtak róla.
A másodiknál lefutott a példa, és a kimenetét össze is vetettük a szöveggel. Csakhogy
mindkettőben ugyanaz a hiba volt, ezért egyeztek.

**A javítás.** A program most a sorban elfoglalt helye szerint vágja ki a naplószintet. A
régi megoldás az ismert hibásak közé került, tehát az ellenőrzésnek mostantól el kell
utasítania. Az új fejezetek olvasási listájára felkerült a kérdés: „a szöveg ugyanazt
a számítást írja le, mint a kód?”

**Ami ebből máshol is igaz.** Egy gépi ellenőrzés arra a kérdésre felel, amelyet
feltettünk neki. A „minden példa lefut” értékes, de nem ugyanaz, mint a „minden
állítás igaz”. Azt is le kell írni, amit csak olvasó vehet észre, különben a zöld
eredményt többnek nézzük annál, ami.

*Javítás: `f50193b`, olvasási lista: [fejlesztői leírás](../engineering/development.md#hibából-őr)*
