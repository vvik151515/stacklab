# Jó ítélet, rossz indoklás

[English](the-right-verdict-for-the-wrong-reason.en.md)

**Tünet.** Egy feladat néhány lemezméret darabszámát, összegét és legnagyobb értékét
kéri. Az egyik ismert hibás megoldás összehasonlítás nélkül minden méretet eltárol
„legnagyobbként”. Az ellenőrzés elutasította, ahogy kellett, és ezt írta mellé:

```text
(darab, osszeg, legnagyobb) = (3, 1350, 600) kellene, de (3, 1350, 250) lett;
a gyűjtőváltozók a ciklus előtt kapjanak kezdőértéket
```

Csakhogy a változók kaptak kezdőértéket a ciklus előtt. Az összehasonlítás
hiányzott.

**Hogyan derült ki.** Nem tesztből: valaki elolvasta az üzenetet, miközben
képernyőkép készült.

**Ok.** Az ellenőrző folyamat minden ismert hibás megoldást kipróbált, de csak egyet
kérdezett: elutasítja-e a feladat? Egyetlen állítás hasonlított össze három
értéket, ezért három különböző hibához egyetlen magyarázat tartozott.

**A javítás.** Az ellenőrzés külön nézi az összeget és külön a legnagyobb értéket,
mindkettőhöz saját magyarázattal. Egy teszt rögzíti, melyik hibás megoldáshoz
melyik magyarázat tartozik.

**Ami ebből máshol is igaz.** A bukó teszt a visszajelzésnek csak a fele. Az az üzenet,
amely rossz ok keresésére küld valakit, rosszabb egy puszta „hibásnál”, mert az
olvasó hisz neki.

*Javítás: `27af816`, teszt:
`test_p4_totals_check_names_the_cause_of_each_known_wrong_solution`, a
[`test_content.py`](../../tests/test_content.py) fájlban*
