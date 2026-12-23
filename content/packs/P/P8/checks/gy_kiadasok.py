"""P8 gy-kiadasok: kategóriánkénti jelentés, külön feldolgozó függvénnyel."""

# ruff: noqa: F821 - the check runner provides with_files


def _text(after, name):
    """A fájl tartalma a futás után; a sorvége jel fajtája nem számít."""
    assert name in after, f"nem készült el ez a fájl: {name}; ezek vannak: {sorted(after)}"
    return after[name].replace("\r\n", "\n")


GIVEN = "d;könyv;300\n\nd;busz;90\nd;könyv;2;5\nd;könyv;45\nd;busz;-3\n"


def check_function(solution, stdout):
    """feldolgoz: listával, fájl nélkül"""
    for rows, want in (
        ([], ({}, [])),
        (["d;a;1\n", "d;b;5\n", "d;a;2"], ({"a": 3, "b": 5}, [])),
        (["\n", "x\n", "d;a;egy\n", "  \n", "d;a;7\n"], ({"a": 7}, [2, 3])),
    ):
        got = solution.feldolgoz(rows)
        assert got == want, f"feldolgoz({rows}) értéke {want} kellene, de {got} lett"


def check_report(solution, stdout):
    """jelentes.txt: rendezve, összeggel, minden futáskor újra"""
    _, after = with_files({"marcius.txt": GIVEN, "jelentes.txt": "tegnapi: 1 Ft\n"})
    got = _text(after, "jelentes.txt").splitlines()
    want = ["busz: 90 Ft", "könyv: 345 Ft", "Összesen: 435 Ft"]
    assert got == want, f"{want} kellene, ez lett: {got}"


def check_screen(solution, stdout):
    """a képernyőn a hibás sorok"""
    out, _ = with_files({"marcius.txt": GIVEN})
    assert out.strip() == "Hibás sorok: [4, 6]", f"'Hibás sorok: [4, 6]' kellene, ez jött: {out.strip()!r}"
    out, _ = with_files({"marcius.txt": "d;a;1\n"})
    assert out.strip() == "Minden sor rendben", f"hibátlan fájlnál 'Minden sor rendben' kellene, ez jött: {out.strip()!r}"


def check_source(solution, stdout):
    """a marcius.txt nem változik"""
    assert with_files({"marcius.txt": GIVEN})[1]["marcius.txt"] == GIVEN, "az eredeti adat megváltozott"
