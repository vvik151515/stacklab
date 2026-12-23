"""K4 gy-forditas: több leírás ellenőrzése, a hiba helyével."""


def _eq(solution, files, want, what):
    got = solution.hianyok(files)
    assert got == want, f"{what}: {want!r} kellene, de {got!r} lett"


START, TEST = "a README nem írja le az indítást", "a README nem írja le a tesztet"


def check_one(solution, stdout):
    """egyetlen leírás, a fájl nevével"""
    good = {"README.md": "x\npython a.py --napok 3\n  python teszt_a.py", "a.py": "", "teszt_a.py": ""}
    _eq(solution, good, [], "hibátlan mappa")
    files = {"README.md": "python z.py\npython b.py\npython teszt_a.py", "teszt_a.py": "", "a.py": ""}
    want = ["README.md: nincs ilyen program: z.py", "README.md: nincs ilyen program: b.py", f"README.md: {START}"]
    _eq(solution, files, want, "hiányzó programok a leírás sorrendjében")
    files = {"README.md": "Futtasd: python a.py\npythonnal\npython\n", "a.py": "", "teszt_a.py": ""}
    _eq(solution, files, [f"README.md: {START}", f"README.md: {TEST}"], "egyetlen parancs sincs")


def check_folder(solution, stdout):
    """ami az egész mappára vonatkozik"""
    _eq(solution, {}, ["nincs README.md", "nincs teszt"], "üres mappa")
    _eq(solution, {"teszt_a.py": ""}, ["nincs README.md"], "leírás nélkül")
    _eq(solution, {"README.md": "python a.py", "a.py": ""}, ["nincs teszt"], "teszt nélkül")
    files = {"README.md": "python a.py", "a.py": "", "teszt_a.txt": "", "a_teszt_b.py": ""}
    _eq(solution, files, ["nincs teszt"], "a teszt neve teszt_ kezdetű és .py végű")


def check_more(solution, stdout):
    """több leírás, ábécérendben"""
    files = {
        "README.md": "python a.py\n",
        "README.en.md": "python indit.py\npython teszt_a.py",
        "README.de.md": "python a.py\npython teszt_a.py",
        "a.py": "",
        "teszt_a.py": "",
    }
    want = ["README.en.md: nincs ilyen program: indit.py", f"README.en.md: {START}", f"README.md: {TEST}"]
    _eq(solution, files, want, "három leírás")


def check_other_only(solution, stdout):
    """README.md nélkül, de más nyelvű leírással"""
    files = {"README.en.md": "python teszt_a.py", "a.py": "", "teszt_a.py": ""}
    _eq(solution, files, ["nincs README.md", f"README.en.md: {START}"], "csak angol leírás")


def check_not_readme(solution, stdout):
    """ami nem leírás, az kimarad"""
    files = {"README.md": "python a.py", "README.txt": "python x.py", "REGI_README.md": "python y.py", "a.py": ""}
    _eq(solution, files, ["nincs teszt"], "a README.txt és a REGI_README.md nem leírás")
