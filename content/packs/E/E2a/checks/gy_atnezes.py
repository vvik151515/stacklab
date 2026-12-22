"""E2a gy-atnezes: egy kapott függvény átnézése a kérés alapján."""

GIVEN = """def osszevon(foglalasok):
    foglalasok.sort()
    eredmeny = []
    for kezdet, veg in foglalasok:
        if eredmeny and kezdet < eredmeny[-1][1]:
            eredmeny[-1] = (eredmeny[-1][0], veg)
        else:
            eredmeny.append((kezdet, veg))
    return eredmeny
"""
FIXED = """def osszevon(foglalasok):
    eredmeny = []
    for kezdet, veg in sorted(foglalasok):
        if eredmeny and kezdet <= eredmeny[-1][1]:
            eredmeny[-1] = (eredmeny[-1][0], max(veg, eredmeny[-1][1]))
        else:
            eredmeny.append((kezdet, veg))
    return eredmeny
"""


def _sections(text):
    """A jegyzet részei: cím kisbetűvel -> a nem üres sorai."""
    out, title = {}, ""
    for line in text.split("\n"):
        if line.startswith("#"):
            title = line.strip("# ").lower()
            out.setdefault(title, [])
        elif line.strip():
            out.setdefault(title, []).append(line.strip())
    return out


def _check_notes(text, titles):
    parts = _sections(text)
    for title in titles:
        assert parts.get(title.lower()), f"az atnezes.md fájlban nincs kitöltött {title!r} rész (a címe egy # jellel kezdődő sor)"
    decision = " ".join(parts["döntés"]).lower()
    assert any(word in decision for word in ["elfogadom", "javítom", "elvetem"]), "a Döntés részben nincs ott, hogy elfogadom, javítom vagy elvetem"
    assert len(decision.split()) >= 5, "a Döntés mellé írd oda az indokot is"
    return parts


def _last(run):
    return (run.err.strip().split("\n") or [""])[-1]


def _with(folder, code, program):
    mine = folder.read("foglalas.py")
    folder.write("foglalas.py", code)
    run = folder.run(program)
    folder.write("foglalas.py", mine)
    return run


def check_program(folder):
    """a javított függvény a kérés szerint működik"""
    rows = [
        ([], "[]"),
        ([(9, 10)], "[(9, 10)]"),
        ([(9, 10), (10, 11)], "[(9, 11)]"),
        ([(9, 14), (10, 11)], "[(9, 14)]"),
        ([(16, 18), (9, 11), (10, 12)], "[(9, 12), (16, 18)]"),
        ([(9, 14), (10, 11), (13, 15), (17, 18)], "[(9, 15), (17, 18)]"),
        ([(9, 10), (11, 12)], "[(9, 10), (11, 12)]"),
    ]
    for days, want in rows:
        code = f"from foglalas import osszevon\nlista = {days!r}\nprint(osszevon(lista))\nprint(lista == {days!r})"
        folder.write("proba_stacklab.py", code)
        run = folder.run("proba_stacklab.py")
        folder.remove("proba_stacklab.py")
        assert run.code == 0, "a foglalas.py hibával leáll: " + _last(run)
        got, same = run.out.strip().split("\n")[-2:]
        assert got == want, f"osszevon({days}): {want} kellene, de {got} lett"
        assert same == "True", f"osszevon({days}) megváltoztatta a kapott listát"


def check_test(folder):
    """a teszt a jó függvényen lefut, a kapotton elbukik"""
    run = folder.run("teszt_foglalas.py")
    assert run.code == 0, "a teszt a te függvényeden elbukik: " + _last(run)
    run = _with(folder, FIXED, "teszt_foglalas.py")
    assert run.code == 0, "a teszt egy jó függvényt is megbuktat: " + _last(run)
    assert _with(folder, GIVEN, "teszt_foglalas.py").code != 0, "a teszt a kapott, hibás függvényt átengedi"


def check_test_details(folder):
    """a teszt minden követelményt külön is figyel"""
    changes = [
        ("a tartalmazott foglalás megrövidíti a nagyobbat", "max(veg, eredmeny[-1][1])", "veg"),
        ("az egymásba érőket nem vonja össze", "kezdet <= ", "kezdet < "),
        ("nem rendezi a bemenetet", "sorted(foglalasok)", "foglalasok"),
        ("átrendezi a kapott listát", "    eredmeny = []\n", "    foglalasok.sort()\n    eredmeny = []\n"),
        ("a különálló foglalásokat is összevonja", "kezdet <= eredmeny[-1][1]", "kezdet <= eredmeny[-1][1] + 1"),
    ]
    for name, old, new in changes:
        run = _with(folder, FIXED.replace(old, new), "teszt_foglalas.py")
        assert run.code != 0, f"a teszt átenged egy ilyen változatot: {name}"


def check_notes(folder):
    """atnezes.md: Kérés, Ellenpélda, Döntés"""
    parts = _check_notes(folder.read("atnezes.md"), ["Kérés", "Ellenpélda", "Döntés"])
    assert any(c.isdecimal() for c in " ".join(parts["ellenpélda"])), "az Ellenpélda részbe írj konkrét bemenetet, kapott és várt értékkel"
