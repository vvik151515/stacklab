"""D2 pj-tesztek: teszt a műhely mindkét programjához."""

import ast

COUNTER = """
import atexit as _a
_n = [0]
def _count(f):
    def g(*args, **kwargs):
        _n[0] += 1
        return f(*args, **kwargs)
    return g
for _name in {names!r}:
    globals()[_name] = _count(globals()[_name])
_a.register(lambda: print("#hivasok", _n[0]))
"""


def _projects(folder):
    """Almappák, amelyekben teszt_ kezdetű Python-fájl van, a tesztfájljaikkal."""
    found = {}
    for name in folder.files():
        parts = name.split("/")
        if len(parts) == 2 and parts[1].startswith("teszt_") and parts[1].endswith(".py"):
            found.setdefault(parts[0], []).append(parts[1])
    return found


def _tested(folder, project, tests):
    """modulfájl -> az onnan importált függvények"""
    out = {}
    for test in tests:
        tree = ast.parse(folder.read(f"{project}/{test}"))
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and folder.exists(f"{project}/{node.module}.py"):
                module = ast.parse(folder.read(f"{project}/{node.module}.py"))
                functions = {n.name for n in module.body if isinstance(n, ast.FunctionDef)}
                names = functions if node.names[0].name == "*" else functions & {a.name for a in node.names}
                out.setdefault(f"{node.module}.py", set()).update(names)
    return {module: sorted(names) for module, names in out.items() if names}


def _last(run):
    return (run.err.strip().split("\n") or [""])[-1]


def _with(folder, name, extra, project, tests):
    """A tesztek futása úgy, hogy a modul végére még odakerül valami."""
    mine = folder.read(name)
    folder.write(name, mine + "\n" + extra)
    runs = [folder.run(test, cwd=project) for test in tests]
    folder.write(name, mine)
    return runs


def check_two(folder):
    """mindkét projektben van tesztfájl, és hiba nélkül lefut"""
    projects = _projects(folder)
    assert len(projects) >= 2, f"két projektmappában kell teszt_ kezdetű fájl; itt találtam: {sorted(projects)}"
    for project, tests in projects.items():
        for test in tests:
            run = folder.run(test, cwd=project)
            assert run.code == 0, f"{project}/{test} elbukik: {_last(run)}"


def check_import(folder):
    """a teszt a projekt saját fájljából importál függvényt"""
    for project, tests in _projects(folder).items():
        text = f"{project}: egyik teszt sem importál függvényt a mellette lévő fájlból (from … import …)"
        assert _tested(folder, project, tests), text


def check_silent(folder):
    """a tesztelt fájl importáláskor nem ír ki és nem kér be semmit"""
    for project, tests in _projects(folder).items():
        for module in _tested(folder, project, tests):
            run = folder.run(module, cwd=project)
            assert run.code == 0, f"{project}/{module} magában elindítva leáll: {_last(run)}"
            assert not run.out.strip(), f"{project}/{module} már importáláskor kiír valamit; az a főprogramba való"


def check_cases(folder):
    """legalább öt eset projektenként"""
    for project, tests in _projects(folder).items():
        total = 0
        for module, names in _tested(folder, project, tests).items():
            for run in _with(folder, f"{project}/{module}", COUNTER.format(names=names), project, tests):
                total += sum(int(line.split()[1]) for line in run.out.split("\n") if line.startswith("#hivasok "))
        assert total >= 5, f"{project}: a tesztek összesen {total} alkalommal hívják meg a függvényeidet; legalább öt eset kell"


def check_catches(folder):
    """ha egy importált függvény None-t ad vissza, a teszt elbukik"""
    for project, tests in _projects(folder).items():
        for module, names in _tested(folder, project, tests).items():
            for name in names:
                broken = f"def {name}(*args, **kwargs):\n    return None"
                runs = _with(folder, f"{project}/{module}", broken, project, tests)
                assert any(run.code for run in runs), f"{project}: a {name} függvényt elrontva is minden teszt sikeres"
