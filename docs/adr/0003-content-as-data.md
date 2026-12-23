# ADR 0003: A tananyag adat, a motor általános

[English](0003-content-as-data.en.md) (eredeti)

- Állapot: elfogadva
- Dátum: 2026-12-21

## Helyzet

A keretrendszernek további tananyagokat is ki kell szolgálnia úgy, hogy a motor nem változik.
Ugyanannak a fejezetnek meg kell jelennie a webes olvasóban, Wordben, PDF-ben és diákon. Az
ellenőrzésnek (M11) gépi úton kell tudnia megvizsgálni az állításokat, a kódpéldákat és a
feladatokat.

## Döntés

- **Tananyagcsomagok.** Egy tananyag egy *csomag*: `course.yaml`, fejezetmappák
  (`chapter.md`, feladatok, kérdések, `claims.yaml`, adatok, ábrák) és egy fogalomtár.
- **Hol vannak.** A nyilvános csomagok helye `content/packs/<PACK>/<CHAPTER>/`. A privát
  csomagok a repón kívül vannak, a helyi beállítás hivatkozik rájuk
  ([ADR 0004](0004-privacy-zones.md)).
- **Direktívák.** A fejezetek Markdown-fájlok, direktívákkal: `:::exercise`,
  `:::prediction`, `:::claim`, `:::viz`, `:::walkthrough`, `:::scenario`, és `[[term]]`
  hivatkozások. A háttérrendszer JSON-szintaxisfát készít belőlük. A böngésző ezt a fát
  jeleníti meg, nyers HTML-t soha, és az exportok is ugyanebből a fából dolgoznak.
- **Témához illő ábrák.** A csomag jelöli meg, melyik ábrát használja a közös készletből; a
  motorban nincs egyedi eset.
- **Tantervi nyilvántartás.** A `content/registry.yaml` az első naptól felsorol minden
  tervezett fejezetet. Azt, hogy egy fejezet kész-e, a program számolja ki a tartalomból és az
  ellenőrzés eredményéből (`tanoda registry`); kézzel nem írható be.

## Ami még szóba jött

- **A fejezetek React-komponensek.** Elvetve: nem exportálhatók, gépi úton nem
  ellenőrizhetők, és a tananyag a motor kódjához kötődne.
- **Tananyagonként egyetlen nagy dokumentum.** Elvetve: a fejezeteknek így nem volna saját
  változatuk, ellenőrzésük és előfeltételük.

## Következmények

- A Markdown-direktívák formája szerződés. Ellenőrző és tesztek kellenek hozzá.
- Egy új interaktív elemhez ábra és direktíva is kell. Ez valamivel több munka, mint egy
  egyszeri megoldás, de a motor általános marad.
