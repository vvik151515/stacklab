# A fájl, amelyből mappa lett

[English](the-file-that-became-a-folder.en.md)

**Helyzet.** A tanuló a program stabil példányát használja, a legújabb kiadást. A nagyon
régi kiadásokban más volt a csomag neve, ezért a programnak ki kell derítenie, melyik
van egy példányban:

```python
return "stacklab" if (repo / "engine" / "stacklab" / "cli.py").is_file() else "tanoda"
```

**Mi történt.** Egy átszervezés a `cli.py` fájlból több modulból álló mappát csinált.
Minden teszt sikeres volt. A következő kiadás mégsem indult volna el a tanuló gépén:
`cli.py` nélkül a program a régi csomagot kereste volna.

**Miért voltak zöldek a tesztek.** A függvény tesztje saját kis mappát készített, és egy
üres `cli.py` fájlt tett bele. Ezzel megismételte a kód feltevését. Amikor a feltevés
már nem volt igaz, a teszt és a kód továbbra is egyezett egymással, a repóval viszont
egyik sem.

**Hogyan derült ki.** A kiadás előtt, amikor más miatt újra kellett olvasni a kódot.

**A javítás.** A függvény azt nézi, amit tudni akar: a csomag mappáját. Egy második teszt
a valódi repóról teszi fel ugyanezt a kérdést.

**Ami ebből máshol is igaz.** Átnevezés után a kód *szövegeiben* is keresni kell, nem csak
az importokban. Ha pedig a tesztadat a kód feltevését másolja, a teszt nem veheti
észre, amikor az elromlik. Legalább egy tesztnek a valódi dologhoz kell nyúlnia.

*Javítás: `d44fcd0`, teszt: `test_the_package_of_a_copy_is_told_by_its_folder`, a
[`test_copies.py`](../../tests/test_copies.py) fájlban*
