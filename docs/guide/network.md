# Hálózat és külső szolgáltatások

A tanulás egyetlen része sem igényel internetet vagy külső szolgáltatást.
Hálózatot a telepítés, a hiányzó csomagok pótlása és a karbantartás
használ. Ez az oldal felsorolja, mikor, mivel és miért.

## Tanulás közben

| Rész | Hol fut | Internet |
| --- | --- | --- |
| Tanulóalkalmazás (szerver) | saját gép, csak a `127.0.0.1` címen | nem kell |
| Felület, betűtípusok, kódszerkesztő | a helyi szerver adja ki | nem kell |
| Példák, feladatok, nyomkövetés, új helyzetek, ismétlés | helyi Python-folyamat | nem kell |
| Haladás, értékelések, mentések | SQLite-fájlok a tanulói adatmappában | nem kell |
| Word-export, mentés PDF-be | saját gép | nem kell |

Nincs bejelentkezés, telemetria, hirdetés vagy felhőszinkron, és nem fut
AI-modell. A források hivatkozásai külső oldalakra mutatnak; ezeket a
böngésző csak kattintásra nyitja meg. A Python-dokumentáció egyszer
letölthető, utána a hivatkozások a helyi példányt is megnyitják. A
tananyag az idézett mondatokat helyben is tartalmazza.

A korlátot nem csak a szándék tartja be:

- A lapok tartalombiztonsági szabálya (`Content-Security-Policy`) csak a
  helyi szervert engedi, más címre a böngésző nem küld kérést.
- A `StackLab.cmd` a uv-t `--offline` kapcsolóval indítja.
- A `tests/test_offline.py` úgy játszik végig egy tanulási menetet, hogy
  minden külső cím le van tiltva. Azt is figyeli, melyik modul nyithat
  egyáltalán kapcsolatot.

A tanuló saját kódja a gép jogaival fut, ezért ha hálózati kérést ír bele,
az ki is megy.

## Amikor mégis kell internet

| Mikor | Mivel kommunikál | Miért |
| --- | --- | --- |
| Első telepítés | PyPI; szükség esetén a Python letöltése; a repóból telepítve npm is | a csomagok letöltése |
| Új kiadás telepítése | alapesetben semmivel | a kód a helyi repóból, a csomagok a helyi gyorsítótárból jönnek; csak a hiányzó csomagot tölti le |
| Python-dokumentáció letöltése (profiloldal vagy `stacklab docs download`) | docs.python.org | csak a tanuló kérésére: a hivatalos leírás helyi példánya, kb. 50 MB |
| `stacklab sources check` | az idézett oldalak | karbantartói parancs: megvannak-e még az idézett mondatok |
| `git push`, `git fetch`, pull request | GitHub | verziókezelés |
| Push előtti ellenőrzés | GitHub API | igazolja, hogy a feltöltés a megfelelő repóba megy, és annak a láthatósága a várt; kapcsolat nélkül a push nem megy ki |

## Mi fut a GitHubon

A GitHub a kód és az előzmények tárolója. A StackLab működéséhez nem kell:
a repó helyi másolata teljes értékű.

| Funkció | Állapot | Költség |
| --- | --- | --- |
| Nyilvános repó, pull request, címkék | használatban | ingyenes |
| Dependabot-riasztás | bekapcsolva | ingyenes |
| Dependabot verziófrissítés | havonta, csoportosítva | ingyenes, a GitHub szabványos futtatóin nem fogyaszt Actions-percet |
| Függőségi gráf frissítése | a függőségi fájlok változásakor fut, kb. egy perc | 0 számlázható perc |
| GitHub Actions (saját munkafolyamat) | kikapcsolva; a `ci.yml` csak minta | – |
| Pages, Packages, Codespaces, webhook, saját futtató, titkok | nincs | – |

Az adatok a GitHub API-jából valók, 2026-12-22-i lekérdezéssel, a projekt
korábbi, privát repójából ([ADR 0042](../adr/0042-public-repository.md)). Addig
összesen 18 futás volt: 12 gráffrissítés, 4 Dependabot-ellenőrzés és a
saját CI két sikertelen futása, még az Actions kikapcsolása előtt.
Mindegyiknél 0 a számlázható idő.

A Dependabot a kikapcsolt Actions mellett is fut, a GitHub gépein.
[A GitHub leírása szerint](https://docs.github.com/en/code-security/concepts/supply-chain-security/dependabot-on-actions)
ez a szabványos futtatókon nem számít bele a keretbe. Fizetési mód nélkül
pedig a keret elfogyása után
[a GitHub leállítja a használatot](https://docs.github.com/en/billing/concepts/product-billing/github-actions),
nem számláz.
