# ADR 0010: Általános célú, anonim rendszer, amely AI nélkül fut

[English](0010-general-purpose-and-ai-free.en.md) (eredeti)

- Állapot: elfogadva; az anonimitást az
  [ADR 0039](0039-the-projects-own-story-is-public.md) szűkítette: a projekt szakmai
  eredete elmondható
- Dátum: 2026-12-21

## Helyzet

A tulajdonos két alapelvet adott az egész projektnek:

1. **Anonim tartalom.** A Tanoda általános célú tanulórendszer. Munkáltató, cégnév,
   álláshirdetés, személyes motiváció, munkahelyi információ vagy más privát adat nem
   szerepelhet a forráskódban, a programban, a dokumentációban, a tananyagban, a
   tesztadatokban, az exportokban és a régebbi commitok tartalmában sem. A kompetenciák
   általános iparági tudásként szerepelnek, amelyet bárki használhat. A karbantartó
   személye nem titkos: a GitHub-fiók, a szerző neve és a noreply cím látható marad, hogy a
   projekt szakmai referencia lehessen.
2. **Futás közben nincs AI.** A Tanoda hagyományos interaktív tanulóprogram. Nem kell hozzá
   AI-modell, modellletöltés, tanítás, külső AI-szolgáltatás vagy külön videokártya, és egy
   hétköznapi gépen internet nélkül is működik. AI csak a Tanoda fejlesztéséhez, a tananyag
   megírásához és ellenőrzéséhez használatos.

Egy átvizsgálás ezeket találta:

- egy mondat a személyes motivációról mindkét README-ben;
- egy konkrét munkakör célként a követelményekben és a kompetenciák fájljában;
- a tanuló háttere és tanulmányai két korai tervben, amelyek azóta kikerültek a repóból;
- a privát esettanulmány-projekt neve a nyilvántartásban és a beállítási példákban.

## Döntés

**Anonimitás:**

- A nyilvános szöveg semlegesen beszél a tanulóról és a karbantartóról. A kompetenciatérkép
  a tanterv térképe, nem egy munkakör leírása.
- A privát esettanulmány-projekt neve a nyilvános anyagban „az ügynök-esettanulmány”. A
  valódi neve és az útvonalai csak a helyi beállításban állnak.
- A repó azonosítása, amelyet a láthatóság őre ellenőriz (fiók, repó, azonosító), helyi
  beállítás. A nem követett `.tanoda/local/repo.json` fájlba kerül; a formáját a
  `.tanoda/repo.example.json` mutatja.
- Egy helyi adatvédelmi szabály hatóköre `tree` is lehet. Az ilyen szabály a jelenlegi
  fájlokat, a commitra váró tartalmat és az új commitüzeneteket nézi, a régebbi előzményt
  nem. A privát projekt nevére ilyen szabály vonatkozik. A személyes leírások szabálya a
  teljes előzményre érvényes.
- A privát tartalmú régebbi commitokat egyszer átírjuk; a szerzők, a dátumok és a végső
  állapot megmaradnak. A szerzőség önmagában nem privát adat.

**Futás közben nincs AI:**

- Futás közben semmi nem függ modelltől, modellfájltól, kiszolgálótól, GPU-tól vagy külső
  AI-felülettől. Az olvasó, a munkafelület, az ellenőrzések, a mérés és a személyre szabás
  hagyományos kód ([ADR 0011](0011-adaptive-learning.md)).
- Az AI-tanár (a korábbi M15 modul) kikerül a tervből. Az M15 az alkalmazkodó tanulás
  modulja lesz.
- Az AI-ról szóló fejezetek így mutatják meg, hogyan működik egy modell:
  - valódi futásokból rögzített adatokkal (másolatok, ellenőrző összeggel);
  - kis, átlátható szimulációkkal, hagyományos kódban: softmax, mintavétel, játék-tokenizáló
    vagy szópárszámláló. Ezek processzoron azonnal lefutnak, és semmit nem kell letölteni.
- Az a gyakorlat, amely valódi modellt indítana, nem része a magnak. A bekapcsolásáról a
  tulajdonos külön dönt.

## Következmények

- Teszt őrzi, hogy a repó azonosítását tartalmazó fájl ne kerüljön a repóba. A `tree`
  hatókörű szabályok megakadályozzák, hogy azonosító részletek visszakerüljenek.
- Az előzmény átírása nem éri el azokat a másolatokat, amelyeket a szolgáltató a lezárt
  pull requestekről őriz (`refs/pull/*`). Azokat csak az ügyfélszolgálata tudja törölni.
- A `tests/test_no_ai_runtime.py` elbukik, ha a `pyproject.toml` vagy az `uv.lock` olyan
  csomagot tartalmaz, amely AI-modellt tölt be, futtat, tanít vagy hív.
