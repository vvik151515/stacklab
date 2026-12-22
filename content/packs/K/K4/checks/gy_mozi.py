"""K4 gy-mozi: két hiba, két bizonyított javítás."""

PROGRAM, TEST = "jegyek.py", "teszt_jegyek.py"
FIXED = '''"""Mozijegyek ára."""

ARAK = {"felnőtt": 2400, "diák": 1800, "nyugdíjas": 1500}


def osszesen(jegyek):
    """Öt vagy több jegynél a legolcsóbb ingyen van."""
    arak = sorted(ARAK[jegy] for jegy in jegyek)
    if len(arak) >= 5:
        arak = arak[1:]
    return sum(arak)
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


def _fixes(folder):
    """(üzenet, a szülő programja, az új program, a teszt) minden Javítás kezdetű commithoz"""
    out, before = [], None
    for commit, subject, files in _commits(folder):
        if subject.lower().startswith("javítás"):
            out.append((subject, files, before, _at(folder, commit, PROGRAM), _at(folder, commit, TEST)))
        before = _at(folder, commit, PROGRAM)
    return out


def check_program(folder):
    """a két bejelentés és más társaságok"""
    folder.need_repo()
    rows = [(["diák"] * 5, 7200), (["felnőtt"] * 5 + ["nyugdíjas"], 12000), (["diák"] * 4, 7200), ([], 0)]
    rows += [(["nyugdíjas", "felnőtt", "diák", "diák", "felnőtt"], 8400), (["felnőtt"] * 10, 21600)]
    code = "from jegyek import osszesen\n" + "\n".join(f"print(osszesen({jegyek!r}))" for jegyek, _ in rows)
    folder.write("proba_stacklab.py", code)
    run = folder.run("proba_stacklab.py")
    folder.remove("proba_stacklab.py")
    assert run.code == 0, "a jegyek.py hibával leáll: " + _last(run)
    for (jegyek, want), got in zip(rows, run.out.strip().split("\n")):
        assert str(want) == got, f"{jegyek}: {want} kellene, de {got} lett"


def check_two_fixes(folder):
    """két Javítás commit, mindkettőben program és teszt"""
    fixes = _fixes(folder)
    assert len(fixes) >= 2, f"két Javítás kezdetű commit kell, eddig {len(fixes)} van"
    for subject, files, _, _, _ in fixes:
        assert PROGRAM in files and TEST in files, f"ebben a commitban a {PROGRAM} és a {TEST} is legyen benne: {subject}"


def check_proof(folder):
    """mindkét új teszt az előző programmal elbukik, a javítottal lefut"""
    for subject, _, before, after, test in _fixes(folder):
        assert _passes(folder, {PROGRAM: after, TEST: test}, TEST), f"a teszt a javítás után is elbukik: {subject}"
        assert not _passes(folder, {PROGRAM: before, TEST: test}, TEST), f"a teszt az előző programmal is lefut: {subject}"


def check_final_test(folder):
    """a végső teszt mindkét hibát megfogja"""
    test = folder.read(TEST)
    assert _passes(folder, {PROGRAM: FIXED, TEST: test}, TEST), "a teszt egy jó programot is megbuktat"
    for name, old, new in [("az öt jegy határa", ">= 5", "> 5"), ("a legdrágább marad ki", "[1:]", "[:-1]")]:
        assert not _passes(folder, {PROGRAM: FIXED.replace(old, new), TEST: test}, TEST), f"a végső teszt ezt a hibát átengedi: {name}"


def check_clean(folder):
    """tiszta munkamappa"""
    _clean(folder)
