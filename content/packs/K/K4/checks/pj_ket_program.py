"""K4 pj-ket-program: a szakasz záró projektje két külön repóban."""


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


def _repos(folder):
    """A közös mappa azon almappái, amelyek maguk is repók, és van bennük commit."""
    names = sorted(p.name for p in folder.path.iterdir() if (p / ".git").exists())
    return [n for n in names if folder.git("-C", n, "log", "--format=%H", check=False)]


def _tests(names):
    return [n for n in names if n.split("/")[-1].startswith("teszt_") and n.endswith(".py")]


def _state(folder, where, commit):
    """Minden Python- és szöveges fájl egy commit állapotában."""
    names = folder.git("-C", where, "ls-tree", "-r", "--name-only", commit).split("\n")
    return {n: folder.git("-C", where, "show", f"{commit}:{n}") for n in names if n.endswith((".py", ".txt", ".csv", ".json"))}


def _failures(folder, state):
    """Az elbukó tesztek hibaüzeneteinek utolsó sora; a fájlok egy külön próbamappába kerülnek."""
    for name, text in state.items():
        folder.write(f"proba_stacklab/{name}", text)
    runs = [folder.run(n.split("/")[-1], cwd="/".join(["proba_stacklab", *n.split("/")[:-1]])) for n in _tests(state)]
    for name in state:
        folder.remove(f"proba_stacklab/{name}")
    return [_last(run) for run in runs if run.code]


def _not_started(error):
    """A teszt olyan nevet keres, amely a régi programban még nincs meg: így nem jut el a hibáig."""
    return error.startswith(("ImportError", "ModuleNotFoundError")) or ("module '" in error and "has no attribute" in error)


def _marked(folder, word):
    """(repó, commit, üzenet, fájlok, a megelőző commit) az így kezdődő üzenetekhez"""
    out = []
    for repo in _repos(folder):
        before = None
        for commit, subject, files in _commits(folder, repo):
            if subject.lower().startswith(word):
                out.append((repo, commit, subject, files, before))
            before = commit
    return out


def _starts(folder, repo, command):
    """A README parancsa elindul. Billentyűzet nincs, ezért az első kérdésnél (EOFError) vagy várakozásnál megállhat."""
    try:
        run = folder.run(*command, cwd=repo)
    except AssertionError as exc:
        if "másodperc" in str(exc):
            return
        raise
    error = _last(run)
    ok = run.code == 0 or error.startswith("EOFError") or "Traceback" not in run.err
    assert ok, f"{repo}: a README szerint indítva a program hibával leáll: python {' '.join(command)}: {error}"


def check_two(folder):
    """két külön repó, tiszta munkamappával"""
    found = _repos(folder)
    assert len(found) >= 2, f"legalább két almappa legyen repó, commitokkal; ezeket találtam: {found}"
    for repo in found:
        _clean(folder, repo)


def check_readme(folder):
    """a README parancsai működnek: a program elindul, a teszt lefut"""
    for repo in _repos(folder):
        assert folder.exists(f"{repo}/README.md"), f"{repo}: nincs README.md"
        lines = [line.strip().strip("`").split() for line in folder.read(f"{repo}/README.md").split("\n")]
        programs = [words[1] for words in lines if len(words) >= 2 and words[0] == "python"]
        for name in programs:
            assert folder.exists(f"{repo}/{name}"), f"{repo}: a README nem létező programot indít: {name}"
        tests = _tests(programs)
        assert len(tests) < len(programs), f"{repo}: a README-ben nincs külön sorban a program indítása (python …)"
        assert tests, f"{repo}: a README-ben nincs külön sorban a teszt futtatása (python teszt_….py)"
        for name in tests:
            run = folder.run(name, cwd=repo)
            assert run.code == 0, f"{repo}/{name} elbukik: {_last(run)}"
        for words in lines:
            if len(words) >= 2 and words[0] == "python" and not _tests([words[1]]):
                _starts(folder, repo, words[1:])


def check_refactoring(folder):
    """Átalakítás: a program változik, a teszt nem, és lefut"""
    found = _marked(folder, "átalakítás")
    assert found, "egyik repóban sincs Átalakítás kezdetű commit"
    problems = []
    for repo, commit, subject, files, _ in found:
        code = [n for n in files if n.endswith(".py")]
        state = _state(folder, repo, commit)
        if not code or _tests(files):
            problems.append(f"{repo}, {subject}: Python-programnak változnia kell benne, tesztnek nem")
        elif not _tests(state):
            problems.append(f"{repo}, {subject}: ekkor még nem volt teszt, tehát semmi nem mutatja, hogy ugyanaz maradt")
        elif _failures(folder, state):
            problems.append(f"{repo}, {subject}: ebben az állapotban a teszt elbukik")
        else:
            return
    raise AssertionError(problems[0])


def check_fix(folder):
    """Javítás: a teszt az előző programmal elbukik, az újjal lefut"""
    found = _marked(folder, "javítás")
    assert found, "egyik repóban sincs Javítás kezdetű commit"
    problems = []
    for repo, commit, subject, files, before in found:
        tests = _tests(files)
        code = [n for n in files if n.endswith(".py") and n not in tests]
        if not tests or not code or before is None:
            problems.append(f"{repo}, {subject}: a programnak és a tesztnek is benne kell lennie")
            continue
        new, old = _state(folder, repo, commit), _state(folder, repo, before)
        mixed = {**new, **{n: old[n] for n in code if n in old}}
        if _failures(folder, new):
            problems.append(f"{repo}, {subject}: a teszt a javítás után is elbukik")
            continue
        errors = _failures(folder, mixed)
        if not errors:
            problems.append(f"{repo}, {subject}: a teszt az előző programmal is lefut, tehát nem ezt a hibát fogja meg")
        elif all(_not_started(e) for e in errors):
            problems.append(
                f"{repo}, {subject}: a teszt az előző programmal el sem jut a hibáig, mert olyan nevet keres, amely ott még "
                f"nincs meg ({errors[0]}). Az új függvényt előbb egy Átalakítás commit vezesse be, és utána jöjjön a javítás"
            )
        else:
            shown = next(e for e in errors if not _not_started(e))
            return (
                f"{repo}, {subject}: az előző programmal így bukott el a teszt: {shown}. Valóban ez az a hiba, amelyet "
                "javítottál? Ezt a gép nem tudja eldönteni, csak te."
            )
    raise AssertionError(problems[0])
