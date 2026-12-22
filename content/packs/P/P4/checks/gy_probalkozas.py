"""P4 gy-probalkozas: legfeljebb három próba, a ciklus else ágával."""

import contextlib
import io
import sys

STDIN = "abc\n70000\n443\n"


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


def check_third_try(solution, stdout):
    """abc, 70000, 443: a harmadik próbára elfogadja"""
    assert solution.port == 443, (
        f"a harmadik próba (443) után a port 443 kellene, de {solution.port!r} lett: hány próbát ad a range?"
    )
    assert "Elfogadva: 443" in stdout, f"az 'Elfogadva: 443' sort vártam, ez jött: {stdout.strip()!r}"
    assert "Túl sok" not in stdout, (
        "elfogadott port mellett nem jelenhet meg a 'Túl sok hibás próbálkozás' üzenet: melyik utasításhoz tartozik az else?"
    )


def check_first_try(solution, stdout):
    """az első próbára érvényes: 22"""
    names, out = _rerun(solution, "22\n")
    assert names.get("port") == 22 and "Elfogadva: 22" in out, f"a 22-re azonnal el kellene fogadnia: {out.strip()!r}"


def check_edges(solution, stdout):
    """a tartomány két széle is érvényes: 1 és 65535"""
    for port in (1, 65535):
        names, out = _rerun(solution, f"{port}\n")
        assert names.get("port") == port and f"Elfogadva: {port}" in out, f"a {port} érvényes port, el kellene fogadnia"


def check_three_bad(solution, stdout):
    """három rossz próba: port 0, és az üzenet pontosan egyszer"""
    names, out = _rerun(solution, "x\n0\n99999\n")
    assert names.get("port") == 0, f"három rossz próba után a port 0 kellene, de {names.get('port')!r} lett"
    n = out.count("Túl sok hibás próbálkozás")
    assert n == 1, (
        f"a 'Túl sok hibás próbálkozás' üzenetnek pontosan egyszer kell megjelennie, most {n}-szer jelent meg"
    )
    assert out.count("próba)") == 3, f"pontosan háromszor kell kérdeznie, a kimenet: {out.strip()!r}"
