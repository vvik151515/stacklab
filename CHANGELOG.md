# Változásnapló

Formátum: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Verziózás:
[SemVer](https://semver.org/). A 0.4.3-as változatig a bejegyzések angolul készültek, és
úgy is maradnak ([ADR 0041](docs/adr/0041-hungarian-first.md)).

## [Készülő változat]

### Új
- Rövid felvétel az alkalmazásról a README elején, és egy teljes angol README a magyar mellett.
- Kódséta: egyetlen *Ellenőrzés* gombnyomás útja a böngészőtől az eltárolt eredményig, magyarul és angolul. A `docs/cases/` mappában a fejlesztés nyolc problémája olvasható, külső olvasónak megírva.
- A `NOTICE.md` megnevezi, mi az, ami másoké. A webes build a `licenses.md` fájlba gyűjti a betűtípusok és a csomagok licencét, és enélkül nem készül letölthető kiadás.
- Tárgymutató a dokumentációhoz, a döntésekhez és a tananyag mappájához; külön oldal a funkcióknak és a telepítésnek.
- Az első indításhoz elég a `StackLab.cmd`: elkészíti a webes felületet, ha hiányzik vagy régebbi a forrásánál. A `stacklab package` letölthető csomagot készít egy kiadásból, benne a kész felülettel, így aki csak tanulni szeretne, annak sem Git, sem Node.js nem kell.
- 23. fejezet, JSON, CSV és beállítófájlok: mit őriz meg és mit veszít el egy formátum, az értékhez vezető út egymásba ágyazott adatban, hibás alakú fájl és hibás tartalom, beállítások alapértékekkel és figyelmeztetéssel minden ismeretlen névre, formátumválasztás. 31 példa, 26 feladat és tizennégy új helyzet. A szervermonitor minden beállítását egyetlen TOML-fájlból olvassa, a jelentését pedig JSON-ban is kiírja.
- Ábra az egymásba ágyazott adathoz: egy értékre kattintva látszik a hozzá vezető út, egy begépelt útnál pedig az, hogy lépésenként mi van ott, egészen addig a hibáig, amelyet a Python adna.
- Ha egy feladathoz korábbi fejezet tudása kell, a feladat ezt jelzi, de nem nevezi meg, melyiké, és visszavezet hozzá. A `stacklab content returns` felsorolja, mit tanítottunk már, amire azóta nem volt szükség (ADR 0038).
- A 12. fejezet megmutatja, hogyan különböztethető meg a rossz betűket tartalmazó fájl attól a programtól, amely egy jó fájlt olvas rosszul. A 14. fejezet öt megnevezett lépésben jut el egy leírástól a programig, a végén a kód előtt kiválasztott esetekkel. A 15. fejezet elmagyarázza, miért van egy commiton név és cím, és két beállítás közül melyik számít. A 20. fejezet az első találatnál abbahagyja az olvasást. Mindegyikhez új feladat tartozik.
- 22. fejezet, idők és időzónák: pillanat és időtartam, dátumok olvasása és írása, eltolás és időzóna, az óraátállítás két éjszakája, időbélyegek. Azt is megtanítja, hogyan használható egy olyan eszköz, amelyet csak a hivatalos leírásából ismerünk. 24 példa, 22 feladat és tizenkét új helyzet. A szervermonitor már azt is észreveszi, ha egy szerver elhallgatott.
- Ábra több város óráival: a tanuló egyetlen pillanatot visz végig az óraátállítás éjszakáján, és összeveti az eltelt időt azzal, amit a falióra mutat.
- Az IANA időzóna-adatbázis függőségként (`tzdata`), mert a Windowsban nincs ilyen.
- A 16. fejezet megmutatja, mit tesz valójában az `import` sora, és miért kerülnek külön fájlba a tesztelt függvények. A 18. fejezetben két jó válasz van ugyanarra a kérésre, és az a kérdés, melyiket tudná a tanuló módosítani. A 19. fejezet elmagyarázza, miért kell az új tesztnek előbb elbuknia, méghozzá a jó okból, és egy listával zárul, amelyen a program átadása előtt érdemes végigmenni. Mindegyikhez új feladat tartozik.
- Két működő program egymás mellett: az olvasó öt szempontból ítéli meg őket (átlátható, karbantartható, bővíthető, hatékony, megbízható), és utána látja a szerző ítéletét és indokát. Pontszám nincs (ADR 0037).
- A 20. fejezet megtanítja az öt kérdést, két feladattal és két helyzettel olyan programokról, amelyek már működnek, de módosítani kell őket.
- A 21. fejezet négy kérdéssel jut el egy hibaüzenettől az okáig, és elkülöníti az átalakítandó adatot, a jelzendő adatot és a javítandó kódot. Új részek: az ágak sorrendje, két egymás alatti traceback, és ugyanazoknak a hibáknak kétféle kezelése.
- A 17. fejezet megtanítja, hogyan követhető vissza egy rossz érték oda, ahonnan jött, hogyan zárják ki a jól választott esetek a téves gyanúkat, ha egy program „néha” hibázik, és hogyan kicsinyíthető le kézzel egy bemenet. Két új feladat és két új kérdés tartozik hozzá.
- A `stacklab content check` nem fogad el üres részt és két azonos nevű részt.
- A tanuló saját programjában keletkezett hiba magyarázata a konkrét üzenetet bontja szét: melyik név, melyik érték, milyen típusok. Addig zárva marad, amíg a tanuló nem kéri.
- Az 1–23. fejezet újbóli átnézése, a tanulás sorrendjében. A szöveg előbb kérdez, és csak utána magyaráz meg egy hibaüzenetet. A 4., 6., 7., 8. és 9. fejezetben új nyomtáblák követik soronként egy változó értéket. A 10. fejezet elmagyarázza az UTF-16-ot, amelyet a régebbi Windows-terminálok írnak. A 11. fejezet összeveti a leggyakoribb következő szót egy kisorsolttal. A 13. fejezet nevet ad annak a hat lépésnek, amellyel egy ismeretlen függvény megismerhető, és a későbbi feladatokban használja is.
- A 2–23. fejezet mindegyikében van legalább egy feladat, amelyhez egy korábbi fejezet kell; eddig tizenötben nem volt.

### Változott
- A projekt új, nyilvános repóban folytatódik, a teljes fejlesztéstörténetével (ADR 0042). A feltöltés előtti ellenőrzés a tulajdonos által feljegyzett láthatóságot igazolja; eddig csak privát repót engedett.
- A stabil példány frissítése akkor is működik, ha a kiadások címkéi közben más commitra kerültek.
- A dokumentáció és a README első nyelve a magyar; az angol változat fájlneve `*.en.md` (ADR 0041). Az öt legfontosabb korábbi döntés is olvasható magyarul.
- A tanuló által használt parancsok (indítás, profil, mentés, dokumentáció, stabil példány, gyakorlómásolat) magyarul írnak ki mindent; eddig keveredett bennük a két nyelv.
- A dokumentáció az olvasói szerint tagolódik: `guide`, `authoring`, `engineering`, `project`. Az állapotoldal valódi számokkal sorolja fel a kész fejezeteket. Tesztek követik végig a hivatkozásokat, vetik össze a két nyelvet, és ellenőrzik, hogy az idézett kód és a számok valódiak.
- A tanuláshoz használt példány már nem telepíti a fejlesztői eszközöket (teszteket, kódellenőrzőket).
- A webes felület akkor tölti be az oldalait és a kódszerkesztőt, amikor először kellenek: indításkor 873 kB helyett 257 kB-ot. Egy oldal hibája már nem viszi magával az egész programot.
- A webes részt kódellenőrző (Biome) és saját tesztek (Vitest) vizsgálják, a motor által készített adatokon (ADR 0040).
- A motor feladatok szerint tagolódik: a `learning`, a `storage` és a `qa` saját csomagot kapott, a szerverben témánként egy router, a parancsoknál területenként egy modul van. Az API és a parancsok nem változtak. Tesztek ellenőrzik, melyik csomag melyiket használhatja, a kódellenőrzés pedig korlátozza egy függvény bonyolultságát.
- A projekt szakmai eredete nyilvánosan elmondható, és a README leírja az AI szerepét. A commit-hook már nem keres AI-megjelölést (ADR 0039).
- A tanuló saját próbaeseteiben egy JSON-fájl az adata szerint számít: a sortörések és a kulcsok sorrendje közömbös.
- Az egy bekezdésbe zsúfolt felsorolások minden fejezetben listák lettek.
- A 20. és a 21. fejezet magyarázatai ugyanolyan részletesek, mint a legjobb korábbi fejezeteké. A fejezetszabvány kimondja, hogy a mélység a tananyag haladtával nem csökken.

### Javítva
- A fejezetlista sávja a tanuló saját haladását mutatja, jelmagyarázattal. Eddig azt jelezte, hogy a fejezet elkészítésének hány szempontja van kész, ezért minden kész fejezetnél ugyanolyan zöld volt.
- Ha a tanuló programjából hiányzik egy változó vagy függvény, amelyet a feladat kér, az ellenőrzés közérthetően megnevezi. Eddig a Python saját üzenete jelent meg egy `solution` nevű modulról.
- A helyi kapu három webes lépése semmit nem futtatott, mégis sikert jelzett: az `npm.ps1` elvesztette a feladat nevét. Most már lefutnak, és a kapu elbukik, ha egyetlen webes teszt sem futott.
- Egy feladat nagy nézetében az ellenőrzés eredménye és a gombok lemaradtak, ha nem fértek be az ablakba, és görgetni sem lehetett hozzájuk. A szerkesztő a jobb szélen is túllógott.
- A következő kiadás a stabil példányból nem indult volna el: a program egy olyan fájlt keresett, amelyből azóta mappa lett.
- A JSON-ábra billentyűzettel is használható; eddig csak egérrel lehetett végigmenni a karakterein.
- A kereső ragozott alakból is megtalál egy szakkifejezést („függvényről”, „CSV-ről”) akkor is, ha egy feladat épp ezt az alakot használja. Eddig az egyetlen pontos találat miatt a kifejezés kimaradt a listából.
- Ha egy feladat programja véletlen számokat húz, a tanuló saját próbaesete azokra a függvényekre megadható, amelyek mindig ugyanazt felelik. A 9. fejezet párosságos feladatánál eddig nem lehetett ilyet írni.

## [0.4.3] - 2026-12-23

The first two chapters of stage 5, and corrections after a review of v0.4.2: in
the step view, in the checks of the tasks, and in what counts as evidence.

### Added
- Chapter 20, files and text processing: reading and writing, the reading place, paths and folders, line endings and encodings in real files, and calculations kept apart from the files. It has 27 examples, 20 tasks and eight new situations, and the monitor now reads its data from a file and writes a report.
- Chapter 21, exceptions and error handling: which error to catch and at which level, functions that refuse bad data, results that survive a failed run, and programs that stop with a message and an exit code. It has 23 examples, 17 tasks and nine new situations. The monitor now runs unattended: it names what is wrong, and reads its limits from a file.
- Files next to the examples, tasks and situations. The learner can rewrite them, and sees which files a run made or changed. Every run has a temporary folder of its own (ADR 0035).
- Examples of one's own before the code also for tasks that work with files: the learner rewrites a file or takes it away, and says what appears on the screen and what each written file will hold.
- A figure of an open file: the reading place, what is on the disk, and what still waits in the memory.
- A figure of an exception on its way up: the learner picks what goes wrong and who catches it.
- A program that stops itself with a message is a result in tasks and situations, and a function may be expected to raise an exception.
- Explanations for four more error types: missing and existing files, permissions, and wrong encodings.

### Changed
- An objective that promises writing is mastered only with a program written without help. Until now, questions and one program read were enough (ADR 0036).
- After a solution was shown, a success confirms lasting knowledge only three days later, and a folder counts as own work only if it was made again.
- The step view says when its recording ends before the program does.

### Fixed
- The step view could show a branch that ran as skipped (`if [x]:` with a zero in the list), and `[1] + 5` for `a += [5]`. Programs with classes can be stepped through, and an object is asked for its truth only as often as without the step view.
- The checks of the monitor in chapters 7, 20 and 21 accepted a program that ignored the memory when it decided the state. The checks of six more tasks accepted a program that forgot one side of a condition.
- The monitor of chapter 7 promised files for chapter 12; they come in chapter 20.

## [0.4.2] - 2026-12-23

All nineteen chapters are reworked, from the first program to the project that
closes the fourth stage (ADR 0031 to 0034). They start from the problem, take
dense lines apart, and leave more and more of the thinking to the learner. The
feature level stays v0.4. No chapter has an independent expert review yet.

### Added
- 189 more tasks in the chapters: predictions, decisions without code, finished programs to change after a new request, and searches for a mistake. Tasks between the explanations are in every chapter.
- 64 new situations. Every objective has at least two, about different problems.
- The step view goes inside a line: the order of the operations, what was left out and why, and the difference between a false condition and one never examined. A flowchart follows the steps, a drawing shows which name points to which object.
- Values of the examples can be changed in place, and the explanations say which values they are about.
- Plans in words become a live flowchart before there is any code.
- Trace tables to fill in, the solution in mixed pieces after the last hint, and the learner's own example before the code of every task.
- Figures made for one topic in chapters 9 to 19: bits, bytes, a word model, a terminal, call headers, grammars, limits, sentences, the three places of Git, test cases, halving a calculation, reviewing received code, and planning commits.
- A finished task can be continued from the learner's own solution, and compared with another one. Knowledge that is still there two weeks later is shown on its own.

### Changed
- Every concept says how a problem points to it. Examples and tasks have numbers instead of internal ids.
- What the topic decides is advice from `stacklab content check`, not an error (ADR 0032).
- Long lines go on below in the editor too, so questions are readable on a phone.
- The plugin return codes in chapter 3 cite the Nagios documentation, because the earlier page has not answered for days.

### Fixed
- A long recording of the step view was cut, so twenty examples could not be stepped through.
- A condition with `and` or `or` took two steps although it is one line.
- The answer of a review told the date of a new objective instead of the one that came back.
- Chapter 1 called `print` a reserved word.
- Sentences with an open article (`a(z)`) in chapters, situations and messages.

## [0.4.1] - 2026-12-23

Fixes after a second outside review. Every finding was run on our own code
first, and the same kinds of mistakes were looked for in all 19 chapters
(ADR 0030). The review was made by an AI, so it does not count as an
independent expert review. The feature level stays v0.4.

### Changed
- The line explanations of chapters 11 to 19 are rewritten: lines are grouped by what they do, and each group says why it is there. In chapters 1 to 10 only sentences cut into pieces were joined.
- An objective about a way of working (project folder, regression test, Git history, debugging log, handing over a repository) is mastered only with a checked task from the learner's own folder. The reader names the task that is missing.
- A check can show what it saw when it passes. The project of chapter 19 shows how the new test failed on the old program.
- QA spoils the reference solutions in more ways, and adds comments and other spacing to right solutions, which must still pass.
- `stacklab content check` refuses explanations that are not whole sentences, or only name the line in chapters after the tenth.

### Fixed
- The first exercises refused a right program if a comment named the expected result.
- Checks let through wrong signs, missing units, swapped disk and memory values, early rounding, a missing `strip` or `lower`, and unchecked percentages in the server monitor of chapters 1 to 7. The tasks now say what is checked.
- The project of chapter 19 accepted a new test that failed on the old program only because a name could not be imported.
- Statements that were too strong: which branches of an `if` run, what is false, what `sort` returns, how to make an empty set, what can be a key, and how long a commit id is.
- Chapter 12 warns about the `>` sign before the first command, not after it.
- Two situations did not test the exact limit of a data plan and a user name with capital letters.
- One quoted Microsoft page had moved.

## [0.4.0] - 2026-12-23

The developer's workplace: stages 2 to 4 of the learning path are complete,
chapters 1 to 19. The learner works in an editor, a terminal and Git
repositories of their own, writes tests, finds bugs and checks code written
by others. The path itself has smaller steps (ADR 0028). The first ten
chapters keep their numbers; only their references to later chapters changed.
The feature level is v0.4. No chapter has an independent expert review yet.

### Added
- Chapter 19 (K4), the project that closes the fourth stage: characterization tests, a refactoring commit that must not change behaviour, a requirement that does not fit, fixes proven by a test that fails on the previous commit, and handing over a repository. The checks replay the learner's own history. 11 examples, four new situations, and a combined task about rules that change during the day.
- Chapter 18 (E2a), checking AI-written code: a precise request, reading what the code really does, counterexamples, circular tests and the decision to accept, fix or reject. All answers are recorded; no model runs. 7 examples, four new situations.
- Chapter 17 (E1a), debugging: reading a traceback, reproducing and shrinking a failure, intermediate values, bisection and a debugging log. 8 examples, four new situations.
- Chapter 16 (D2), the learner's first tests: `assert`, boundary values, regression tests, and measuring a test suite with deliberately broken programs. The checks run the learner's own tests against right and wrong versions. 9 examples, four new situations.
- Chapter 15 (O7a), Git on one's own machine: staging, commits, `.gitignore`, diffs, `git restore` and `git revert`. Nine replayed Git sessions, four exercises in the learner's own folder, five new situations.
- Chapter 14 (I5a), technical English: error messages, words of limits and conditions, and programs written from English descriptions. 8 examples, four new situations.
- Chapter 13 (F7), learning from official documentation, standards and RFCs: signatures, experiments, requirement lists. 8 examples, four new situations.
- Chapter 12 (D1), the learner's own editor, terminal and project folder: 14 examples, half of them terminal sessions, and four new situations.
- Exercises in the learner's own folder: the app checks a copy of it, and can make the faulty starting folder of a debugging task. QA replays every terminal session shown in a chapter (ADR 0029).
- Chapter 11 (M1), the first language model: tokens, counted word pairs, weighted draw, why a fluent sentence can be false, and a measurement on held-out text. 14 examples, five new situations, a challenge, the first version of the learner's own model, and an independent program that breaks a cipher.
- 186 chapters in 19 stages. Every stage says what the learner can plan, build, check and operate alone at its end, and closes with a project.
- New kinds of chapters: developer practice, stage projects, operations practice, reading unfamiliar code, the MiniAgent, and five trials without help.
- A shorter route of five stations, computed from the prerequisites. The overview can show only its chapters.

### Changed
- 32 large chapters are split; every topic of the first plan stays.
- A private pack brings its own registry. Its chapters appear as inserts without a number, and the public course is checked without them.
- Milestones follow the stages. Slides move to v1.0.

### Fixed
- An exercise check can replace a starting list, not only a number or a text.
- Form controls follow the theme of the app, not the theme of the system.

## [0.3.10] - 2026-12-22

The official Python documentation without a connection (ADR 0027). No chapter
text changed. The feature level stays v0.3.

### Added
- "Python-dokumentáció" on the profile page, and `stacklab docs status|download|remove`: one download of about 50 MB, only when the learner asks for it; 10 MB of it stays on the computer. All 67 addresses the chapters cite there open in the copy.
- A source in a chapter opens the local copy if it is there; the web address stays next to it.
- The pages run isolated from the app: their scripts cannot reach the learner's data, and the visit counter built into them is blocked.

## [0.3.9] - 2026-12-22

Reading without distraction, and the chapter on paper. No chapter text
changed. The feature level stays v0.3.

### Added
- Focus mode in the reader: one section at a time, without the menus. "Előző" and "Következő" turn the page, Esc leaves it. Links, search results and the bookmark open the section they lead to.
- "Nyomtatás vagy mentés PDF-be": the browser's own printing, with a layout for paper. The examples are printed with their output; menus, hints, solutions and test results are not.

### Fixed
- The comparison of a prediction used the wrong Hungarian article before 1 and 5 ("a 1. sorban").

## [0.3.8] - 2026-12-22

Think before running, and write it again a week later (ADR 0026). No chapter
text changed. The feature level stays v0.3.

### Added
- "Előbb megjósolom" on every runnable example, edited ones included: write down the expected output, then see the first line that differs. Examples that show an error ask for its name.
- "Újra, üres lapról" on the review page: an exercise solved at least a week ago comes back without the old solution. After it passes, the two versions stand side by side.
- Neither changes the estimates: the example stands next to its explanation, and the exercise is a known task.

## [0.3.7] - 2026-12-22

Problems that combine several chapters and do not say which method they need
(ADR 0025). No chapter text changed. The feature level stays v0.3.

### Added
- "Összetett feladatok" (challenges): six problems, each from at least three chapters. The first opens after chapters 1-3. Two of them share the same input but need different solutions.
- Trials before code: the learner writes an input and the output they expect, and learns whether it is right and how many typical mistakes it would catch.
- Three steps of help: a question, the parts, the tools. The result keeps "alone" and "with help" apart.
- After the solution: the tools of both programs side by side, and the typical mistakes that the learner's trials would have missed.

### Fixed
- The named mistakes of four situations showed a placeholder, such as `$least`, instead of the drawn value.

## [0.3.6] - 2026-12-22

Every objective can be measured and mastered, and mistakes become something to
learn from (ADR 0024). No chapter text changed. The feature level stays v0.3.

### Added
- "Hibáim" (my mistakes): what went wrong, the learner's own sentence about the cause, and whether it has been put right. Reading the solution does not put a mistake right; solving the task, or a right answer on a later day, does.
- Reading tasks among the new situations: follow a program by eye and write down what it prints.
- Five new situations, for the objectives of chapters P1, P3, P7 and F1 that had none.
- The "Megértés" panel says what is still missing from each objective, and gives a suitable situation.
- `stacklab content check` plays two made-up learners through every chapter and reports each objective that one of them could never master.
- The privacy scan refuses archives in the repository, because it cannot see what is in them.

### Changed
- In the spaced review a missed question comes back before the others, and shows what the learner wrote about it.

### Fixed
- A situation that failed at first sight closed the way to mastery for good. New data at least three days after the solution was shown now makes up for it.

## [0.3.5] - 2026-12-22

The reader gets a search and the learner's own notes. The feature level stays
v0.3.

### Added
- Search on every page (Ctrl+K or the search button): chapters, examples, exercises, terms and the learner's notes. Accents and most Hungarian endings do not matter. Hints, solutions and check questions are not searched (ADR 0023).
- Notes and highlights: select a passage, or write a note to a whole section. They stay in the learner's profile, move with it, and can be copied or downloaded as Markdown.

### Fixed
- The jump list (Ctrl+K) showed the right answer of a check question next to its text.
- A link to another chapter opens it at the bookmark, or at the linked section, also from inside the reader.

## [0.3.4] - 2026-12-22

A review of chapters P1–P7 led to corrections, and to checks that catch the
same kinds of mistakes in later chapters (ADR 0021). The first two chapters
let the learner write code much earlier. The feature level stays v0.3.

### Added
- Eleven short tries in chapters P1 and P2: right after an explanation the learner completes, changes or writes two to five lines, and an automatic check answers (ADR 0022). They do not count in the estimates.
- Every programming exam has an automatic check. Before, the learner could only compare the program with the solution.
- Chapter QA changes each comparison of a reference solution (`>=` to `>`) and requires that a check notices it. It also runs right solutions that are written another way.

### Changed
- Answers are shuffled while reading and in the pre- and post-tests, not only in the reviews.
- The post-test shows progress since the pre-test and no longer raises the estimated knowledge, because its questions were explained in the chapter.
- An objective counts as mastered only when one of its new situations was solved at first sight.
- The chapters teach `isdecimal` instead of `isdigit`, which also accepts characters that `int` refuses.

### Fixed
- Check messages keep their spaces, so a mistake in alignment is visible.
- Chapter P2: converting to GiB is a division; a decimal comma is replaced, not removed.
- Chapter P3: the exam reads the log level by its place, so `INFO previous ERROR resolved` is no longer an alarm.
- Chapter P4: the forecast handles a disk that is already full.
- Chapter P7: the device register accepts several spaces, and an incomplete command changes nothing. `d[k]` and `d.get(k)` of a `defaultdict` are told apart.
- Checks of chapters P1 and P3–P7, F1–F3 accept every right way to write the data and notice a mistake at each limit.

## [0.3.3] - 2026-12-22

How a computer stores what a program works with. Three chapters, a second
program that grows across them, and proof that learning needs no network.
Chapters P1–P7 and F1–F3 are complete; the feature level stays v0.3.

### Added
- Chapter F1, "How a computer works": the instruction cycle on a small simulated processor, storage latency and caches, units and transfer times, processes and virtual memory, durability, and finding the bottleneck. Fifteen examples, three exercises, four new situations.
- Chapter F2, "Number systems and data representation": binary and hexadecimal, overflow, two's complement, bitwise operations and masks, floating point, byte order. Sixteen examples (among them subnets, a wrapped traffic counter and money in cents), three exercises, five new situations.
- Chapter F3, "Text encoding": code points, UTF-8 bit by bit, wrong decoding and how to undo it, normalization, invisible characters, limits given in bytes. Fifteen examples, three exercises (one is the learner's own UTF-8 encoder), five new situations.
- The data inspector, a second growing program: sizes in chapter 8, numbers in chapter 9, text and raw bytes in chapter 10.
- The third independent program closes the stage: a list of names from two sources, with broken accents and hidden duplicates.
- Chapter QA runs the starting code of every exercise. It must end by itself and must not pass the checks already.
- `docs/halozat.md` lists every use of the network: when, with whom and why, and what runs on GitHub, checked against the GitHub API.
- A test plays a learning session with every external address blocked, and names the only modules that may open a connection.

### Changed
- The pages carry a content security policy: the browser refuses any request that is not for the local server.
- `StackLab.cmd` starts uv offline, and installing a release uses only the local caches. Either goes to the internet only when a package is missing.

### Fixed
- The first page after a start no longer waits for every new situation to run once: 0.6 s instead of 7.6 s with ten chapters.

## [0.3.2] - 2026-12-22

Three more chapters, and more independent work. The learner plans a program
before writing it, closes a stage with one that has no starting code, and
meets earlier material again at growing intervals. Chapters P1–P7 are
complete; the feature level stays v0.3.

### Added
- Five more programs that grow across chapters are planned in the registry (ADR 0020): a data inspector, an operations kit, a web status page, a defended service, and a tiny language model with fixed numbers. Three of them work on the learner's own monitoring service.
- Chapter P7, "Dictionaries and sets": missing keys, iteration, counting and grouping, records and nested structures, sets, and choosing a structure. Seventeen examples (among them the difference of two configurations and costs per team), three exercises, three new situations, and version 7 of the server monitor, with roles and limits per role.
- Independent programs: every stage of the learning path with a growing program closes with one that has no starting code, only requirements. The first two are a head count at a door (chapter 4) and an equipment loan register (chapter 7).
- Chapter P6, "Lists and tuples": lists and shared references, tuples and unpacking, `enumerate`, `zip`, comprehensions, aggregation, sorting by key, `split` and `join`. Seventeen examples (among them `df` output and percentiles), three exercises, three new situations, and version 6 of the server monitor, which remembers the servers and ranks them.
- Spaced review (ADR 0019): learned objectives come back after 1, 3, 7, 16, 35 and 90 days, theory as a question and practice as a task with new data. A sitting is at most eight questions and one task; the overview recommends it when something is due.
- Projects start with a plan (ADR 0018): three questions before the editor opens and one after the program works. The project texts of P1–P6 state requirements; a possible design is in the hints and the solution.
- Every version of the server monitor has a check that runs the learner's whole program with several inputs, whatever its structure.
- The stepper shows when two names refer to the same list, dictionary or set.
- Chapter P5, "Functions": `def` and `return`, `None`, local and global variables, default and keyword arguments, `*args`, modules with `math` and `random`. Fourteen examples, three exercises (the IPv4 check is compared with the standard library's `ipaddress`), three new situations, and version 5 of the server monitor, split into functions.
- Chapters refer to each other with a link (`[13. fejezet](chapter:P9)`) that opens the chapter in the reader; `stacklab content check` compares the number with the learning path.

### Changed
- Measuring parses the text of a chapter once instead of at every request; with six chapters the overview's figures take 0.03 s instead of 0.3 s.
- Exercise checks run in the order of the check file, which follows the steps of the task; they used to be sorted by name.

### Fixed
- On a phone the navigation no longer makes every page wider than the screen.
- `stacklab sources check` no longer erases an earlier confirmation when a cited page does not answer. The record keeps it with its own date, and the command still reports the page.
- After a skipped chapter the project editor opened with the reference program, and the learner's own program seemed lost. It now opens with their latest own version, names the skipped chapters and offers the reference as an alternative.
- A new situation that asks for a function judges the returned value only. Before, a right function failed when the program printed something else, and the page showed two equal values.
- Chapters 2–4 named four later chapters by a wrong number (exceptions as chapter 9 instead of 13, files as 8 instead of 12, command-line programs as 13 instead of 20).

## [0.3.1] - 2026-12-22

The project becomes StackLab. Learners get their own profiles, new situations
measure what they can do outside the chapters, and every quoted source has
been compared with the live page. The chapters are still P1–P4; the feature
level stays v0.3.

### Added
- New situations (ADR 0017): practical tasks that appear in no chapter, with data drawn for each attempt; twelve for chapters 1–4. The program runs on inputs the task does not show, and a known mistake is named. The result is a third estimate per objective, next to theory and practice; only a situation never met before counts there. `stacklab situations check` verifies the tasks in the gate.
- `stacklab sources check` compares every quoted excerpt with the live page and the section it cites, and records the result for the review sheet and the app.
- Next steps on the dashboard, each with its reason: a weak objective to go back to (first what the next chapter builds on), an unseen situation, an unfinished one.
- Learner profiles (ADR 0016). At start the app asks who is learning: choose, create or load a profile. Each learner has their own progress, knowledge level, solutions, projects, bookmark, assessments and backups, and continues where they stopped. The profile page shows the knowledge level per chapter and the versions of the learner's projects, and saves, moves and resets the data. `stacklab profile list|export|import` does the same from the command line. The data of v0.3.0 is copied into the first profile; the old file stays.
- Starting again: one exercise, one chapter, the whole knowledge profile, or everything. A backup is made first and can be restored from the profile page.
- A visual identity for StackLab: a mark (an S of two stacked frames), new light and dark colours, Archivo for headings and the interface, and the learning path drawn as a stack on the overview, with the learner's current stage in amber ([design system](docs/engineering/design-system.md)).

### Changed
- `StackLab.cmd` keeps the stable copy up to date: at start it installs a newer release if there is one, and goes back to the previous one if that fails. If the app is already running, it opens it in the browser.
- The project is called StackLab (it was Tanoda until v0.3.0; ADR 0015). The Python package and the command are `stacklab`, the launchers are `StackLab.cmd` and `scripts/stacklab.ps1`, the environment variables start with `STACKLAB_` and the local repository identity is in `.stacklab/local/`. Existing learner data, backups, browser settings and an installed v0.3.0 stable copy keep working. Older entries below, older ADRs and the Git history keep the name they were written with.
- The local gate runs its steps side by side and divides the test files into four groups. It runs the same checks as before and reports the total number of tests passed.
- The privacy scan of the Git history reads all objects through one git process instead of two per object, so it finishes in under a second instead of minutes. It scans the same files and messages.

### Fixed
- Sources of chapters 1, 3 and 4, found by the live check and by reading each claim next to its quotes: a link to a section that does not exist, and excerpts that carried only part of a claim (exit codes, host names, truth values, rounding). Chapter 1 now says that Python prints integers only up to 4300 digits by default.
- Going back to the starter code of an exercise is saved. Before, the previous version came back after a reload.
- An open learning app no longer blocks updating the development environment: the launchers start the app with `python -m`, so a running `stacklab.exe` is not locked.

## [0.3.0] - 2026-12-22

v0.3 First learning release: chapters P1–P4 (Python from zero) complete and
verified, comprehension measured per objective with pre- and post-tests, the
learner's own assessment in the app, four kinds of verification kept apart,
backups of learner data, the stable learning channel and practice copies.

### Added
- Stable learning channel: `tanoda stable status|update` keeps a clone at the newest release tag (v0.3.0 or later, never backwards) in the learner-data folder, installed from local caches, with the same packs and learner data; `tanoda learn` (and `Tanoda.cmd`) starts it when it is installed, otherwise the checkout.
- Practice copies: `tanoda lab create|list|diff|reset|remove`, a clone at any commit with its own data folder. Clones, not worktrees, and push is disabled, so nothing done in a copy reaches the original.
- Comprehension measurement (ADR 0011, `tanoda.assess`): an optional pre-test before reading (no feedback) and a post-test after it, on the chapter's own check questions, graded on the server, with the normalized gain; a "Megértés" panel with mastery per objective (Bayesian Knowledge Tracing, theory and practice apart) and a per-section summary (examples tried, predictions right first time, the learner's own rating). Only the first answer per phase counts, and an exercise solved after revealing the solution does not count as solved.
- Chapter standard: every check, exercise and exam names the objectives it measures (`objective=`), and every objective is measured. P1 gains a check on reading an error message, which no item measured before.
- Backups of the learner database (`tanoda backup create|list|restore`, and "Adataid" on the overview page). A consistent copy is made with SQLite's backup API, once a day at start-up and on demand; restoring first backs up the current state, and the newest 20 backups are kept. Backups stay in the user-data folder.
- `tanoda qa run` checks the Word output (`output_word`): it exports the chapter as the app does and checks that every piece of text is in the document, in order, and that every figure has its image.
- Chapter P4, "Repetition: loops": `while`, reading input up to a sentinel, `break` and `continue`, `for` with `range` and over strings, the loop `else` clause, nested loops, accumulators and trace tables. The monitor program checks several servers, asks until the input is valid, and prints a summary. Verified by `tanoda qa run` (11 examples). With it, the first stage of the learning path (P1–P4) is written.
- Chapter P3, "Decisions: conditions and Boolean expressions": comparisons, `if`/`elif`/`else`, chained comparisons, `and`/`or`/`not` with short-circuit evaluation, truth values, `in`, conditional expressions. The monitor program gets thresholds and states and validates its input. Verified by `tanoda qa run` (15 examples).
- An `expect=error` example may show a syntax error, such as a missing indentation; QA checks the error line.
- Learner feedback in the app (ADR 0014). Every section ends with "Hogy ment ez a rész?": one click rates clarity, and the details add difficulty, what got in the way and a note. The whole chapter can be rated too. Assessments stay in the learner database with their history and the chapter version they refer to. The overview lists the sections that were hard and copies a plain-text summary to share. Each chapter shows its four kinds of verification side by side.
- `Tanoda.cmd` starts the learning app by double-click, and `scripts/tanoda.ps1` runs any command from any folder.

### Changed
- Chapter standard: every exercise has at least two graded hints, numbered in order. The debug exercises of P1–P4 had one each; they get a second, more concrete one.
- The README is in Hungarian only, with screenshots of the real app, an architecture figure and command outputs taken from actual runs; working, in-progress and planned features are listed apart. The command reference moved to `docs/parancsok.md`. The parallel `README.hu.md` is removed. Code identifiers and commit messages stay in English.
- The exercise input box starts with the sample input of its check file.
- Four kinds of verification are kept apart (ADR 0014): automatic checks, source-backed checks, independent expert review, and the learner's own feedback. The review sheet has one part for each. The `human` review kind and the `human_review` dimension are removed, because a beginner can judge clarity but cannot vouch for correctness. `independent_review` accepts only an external expert or a peer; it stays visible in the registry and on every sheet, but no gate waits for it.

### Fixed
- The milestone gate reported unimplemented features from the engine's own feature level, not from the level its statuses were computed at.
- `uv run tanoda` failed with "Failed to spawn: tanoda" outside the repository folder, and `tanoda status` crashed there.
- A P4 exercise check blamed the accumulators' initial values when the largest value was overwritten; each failure now names its own cause.

## [0.2.0] - 2026-12-22

v0.2 Vertical slice I: the local reader and lab, the verification pipeline,
the learning path with chapter standard 2, review records, and the first
verified chapters (P1, P2 and the private case-study chapter).

### Added
- Review records (ADR 0013). `tanoda review record` stores a human or independent verdict against the content hash, and the registry's `human_review` and `independent_review` come from these records. `tanoda review sheet` writes each chapter's `REVIEW.md`: what the machine verified, claim by claim, and what a reviewer has to read, including every sentence the chapter marks as an inference or a simplification. The gate fails when a sheet is out of date.
- Chapter P2, "Types, text, input and conversion": conversion, `input()`, indexing and slicing, string methods, f-strings. The monitor program asks for its data and prints an aligned report. Verified by `tanoda qa run` (13 examples).
- Keyboard input: a `stdin for=` block gives an example its `input()` answers, QA uses it, and the reader, the exercises and the workspace show an editable input box. Check files can set `STDIN`.
- Chapter P1, "Your first program", the first public chapter. It is written for a learner with no programming background, is verified by `tanoda qa run` (13 examples), and starts the monitor program that later chapters extend.
- Claim evidence can name an offline copy of its source (`offline: pydoc:<topic>` or `builtin:<name>`). QA checks the excerpt against the documentation installed with Python.
- ADR 0012 and chapter standard 2. Chapters are numbered by the recommended learning order (registry `stages`). Every chapter uses only Python constructs that it or its prerequisites teach (`content/syllabus.yaml`, checked with `ast`). New concepts get four-part concept blocks, and each chapter has a worked example and a guided, independent and transfer exercise. Programs grow across chapters (`threads`, `projects/<thread>.py`).
- The reader shows the chapter number and stage, what the chapter builds on, what is new in it and its place in the growing program. The project editor continues the learner's own program from the previous chapter. The dashboard follows the learning path.
- ADR 0010: Tanoda is a general-purpose system with anonymous content that runs without any AI model. The maintainer's own identity is not hidden. The AI tutor is removed from the plan.
- ADR 0011: comprehension measurement from v0.3, and adaptive learning with classical algorithms (M15). It also covers an offline reference shelf, faded worked examples and item analysis.
- New packs: computing foundations (F1–F7), web frontend (W1–W4), security and reliability (S1–S5) and capstone projects (X1–X5). The registry now has 99 chapters.
- Local privacy rules can be scoped to the current tree.
- `tanoda qa run <chapter>`: the first part of the verification pipeline (M11). It runs examples in isolation, compares them with `output` blocks, confirms claim evidence and the chapter standard, and writes `qa/status.json` and `qa/runs.json`.
- Content format: `output for=` blocks and `expect=error` examples.
- `tanoda serve`: a local web app (FastAPI on 127.0.0.1, React reader). It has editable, runnable examples, a step-by-step tracer, three interactive figures (sampling, BPE tokenizer, JSON string scan), exercises checked against reference and known-wrong solutions, quizzes with per-option explanations, a request player, a three-pane workspace and Word export from the same AST. Learner data stays in a local SQLite file outside the repository.
- Content format: chapter data files (`data=`), exercise `check=` files with `starter`/`solves` blocks, quiz options, predictions, `viz` and `walkthrough` directives.
- The local gate type-checks the web app when its dependencies are installed.

### Fixed
- The chapter content hash ignores line endings, so a fresh clone on Windows no longer shows every verified chapter as stale.
- The web page is read from disk on every request, so a rebuild no longer breaks a running server.
- The sampling figure no longer sends `top_k: null`; the API treats null as "no filter".
- Exercise checks are requested by exercise id, as the API expects, from both the reader and the workspace.

### Changed
- The Python pack is split into 19 beginner-sized chapters in learning order, including a new chapter on command-line programs and automation. The registry has 103 chapters. U1 depends on what it really uses (P10, P11, F3) and moves to v0.5; v0.3 is now chapters P1–P4.
- Personal and identifying details were removed from the READMEs, the requirements, the competency map and the registry.
- The repository identity used by `repo-check` moved to the untracked file `.tanoda/local/repo.json`.
- Chapter standard 1 ([docs/chapter-standard.md](docs/authoring/chapter-standard.md), ADR 0009). It defines 18 elements per chapter and the validator checks each one. A chapter template is included, and the registry has eleven new completion dimensions (23 in all).

## [0.1.0] - 2026-12-21

v0.1 Foundations.

### Added
- Curriculum registry with 73 planned units and 12 completion dimensions.
  Completion is computed, and milestone gates require only the features that
  exist by then. A status report is generated.
- `tanoda` CLI: `status`, `registry check|report|gate`, `repo-check`,
  `privacy-scan`.
- Authenticated repository visibility check, run before every push and in CI.
- Privacy scanner for staged content, commit messages, tracked files and the
  full history.
- Git hooks (`pre-commit`, `commit-msg`, `pre-push`), a local quality gate
  and GitHub Actions CI.
- Requirements, architecture, roadmap, development guide, ADRs 0001–0008.
- Tanoda as a second case study (ADR 0007): T11–T15 (78 units in all), the
  `app-security` competency, and `cases` links from topic chapters to
  case-study chapters, which the registry validates.
- Tests for the pre-push rules on `main`.
- Content format ([docs/content-format.md](docs/authoring/content-format.md)): chapter
  parser to a JSON AST (markdown-it-py), validator, chapter loader,
  `code-ref` with stale detection, `case` and glossary links, and the
  `tanoda content check|ast|ref` commands.
- `tanoda no-stub`, run in the local gate and in CI.

### Changed
- Bump `actions/checkout` and `actions/setup-python` to v7.
- Pack T chapters are scheduled next to the topics they illustrate, no longer
  all at v0.11.
- Dependabot opens one grouped pull request per ecosystem each month.
- GitHub Actions is disabled for the repository. The local gate is the only
  gate, and the workflow file is kept as a reference (ADR 0008).

### Fixed
- The history scan rejected GitHub's own addresses in Dependabot commits.

### Notes
- 2026-12-21: AI co-author trailers were removed from the first ten commit
  messages, with a one-time, message-only rewrite of `main`. Trees, authors
  and dates are unchanged.
