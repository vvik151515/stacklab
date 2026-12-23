"""P4 gy-osszeg: lemezek összesítése üres sorig."""

import contextlib
import io
import sys

STDIN = "500\n600\nabc\n250\n\n"


def _rerun(solution, text):
    with open(solution.__file__, encoding="utf-8") as f:
        source = f.read()
    names = {}
    old = sys.stdin
    sys.stdin = io.StringIO(text)
    try:
        with contextlib.redirect_stdout(io.StringIO()) as out:
            exec(compile(source, "solution.py", "exec"), names)
    finally:
        sys.stdin = old
    return names, out.getvalue()


def check_totals(solution, stdout):
    """500, 600, abc, 250: 3 lemez, 1350 GB, legnagyobb 600"""
    darab_osszeg = (solution.darab, solution.osszeg)
    assert darab_osszeg == (3, 1350), (
        f"(darab, osszeg) = (3, 1350) kellene, de {darab_osszeg} lett; "
        "a gyűjtőváltozók a ciklus előtt kapjanak kezdőértéket, és csak az érvényes számok számítsanak"
    )
    assert solution.legnagyobb == 600, (
        f"a legnagyobb 600 kellene, de {solution.legnagyobb!r} lett: "
        "csak akkor írd felül, ha az új szám nagyobb az eddigi legnagyobbnál"
    )
    want = "3 lemez, összesen 1350 GB, a legnagyobb 600 GB"
    assert want in stdout and f"-{want}" not in stdout, f"ezt a sort vártam: {want!r}; ez jött: {stdout.strip()!r}"


def check_order(solution, stdout):
    """a legnagyobb nem az utolsó (100, 900, 300)"""
    names, out = _rerun(solution, "100\n900\n300\n\n")
    assert names.get("legnagyobb") == 900, (
        f"a 100, 900, 300 bemenetre a legnagyobb 900, de {names.get('legnagyobb')!r} lett: "
        "csak akkor írd felül, ha az új szám nagyobb"
    )
    assert names.get("darab") == 3 and names.get("osszeg") == 1300, f"3 lemez és 1300 GB kellene: {out.strip()!r}"


def check_empty(solution, stdout):
    """rögtön üres sor: Nem adtál meg lemezt."""
    names, out = _rerun(solution, "\n")
    assert names.get("darab") == 0, f"üres bemenetre a darab 0 kellene, de {names.get('darab')!r} lett"
    assert "Nem adtál meg lemezt." in out, f"üres bemenetre a 'Nem adtál meg lemezt.' sort vártam: {out.strip()!r}"
    assert "lemez, összesen" not in out, "üres bemenetre ne jelenjen meg az összesítő sor"


def check_skips_invalid(solution, stdout):
    """a nem szám sor kimarad, nem áll le a program"""
    try:
        names, _ = _rerun(solution, "1TB\n40\n -5\n\n")
    except ValueError as exc:
        raise AssertionError(
            f"a program ValueError hibával leállt ({exc}): a nem szám sort continue-val ugord át"
        ) from None
    assert (names.get("darab"), names.get("osszeg")) == (1, 40), (
        f"az 1TB, 40, -5 bemenetre csak a 40 számít: (1, 40) kellene, de {(names.get('darab'), names.get('osszeg'))}"
    )
