# A felület szabályai

A StackLab két dologról kapta a nevét. A stack a verem, amelyben minden keret az
alatta lévőkön nyugszik. A lab a labor, ahol kipróbálunk és ellenőrzünk dolgokat. A
megjelenés az elsőből következik: **a tudás alulról felfelé épülő verem, és a
borostyánszín a legfelső keretet jelöli**, vagyis azt, ahol a tanuló most tart. Minden
más visszafogott, mert az alkalmazás hosszú tanuláshoz készül. A színek és méretek a
`web/src/styles/tokens.css` fájlban vannak.

## Jel

Egy S betű két egymásra tett keretből. A felső, borostyánszínű az, amelyik épp a
tetejére került. A fájlok: `web/public/favicon.svg`,
`docs/img/stacklab-vilagos.svg` és `docs/img/stacklab-sotet.svg` (világos és sötét
háttérre); az alkalmazásban a `Mark` ikon. A név írásmódja StackLab, Archivo Bold
betűvel, 118 százalékos szélességgel.

## Színek

| Név | Világos | Mire való |
| --- | --- | --- |
| `--ground` | `#eaf0f2` | az oldal háttere |
| `--sheet` | `#fdfefe` | kártyák, kódcellák, dobozok |
| `--ink` | `#10242e` | szöveg |
| `--graphite` | `#4a606b` | másodlagos szöveg, feliratok |
| `--rule` | `#cfdade` | hajszálvonalak, keretek |
| `--petrol` | `#0b5a75` | műveletek, hivatkozások, a tanuló saját jelölései |
| `--amber` | `#f5a800` | „itt tartasz”: az aktuális szakasz, az olvasott rész, a folytatás |
| `--red` | `#b3261e` | hibák, sikertelen ellenőrzések, tévhitek |
| `--green` | `#22704d` | valódi futás, sikeres ellenőrzés |
| `--ochre` | `#855600` | rögzített vagy mért adat |
| `--violet` | `#66469a` | szimuláció és forrásrepóból vett kód |

A borostyánszín mindig felület vagy sáv, soha nem betűszín, és egyetlen dolgot jelent,
ezért marad feltűnő. A rajta lévő szöveg színe `--on-amber`.

A zöld, az okker és az ibolya címke azt mondja meg, *honnan van egy ábra adata* (valódi
futás, felvétel, szimuláció). Információ, nem díszítés, és mindenhol ugyanazt jelenti.
Minden színnek van sötét párja. A `?tema=vilagos` és a `?tema=sotet` rögzíti a témát,
képernyőképekhez.

## Betűk

- **Literata** az olvasnivalóhoz: 18 px, 1,72-es sormagasság, 40 rem széles hasáb.
- **Archivo** (változtatható vastagság és szélesség) a címekhez és a felülethez. A címek
  kicsit szélesebbek (112%), így külön betűtípus nélkül is elválnak a feliratoktól.
- **JetBrains Mono** a kódhoz, ligatúrák nélkül, hogy a `->` és a `>=` úgy látsszon,
  ahogy be kell gépelni.
- Méretek: az olvasási mérettől 1,25-ös arányban. Csupa nagybetűs felirat nincs.

Minden betűtípus a program része (`@fontsource`), ezért internet nélkül is működik.

## Elrendezés

```
┌──┬───────────┬────────────────────────────┬──────────────┐
│sá│ tartalom  │ olvasóhasáb (40 rem)       │ bizonyítékok │
│v │ 1 …       │ szöveg, kódcellák, ábrák,  │ margója:     │
│  │ 2 …       │ feladatok, kvízek          │ pecsétek     │
└──┴───────────┴────────────────────────────┴──────────────┘
```

- A tartalomjegyzék sorszámai a címek bal oldalán is ott vannak, így egy „8. rész”
  típusú hivatkozás a képernyőn és a Word-exportban is követhető.
- 1280 px alatt a margó a szövegbe húzódik; 900 px alatt a tartalomjegyzék gomb mögé
  kerül, a sáv pedig felülre.
- A szöveg balra zárt. A táblázatok keskeny képernyőn oldalra görgethetők.

## Alapelvek

1. **A verem mutatja, hol tartasz.** Az áttekintés a tanulási utat a szakaszok
   vermeként rajzolja ki, legalul az elsővel.
2. **A margó mutatja a bizonyítékot.** Az állítások mellett pecsét áll, amely megnyitja,
   mire épülnek (forrásidézet, mért adat, futás vagy kód).
3. **A visszajelzés magyaráz.** Egy sikertelen ellenőrzés megmondja, mit várt és miért;
   egy rossz kvízválasz megindokolja magát; egy kivételhez közérthető magyarázat jár. A
   visszajelzés soha nem áll meg annyinál, hogy „hibás”.
4. **A mozgás a tanulónak felel.** Díszítő animáció nincs. A lépések csak akkor
   haladnak, ha a tanuló lejátssza vagy lépteti őket, és a felület figyelembe veszi a
   `prefers-reduced-motion` beállítást.
5. **Őszinte feliratok.** Az állapot azt írja ki, amit tényleg ellenőriztünk („Gépi
   ellenőrzés: 17 / 17 szempont rendben”), egy ábra pedig azt, hogy valódi futást vagy
   szimulációt mutat.
6. **Billentyűzettel is.** A Ctrl+Enter futtat, a nyilak léptetnek, a Ctrl+K keres és
   bárhová odaugrik; a fókusz mindig látszik.
7. **A borostyánszín a tanulóé.** Ahol most tart, és amit ő maga jelölt meg vagy írt.
