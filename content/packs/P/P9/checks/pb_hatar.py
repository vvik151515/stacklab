"""P9 pb-hatar: érthető leállás két várható bajnál."""

# ruff: noqa: F821 - the check runner provides ends_with


def _stops(files, want):
    out, _, left = ends_with(files)
    if not left:
        said = " A mondat megjelent, de a kilépési kód így 0: ehhez SystemExit kell." if want in out else ""
        raise AssertionError(f"{files}: a programnak le kellene állnia ezzel: {want!r}.{said}")
    assert left.strip() == want, f"{files}: {want!r} üzenettel kellene leállnia, ez jött: {left!r}"


def check_missing(solution, stdout):
    """nincs letszam.txt"""
    _stops({}, "Nincs letszam.txt.")


def check_empty(solution, stdout):
    """üres letszam.txt"""
    _stops({"letszam.txt": ""}, "A letszam.txt üres.")


def check_average(solution, stdout):
    """jó adatnál az átlag"""
    for text, want in (("12\n15\n9\n", "Átlag: 12.0"), ("7\n8", "Átlag: 7.5"), ("0\n", "Átlag: 0.0")):
        out, _, left = ends_with({"letszam.txt": text})
        assert not left and out.strip() == want, f"{text!r}: {want!r} kellene, ez jött: {out.strip() or left!r}"


def check_bad_row(solution, stdout):
    """nem szám a sorban: marad a hosszú hibaüzenet"""
    try:
        out, _, left = ends_with({"letszam.txt": "12\nsok\n"})
    except ValueError:
        return
    raise AssertionError(f"ha egy sorban nem szám áll, a mostani viselkedés maradjon (ValueError); most ez jött: {out or left!r}")
