"""O7a gy-szetvalogat: egy délután munkája rendes commitokban."""


def _subjects(folder, where="."):
    return folder.git("-C", where, "log", "--reverse", "--format=%s").split("\n")


def _commits(folder, where="."):
    """Commitonként a módosított fájlok, a legrégebbi elöl."""
    ids = folder.git("-C", where, "log", "--reverse", "--format=%H").split("\n")
    return [folder.git("-C", where, "show", "--name-only", "--format=", i).split("\n") for i in ids]


def _clean(folder, where="."):
    left = folder.git("-C", where, "status", "--short")
    assert not left, "a munkamappa nem tiszta, a git status ezt mutatja:\n" + left


def check_history(folder):
    """a kiinduló commit megvan, és utána új commitok következnek"""
    folder.need_repo()
    subjects = _subjects(folder)
    assert subjects[0] == "Kiszámolja a végösszeget", "az eredeti első commit eltűnt; abból a mappából indulj, amelyet a gomb készít"
    assert len(subjects) >= 3, "a javítás és a leírás két külön commit legyen"


def check_separate(folder):
    """a program és a leírás módosítása külön commitban"""
    later = _commits(folder)[1:]
    assert "2190" in folder.git("show", "HEAD:etlap.py"), "a gulyás kijavított ára (2190) nincs az utolsó commitban"
    assert "Új étel" in folder.git("show", "HEAD:README.md"), "a leírás új mondata nincs az utolsó commitban"
    for names in later:
        assert not {"etlap.py", "README.md"} <= set(names), "van olyan commit, amely a programot és a leírást is módosítja"


def check_secret(folder):
    """napló és jelszó: egyik commitban sincs, a lemezen megvan"""
    for names in _commits(folder):
        bad = [n for n in names if n.endswith(".log") or n == "jelszo.txt"]
        assert not bad, f"ez a fájl bekerült az előzményekbe: {bad[0]}"
    for name in ["jelszo.txt", "futas.log"]:
        assert folder.exists(name), f"a(z) {name} eltűnt a lemezről; elég, ha a Git nem látja"


def check_ignore(folder):
    """a .gitignore a következő fejlesztőnél is kihagyja őket"""
    assert ".gitignore" in folder.git("ls-files").split("\n"), "a .gitignore nincs commitolva"
    for name in ["jelszo.txt", "holnapi.log"]:
        rule = folder.git("check-ignore", "-v", name, check=False)
        assert rule.startswith(".gitignore"), f"a .gitignore ezt a fájlt nem hagyja ki: {name}"


def check_messages(folder):
    """érthető, egymástól különböző üzenetek"""
    subjects = _subjects(folder)
    for text in subjects:
        assert len(text.split()) >= 2, f"ebből az üzenetből nem derül ki, mi történt: {text}"
    assert len(set(subjects)) == len(subjects), "két commitnak ugyanaz az üzenete"


def check_clean(folder):
    """a munkamappa tiszta"""
    _clean(folder)
