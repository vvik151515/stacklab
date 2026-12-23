# ADR 0042: Nyilvános repó, változatlan fejlesztéstörténettel

Dátum: 2026-12-23. Állapot: elfogadva. Módosítja: [0005](0005-github-plan-and-free-workflow.md)
(a feltöltés előtti ellenőrzés), [0010](0010-general-purpose-and-ai-free.md) (egyszeri átírás).

## Helyzet

A StackLab privát repóban indult, és a feltöltés előtti ellenőrzés csak privát repóba engedett
feltölteni. A tulajdonos úgy döntött, hogy a projekt nyilvánosan is olvasható legyen, a teljes
fejlesztéstörténetével együtt.

Két dolog akadályozta, hogy a meglévő repó egyszerűen nyilvánossá váljon. A GitHub megőrzi a
lezárt pull requestek régi állapotát is, köztük olyanokat, amelyek egy korábbi átírás előttről
valók. Az első nap néhány fájljában pedig szerepelt annak a másik, privát projektnek a neve,
amelyből a StackLab ötlete származik.

## Döntés

- **Új repó a `main` előzményével és a kiadások címkéivel.** Az eredeti privát archívumként
  megmarad.
- **Az előzményben egyetlen dolog változott: a másik projekt neve.** Négy régi fájl tíz
  változatában semleges név áll a helyén. A commitok száma, sorrendje, szerzője, dátuma és
  üzenete ugyanaz, a végső állapot is. A commitok azonosítója emiatt más, mint az archívumban.
- **Az őr a kimondott láthatóságot igazolja.** A várt láthatóság a repó azonosítója mellett, a
  helyi beállításban áll; ha nincs megadva, akkor privát. Minden eltérés megállítja a feltöltést,
  az is, ha a nyilvánosnak feljegyzett repó közben privát lett.
- **A GitHub Actions kikapcsolva marad**, a minőségi kapu továbbra is helyi
  ([0008](0008-local-gate-only.md)). Licenc egyelőre nincs.

## Ami még szóba jött

- **Friss kezdés egyetlen committal.** Egyszerűbb lett volna, de épp az veszne el, hogyan
  készült a program.
- **Változatlan előzmény a névvel együtt.** Ami egyszer nyilvános lett, nem vonható vissza.
- **Az ellenőrzés elhagyása, mert úgyis nyilvános a repó.** Az őr mást is igazol: hogy a
  feltöltés abba a repóba megy, amelyikbe a tulajdonos szánta.

## Következmények

- Ami felkerül, azonnal látható. A privát anyagot ezért még a feltöltés előtt kell kiszűrni: a
  commit, az üzenete és a teljes előzmény ellenőrzése változatlanul kötelező.
- A régi commitüzenetekben álló pull request-számok (`#1`–`#76`) az archívumra vonatkoznak.
- A stabil példány frissítése elfogadja, hogy egy kiadás címkéje más commitra mutat, mint
  korábban.
