# Ütemterv

A StackLab a tanulási úttal együtt nő: egy funkció akkor készül el, amikor egy
fejezetnek szüksége van rá. Az első négy szakasz kész, az ötödik folyamatban van. Hogy
melyik fejezet van meg, azt a [tananyag állapota](curriculum-status.md) mutatja.

## Mérföldkövek

Egy mérföldkő akkor zárul le, ha a fejezetei teljesek és ellenőrzöttek, a funkciói pedig
elejétől a végéig működnek (`stacklab registry gate --milestone vX.Y`).

| Mérföldkő | Tartalom | Állapot |
| --- | --- | --- |
| **v0.1** Alapok | tartalomformátum, ellenőrző, nyilvántartás, őrök és a helyi kapu | kiadva |
| **v0.2** Egy fejezet elejétől a végéig | az olvasó, az ellenőrzési folyamat, a fejezetszabvány, Word-export | kiadva |
| **v0.3** Az első kiadás tanuláshoz | 1. szakasz; szerkesztő, futtató, lépésenkénti nézet, ellenőrzött feladatok, mérés, tanulói profilok, stabil példány | kiadva |
| **v0.4** A fejlesztő munkahelye | 2–4. szakasz; keresés és jegyzetek, időzített ismétlés, új helyzetek, összetett feladatok, munka a tanuló saját mappájában, internet nélküli Python-dokumentáció | kiadva (v0.4.3) |
| **v0.5** | 5. szakasz: fájlok, hibák, idő, adatformátumok, programolvasás, egy első kis ügynök. A 20–23. fejezet kész | folyamatban |
| v0.6 | 6. szakasz: Linux, Bash, ütemezés, modulok, parancssori programok, az üzemeltetés első hetei | tervezett |
| v0.7 | 7. szakasz: moduláris tervezés, osztályok, típusok, pytest, Git-ágak, átszervezés, egy kiadás | tervezett |
| v0.8 | 8. szakasz: algoritmusok, ismeretlen kód, felezéses keresés, mintavételezés, X1 záróprojekt | tervezett |
| v0.9 | 9. szakasz: SQL, hálózatok, HTTP, REST | tervezett |
| v0.10 | 10. szakasz: megfigyelhetőség, fenyegetések, párhuzamosság, eszközhívás, egy működő szolgáltatás adatbázissal | tervezett |
| v0.11 | 11. szakasz: a nyelvi modell belseje | tervezett |
| v0.12 | 12. szakasz: konténerek, PostgreSQL, CI/CD, X2 záróprojekt | tervezett |
| v0.13 | 13. szakasz: webes és asztali felületek | tervezett |
| v0.14 | 14. szakasz: rendszertervezés, biztonság, incidensek, egy saját funkció a StackLabban | tervezett |
| v0.15 | 15. szakasz: keresés, RAG, ügynökök, kiértékelés | tervezett |
| v0.16 | 16. szakasz: nagy ügynökrendszerek és ismeretlen nagy projektek, X5 záróprojekt | tervezett |
| v0.17 | 17. szakasz: Kubernetes, Terraform, felhő, X3 záróprojekt | tervezett |
| v0.18 | 18. szakasz: egy AI-platform üzemeltetése | tervezett |
| **v1.0** | 19. szakasz, diák; teljes regressziós és QA-futás; **minden nyilvántartott fejezet kész, és minden szempontból ellenőrzött** | tervezett |

A v0.5-től egy mérföldkőhöz a szakasz azon fejezetei kellenek, amelyek a rövidebb
útvonalhoz tartoznak; a többi a v1.0-ig követheti
([ADR 0028](../adr/0028-learning-path-of-small-steps.md)). A szolgáltatások ellenőrzése a
v0.9-ben, a Docker-laborok a v0.12-ben érkeznek.

## A tanítás: mi készül, és hol

A részletesség és az érthetőség előbbre való a fejezetek számánál és minden határidőnél
([fejezetszabvány](../authoring/chapter-standard.md#a-minőség-az-első)). Az 1–23.
fejezetet újra végignéztük, mielőtt a 24. elkezdődne. Onnantól minden új fejezettel
együtt két-négy kész fejezet is újra sorra kerül, így az új tanítási módok a korábbi
fejezetekbe is eljutnak.

| Mi | Hol tart | Hol folytatódik |
| --- | --- | --- |
| Korábbi tudás új környezetben ([ADR 0038](../adr/0038-introduced-is-not-learned.md)) | 2–23. fejezet | a 20.-tól minden programozási fejezetben legalább két ilyen feladat; tervezés előtt a `stacklab content returns` mutatja, mi hiányzik |
| Egy működő program megítélése ([ADR 0037](../adr/0037-judging-a-program-that-works.md)) | 20–23. fejezet; egy kérdése a 18.-ban | minden programozási fejezetben egy összevetés; a 29.-ben lista a saját program átnézéséhez; az 57.-től két terv összevetése |
| Tanács a tanuló saját megoldásához | a v0.5-ben, a 24. fejezet után | a feladat megoldása után, és csak már tanított elemekkel. Amit a kód vagy a futása bizonyít (nem használt érték, kétszer leírt blokk, mért lassú lépés), azt állítja: mi van ott, melyik sorban, miért számít, mit lehet tenni. Ami a helyzettől függ, azt kérdésként teszi fel. Egyszerre egy-két megjegyzés, pontszám soha. Kimarad az a szabály, amely a mintamegoldások több mint 2 százalékánál ok nélkül szólal meg |
| A hibaüzenettől az okig | a módszert a 17. és a 21. fejezet tanítja; az 1–23. fejezet magyarázat előtt kérdez; a labor kérésre a konkrét üzenetet magyarázza el | a segítség fejezetről fejezetre csökken |
| Nyomtáblák ([ADR 0033](../adr/0033-practice-between-hint-and-solution.md)) | 24 tábla 15 fejezetben | új fejezetekben, ahol egy sor ismétlődik |
| Megnevezett lépések a kidolgozott példákban | a 22. fejezettől | ugyanannak a lépésnek minden példa kódjában ugyanaz a neve |
| Új dolog önálló megtanulása | 13., 14., 22. és 23. fejezet | fejezetenként egy kis feladat olyan eszközzel, amelyet csak a leírásából ismer a tanuló; próbák a 26., az 59. és későbbi fejezetekben |
| Ugyanaz a szerkezet egy másik történetben | a 23. fejezettől | fejezetenként egy kérdés: melyik korábbi programnak ugyanez a váza? |
| Kis tervezési döntések | a 23. fejezettől: melyik formátum, és mit veszít el | a 24.-től egy döntés három mondatban; a 28.-tól táblázat arról, mi történik, ha egy rész elromlik |
| Hiányos vagy később változó követelmények | `follows=` feladatok; összetett feladatok ([ADR 0025](../adr/0025-problems-that-do-not-name-their-method.md)) | a 29. fejezet és minden szakaszzáró projekt |
| Javításra váró, elromlott rendszerek | tervezett | fájlokkal és beállításokkal a 29. fejezetben, szolgáltatásokkal a 6. szakasztól, működő rendszer módosításával a 109. fejezetben, incidensekkel a 14. szakaszban |
| Amit a tanulók jeleznek | az olvasóban | ez dönti el, melyik magyarázatot írjuk újra, és hol túl hosszú a szöveg |

## Amiről külön döntés kell

Ezek egyik mérföldkőhöz sem tartoznak, és egyik sem kezdődik el saját döntés nélkül:

- a licenc;
- minden, ami pénzbe kerül, például a felhőerőforrások;
- egy választható labor, amely valódi AI-modellt indít;
- Kubernetes, Terraform és hasonló eszközök a fejlesztői gépen.
