# Az ellenőrzés, amely nem futtatott semmit

[English](the-check-that-ran-nothing.en.md)

**Helyzet.** A minden feltöltés előtt lefutó kapu három új lépést kapott a webes
részhez: típusok, linter, tesztek. Kiírta a nevüket, és a végén azt, hogy „all steps
passed”. Két pull request így került be.

**Tünet.** Az összesítésbe bekerült a webes tesztek száma is, és ez állt benne:

```text
tests: 903 passed, from 46 files; web tests: 0 passed
check: all steps passed
```

**A téves magyarázat.** Kézzel futtatva mind a 30 teszt sikeres volt. Akkor tehát a
számolás rossz, valószínűleg a kimenetben lévő színkódok miatt. Ez jól hangzott, és
kipróbálás nélkül bekerült a pull request leírásába.

**Mi történt találgatás helyett.** Kikapcsoltuk a színeket, és a kapu szabályt kapott:
bukjon el, ha egyetlen webes teszt sem futott. A következő feltöltést visszautasította,
továbbra is 0-val.

**Ok.** PowerShellben az `npm` az `npm.ps1` fájlt indítja. Ez a szkript a saját hívását
szövegként olvassa vissza, és újra kiértékeli, egy olyan helyen, ahol az `@args` üres.
A feladat neve útközben elveszett. Az `npm run` név nélkül felsorolja a feladatokat,
és sikerrel tér vissza; `--silent` mellett a listát sem írja ki. Kézzel a név ki volt
írva, ezért kézzel működött.

**A javítás.** A kapu az `npm.cmd` fájlt hívja, amely továbbadja az argumentumokat. Egy
teszt nem létező feladatot kér, és hibát vár. A két beolvasztott pull request webes
részét utólag ellenőriztük, nem volt benne hiba.

**Ami ebből máshol is igaz.** A „nincs hiba” és a „lefutott” két külön állítás. Egy
lépésnek meg kell mutatnia, hogy csinált valamit: egy darabszámmal, egy névvel, egy
fájllal. A tünetre illő magyarázat pedig addig feltevés, amíg ki nem próbáltuk.

*Javítás: teszt
`test_the_web_step_passes_the_name_of_the_task_on`, a
[`test_gate.py`](../../tests/guards/test_gate.py) fájlban*
