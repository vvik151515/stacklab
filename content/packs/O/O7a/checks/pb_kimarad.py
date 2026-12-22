"""O7a pb-kimarad: mi nem kerül a következő commitba."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_example(solution, stdout):
    """a minta"""
    _eq(solution.kimarad({"a.py": "új", "b.py": "x", "c.py": "y"}, {"a.py": "régi", "b.py": "x"}), ["a.py", "c.py"], "a minta")


def check_edges(solution, stdout):
    """minden előkészítve, semmi előkészítve, üres mappa"""
    _eq(solution.kimarad({"a": "1", "b": "2"}, {"b": "2", "a": "1"}), [], "minden előkészítve: az érték")
    _eq(solution.kimarad({"b": "2", "a": "1"}, {}), ["a", "b"], "semmi előkészítve: az érték")
    _eq(solution.kimarad({}, {"a": "1"}), [], "üres munkamappa: az érték")


def check_empty_file(solution, stdout):
    """az üres fájl is fájl"""
    _eq(solution.kimarad({"ures.txt": ""}, {}), ["ures.txt"], "üres, nem előkészített fájl: az érték")
