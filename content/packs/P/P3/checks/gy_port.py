"""P3 gy-port: portszám besorolása az RFC 6335 tartományai szerint."""

import contextlib
import io
import sys

STDIN = "443\n"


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


def check_https(solution, stdout):
    """443: rendszerport"""
    assert solution.kategoria == "rendszerport", f"a 443-ra 'rendszerport' kellene, de {solution.kategoria!r} lett"
    assert "Kategória: rendszerport" in stdout, f"a 'Kategória: rendszerport' sort vártam, ez jött: {stdout.strip()!r}"


def check_boundaries(solution, stdout):
    """a tartományhatárok: 0, 1023, 1024, 49151, 49152, 65535, 65536"""
    cases = (
        ("0", "rendszerport"),
        ("1023", "rendszerport"),
        ("1024", "regisztrált port"),
        ("8080", "regisztrált port"),
        ("49151", "regisztrált port"),
        ("49152", "dinamikus port"),
        ("65535", "dinamikus port"),
        ("65536", "érvénytelen"),
    )
    for text, want in cases:
        names, out = _rerun(solution, text + "\n")
        assert names.get("kategoria") == want, f"a {text} portra {want!r} kellene, de {names.get('kategoria')!r} lett"
        assert f"Kategória: {want}" in out, f"a {text} portra a 'Kategória: {want}' sort vártam, ez jött: {out.strip()!r}"


def check_invalid_text(solution, stdout):
    """nem szám (https, -1, üres): érvénytelen, és nincs hibaüzenet"""
    for text in ("https", "-1", "", "\u00b2"):
        try:
            names, _ = _rerun(solution, text + "\n")
        except ValueError as exc:
            raise AssertionError(
                f"a {text!r} bemenetre a program ValueError hibával leállt ({exc}); "
                "az int() előtt ellenőrizd az isdecimal() metódussal"
            ) from None
        assert names.get("kategoria") == "érvénytelen", (
            f"a {text!r} bemenetre 'érvénytelen' kellene, de {names.get('kategoria')!r} lett"
        )
