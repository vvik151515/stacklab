# A 404 nem bizonyíték

[English](a-404-is-not-proof.en.md)

**Helyzet.** Amíg a repó privát, nem mehet ki belőle feltöltés, ha tévedésből
nyilvánossá vált. Ezért minden feltöltés előtt lefut egy ellenőrzés.

**Az első terv.** Kérdezzük meg a GitHubot bejelentkezés nélkül. Ha 404 a válasz,
akkor idegen nem láthatja a repót, tehát privát.

**Mi a baj vele.** A projekt tulajdonosa vette észre a terv olvasásakor, mielőtt egy
sor kód is elkészült volna. A 404-nek más oka is lehet: elgépelt név, törölt vagy
átnevezett repó, rossz fiókhoz küldött kérés. Az ellenőrzés mindegyiknél azt
mondta volna, hogy „privát”, olyasmiről, amit soha nem látott.

**A döntés.** Az ellenőrzés a tulajdonos saját azonosítójával kérdez, és csak pozitív
bizonyítékra engedi tovább a feltöltést: 200-as állapotkód, a várt név és
tulajdonos, `private: true`, `visibility: "private"`, és a repó feljegyzett
azonosítója. Az azonosító azért kell, mert egy törölt repót ugyanazon a néven újra
létre lehet hozni. Minden más válasz megállítja a feltöltést, és az is, ha nem jön
válasz.

**Ami ebből máshol is igaz.** Valaminek a hiánya gyenge bizonyíték. Az őrt úgy kell
megírni, hogy a bizonytalanság megállítsa (fail closed). Fordítva minden esetben
jól működne, kivéve azt az egyet, amelyre készült.

*Kód: [`repo_check.py`](../../engine/stacklab/gh/repo_check.py), tesztek:
[`test_repo_check.py`](../../tests/guards/test_repo_check.py)*
