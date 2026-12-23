# ADR 0011: A megértés mérése és az alkalmazkodó tanulás klasszikus algoritmusokkal

[English](0011-adaptive-learning.en.md) (eredeti)

- Állapot: elfogadva
- Dátum: 2026-12-21

## Helyzet

A tulajdonos kérése, hogy a Tanoda a v0.3-tól mérje, mennyire érthetők egy fejezet részei. A
mérés egy személyre szabott tanulórendszer alapja is:

- megtalálja a hiányzó előfeltételeket és a visszatérő hibákat;
- más magyarázatot és célzott feladatot kínál;
- ütemezi az ismétlést és a tudáspróbákat;
- személyes tanulási utat állít össze;
- térképen mutatja a kompetenciákat;
- külön méri az elméletet és a gyakorlatot.

Az ADR 0010 kizárja a futás közbeni AI-t, ezért ehhez hagyományos, megmagyarázható
algoritmusok kellenek.

## Döntés

**Mit jegyez fel.** Az adat helyben marad, a tanulói adatbázisban, a repón kívül. A Tanoda a
tananyag elemeihez köti az eseményeket. Az 1. fejezetszabvány szerint minden célnak, résznek,
példának, feladatnak, kérdésnek és tévhitnek van azonosítója. Az események:

- válaszok, a rájuk fordított idővel és a kért segítség szintjével;
- „nem értem” jelzés részenként;
- előteszt és utóteszt fejezetenként;
- a munkafelület eredményei, az elbukott teszttel vagy a hiba fajtájával.

**A tanuló modellje.** Minden szabály átlátható, és teszt tartozik hozzá.

- **Elsajátítás célonként**, Bayes-féle tudáskövetéssel (Bayesian Knowledge Tracing). Az
  elméletet (kérdések, jóslások) és a gyakorlatot (programozás, hibakeresés) külön becsli.
- **Hiányzó előfeltételek.** A gyenge eredmény visszafelé halad a nyilvántartás
  előfeltétel-gráfján. A Tanoda ekkor az előfeltétel összefoglalóját vagy fejezetét ajánlja.
- **Visszatérő hibák.** A rossz válaszok és az elbukott tesztek egy-egy tévhithez tartoznak,
  és a program számolja az ismétlődést. Az ismétlődő tévhit megnyitja a másik magyarázatot és
  a hozzá tartozó feladatot.
- **Ismétlés.** Leitner-doboz vagy SM-2 ütemezés dönt az ismétlés idejéről, célonként.
- **Tanulási út.** A következő elem a nyilvántartás topologikus sorrendjéből jön, az
  elsajátítás, a hiányzó előfeltételek és az esedékes ismétlések szerint szűrve.
- **Kompetenciatérkép.** Az elsajátítás kompetenciánként összesítve jelenik meg a
  nyilvántartás gráfján, egymás mellett az elmélet és a gyakorlat.

**A tananyag oldala.** Az 1. fejezetszabvány már azonosítót ad a céloknak, kérdéseknek,
feladatoknak és tévhiteknek. A szabvány későbbi változataiban ezek jönnek hozzá:

- a válaszlehetőségek és az elbukott tesztek kapcsolása a tévhitekhez;
- másik magyarázat minden tévhithez;
- előteszt és utóteszt fejezetenként.

**Tanítási módszerek, amelyek ezzel a döntéssel kerülnek be:**

- **Helyi forráspolc.** Szabadon terjeszthető hivatalos dokumentáció és szabványok helyi
  példánya (például a Python dokumentációja és az RFC-k), a licencükkel és a változatukkal
  együtt. Az állítások idézetei ide mutatnak, így a forrás internet nélkül is olvasható.
- **Halványuló mintapéldák.** A mintapélda először teljes egészében látszik. A későbbi
  változatokból egyesével eltűnnek a lépések, amíg a tanuló egyedül oldja meg a feladatot. A
  halványulás a tanuló elsajátítását követi.
- **Kérdéselemzés.** Klasszikus tesztstatisztika kérdésenként, a helyi válaszokból:
  nehézség (a jó válaszok aránya), megkülönböztetés (mennyire választja szét az erős és a
  gyenge eredményt) és a rossz válaszlehetőségek használata. A túl könnyű, túl nehéz vagy
  félrevezető kérdések javítandóként jelennek meg.

**Az adat a tananyagot is javítja.** A sok jelzést kapó vagy kevés javulást hozó részek egy
jelentésbe kerülnek, átdolgozásra.

## Következmények

- A v0.3 mérőrésze kibővül: eseménynapló, jelzések, előteszt és utóteszt, és az elsajátítás
  első becslése. A többi később jön:
  - v0.4: a forráspolc;
  - v0.5: az ütemezés, a tanulási út, a halványuló példák és a kérdéselemzés;
  - v0.10: a kompetenciatérkép.
- Minden algoritmus determinisztikus vagy rögzített kezdőértékű, ezért az eredménye
  tesztelhető, és a tanulónak is megmagyarázható.
