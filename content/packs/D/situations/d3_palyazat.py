TITLE = "Időben érkezett?"
CHAPTER = "D3"
OBJECTIVES = "D3.o3"

TASK = """
Egy fotópályázat határideje **budapesti idő szerint** `$hatarido`. A `beadasok.txt` minden sorában egy beadás ideje és a pályázó neve áll. A rendszer azt az időt jegyezte fel, amelyet a pályázó gépe mutatott, az eltolásával együtt:

```text
2026-$honap-30T18:20:00-04:00;Maria
2026-$honap-30T21:05:00;Pietro
```

A program a fájl sorrendjében mindenkinek egy választ ír ki:

- `Maria: időben`, ha legkésőbb a határidő pillanatában beadta;
- `Maria: 25 perc késés`, ha később;
- `Pietro: nem dönthető el`, ha a sorban nincs eltolás.

A beadások egész percre esnek, minden sor jó alakú. A határidő a program elején, a `hatarido` változóban áll, a fenti alakban.
"""
STARTER = """
hatarido = "$hatarido"
"""
SOLUTION = """
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

hatarido = "$hatarido"

zaras = datetime.strptime(hatarido, "%Y-%m-%d %H:%M").replace(tzinfo=ZoneInfo("Europe/Budapest"))
zaras = zaras.astimezone(timezone.utc)
with open("beadasok.txt", encoding="utf-8") as f:
    for sor in f:
        mikor, nev = sor.strip().split(";")
        t = datetime.fromisoformat(mikor)
        if t.tzinfo is None:
            print(f"{nev}: nem dönthető el")
        elif t <= zaras:
            print(f"{nev}: időben")
        else:
            keses = (t - zaras).total_seconds() // 60
            print(f"{nev}: {int(keses)} perc késés")
"""
WHY = """
Két időpont csak akkor hasonlítható össze, ha mindkettőről tudjuk, melyik pillanat. A határidőről tudjuk: budapesti óra szerint értendő, ezért a zónát **ráírjuk** (`replace`). A beadásoknál az eltolás a szövegben van.

Ahol nincs eltolás, ott a pillanat ismeretlen. Aki ilyenkor Budapestet feltételezi, egy pályázót igazságtalanul zárhat ki. A becsületes válasz az, hogy nem dönthető el, és meg kell kérdezni.
"""
MISTAKES = [
    (
        "Az órák állását hasonlította össze, az eltolást eldobta. Aki messze nyugaton adta be, annak az órája kevesebbet mutatott.",
        """
from datetime import datetime

hatarido = "$hatarido"

zaras = datetime.strptime(hatarido, "%Y-%m-%d %H:%M")
with open("beadasok.txt", encoding="utf-8") as f:
    for sor in f:
        mikor, nev = sor.strip().split(";")
        t = datetime.fromisoformat(mikor)
        if t.tzinfo is None:
            print(f"{nev}: nem dönthető el")
            continue
        t = t.replace(tzinfo=None)
        if t <= zaras:
            print(f"{nev}: időben")
        else:
            print(f"{nev}: {int((t - zaras).total_seconds() // 60)} perc késés")
""",
    ),
    (
        "A határidőt világidőnek vette, pedig budapesti idő szerint értendő. Így mindenki kap egy-két óra ráadást.",
        """
from datetime import datetime, timezone

hatarido = "$hatarido"

zaras = datetime.strptime(hatarido, "%Y-%m-%d %H:%M").replace(tzinfo=timezone.utc)
with open("beadasok.txt", encoding="utf-8") as f:
    for sor in f:
        mikor, nev = sor.strip().split(";")
        t = datetime.fromisoformat(mikor)
        if t.tzinfo is None:
            print(f"{nev}: nem dönthető el")
        elif t <= zaras:
            print(f"{nev}: időben")
        else:
            print(f"{nev}: {int((t - zaras).total_seconds() // 60)} perc késés")
""",
    ),
    (
        "Ahol nem volt eltolás, ott Budapestet feltételezte. Ezt semmi nem támasztja alá, a pályázó bárhol lehetett.",
        """
from datetime import datetime
from zoneinfo import ZoneInfo

hatarido = "$hatarido"

itt = ZoneInfo("Europe/Budapest")
zaras = datetime.strptime(hatarido, "%Y-%m-%d %H:%M").replace(tzinfo=itt)
with open("beadasok.txt", encoding="utf-8") as f:
    for sor in f:
        mikor, nev = sor.strip().split(";")
        t = datetime.fromisoformat(mikor)
        if t.tzinfo is None:
            t = t.replace(tzinfo=itt)
        if t <= zaras:
            print(f"{nev}: időben")
        else:
            print(f"{nev}: {int((t - zaras).total_seconds() // 60)} perc késés")
""",
    ),
]


def make(rng):
    honap = rng.choice(["04", "06", "09", "11"])
    return {"honap": honap, "hatarido": f"2026-{honap}-30 {rng.randint(20, 23)}:{rng.choice(['00', '15', '30'])}"}


def cases(rng, v):
    m = v["honap"]
    here = "+01:00" if m == "11" else "+02:00"
    rows = [f"2026-{m}-30T18:20:00-04:00;Maria", f"2026-{m}-30T21:05:00;Pietro", f"2026-{m}-30T{rng.randint(10, 19)}:00:00{here};Anna"]
    limit = [f"{v['hatarido'].replace(' ', 'T')}:00{here};Bence", f"2026-{m}-30T23:{rng.randint(31, 59)}:00{here};Cili"]
    far = [f"2026-{m}-30T{rng.randint(12, 13)}:30:00-07:00;Joe", f"2026-{m}-30T23:50:00+09:00;Yuki", f"2026-{m}-30T10:00:00-07:00;Sue"]
    if m == "11":
        other = {"hatarido": "2026-07-01 12:00"}
        edge = ["2026-07-01T12:00:00+02:00;Réka", "2026-07-01T11:01:00+01:00;Ola", "2026-07-01T10:00:00Z;Ivo", "2026-07-03T12:00:00+02:00;Kim"]
    else:
        other = {"hatarido": "2026-01-15 08:00"}
        edge = ["2026-01-15T08:00:00+01:00;Réka", "2026-01-15T07:01:00+00:00;Ola", "2026-01-15T07:00:00Z;Ivo", "2026-01-17T08:00:00+01:00;Kim"]
    out = [{"files": {"beadasok.txt": "\n".join(r) + "\n"}} for r in (rows, limit, far)]
    return [*out, {"values": other, "files": {"beadasok.txt": "\n".join(edge) + "\n"}}]
