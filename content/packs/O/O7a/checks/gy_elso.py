"""O7a gy-elso: a túra projekt első három commitja."""


def _subjects(folder, where="."):
    return folder.git("-C", where, "log", "--reverse", "--format=%s").split("\n")


def _commits(folder, where="."):
    """Commitonként a módosított fájlok, a legrégebbi elöl."""
    ids = folder.git("-C", where, "log", "--reverse", "--format=%H").split("\n")
    return [folder.git("-C", where, "show", "--name-only", "--format=", i).split("\n") for i in ids]


def _clean(folder, where="."):
    left = folder.git("-C", where, "status", "--short")
    assert not left, "a munkamappa nem tiszta, a git status ezt mutatja:\n" + left


def check_repo(folder):
    """a projekt mappája repó, legalább három committal"""
    folder.need_repo()
    assert folder.git("log", "--format=%H", check=False), "még nincs egyetlen commit sem"
    count = len(_commits(folder))
    assert count >= 3, f"három commit kell, eddig {count} van"


def check_first(folder):
    """az első commitban együtt a program és a leírás"""
    assert {"pakolas.py", "README.md"} <= set(_commits(folder)[0]), "az első commitban a pakolas.py és a README.md is legyen"


def check_ignore(folder):
    """.gitignore: követett, és kihagyja a naplót meg a gyorsítótárat"""
    assert ".gitignore" in folder.git("ls-files").split("\n"), "a .gitignore nincs commitolva"
    for name in ["holnap.log", "__pycache__/pakolas.cpython-312.pyc"]:
        rule = folder.git("check-ignore", "-v", name, check=False)
        assert rule.startswith(".gitignore"), f"a .gitignore ezt a fájlt nem hagyja ki: {name}"


def check_program(folder):
    """egy későbbi commit csak a programot módosítja"""
    assert ["pakolas.py"] in _commits(folder)[1:], "az első commit után legyen egy, amelyben csak a pakolas.py szerepel"
    assert folder.run("pakolas.py").code == 0, "a pakolas.py hibával leáll"


def check_clean(folder):
    """a munkamappa tiszta"""
    _clean(folder)
