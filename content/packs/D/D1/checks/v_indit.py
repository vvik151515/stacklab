"""D1 v-indit: szimulált terminál."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"

FILES = {"haz/konyha/recept.py", "haz/konyha/regi/recept.py", "haz/lista.py"}


def _run(solution, where, *lines):
    return solution.terminal(FILES, where, list(lines))


def check_move(solution, stdout):
    """cd és pwd: a siker csendes, a hely megváltozik"""
    _eq(_run(solution, "haz", "cd konyha", "pwd", "cd regi/../..", "pwd"), ["haz/konyha", "haz"], "cd konyha, pwd, cd regi/../.., pwd")


def check_no_folder(solution, stdout):
    """cd: nem létező mappánál marad, ahol volt"""
    _eq(_run(solution, "haz", "cd kert", "pwd"), ["nincs ilyen mappa: haz/kert", "haz"], "cd kert, pwd")
    _eq(_run(solution, "haz", "cd kony"), ["nincs ilyen mappa: haz/kony"], "cd kony (csak konyha van)")
    _eq(_run(solution, "haz", "cd lista.py"), ["nincs ilyen mappa: haz/lista.py"], "cd lista.py (ez fájl)")


def check_start(solution, stdout):
    """python: a fájl teljes helye, vagy ahol kereste"""
    _eq(_run(solution, "haz", "python konyha/recept.py"), ["fut: haz/konyha/recept.py"], "python konyha/recept.py")
    _eq(_run(solution, "haz/konyha", "python ../lista.py", "python lista.py"), ["fut: haz/lista.py", "nincs ilyen fájl: haz/konyha/lista.py"], "python ../lista.py, python lista.py")
    _eq(_run(solution, "haz", "cd konyha/regi", "python ./recept.py"), ["fut: haz/konyha/regi/recept.py"], "cd konyha/regi, python ./recept.py")
    _eq(_run(solution, "haz", "python konyha"), ["nincs ilyen fájl: haz/konyha"], "python konyha (ez mappa)")


def check_unknown(solution, stdout):
    """ismeretlen parancs, és üres sorozat"""
    _eq(_run(solution, "haz", "pyton lista.py", "pwd"), ["ismeretlen parancs: pyton", "haz"], "pyton lista.py, pwd")
    _eq(_run(solution, "haz"), [], "parancsok nélkül")
