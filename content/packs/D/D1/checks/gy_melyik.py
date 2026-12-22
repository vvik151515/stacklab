"""D1 gy-melyik: keresés a PATH mappáin."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"

PLACES = [
    ("sajat", {"git.cmd", "jegyzet.exe"}),
    ("program", {"git.exe", "git.cmd", "node.exe"}),
    ("regi", {"node.exe", "node.cmd", "git.exe"}),
]


def check_first(solution, stdout):
    """indul: az első mappa nyer, azon belül az .exe"""
    for name, want in (("git", "sajat/git.cmd"), ("node", "program/node.exe"), ("jegyzet", "sajat/jegyzet.exe")):
        _eq(solution.indul(PLACES, name), want, f"indul(…, {name!r})")
    _eq(solution.indul(PLACES[1:], "git"), "program/git.exe", "indul(…, 'git') a sajat mappa nélkül")


def check_exact(solution, stdout):
    """indul: ponttal pontosan az a fájl; a nagybetű nem számít"""
    _eq(solution.indul(PLACES, "git.exe"), "program/git.exe", "indul(…, 'git.exe')")
    _eq(solution.indul(PLACES, "NODE.CMD"), "regi/node.cmd", "indul(…, 'NODE.CMD')")


def check_missing(solution, stdout):
    """indul: None, ha sehol nincs"""
    _eq(solution.indul(PLACES, "python"), None, "indul(…, 'python')")
    _eq(solution.indul([], "git"), None, "indul([], 'git')")


def check_hidden(solution, stdout):
    """rejtve: a további találatok, sorrendben"""
    _eq(solution.rejtve(PLACES, "git"), ["program/git.exe", "program/git.cmd", "regi/git.exe"], "rejtve(…, 'git')")
    _eq(solution.rejtve(PLACES, "node"), ["regi/node.exe", "regi/node.cmd"], "rejtve(…, 'node')")
    _eq(solution.rejtve(PLACES, "node.exe"), ["regi/node.exe"], "rejtve(…, 'node.exe')")
    _eq(solution.rejtve(PLACES, "jegyzet"), [], "rejtve(…, 'jegyzet')")
    _eq(solution.rejtve(PLACES, "python"), [], "rejtve(…, 'python')")
