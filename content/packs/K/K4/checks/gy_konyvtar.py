"""K4 gy-konyvtar: jellemző teszt, átalakítás, új szabály, három commitban."""

PROGRAM, TEST = "dijak.py", "teszt_dijak.py"
ORIGINAL = '''"""Könyvtári késedelmi díj."""

NAPIDIJ = 50


def dij(napok):
    """A díj forintban; napok: hány nappal a határidő után hozták vissza."""
    if napok <= 0:
        return 0
    return napok * NAPIDIJ


def ertesito(nev, napok):
    """Egy sor az olvasónak."""
    if napok <= 0:
        return f"{nev}: nincs tartozás"
    return f"{nev}: {napok} nap késés, {napok * NAPIDIJ} Ft"
'''
FIXED = '''"""Könyvtári késedelmi díj."""

NAPIDIJ = 50
GYEREK_NAPIDIJ = 20
LEGFELJEBB = 2000


def dij(napok, gyerek=False):
    """A díj forintban; napok: hány nappal a határidő után hozták vissza."""
    if napok <= 0:
        return 0
    napi = GYEREK_NAPIDIJ if gyerek else NAPIDIJ
    return min(napok * napi, LEGFELJEBB)


def ertesito(nev, napok, gyerek=False):
    """Egy sor az olvasónak."""
    if napok <= 0:
        return f"{nev}: nincs tartozás"
    return f"{nev}: {napok} nap késés, {dij(napok, gyerek)} Ft"
'''


def _at(folder, commit, name, where="."):
    """Egy fájl szövege egy régi commitban, vagy None."""
    names = folder.git("-C", where, "ls-tree", "-r", "--name-only", commit).split("\n")
    return folder.git("-C", where, "show", f"{commit}:{name}") if name in names else None


def _commits(folder, where="."):
    """(azonosító, üzenet, módosított fájlok), a legrégebbi elöl."""
    out = []
    for line in folder.git("-C", where, "log", "--reverse", "--format=%H %s").split("\n"):
        commit, _, subject = line.partition(" ")
        files = folder.git("-C", where, "show", "--name-only", "--format=", commit).split("\n")
        out.append((commit, subject, files))
    return out


def _last(run):
    return (run.err.strip().split("\n") or [""])[-1]


def _clean(folder, where="."):
    left = folder.git("-C", where, "status", "--short")
    assert not left, "a munkamappa nem tiszta, a git status ezt mutatja:\n" + left


def _passes(folder, files, test):
    """A teszt lefut-e egy külön próbamappában, ezekkel a fájlokkal."""
    for name, text in files.items():
        folder.write(f"proba_stacklab/{name}", text)
    run = folder.run(test, cwd="proba_stacklab")
    for name in files:
        folder.remove(f"proba_stacklab/{name}")
    return run.code == 0


def _calls(folder, code, calls):
    """A megadott hívások eredményei egy adott programmal."""
    probe = "from dijak import *\n" + "\n".join(f"print(repr({c}))" for c in calls)
    folder.write("proba_stacklab/dijak.py", code)
    folder.write("proba_stacklab/proba.py", probe)
    run = folder.run("proba.py", cwd="proba_stacklab")
    folder.remove("proba_stacklab/dijak.py")
    folder.remove("proba_stacklab/proba.py")
    assert run.code == 0, "a dijak.py hibával leáll: " + _last(run)
    return run.out.strip().split("\n")


OLD_CALLS = [f"dij({n})" for n in range(-2, 60)] + [f"ertesito('Anna', {n})" for n in range(-2, 60)]


def check_program(folder):
    """az új szabályok, a régi hívásokkal együtt"""
    folder.need_repo()
    calls = [c.replace(")", more) for c in OLD_CALLS for more in [")", ", gyerek=True)", ", False)"]]
    calls += ["dij(99, True)", "dij(100, True)", "dij(101, True)"]
    want = _calls(folder, FIXED, calls)
    for call, a, b in zip(calls, want, _calls(folder, folder.read(PROGRAM), calls)):
        assert a == b, f"{call}: {a} kellene, de {b} lett"


def check_first_commit(folder):
    """a jellemző teszt külön commitban, változatlan programmal"""
    for commit, _, files in _commits(folder):
        test = _at(folder, commit, TEST)
        if test is None:
            continue
        assert PROGRAM not in files, f"a {TEST} abban a commitban jelenik meg, amelyben a {PROGRAM} is változott"
        code = _at(folder, commit, PROGRAM)
        assert code.strip() == ORIGINAL.strip(), f"a {TEST} előtt már változott a {PROGRAM}"
        assert _passes(folder, {PROGRAM: code, TEST: test}, TEST), "a jellemző teszt az eredeti programon elbukik"
        broken = ORIGINAL.replace("NAPIDIJ = 50", "NAPIDIJ = 51")
        assert not _passes(folder, {PROGRAM: broken, TEST: test}, TEST), "a jellemző teszt nem veszi észre, ha a napi díj 51 Ft"
        text = ORIGINAL.replace("{napok * NAPIDIJ}", "{napok * 51}")
        assert not _passes(folder, {PROGRAM: text, TEST: test}, TEST), "a jellemző teszt nem figyeli az értesítőben lévő összeget"
        return
    raise AssertionError(f"egyetlen commitban sincs {TEST}")


def check_refactoring(folder):
    """Átalakítás: a program változik, a viselkedése és a teszt nem"""
    found = [(c, files) for c, subject, files in _commits(folder) if subject.lower().startswith("átalakítás")]
    assert found, "nincs olyan commit, amelynek az üzenete így kezdődik: Átalakítás"
    commit, files = found[0]
    assert PROGRAM in files, f"az Átalakítás commitban nem változott a {PROGRAM}"
    assert TEST not in files, "az Átalakítás commitban a teszt is változott; így nem bizonyítja, hogy a viselkedés ugyanaz"
    code, test = _at(folder, commit, PROGRAM), _at(folder, commit, TEST)
    assert test is not None, "az Átalakítás commitnál még nincs jellemző teszt"
    assert _passes(folder, {PROGRAM: code, TEST: test}, TEST), "az Átalakítás commit programján a teszt elbukik"
    for call, a, b in zip(OLD_CALLS, _calls(folder, ORIGINAL, OLD_CALLS), _calls(folder, code, OLD_CALLS)):
        assert a == b, f"az Átalakítás megváltoztatta a viselkedést: {call} eddig {a} volt, most {b}"


def check_test(folder):
    """a végső teszt a jó programon lefut, a hibásakat megfogja"""
    test = folder.read(TEST)
    assert _passes(folder, {PROGRAM: folder.read(PROGRAM), TEST: test}, TEST), "a teszt a te programodon elbukik"
    assert _passes(folder, {PROGRAM: FIXED, TEST: test}, TEST), "a teszt egy jó programot is megbuktat"
    changes = [
        ("a gyerekek díja is 50 Ft", "GYEREK_NAPIDIJ = 20", "GYEREK_NAPIDIJ = 50"),
        ("nincs felső határ", "LEGFELJEBB = 2000", "LEGFELJEBB = 10**9"),
        ("a felső határ 1950 Ft", "LEGFELJEBB = 2000", "LEGFELJEBB = 1950"),
        ("az értesítő nem tud a gyerekekről", "{dij(napok, gyerek)}", "{dij(napok)}"),
    ]
    for name, old, new in changes:
        assert not _passes(folder, {PROGRAM: FIXED.replace(old, new), TEST: test}, TEST), f"a teszt ezt átengedi: {name}"


def check_clean(folder):
    """tiszta munkamappa"""
    _clean(folder)
