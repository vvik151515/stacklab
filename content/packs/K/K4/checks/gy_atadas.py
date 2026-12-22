"""K4 gy-atadas: mi hiányzik egy átadandó mappából."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


NO_README, NO_TEST = "nincs README.md", "nincs teszt"
NO_START, NO_TEST_LINE = "a README nem írja le az indítást", "a README nem írja le a tesztet"


def check_example(solution, stdout):
    """a minta: elírt tesztnév"""
    files = {"README.md": "# L\n\n    python program.py\n    python teszt_x.py\n", "program.py": "", "teszt_y.py": ""}
    _eq(solution.hianyok(files), ["nincs ilyen program: teszt_x.py", NO_TEST_LINE], "az érték")


def check_good(solution, stdout):
    """hibátlan mappa"""
    files = {"README.md": "x\npython a.py --napok 3\n  python teszt_a.py", "a.py": "", "teszt_a.py": ""}
    _eq(solution.hianyok(files), [], "az érték")


def check_missing_files(solution, stdout):
    """README és teszt nélkül"""
    _eq(solution.hianyok({}), [NO_README, NO_TEST], "üres mappánál az érték")
    _eq(solution.hianyok({"teszt_a.py": ""}), [NO_README], "README nélkül az érték")
    _eq(solution.hianyok({"README.md": "python a.py", "a.py": ""}), [NO_TEST], "teszt nélkül az érték")
    _eq(solution.hianyok({"README.md": "", "teszt_jegyzet.txt": "", "a_teszt_b.py": ""}), [NO_TEST, NO_START], "az érték")


def check_commands(solution, stdout):
    """csak a python kezdetű sor parancs"""
    files = {"README.md": "Futtasd: python a.py\npythonnal\npython\n", "a.py": "", "teszt_a.py": ""}
    _eq(solution.hianyok(files), [NO_START, NO_TEST_LINE], "az érték")


def check_order(solution, stdout):
    """hiányzó programok a README sorrendjében; csak a teszt van leírva"""
    text = "python z.py\npython b.py\npython teszt_a.py"
    want = ["nincs ilyen program: z.py", "nincs ilyen program: b.py", NO_START]
    _eq(solution.hianyok({"README.md": text, "teszt_a.py": "", "a.py": ""}), want, "az érték")
