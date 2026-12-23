# A sor előtti érték

[English](the-value-from-before-the-line.en.md)

**Tünet.** A lépésenkénti nézetben ki volt emelve egy sor, például az `x = x + 1`, és
mellette az `x` régi értéke állt. Egy kezdő ebből azt látja, hogy a sor nem csinált
semmit. Az új érték egy lépéssel később jelent meg, már egy másik sor mellett.

**Ok.** A Python `sys.settrace` függvénye *azelőtt* szól egy sorról, hogy az lefutna. A
felvétel ezt változtatás nélkül adta tovább. Minden érték helyes volt, és ahhoz a
pillanathoz tartozott, amelyről a Python beszámolt.

**A csábító javítás.** Írjuk ki, hogy „a sor előtt”. Ez igaz lett volna, de nem segít:
a tanuló azt kérdezi, mit tett ez a sor.

**A javítás.** Egy sor nézete most a lefutása utáni értékeket mutatja, és megjelöli, mi
változott. Ha a sor a program saját függvényét hívja, két nézete van: az egyik,
amikor belép, a másik, amikor visszatér az eredménnyel.

**Ami ebből máshol is igaz.** Egy eszköz belső sorrendje ritkán egyezik azzal, ahogyan
a felhasználó gondolkodik. Ezt a projekt tulajdonosa vette észre, miközben az
oldalból tanult. Teszt nem kereste, mert a nézet a saját meghatározása szerint jó
volt.

*Kód: [`trace.py`, `views`](../../engine/stacklab/lab/trace.py), döntés:
[ADR 0032](../adr/0032-show-what-really-happens.md)*
