"""D1 pj-muhely: két saját projekt egy közös mappában, leírással."""

import sys


def _projects(folder):
    """A közös mappa azon almappái, amelyekben Python-fájl van."""
    return sorted({name.split("/")[0] for name in folder.files() if name.count("/") == 1 and name.endswith(".py")})


def _programs(folder, project):
    return [n for n in folder.files() if n.startswith(f"{project}/") and n.count("/") == 1 and n.endswith(".py")]


def check_two(folder):
    """két külön projektmappa"""
    found = _projects(folder)
    assert len(found) >= 2, f"legalább két almappa kell, bennük Python-fájllal; ezeket találtam: {found}"


def check_names(folder):
    """nevek: se szóköz, se ékezet, se foglalt modulnév"""
    for project in _projects(folder):
        for name in [project, *_programs(folder, project)]:
            assert " " not in name and name.isascii(), f"szóköz vagy ékezet van a névben: {name}"
        for name in _programs(folder, project):
            stem = name.split("/")[1][:-3]
            assert stem not in sys.stdlib_module_names, f"a(z) {name} eltakarja a Python azonos nevű modulját; nevezd át"


def check_programs(folder):
    """a programok UTF-8 kódolásúak, és nincs bennük szintaktikai hiba"""
    for project in _projects(folder):
        for name in _programs(folder, project):
            try:
                compile(folder.read(name), name, "exec")
            except SyntaxError as exc:
                raise AssertionError(f"{name}, {exc.lineno}. sor: {exc.msg}") from None


def check_readme(folder):
    """README.md mindkettőben, létező programot indító paranccsal"""
    for project in _projects(folder):
        lines = [line.strip() for line in folder.read(f"{project}/README.md").split("\n") if line.strip()]
        assert any(line.startswith("# ") for line in lines), f"{project}/README.md: hiányzik a # jellel kezdődő cím"
        programs = [name.split("/")[1] for name in _programs(folder, project)]
        started = [line for line in lines if any(f"python {p}" in line for p in programs)]
        assert started, f"{project}/README.md: nincs benne olyan python … parancs, amely a mappa egyik programját indítja"
        rest = [line for line in lines if not line.startswith("#") and line not in started]
        assert rest, f"{project}/README.md: írj egy mondatot arról, mit csinál a program"
