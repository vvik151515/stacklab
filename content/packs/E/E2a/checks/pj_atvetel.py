"""E2a pj-atvetel: egy átvett megoldás jegyzete és tesztje a saját projektben."""

import ast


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


def _notes(folder):
    names = [n for n in folder.files() if n.split("/")[-1].lower() == "atnezes.md"]
    assert names, "nincs atnezes.md a mappában"
    return folder.read(names[0])


def _tests(folder):
    names = [n for n in folder.files() if n.split("/")[-1].startswith("teszt_") and n.endswith(".py")]
    assert names, "nincs teszt_ kezdetű Python-fájl a mappában"
    return names


def _run(folder, name):
    where, _, program = name.rpartition("/")
    return folder.run(program, cwd=where or ".")


def _asserts_done(folder, name):
    """Hány assert vizsgálat történik meg futás közben."""

    class Count(ast.NodeTransformer):
        def visit_Assert(self, node):
            return [ast.parse("print('#assert')").body[0], node]

    mine = folder.read(name)
    folder.write(name, ast.unparse(ast.fix_missing_locations(Count().visit(ast.parse(mine)))))
    run = _run(folder, name)
    folder.write(name, mine)
    return run.out.count("#assert")


def check_notes(folder):
    """atnezes.md: Kérés legalább három sorral, Forrás, Ellenpélda, Döntés indokkal"""
    parts = _check_notes(_notes(folder), ["Kérés", "Forrás", "Ellenpélda", "Döntés"])
    assert len(parts["kérés"]) >= 3, "a Kérés részben legalább három követelmény kell, külön sorokban"


def check_tests(folder):
    """a tesztek lefutnak, és van bennük legalább három vizsgálat"""
    most = 0
    for name in _tests(folder):
        run = _run(folder, name)
        assert run.code == 0, f"{name} elbukik: {_last(run)}"
        most = max(most, _asserts_done(folder, name))
    assert most >= 3, f"a legalaposabb teszt is csak {most} assert vizsgálatot végez futás közben; legalább három kell"
