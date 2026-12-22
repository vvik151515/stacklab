"""P7 pj-monitor: szerepkörök, saját határértékek, frissítés név alapján."""

import re

STATES = ("KRITIKUS", "FIGYELEM", "OK")


def _lines(out):
    return [line.strip() for line in out.splitlines() if line.strip()]


def _run(*answers):
    return run_program("".join(f"{a}\n" for a in answers))  # noqa: F821 - the check runner provides it


def _numbers(text):
    return re.findall(r"\d+(?:\.\d+)?", text.replace(",", "."))


def _state(text):
    return next((s for s in STATES if re.search(rf"\b{s}\b", text)), None)


def _server(out, name):
    """A szerver sora: a neve és egy állapot is benne van."""
    return [line for line in _lines(out) if name in line and _state(line)]


def _summary(out):
    found = re.search(r"OK:\s*(\d+),\s*FIGYELEM:\s*(\d+),\s*KRITIKUS:\s*(\d+)", out)
    return tuple(int(x) for x in found.groups()) if found else None


STDIN = (
    "web01\nweb\n500\n365\n16384\n12288\n"
    "db01\nadatbázis\n1000\n860\n100\n40\n"
    "bk01\nmentés\n100\n88\n100\n12\n"
    "web02\nWeb\n100\n84\n100\n12\n\n"
)


def check_limits_by_role(solution, stdout):
    """a határérték a szerepkörtől függ"""
    for name, state, why in (
        ("DB01", "KRITIKUS", "adatbázisnál 85%-tól kritikus, és ez 86%"),
        ("BK01", "OK", "mentésnél 90%-ig rendben, és ez 88%"),
        ("WEB02", "FIGYELEM", "a megszokott határ 80%, és ez 84%"),
        ("WEB01", "OK", "a megszokott határ 80%, és ez 75%"),
    ):
        rows = _server(stdout, name)
        assert rows, f"nincs olyan sor, amelyben a {name} és az állapota is szerepel"
        assert _state(rows[0]) == state, f"a {name} állapota {state} kellene ({why}): {rows[0]!r}"


def check_edges(solution, stdout):
    """a határok pontosan: 70, 85, 90, 95"""
    for role, used, state in (
        ("adatbázis", 69, "OK"),
        ("adatbázis", 70, "FIGYELEM"),
        ("adatbázis", 85, "KRITIKUS"),
        ("mentés", 89, "OK"),
        ("mentés", 90, "FIGYELEM"),
        ("mentés", 95, "KRITIKUS"),
    ):
        rows = _server(_run("gep1", role, 100, used, 100, 5, ""), "GEP1")
        assert rows and _state(rows[0]) == state, f"{role}, {used}%: {state} kellene, de ez lett: {rows[:1]}"


def check_summary(solution, stdout):
    """összesítés: OK: 2, FIGYELEM: 1, KRITIKUS: 1"""
    assert _summary(stdout) == (2, 1, 1), f"OK: 2, FIGYELEM: 1, KRITIKUS: 1 kellene, de ez lett: {_summary(stdout)}"


def check_order(solution, stdout):
    """elöl a KRITIKUS, majd a FIGYELEM, végül az OK"""
    names = ("WEB01", "DB01", "BK01", "WEB02")
    got = [name for line in _lines(stdout) if _state(line) for name in names if name in line]
    want = ["DB01", "WEB02", "BK01", "WEB01"]
    assert got == want, f"a sorrend {want} kellene (a 88%-os BK01 OK, ezért hátrébb áll), de ez lett: {got}"


def check_roles(solution, stdout):
    """szerepkörönként egy sor, a legrosszabb állapottal"""
    rows = [line for line in _lines(stdout) if re.fullmatch(r"\S+: \d+ szerver, \w+", line)]
    want = ["adatbázis: 1 szerver, KRITIKUS", "mentés: 1 szerver, OK", "web: 2 szerver, FIGYELEM"]
    assert rows == want, f"a szerepkörök sorai {want} kellenének, de ez lett: {rows}"


def check_default_role(solution, stdout):
    """üres szerepkör: egyéb"""
    out = _run("gep1", "", 100, 10, 100, 10, "")
    assert "egyéb: 1 szerver, OK" in out, "üres szerepkörnél az 'egyéb: 1 szerver, OK' sor kellene"


def check_update(solution, stdout):
    """másodszor megadott név: az új adat érvényes, egyszer szerepel"""
    out = _run("web01", "web", 100, 95, 100, 10, "web01", "web", 100, 20, 100, 10, "")
    assert "frissít" in out, "a második megadásnál jelenjen meg egy sor a 'frissít' szóval"
    rows = _server(out, "WEB01")
    assert len(rows) == 1 and _state(rows[0]) == "OK", f"a WEB01 egyszer, OK állapottal szerepeljen: {rows}"
    assert _summary(out) == (1, 0, 0), f"egyetlen szerver van, és rendben: {_summary(out)}"
    assert "frissít" not in _run("web01", "web", 100, 20, 100, 10, ""), "új szervernél nincs mit frissíteni"


def check_retry(solution, stdout):
    """hibás szám után újra ugyanazt kérdezi"""
    out = _run("web01", "web", "sok", 0, 100, 150, 85, 100, "-5", 10, "")
    assert _summary(out) == (0, 1, 0), "a 'sok', a 0 méret, a 150/100 és a '-5' után ugyanazt a számot kell újra kérni"
    assert _summary(_run("tele", "web", 100, 100, 100, 100, "")) == (0, 0, 1), "a pontosan tele lemez (100/100) érvényes adat"
    assert _summary(_run("kicsi", "web", 1, 0, 1, 0, "")) == (1, 0, 0), "az 1-es méret és a 0 foglalt hely érvényes adat"


def check_average_and_todo(solution, stdout):
    """átlag és teendő, ahogy eddig"""
    row = next((line for line in _lines(stdout) if "átlag" in line.lower()), "")
    assert "82.8" in _numbers(row), f"a 73, 86, 88 és 84 átlaga 82.8; az átlagot tartalmazó sor: {row!r}"
    todo = next((line for line in _lines(stdout) if line.startswith("Teendő")), "")
    assert "DB01, WEB02" in todo and "BK01" not in todo, f"a Teendő sorban DB01, WEB02 kellene, de ez lett: {todo!r}"
    assert "Teendő" not in _run("a1", "web", 100, 10, 100, 10, ""), "ha minden szerver OK, a Teendő sor maradjon el"


def check_nothing(solution, stdout):
    """szerver nélkül sem áll le hibával"""
    try:
        _run("")
    except Exception as exc:
        raise AssertionError(f"üres bevitelnél a program leáll: {type(exc).__name__}: {exc}") from None
