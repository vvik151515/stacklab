# Fejlesztői leírás

## Beállítás

```powershell
uv sync
npm --prefix web ci
scripts\install-hooks.ps1
```

A `scripts\check.ps1` minden ellenőrzést egymás mellett futtat, nagyjából három perc
alatt. Ha csak egy részen dolgozol, elég annak a saját ellenőrzése:

```powershell
uv run pytest tests/test_server.py
npm --prefix web run test
npm --prefix web run lint
npm --prefix web run build    # utána töltsd újra az oldalt; a futó szerver már az újat küldi
```

A webes tesztek egy fejezetet és egy felvételt olvasnak, mindkettőt a motor készíti. A
beolvasó vagy a nyomkövető módosítása után az
`uv run python tests/test_web_data.py` írja ki őket újra.

A helyi beállítások nem kötelezők. A repó mellett vannak, a `..\config.local.toml`
fájlban:

```toml
[packs]
U = "private/agent-case/chapters"   # privát csomag, a repón kívül

[paths]
userdata = "userdata"
devnotes = "private/dev"                # HANDOVER.md, a `stacklab status` mutatja
```

## Szabályok

- Privát csomag, tanulói adat, helyi beállítás, nyers modellhívás és privát forráskód
  soha nem kerül a repóba. Őrt nem gyengítünk azért, hogy egy commit átmenjen. A
  tartalmat kell javítani, vagy egysoros kivételt adni
  (`privacy-scan: allow <szabály> -- <indok>`), és a pull requestben megemlíteni.
- Az esettanulmány-projekt forrása és mérési adatai csak olvashatók. AI-modellt nem
  indítunk.
- Az alkalmazás szervere csak a `127.0.0.1` címen figyel. Az alapfunkcióknak internet
  és Docker nélkül is működniük kell.
- A `stacklab.FEATURE_LEVEL` csak akkor emelhető, ha egy mérföldkő funkciói elejétől a
  végéig működnek.

## Esetnapló

Minden valódi problémáról, sikertelen próbálkozásról és fontos döntésről feljegyzés
készül, amikor megtörténik. A mezői:

- a tünet és a pontos kimenet;
- a feltevések;
- ami nem működött;
- a gyökérok;
- a javító commit és a regressziós teszt;
- ki vagy mi vette észre;
- a kapcsolódó témák.

A nyers feljegyzések a privát zónában maradnak. A szerkesztett esetek a T csomagba
kerülnek, a legtanulságosabbak pedig az [esetek](../cases/README.md) közé.

## Hibából őr

Amit egyszer megtaláltunk, azt a tanulónak nem szabad újra megtalálnia. A javítás
után:

1. **A fajtát kell megnevezni, nem az esetet.** Mi lehet még ugyanígy hibás? Minden
   fejezetben meg kell nézni, mielőtt az eset lezárul.
2. **Szkripttel kell megmérni, mennyire gyakori**, és a számot le kell írni.
3. **Olyan őr kell, amely elkapta volna**, és látni kell, hogy a javítás előtti
   állapoton elbukik. Ha program nem tudja ellenőrizni, akkor a lenti olvasási listára
   kerül egy új sor.
4. **Az őrt az eset is megnevezi** (`guard:`), így látszik, melyik tanulság múlik
   továbbra is a figyelmen.

Az eddigi hibákból ezek lettek:

| A hiba fajtája | Az őr |
| --- | --- |
| egy ellenőrző átenged egy hibás programot, vagy elutasít egy jót | elrontott mintamegoldások, ártalmatlan átírások, `_wrong_` és `_ok_` programok (`stacklab qa run`, ADR 0021, ADR 0030) |
| egy kérdés vagy lista elárulja a választ | kevert válaszok; a `tests/test_web_labels.py` minden fejezeten lefuttatja az oldal címkéző függvényét |
| a tanulónak szóló szövegben benne marad a sablon helyőrzője | `tests/test_situations.py`: a magyarázatokban a kisorsolt értékek állnak |
| egy munkamódszerről szóló cél, amelyet kvízzel is el lehet érni | az `own_work: true` jelöléshez a tanuló saját mappájában megoldott feladat kell (ADR 0030) |
| egy cél programírást ígér, de olvasással is elérhető | `writes: true` vagy `writes: false`, ahol egy célhoz olvasós helyzet tartozik (`stacklab content check`, ADR 0036) |
| egy ellenőrző megfeledkezik a döntés egyik oldaláról (`max(a, b)`, `a and b`) | olyan programok, amelyekből kimaradt az egyik oldal (`stacklab qa run`) |
| egy figyelő eszköz megváltoztatja vagy rosszul olvassa a programot | minden példa figyelve és figyelés nélkül is lefut, és egy olyan osztály is, amely észreveszi, ha kérdezik (`tests/test_lab.py`) |
| szerkesztés után kétszer vagy szöveg nélkül maradt cím | `stacklab content check` (a címek egyediek, egyetlen rész sem üres) |
| két működő programra indoklás nélkül mondjuk, hogy jobb vagy rosszabb | a `:::compare` egyforma kimenetet és szempontonként indokot kér (ADR 0037); hogy az indok jó-e, azt olvasónak kell megítélnie |
| a tananyag haladtával egyre soványabb magyarázatok | olvasó kell hozzá: a [fejezetszabvány](../authoring/chapter-standard.md) „A minőség az első” része |
| magyarázat, amely csak azért van, hogy a sorhoz tartozzon valami | legalább három szavas, teljes mondatok (`stacklab content check`, ADR 0030); a minőségéhez olvasó kell |
| egy feladat elárulja, melyik módszer kell hozzá | szólista és szabályok (`stacklab situations check`, ADR 0025) |
| egy cél, amelyet semmi nem mér, vagy kudarc után már nem érhető el | két kitalált tanuló (`stacklab content check`, ADR 0024) |
| egy feladat olyat használ, amit még nem tanítottunk | a kód szerkezetét az `ast` olvassa ki (`content/syllabus.yaml`) |
| egy forrásban már nem az áll, amit idézünk | `stacklab sources check` |
| olyan fájl, amelynek a tartalmát az adatvédelmi kereső nem látja | a repó nem fogad el tömörített fájlt |

Amit csak olvasó vehet észre. Minden új vagy módosított fejezetnél végig kell menni
rajta:

- Igaz-e minden mondat önmagában, a mellette lévő példa nélkül is?
- Ugyanazt a számítást írja-e le a szöveg, mint a kód (szorzás vagy osztás,
  mértékegység, határ)?
- Érthető-e a feladat a megoldás ismerete nélkül?
- Tényleg a megnevezett cél kell-e a helyzethez, olyan környezetben, amelyet a
  fejezet nem mutatott?
- Elárulja-e egy összetett feladat címe vagy története, melyik eszköz kell hozzá?
- Lett-e beállítás egy addig rögzített számból? Akkor a számítást olyan értékekkel is
  ki kell próbálni, amelyek korábban nem fordulhattak elő (a 100 58 százaléka).
- Az oldalt böngészőben is ki kell próbálni: az üzeneteket, a szóközöket, egy
  szándékosan rossz választ.
- Mit gondol egy jelzésről az, aki csak tanul? Amit magyarázat nélkül a saját
  haladásának nézne, az a saját haladását mutassa.

## Ágak és pull requestek

- A `main` csak pull requesten át változik. A GitHub ágvédelme ebben a csomagban nem
  érhető el ([ADR 0005](../adr/0005-github-plan-and-free-workflow.md)), ezért a
  pre-push hook helyben tiltja a `main` közvetlen feltöltését.
- Ágnevek: `feat/<modul>-<téma>`, `fix/<téma>`, `docs/<téma>`, `content/<fejezet>`,
  `chore/<téma>`.
- A GitHub Actions ki van kapcsolva ([ADR 0008](../adr/0008-local-gate-only.md)).
  Beolvasztani akkor lehet, ha a helyi kapu a pull request utolsó commitján sikeres; a
  `scripts\check.ps1` eredménye a pull request leírásába kerül.
- A tulajdonos kézzel írt pull requestjei `hand-written` címkét kapnak.

## Commitok

- Conventional Commits, angolul, felszólító módban, legfeljebb 72 karakteres tárggyal.
  Például: `fix(registry): reject prerequisites planned later`.
- Törzs csak akkor kell, ha az ok nem nyilvánvaló, és akkor is egy-három sor.
- A `fix:` commithoz regressziós teszt tartozik, amely a javítás nélkül elbukik. Így
  minden hiba feladatként is visszajátszható
  ([ADR 0007](../adr/0007-tanoda-as-case-study.md)).
- A StackLab AI-kódolóasszisztenssel készül, és ezt a README is leírja. Ez szinte minden
  commitra igaz, ezért a commitok nem kapnak külön jelölést. A kézzel írt munkák kapnak
  (`hand-written`).
- Commit a munkával párhuzamosan készül. A hibát új commit vagy `git revert` javítja. A
  feltöltött előzményt nem írjuk át; az eddigi két kivételt az
  [ADR 0010](../adr/0010-general-purpose-and-ai-free.md) és az
  [ADR 0042](../adr/0042-public-repository.md) írja le.

## Hookok

| Hook | Mit ellenőriz |
| --- | --- |
| `pre-commit` | adatvédelmi keresés a commitra váró tartalomban |
| `commit-msg` | adatvédelmi keresés az üzenetben |
| `pre-push` | tiltja a `main` közvetlen feltöltését; igazolja a repó azonosságát és feljegyzett láthatóságát; átnézi a teljes előzményt; lefuttatja a `scripts\check.ps1` szkriptet |

A `pre-push` a `main` ágra két kifejezett kivételt ismer:

- az első feltöltés egy üres repóba (`STACKLAB_BOOTSTRAP_PUSH=1`);
- csak az üzeneteket érintő előzmény-átírás (`STACKLAB_HISTORY_REWRITE=1`), amelyhez
  azonos végállapot és azonos commitszám kell.

## Mikor kész egy modul

1. Minden tervezett funkció elejétől a végéig működik. Egy üres felület vagy helyőrző
   nem számít.
2. A tesztek a helyi kapuban sikeresek, és a funkciót böngészőben is kipróbáltuk.
3. Az [architektúra](architecture.md) megnevezi az új részeket, a nem magától értetődő
   döntésekről pedig ADR készült.
4. A kapcsolódó tananyag QA-jelentései tiszták, vagy minden kivétel indokolt.
5. A változásnapló és az ütemterv friss, a mérföldkő címkét kapott.
6. A [dokumentáció](../README.md) leírja a változást. A képernyőképek a valódi
   alkalmazásból valók, és minden bemutatott parancskimenet futtatásból származik.
   Ahol egy oldalnak angol változata is van (`*.en.md`), a kettő ugyanazt mondja. A
   `tests/test_docs.py` ellenőrzi a hivatkozásokat, a tárgymutatókat és az elavulni
   képes számokat.

## Kiadás

1. A `stacklab registry gate --milestone vX.Y` sikeres, és a változásnaplóban van rész a
   verzióhoz.
2. A verziószám a `pyproject.toml`, az `engine/stacklab/__init__.py`, a
   `web/package.json` és a két lock fájlban emelkedik. Egy teszt összeveti őket.
3. A beolvasztás után annotált címke és GitHub-kiadás készül, a `stacklab package` által
   írt zip fájllal.

## A mérföldkövek ellenőrzése

A `stacklab registry gate --milestone vX.Y` egy dimenziót csak attól a mérföldkőtől kér
számon, amelyet a `required_from` megad. Amikor egy új funkció megérkezik, a már kész
fejezeteket is ehhez kell igazítani.
