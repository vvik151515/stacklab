"""P9 gy-mentes: megbízható mentőprogram a tanuló saját mappájában."""

import ast
import json

PICTURE = b"\x89PNG\r\n\x1a\n\x00\xff"


def _text(run):
    return (run.err.strip() or run.out.strip() or "semmi")[-300:]


def _set(folder, names, have, saved=None):
    """A tanuló adatai helyett a mieink: így derül ki, hogy a program nem egy adott listára készült."""
    for name in [*folder.files("forras/**/*"), *folder.files("mentes/**/*")]:
        folder.remove(name)
    for where, files in (("forras", have), ("mentes", saved or {})):
        for name, data in files.items():
            (folder.path / where).mkdir(exist_ok=True)
            (folder.path / where / name).write_bytes(data)
    folder.write("lista.txt", names)


def _saved(folder):
    root = folder.path / "mentes"
    return {name.removeprefix("mentes/"): (root.parent / name).read_bytes() for name in folder.files("mentes/**/*")}


def _stopped(run, when):
    """Hibát jelző kód, egy mondat, és nem egy kezeletlen kivétel hosszú üzenete."""
    assert "Traceback" not in run.err, f"{when} hosszú hibaüzenettel áll le: {run.err.strip().splitlines()[-1]}"
    assert run.code == 1, f"{when} a kilépési kód 1 kellene, de {run.code} lett; ezt láttam: {_text(run)}"
    assert run.err.strip(), f"{when} a program üzenet nélkül állt le"


def check_all(folder):
    """minden fájl megvan: másolás, összegzés, 0 kilépési kód"""
    have = {"a.txt": "egy\n".encode(), "kép.png": PICTURE, "nincs_a_listán.txt": b"x"}
    _set(folder, "# lista\nkép.png\n\na.txt\n", have, {"a.txt": b"regi"})
    run = folder.run("mentes.py")
    assert run.code == 0, f"minden fájl megvolt, a kilépési kód mégis {run.code}: {_text(run)}"
    want = {"a.txt": have["a.txt"], "kép.png": PICTURE}
    got = _saved(folder)
    assert got == want, f"a mentes mappában ezek kellenének, változatlan tartalommal: {sorted(want)}; ez van ott: {sorted(got)}"
    last = (run.out.strip().splitlines() or [""])[-1]
    assert last == "Elmentve: 2 fájl", f"az utolsó sor 'Elmentve: 2 fájl' kellene, ez lett: {last!r}"


def check_missing(folder):
    """hiányzó fájl: a többi elkészül, a régi példány megmarad, 1 kilépési kód"""
    _set(folder, "x.txt\na.txt\ny.txt\nb.txt\n", {"a.txt": b"uj", "b.txt": b"2"}, {"x.txt": b"regi x", "a.txt": b"regi"})
    run = folder.run("mentes.py")
    _stopped(run, "hiányzó fájlnál")
    rows = [line.strip() for line in run.out.splitlines() if "Kimaradt" in line]
    assert rows == ["Kimaradt: x.txt", "Kimaradt: y.txt"], f"a két kimaradt fájl neve kellene, ez jött: {rows}"
    got = _saved(folder)
    assert got.get("x.txt") == b"regi x", "a hiányzó x.txt korábbi mentése eltűnt vagy megváltozott"
    assert got == {"x.txt": b"regi x", "a.txt": b"uj", "b.txt": b"2"}, f"a mentes mappában ez lett: {got}"


def check_no_list(folder):
    """nincs lista.txt: egy mondat, 1 kilépési kód"""
    folder.remove("lista.txt")
    _stopped(folder.run("mentes.py"), "lista.txt nélkül")


def check_outside(folder):
    """a listán mappa is szerepel: megáll, és semmit nem másol"""
    for row in ("../a.txt", "alma\\a.txt"):
        _set(folder, f"a.txt\n{row}\n", {"a.txt": b"uj"}, {"a.txt": b"regi"})
        run = folder.run("mentes.py")
        _stopped(run, f"ennél a sornál: {row}")
        assert _saved(folder) == {"a.txt": b"regi"}, f"ennél a sornál semmit nem lett volna szabad másolni: {row}"


def check_names(folder):
    """lista.py: a nevek függvény"""
    cases = [["# x\n", "\n", " a.txt \n", "b c.txt"], [], ["a.txt\n", "b/c.txt\n"], ["b\\c.txt"]]
    folder.write(
        "stacklab_proba.py",
        "import json\nfrom lista import nevek\nout = []\n"
        f"for sorok in {cases!r}:\n    try:\n        out.append(list(nevek(sorok)))\n"
        "    except ValueError:\n        out.append('ValueError')\nprint(json.dumps(out))\n",
    )
    run = folder.run("stacklab_proba.py")
    folder.remove("stacklab_proba.py")
    assert run.code == 0, f"a nevek függvény nem próbálható ki: {_text(run).splitlines()[-1]}"
    got = json.loads(run.out.strip().splitlines()[-1])
    for sorok, value, want in zip(cases, got, [["a.txt", "b c.txt"], [], "ValueError", "ValueError"]):
        assert value == want, f"nevek({sorok}): {want} kellene, ez lett: {value}"


def check_honest(folder):
    """nincs széles hibakezelés, és a főprogram a lista.py függvényét használja"""
    tree = ast.parse(folder.read("mentes.py"))
    for name in ("mentes.py", "lista.py"):
        for node in ast.walk(ast.parse(folder.read(name))):
            if isinstance(node, ast.ExceptHandler):
                names = {n.id for n in ast.walk(node.type) if isinstance(n, ast.Name)} if node.type else set()
                assert names and not names & {"Exception", "BaseException"}, f"{name}, {node.lineno}. sor: ez az ág a programozási hibát is elrejti"
    modules = {n.module for n in ast.walk(tree) if isinstance(n, ast.ImportFrom)}
    modules |= {a.name for n in ast.walk(tree) if isinstance(n, ast.Import) for a in n.names}
    assert "lista" in modules, "a mentes.py nem importál semmit a lista.py fájlból"


def check_test(folder):
    """teszt_lista.py: lefut, legalább négy állítással"""
    run = folder.run("teszt_lista.py")
    assert run.code == 0, f"a teszt elbukik: {_text(run).splitlines()[-1]}"
    found = sum(isinstance(n, ast.Assert) for n in ast.walk(ast.parse(folder.read("teszt_lista.py"))))
    assert found >= 4, f"legalább négy állítás kell, de {found} assert van benne"


def check_test_works(folder):
    """a teszt észreveszi, ha a nevek nem szól, vagy rossz listát ad"""
    text = folder.read("lista.py")
    silent = "def nevek(sorok):\n    return [s.strip() for s in sorok if s.strip() and not s.strip().startswith('#')]\n"
    for what, body in (("nem ad kivételt a / vagy \\ jelre", silent), ("mindig üres listát ad", "def nevek(sorok):\n    return []\n")):
        folder.write("lista.py", text + "\n\n" + body)
        run = folder.run("teszt_lista.py")
        folder.write("lista.py", text)
        assert run.code != 0, f"a teszt akkor is zöld, ha a nevek függvény {what}"
