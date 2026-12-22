"""O7a gy-visszavon: egy régi hibás commit visszavonása."""


def _subjects(folder, where="."):
    return folder.git("-C", where, "log", "--reverse", "--format=%s").split("\n")


def _commits(folder, where="."):
    """Commitonként a módosított fájlok, a legrégebbi elöl."""
    ids = folder.git("-C", where, "log", "--reverse", "--format=%H").split("\n")
    return [folder.git("-C", where, "show", "--name-only", "--format=", i).split("\n") for i in ids]


def _clean(folder, where="."):
    left = folder.git("-C", where, "status", "--short")
    assert not left, "a munkamappa nem tiszta, a git status ezt mutatja:\n" + left

OLD = [
    "Kiszámolja a végösszeget",
    "Tea az étlapra",
    "Leírja, hogyan kell új ételt felvenni",
    "Szebb behúzás",
    "A rendelés külön változóban",
    "Leírja a szervizdíjat",
]


def check_result(folder):
    """a végösszeg 2980 Ft"""
    run = folder.run("etlap.py")
    assert run.code == 0, "az etlap.py hibával leáll: " + (run.err.strip().split("\n") or [""])[-1]
    assert "2980" in run.out, f"a program ezt írja ki: {run.out.strip()}"
    assert "SZERVIZ = 200" in folder.read("etlap.py"), "a hiba oka a szervizdíj; azt állítsd vissza, ne mást igazíts hozzá"


def check_later(folder):
    """a többi változás megmaradt"""
    program = folder.read("etlap.py")
    assert '"tea": 450' in program, "a tea eltűnt az étlapról"
    assert "RENDELES = " in program, "a külön változóba tett rendelés eltűnt"
    assert "Új étel" in folder.read("README.md"), "a leírás egyik mondata eltűnt"
    assert "szervizdíj" in folder.read("README.md"), "a leírás egyik mondata eltűnt"


def check_history(folder):
    """az előzmények: minden régi commit megvan, és van utánuk új"""
    folder.need_repo()
    subjects = _subjects(folder)
    assert subjects[: len(OLD)] == OLD, "a régi commitok közül valamelyik eltűnt vagy megváltozott"
    assert len(subjects) > len(OLD), "a javítás nincs commitolva"


def check_clean(folder):
    """a munkamappa tiszta"""
    _clean(folder)
