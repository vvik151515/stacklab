"""O7a pj-elozmenyek: két projekt, két külön előzmény."""


def _subjects(folder, where="."):
    return folder.git("-C", where, "log", "--reverse", "--format=%s").split("\n")


def _commits(folder, where="."):
    """Commitonként a módosított fájlok, a legrégebbi elöl."""
    ids = folder.git("-C", where, "log", "--reverse", "--format=%H").split("\n")
    return [folder.git("-C", where, "show", "--name-only", "--format=", i).split("\n") for i in ids]


def _clean(folder, where="."):
    left = folder.git("-C", where, "status", "--short")
    assert not left, "a munkamappa nem tiszta, a git status ezt mutatja:\n" + left


def _repos(folder):
    """A közös mappa azon almappái, amelyek maguk is repók."""
    return sorted(p.name for p in folder.path.iterdir() if (p / ".git").exists())


def check_two(folder):
    """két külön repó, a közös mappa nem az"""
    assert not folder.exists(".git"), "a közös mappában is van .git; a git init a projektek mappájában kell"
    found = _repos(folder)
    assert len(found) >= 2, f"legalább két almappa legyen repó; ezeket találtam: {found}"


def check_commits(folder):
    """mindkettőben legalább három commit, külön és érthető üzenettel"""
    for name in _repos(folder):
        assert folder.git("-C", name, "log", "--format=%H", check=False), f"{name}: még nincs commit"
        subjects = _subjects(folder, name)
        assert len(subjects) >= 3, f"{name}: három commit kell, eddig {len(subjects)} van"
        assert len(set(subjects)) == len(subjects), f"{name}: két commitnak ugyanaz az üzenete"
        for text in subjects:
            assert len(text.split()) >= 2, f"{name}: ebből az üzenetből nem derül ki, mi történt: {text}"


def check_files(folder):
    """követett program, README.md és .gitignore mindkettőben"""
    for name in _repos(folder):
        tracked = folder.git("-C", name, "ls-files").split("\n")
        assert any(n.endswith(".py") for n in tracked), f"{name}: nincs commitolt Python-program"
        for needed in ["README.md", ".gitignore"]:
            assert needed in tracked, f"{name}: a {needed} nincs commitolva"


def check_progress(folder):
    """legalább az egyik program az első commit után is fejlődött"""
    changed = [
        n for n in _repos(folder) if folder.git("-C", n, "log", "--diff-filter=M", "--format=%H", "--", "*.py", check=False)
    ]
    assert changed, "egyik repóban sincs olyan commit, amely egy már követett programot módosít"


def check_clean(folder):
    """tiszta munkamappák"""
    for name in _repos(folder):
        _clean(folder, name)
