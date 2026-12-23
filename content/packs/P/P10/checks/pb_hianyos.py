"""P10 pb-hianyos: hiányos és nem számos sorok egy CSV-ben."""

# ruff: noqa: F821 - the check runner provides ends_with

HEAD = "lakas,ora,allas\n"


def _case(rows, want):
    out, _, left = ends_with({"meroallas.csv": HEAD + "".join(row + "\n" for row in rows)})
    assert not left, f"{rows}: a program itt nem állhatna le, mégis ezzel ért véget: {left!r}"
    got = [line.strip() for line in out.splitlines() if line.strip()]
    assert got == want, f"{rows}: {want} kellene, ez jött: {got}"


def check_given(solution, stdout):
    """a mellékelt fájl"""
    _case(["A1,víz,430", "A2,víz", 'B1,"víz, hideg",800', "B2,víz,nem olvasható"], ["Hibás sor: 3", "Hibás sor: 5", "Összesen: 1230"])


def check_length(solution, stdout):
    """rövidebb és hosszabb sor"""
    _case(["A1", "A2,víz,5,új", "A3,víz,7"], ["Hibás sor: 2", "Hibás sor: 3", "Összesen: 7"])


def check_number(solution, stdout):
    """üres és tört állás"""
    _case(["A1,víz,", "A2,víz,12.5", "A3,víz,0"], ["Hibás sor: 2", "Hibás sor: 3", "Összesen: 0"])


def check_all_good(solution, stdout):
    """nincs hibás sor, illetve nincs egyetlen sor sem"""
    _case(["A1,víz,1", "A2,víz,2"], ["Összesen: 3"])
    _case([], ["Összesen: 0"])
