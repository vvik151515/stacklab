"""D3 gy-naplok: több gép naplója egy időrendben, a tanuló saját mappájában."""

import ast
import json

LOGS = {
    "web01.log": ["2026-03-29T01:50:00+01:00 lassú válasz", "2026-03-29T03:05:00+02:00 nem elérhető", "2026-03-29T03:05:00+02:00 belépés letiltva"],
    "db01.log": ["2026-03-28T20:55:00-04:00 leállt, elfogyott a hely", "2026-03-28T21:35:00-04:00 elindult"],
    "a2.log": ["2026-03-29T01:05:00Z mentés kihagyva"],
}
MERGED = [
    "2026-03-29T00:50:00+00:00 web01 lassú válasz",
    "2026-03-29T00:55:00+00:00 db01 leállt, elfogyott a hely",
    "2026-03-29T01:05:00+00:00 a2 mentés kihagyva",
    "2026-03-29T01:05:00+00:00 web01 nem elérhető",
    "2026-03-29T01:05:00+00:00 web01 belépés letiltva",
    "2026-03-29T01:35:00+00:00 db01 elindult",
]


def _text(run):
    return (run.err.strip() or run.out.strip() or "semmi")[-300:]


def _set(folder, logs):
    """A tanuló naplói helyett a mieink: így derül ki, hogy a program nem egy adott listára készült."""
    for name in folder.files("naplok/**/*"):
        folder.remove(name)
    if folder.exists("kozos.log"):
        folder.remove("kozos.log")
    for name, rows in logs.items():
        folder.write(f"naplok/{name}", "\n".join(rows))


def _stopped(run, when):
    assert "Traceback" not in run.err, f"{when} hosszú hibaüzenettel áll le: {run.err.strip().splitlines()[-1]}"
    assert run.code == 1, f"{when} a kilépési kód 1 kellene, de {run.code} lett; ezt láttam: {_text(run)}"


def _merged(folder):
    assert folder.exists("kozos.log"), "nem készült el a kozos.log"
    return [row.rstrip() for row in folder.read("kozos.log").splitlines()]


def check_merge(folder):
    """három gép egy időrendben, világidőben"""
    _set(folder, LOGS)
    run = folder.run("osszefesul.py")
    assert run.code == 0, f"minden sor jó volt, a kilépési kód mégis {run.code}: {_text(run)}"
    got = _merged(folder)
    for k, (have, want) in enumerate(zip(got, MERGED), 1):
        assert have == want, f"a kozos.log {k}. sora {want!r} kellene, de {have!r} lett"
    assert len(got) == len(MERGED), f"{len(MERGED)} sor kellene a kozos.log fájlba, de {len(got)} van benne"
    last = (run.out.strip().splitlines() or [""])[-1]
    assert last == "Összefésülve: 6 bejegyzés", f"az utolsó sor 'Összefésülve: 6 bejegyzés' kellene, ez lett: {last!r}"


def check_again(folder):
    """kétszer futtatva is ugyanaz a közös napló"""
    _set(folder, LOGS)
    folder.run("osszefesul.py")
    first = _merged(folder)
    folder.run("osszefesul.py")
    assert _merged(folder) == first, "a második futás után más lett a kozos.log; talán a végére írtál, vagy a saját eredményét is beolvasta"


def check_bad_rows(folder):
    """ami nem értelmezhető: megjelenik, a többi elkészül, 1 kilépési kód"""
    rows = ["2026-05-04T08:00:00Z első", "", "--- karbantartás ---", "2026-05-04T09:00:00 nincs eltolás", "2026-05-04T07:00:00Z utolsó"]
    _set(folder, {"x.log": rows, "y.log": ["2026-02-30T08:00:00Z nincs ilyen nap", "2026-05-04T09:30:00+02:00 közép"]})
    run = folder.run("osszefesul.py")
    _stopped(run, "kimaradt sornál")
    told = [line.strip() for line in run.out.splitlines() if line.strip().startswith("Kimaradt")]
    want = ["Kimaradt: x.log, 3. sor", "Kimaradt: x.log, 4. sor", "Kimaradt: y.log, 1. sor"]
    assert told == want, f"ezeket kellene kiírnia: {want}; ez jött: {told}"
    good = ["2026-05-04T07:00:00+00:00 x utolsó", "2026-05-04T07:30:00+00:00 y közép", "2026-05-04T08:00:00+00:00 x első"]
    assert _merged(folder) == good, f"a jó soroknak ettől még el kell készülniük: {good}; ez lett: {_merged(folder)}"


def check_nothing(folder):
    """nincs egyetlen .log fájl sem"""
    _set(folder, {})
    run = folder.run("osszefesul.py")
    _stopped(run, "naplófájl nélkül")
    assert run.err.strip(), "naplófájl nélkül a program üzenet nélkül állt le"


def check_function(folder):
    """idopont.py: a vilagido függvény"""
    cases = {
        "2026-01-15T12:00:00+01:00": "2026-01-15T11:00:00+00:00",
        "2026-07-15T12:00:00+02:00": "2026-07-15T10:00:00+00:00",
        "2026-01-01T03:00:00+09:00": "2025-12-31T18:00:00+00:00",
        "2026-07-15T12:00:00Z": "2026-07-15T12:00:00+00:00",
        "2026-07-15T12:00:00": "ValueError",
        "holnap": "ValueError",
    }
    folder.write(
        "stacklab_proba.py",
        "import json\nfrom idopont import vilagido\nout = []\n"
        f"for szoveg in {list(cases)!r}:\n    try:\n        out.append(vilagido(szoveg).isoformat())\n"
        "    except ValueError:\n        out.append('ValueError')\nprint(json.dumps(out))\n",
    )
    run = folder.run("stacklab_proba.py")
    folder.remove("stacklab_proba.py")
    assert run.code == 0, f"a vilagido függvény nem próbálható ki: {_text(run).splitlines()[-1]}"
    for (szoveg, want), got in zip(cases.items(), json.loads(run.out.strip().splitlines()[-1])):
        assert got == want, f"vilagido({szoveg!r}): {want} kellene, ez lett: {got}"


def check_uses(folder):
    """a főprogram az idopont.py függvényét használja"""
    tree = ast.parse(folder.read("osszefesul.py"))
    modules = {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
    modules |= {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
    assert "idopont" in modules, "az osszefesul.py nem importál semmit az idopont.py fájlból"


def check_test(folder):
    """teszt_idopont.py: lefut, legalább négy állítással"""
    run = folder.run("teszt_idopont.py")
    assert run.code == 0, f"a teszt elbukik: {_text(run).splitlines()[-1]}"
    found = sum(isinstance(n, ast.Assert) for n in ast.walk(ast.parse(folder.read("teszt_idopont.py"))))
    assert found >= 4, f"legalább négy állítás kell, de {found} assert van benne"


HEAD = "from datetime import datetime, timedelta, timezone\n\n\ndef vilagido(szoveg):\n    t = datetime.fromisoformat(szoveg)\n"
NEED = "    if t.tzinfo is None:\n        raise ValueError(szoveg)\n"
BROKEN = {
    "az eltolás nélküli időpontot is elfogadja": HEAD + "    return t.replace(tzinfo=timezone.utc) if t.tzinfo is None else t.astimezone(timezone.utc)\n",
    "mindig egy órát von le, nyáron is": HEAD + NEED + "    return t.replace(tzinfo=timezone.utc) - timedelta(hours=1)\n",
    "csak ráírja a világidőt, nem számol át": HEAD + NEED + "    return t.replace(tzinfo=timezone.utc)\n",
    "éjfélen átlépve nem vált napot": HEAD + NEED + "    return t.astimezone(timezone.utc).replace(year=t.year, month=t.month, day=t.day)\n",
}


def check_test_works(folder):
    """a teszt észreveszi az elrontott vilagido függvényt"""
    right = folder.read("idopont.py")
    for what, text in BROKEN.items():
        folder.write("idopont.py", text)
        run = folder.run("teszt_idopont.py")
        folder.write("idopont.py", right)
        assert run.code != 0, f"a teszt átengedi azt a függvényt, amelyik {what}"
