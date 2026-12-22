"""P4 gy-hostnev: egy gépnév-címke ellenőrzése (RFC 1123, RFC 1035)."""

import contextlib
import io
import sys

STDIN = "web01\n"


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


CASES = (
    ("web01", True),
    ("Web-01", True),
    ("01web", True),
    ("a" * 63, True),
    ("x", True),
    ("", False),
    ("a" * 64, False),
    ("-web", False),
    ("web-", False),
    ("web_01", False),
    ("web.01", False),
    ("wéb", False),
)


def check_valid(solution, stdout):
    """web01: érvényes"""
    assert solution.ervenyes is True, f"a 'web01' érvényes, de az ervenyes értéke {solution.ervenyes!r}"
    assert "Érvényes címke." in stdout, f"az 'Érvényes címke.' sort vártam, ez jött: {stdout.strip()!r}"


def check_cases(solution, stdout):
    """sok címke, a határesetekkel (üres, 63 és 64 karakter, kötőjel, aláhúzás, pont)"""
    for text, want in CASES:
        names, out = _rerun(solution, text + "\n")
        shown = text if len(text) < 20 else f"{len(text)} karakteres"
        assert names.get("ervenyes") is want, (
            f"a {shown!r} címkére ervenyes = {want} kellene, de {names.get('ervenyes')!r} lett"
        )
        word = "Érvényes címke." if want else "Érvénytelen címke:"
        assert word in out, (
            f"a {shown!r} címkére a kimenetben ennek kell szerepelnie: {word!r}; ez jött: {out.strip()!r}"
        )


def check_reason(solution, stdout):
    """az ok megjelenik: üres, túl hosszú, tiltott karakter, kötőjel"""
    for text, reason in (("", "üres"), ("a" * 64, "túl hosszú"), ("web_01", "tiltott karakter"), ("-web", "kötőjel")):
        _, out = _rerun(solution, text + "\n")
        assert reason in out, f"az okot is ki kell írni ({reason!r}); a kimenet: {out.strip()!r}"
