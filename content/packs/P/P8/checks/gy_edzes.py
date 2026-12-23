"""P8 gy-edzes: több fájl feldolgozása a tanuló saját mappájában, külön számolással és teszttel."""

import ast

MINE = {
    "adatok/2028-01.txt": "2028-01-01;tánc;20\n2028-01-02;evezés;60\n",
    "adatok/2028-02.txt": "2028-02-01;tánc;40\n\n2028-02-02;séta;5\n2028-02-03;tánc\n2028-02-04;séta;x\n",
}
WANT = ["evezés: 60 perc", "tánc: 60 perc", "séta: 5 perc"]


def _last(run):
    return (run.err.strip().split("\n") or [""])[-1]


def _run(folder):
    run = folder.run("osszesito.py")
    assert run.code == 0, f"az osszesito.py hibával leáll: {_last(run)}"
    return run.out, folder.read("jelentes.txt").splitlines()


def _with_mine(folder):
    """A tanuló adatai helyett a mieink: így derül ki, hogy a program nem egy adott fájlra készült."""
    for name in folder.files("adatok/*"):
        folder.remove(name)
    for name, text in MINE.items():
        folder.write(name, text.strip("\n") if name.endswith("01.txt") else text)
    return _run(folder)


def check_source(folder):
    """az adatfájlok változatlanok a futás után"""
    before = {name: folder.read(name) for name in folder.files("adatok/*")}
    assert before, "az adatok mappában nincs fájl; a kiinduló mappában dolgozol?"
    _run(folder)
    after = {name: folder.read(name) for name in folder.files("adatok/*")}
    assert after == before, "az adatok mappa megváltozott a futás alatt"


def check_test(folder):
    """teszt_szamolas.py: lefut, legalább három esettel"""
    run = folder.run("teszt_szamolas.py")
    assert run.code == 0, f"a teszt elbukik: {_last(run)}"
    asserts = [n for n in ast.walk(ast.parse(folder.read("teszt_szamolas.py"))) if isinstance(n, ast.Assert)]
    assert len(asserts) >= 3, f"legalább három eset kell, de {len(asserts)} assert van benne"


def check_split(folder):
    """szamolas.py: nem nyit meg semmit, és mindkét másik fájl használja"""
    names = set()
    for node in ast.walk(ast.parse(folder.read("szamolas.py"))):
        if isinstance(node, ast.Name | ast.Attribute):
            names.add(node.id if isinstance(node, ast.Name) else node.attr)
    used = sorted(names & {"open", "read_text", "write_text", "read_bytes", "write_bytes", "glob", "iterdir"})
    assert not used, f"a szamolas.py fájlokkal dolgozik ({', '.join(used)}); ez az osszesito.py dolga"
    for name in ("osszesito.py", "teszt_szamolas.py"):
        tree = ast.walk(ast.parse(folder.read(name)))
        found = {n.module for n in tree if isinstance(n, ast.ImportFrom)}
        found |= {a.name for n in ast.walk(ast.parse(folder.read(name))) if isinstance(n, ast.Import) for a in n.names}
        assert "szamolas" in found, f"a {name} nem importál semmit a szamolas.py fájlból"


def check_test_works(folder):
    """a teszt észreveszi, ha a számolás elromlik"""
    text = folder.read("szamolas.py")
    functions = [n.name for n in ast.parse(text).body if isinstance(n, ast.FunctionDef)]
    folder.write("szamolas.py", text + "\n" + "\n".join(f"{n} = lambda *a, **k: ({{}}, [])" for n in functions))
    run = folder.run("teszt_szamolas.py")
    folder.write("szamolas.py", text)
    assert run.code != 0, "a teszt akkor is zöld, ha a számoló függvény mindig üres eredményt ad"


def check_report(folder):
    """jelentes.txt más adatokkal: összeadva, a legtöbb perccel kezdve"""
    _, rows = _with_mine(folder)
    assert rows == WANT, f"a két próbahónapra {WANT} kellene, ez lett: {rows}"


def check_twice(folder):
    """második futásra ugyanaz a jelentés"""
    _, first = _run(folder)
    _, second = _run(folder)
    assert first == second, "a második futás után más van a jelentés fájlban, mint az első után"


def check_bad_rows(folder):
    """a képernyőn a hibás sorok, fájlnévvel és sorszámmal"""
    out, _ = _with_mine(folder)
    missing = [text for text in ("2028-02.txt, 4. sor", "2028-02.txt, 5. sor") if text not in out]
    assert not missing, f"ez hiányzik a kiírásból: {missing}"
    extra = [line for line in out.splitlines() if ". sor" in line and "2028-02.txt, 4." not in line and "2028-02.txt, 5." not in line]
    assert not extra, f"ezek a sorok nem hibásak: {extra}"
