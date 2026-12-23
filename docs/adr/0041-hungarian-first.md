# ADR 0041: A szövegek első nyelve a magyar

Dátum: 2026-12-23. Állapot: elfogadva.

## Helyzet

A tananyag és a felület magyar. A fejlesztői dokumentáció angolul készült, a README pedig
rövid ideig angol volt az első helyen, magyar változattal mellette. Aki a repót megnyitotta,
így előbb egy olyan nyelvvel találkozott, amelyen a program nem szólal meg, a karbantartó
pedig a saját projektjének leírását idegen nyelven olvasta.

## Döntés

- **Minden élő oldal magyar.** A README, a használati útmutatók, a fejlesztői leírás, a
  fejezetírás szabályai, az ütemterv és a változásnapló új bejegyzései is.
- **Angol változat ott van, ahol egy magyarul nem olvasó végigmegy:** README, a
  dokumentáció tárgymutatója, kódséta, architektúra, esetek és a döntések tárgymutatója.
- **A fájlnév mutatja a nyelvet.** Az `x.md` magyar, az `x.en.md` az angol párja. A
  `tests/test_docs.py` ellenőrzi, hogy a kettő felépítése és hivatkozásai egyeznek.
- **A keltezett feljegyzések az eredeti nyelvükön maradnak:** a 0001–0040. döntés, a
  változásnapló a 0.4.3-as változatig, a commitok és a pull requestek.
- **A kód angol:** azonosítók, megjegyzések, fájl- és mappanevek, commitüzenetek, a
  fejlesztéshez használt parancsok kimenete és a `--help`. A tanuló által használt parancsok (indítás,
  profil, mentés, dokumentáció, gyakorlómásolat) magyarul írnak ki mindent.

## Ami még szóba jött

- **Minden oldal két nyelven.** Kétszer annyi szöveget kellene naprakészen tartani, és az
  első elmaradt javításnál a kettő már mást mondana. Az angol párok száma ezért kicsi.
- **A régi döntések lefordítása.** Egy keltezett feljegyzés azt mutatja, mit gondoltunk
  akkor. A magyar tárgymutatóból kiderül, melyik miről szól.
- **Magyar commitüzenetek.** A meglévő előzmény angol, a Conventional Commits szavai is
  azok; a keverés nehezebben olvasható volna.

## Következmények

- Egy angol párral rendelkező oldal módosításakor a párját is módosítani kell. A teszt a
  felépítés és a hivatkozások eltérését észreveszi, a szövegét nem.
- Az új döntések magyarul készülnek.
