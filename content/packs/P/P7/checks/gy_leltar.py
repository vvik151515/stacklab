"""P7 gy-leltar: külön rekord minden gépnek, és valódi számlálás."""

ROWS = [("web01", "web", 73), ("web02", "web", 41), ("db01", "adatbázis", 91)]


def check_records(solution, stdout):
    """leltar: minden gép a saját adatával"""
    want = {n: {"szerep": r, "lemez": d} for n, r, d in ROWS}
    got = solution.leltar(ROWS)
    assert got == want, f"leltar(...) értéke {want} kellene, de ez lett: {got}"


def check_separate(solution, stdout):
    """leltar: egy gép módosítása nem hat a többire"""
    got = solution.leltar(ROWS)
    got["web01"]["lemez"] = 5
    assert got["web02"]["lemez"] == 41, "a web01 módosítása a web02 adatát is átírta: közös a belső szótár"


def check_counts(solution, stdout):
    """szerepek: hány gép tartozik egy szerepkörhöz"""
    machines = {n: {"szerep": r, "lemez": d} for n, r, d in [*ROWS, ("web03", "web", 1)]}
    got = solution.szerepek(machines)
    assert got == {"web": 3, "adatbázis": 1}, f"három web és egy adatbázis kellene, de ez lett: {got}"
    assert solution.szerepek({}) == {}, "üres leltárra üres szótár az eredmény"
