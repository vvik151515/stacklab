"""P10 gy-nevjegyek: régi telefonkönyvből JSON, a tanuló saját mappájában."""

import ast
import json

HEAD = "\ufeffnev;telefon;csoportok;szuletett\n"
ROWS = ["Kiss Anna;06 30 123-4567;család, úszás;1990-05-04", "Tóth Lili;+36 20 765 4321;;", '"Bán Zoé; dr.";0611234;"orvos,munka";2000-02-29']
WANT = [
    {"nev": "Kiss Anna", "telefon": "06301234567", "csoportok": ["család", "úszás"], "szuletett": "1990-05-04"},
    {"nev": "Tóth Lili", "telefon": "+36207654321", "csoportok": [], "szuletett": None},
    {"nev": "Bán Zoé; dr.", "telefon": "0611234", "csoportok": ["orvos", "munka"], "szuletett": "2000-02-29"},
]


def _text(run):
    return (run.err.strip() or run.out.strip() or "semmi")[-300:]


def _run(folder, rows):
    """A tanuló telefonkönyve helyett a miénk."""
    if folder.exists("nevjegyek.json"):
        folder.remove("nevjegyek.json")
    folder.write("nevjegyek.csv", HEAD + "\n".join(rows))
    run = folder.run("koltoztet.py")
    assert "Traceback" not in run.err, f"a program hosszú hibaüzenettel áll le: {run.err.strip().splitlines()[-1]}"
    assert folder.exists("nevjegyek.json"), f"nem készült el a nevjegyek.json; ezt láttam: {_text(run)}"
    try:
        return run, json.loads(folder.read("nevjegyek.json"))
    except json.JSONDecodeError as exc:
        raise AssertionError(f"a nevjegyek.json nem szabályos JSON: {exc}") from None


def _lines(run):
    return [line.strip() for line in run.out.splitlines() if line.strip()]


def check_good(folder):
    """minden sor jó: a teljes tartalom, a sorrend és a kilépési kód"""
    run, got = _run(folder, ROWS)
    for k, want in enumerate(WANT):
        have = got[k] if k < len(got) else None
        assert have == want, f"{k + 1}. névjegy: {want} kellene, ez lett: {have}"
    assert len(got) == len(WANT), f"{len(WANT)} névjegy kellene, de {len(got)} van a fájlban"
    assert _lines(run)[-1:] == ["3 névjegy kész, 0 kimaradt"], f"az utolsó sor '3 névjegy kész, 0 kimaradt' kellene, ez lett: {_lines(run)[-1:]}"
    assert run.code == 0, f"minden sor átment, a kilépési kód mégis {run.code}"


def check_bad_rows(folder):
    """hibás sorok: név és sorszám, a többi elkészül, 1 kilépési kód"""
    rows = ["Nagy Béla;hívd;munka;", ROWS[0], "Kis Pál;0630;a", ";0620;;", "Ede;06+20;;", "Fáni;0670;;2001-02-29", "Géza;0670;x;1999-01-01;új", ROWS[1], "Hédi;;;"]
    run, got = _run(folder, rows)
    want = ["2. sor: Nagy Béla", "4. sor: Kis Pál", "5. sor: ?", "6. sor: Ede", "7. sor: Fáni", "8. sor: Géza", "10. sor: Hédi"]
    told = [line for line in _lines(run) if line.startswith("Kimaradt")]
    assert told == [f"Kimaradt, {w}" for w in want], f"ezeket kellene kiírnia: {want}; ez jött: {told}"
    assert got == WANT[:2], f"a jó soroknak ettől még el kell készülniük; ez lett: {got}"
    assert _lines(run)[-1] == "2 névjegy kész, 7 kimaradt", f"az utolsó sor '2 névjegy kész, 7 kimaradt' kellene, ez lett: {_lines(run)[-1]!r}"
    assert run.code == 1, f"kimaradt sornál a kilépési kód 1 kellene, de {run.code} lett"


def check_missing(folder):
    """nincs meg a nevjegyek.csv"""
    folder.remove("nevjegyek.csv")
    run = folder.run("koltoztet.py")
    assert "Traceback" not in run.err, f"hiányzó fájlnál hosszú hibaüzenet jön: {run.err.strip().splitlines()[-1]}"
    assert run.code == 1 and run.err.strip(), f"hiányzó fájlnál egy mondat és 1 kilépési kód kell; a kód {run.code}, ezt láttam: {_text(run)}"


def check_function(folder):
    """nevjegy.py: a nevjegy függvény"""
    good = {"nev": "A", "telefon": "+36 1", "csoportok": " x ,y", "szuletett": ""}
    cases = [
        (good, {"nev": "A", "telefon": "+361", "csoportok": ["x", "y"], "szuletett": None}),
        *(({**good, **change}, "ValueError") for change in ({"telefon": "abc"}, {"telefon": "+"}, {"nev": " "}, {"szuletett": "2026-13-01"}, {"szuletett": None}, {None: ["több"]})),
    ]
    folder.write(
        "stacklab_proba.py",
        "import json\nfrom nevjegy import nevjegy\nout = []\n"
        f"for sor in {[sor for sor, _ in cases]!r}:\n    try:\n        out.append(nevjegy(sor))\n"
        "    except ValueError:\n        out.append('ValueError')\nprint(json.dumps(out))\n",
    )
    run = folder.run("stacklab_proba.py")
    folder.remove("stacklab_proba.py")
    assert run.code == 0, f"a nevjegy függvény nem próbálható ki: {_text(run).splitlines()[-1]}"
    for (sor, want), got in zip(cases, json.loads(run.out.strip().splitlines()[-1])):
        assert got == want, f"nevjegy({sor}): {want} kellene, ez lett: {got}"


def check_uses(folder):
    """a főprogram a nevjegy.py függvényét használja"""
    tree = ast.parse(folder.read("koltoztet.py"))
    modules = {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
    modules |= {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
    assert "nevjegy" in modules, "a koltoztet.py nem importál semmit a nevjegy.py fájlból"


def check_test(folder):
    """teszt_nevjegy.py: lefut, legalább négy állítással"""
    run = folder.run("teszt_nevjegy.py")
    assert run.code == 0, f"a teszt elbukik: {_text(run).splitlines()[-1]}"
    found = sum(isinstance(n, ast.Assert) for n in ast.walk(ast.parse(folder.read("teszt_nevjegy.py"))))
    assert found >= 4, f"legalább négy állítás kell, de {found} assert van benne"


def check_test_works(folder):
    """a teszt észreveszi, ha a függvény soha nem szól"""
    right = folder.read("nevjegy.py")
    folder.write("nevjegy.py", right.replace("raise ValueError", "return ValueError") + "\n\n_jo = nevjegy\n\n\ndef nevjegy(sor):\n    try:\n        return _jo(sor)\n    except Exception:\n        return {}\n")
    run = folder.run("teszt_nevjegy.py")
    folder.write("nevjegy.py", right)
    assert run.code != 0, "a teszt átengedi azt a függvényt, amelyik hibás sornál nem ad kivételt"
