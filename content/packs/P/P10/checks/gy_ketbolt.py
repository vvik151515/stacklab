"""P10 gy-ketbolt: két forrás árai, hol olcsóbb."""

import json

# ruff: noqa: F821 - the check runner provides ends_with


def _case(a, b, want, bom=True):
    rows = "".join(f'"{nev}";{ar}\n' for nev, ar in a)
    files = {
        "a_bolt.csv": ("\ufeff" if bom else "") + "termek;ar\n" + rows,
        "b_bolt.json": json.dumps({"bolt": "B", "aruk": [{"nev": nev, "ar": ar} for nev, ar in b]}, ensure_ascii=False),
    }
    out, _, left = ends_with(files)
    assert not left, f"a program itt nem állhatna le, mégis ezzel ért véget: {left!r}"
    got = [line.strip() for line in out.splitlines() if line.strip()]
    assert got == want, f"A: {a}, B: {b}; {want} kellene, ez jött: {got}"


def check_given(solution, stdout):
    """a mellékelt fájlok"""
    a = [("Csavar", "3,25"), ("kábel", "12,5"), ("zár; lakat", "2400")]
    b = [("kábel", 12.5), ("csavar", 2.9), ("anya", 1.1)]
    _case(a, b, ["csavar: B, 2.90 Ft", "kábel: mindegy, 12.50 Ft", "Csak egy helyen: anya, zár; lakat"])


def check_cheaper(solution, stdout):
    """az A bolt olcsóbb, egész és tört ár vegyesen; BOM nélkül is"""
    a = [("izzó", "890"), ("Elem", "1000,5")]
    b = [("ELEM", 1000.75), ("Izzó", 1200)]
    _case(a, b, ["elem: A, 1000.50 Ft", "izzó: A, 890.00 Ft"])
    _case(a, b, ["elem: A, 1000.50 Ft", "izzó: A, 890.00 Ft"], bom=False)


def check_apart(solution, stdout):
    """nincs közös termék, illetve az egyik lista üres"""
    _case([("c", "1"), ("a", "2")], [("b", 3)], ["Csak egy helyen: a, b, c"])
    _case([], [("b", 3)], ["Csak egy helyen: b"])
    _case([], [], [])
