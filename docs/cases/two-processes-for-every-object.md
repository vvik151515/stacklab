# Két folyamat minden objektumhoz

[English](two-processes-for-every-object.en.md)

**Tünet.** Feltöltés előtt egy kereső a Git-előzmény minden fájljának minden változatát
elolvassa, és privát adatot keres bennük. Ahogy a repó nőtt, egy feltöltés már percekig
tartott.

**Először: mérés.** A kézenfekvő gyanúsított a reguláris kifejezések listája volt. A
mérés mást mutatott: a szabályok szinte semmi időt nem vittek el. A kereső viszont
objektumonként két `git cat-file` folyamatot indított, és Windowson a
folyamatindítás drága.

| | Bejegyzés | Idő |
| --- | --- | --- |
| Két folyamat objektumonként | 862 | 148,5 s |
| Egyetlen `git cat-file --batch` mindenre | 862 | 0,6 s |

**A kockázat.** Ez biztonsági ellenőrzés. Egy gyorsabb változat, amely valamit nem vesz
észre, rosszabb a lassúnál. A „0 találat” pedig semmit nem bizonyít: ezt írja ki az a
kereső is, amelyik semmit nem olvas el.

**A bizonyíték.** A régi és az új változat ugyanazon az előzményen futott le, és a
bejegyzéseiket egyenként vetettük össze: ugyanaz a 862, ugyanazzal a tartalommal. A
régi csak ezután került ki.

**Ami ebből máshol is igaz.** Optimalizálás előtt mérni kell. Ha pedig olyan részt
cserélünk le, amelynek a hibája csendben maradna, a teljes eredményt össze kell
hasonlítani.

*Kód: [`scan.py`](../../engine/stacklab/privacy/scan.py), teszt:
`test_history_entries_are_exact`, a
[`test_privacy_scan.py`](../../tests/guards/test_privacy_scan.py) fájlban*
