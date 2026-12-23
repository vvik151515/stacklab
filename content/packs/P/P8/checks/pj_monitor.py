"""P8 pj-monitor: mérések naplófájlból, jelentés fájlba, előzmény."""

import re

# ruff: noqa: F821 - the check runner provides numbers, rounds_to and with_files
STATES = ("KRITIKUS", "FIGYELEM", "OK")
LOG = """# fejléc
t01 web01 Web 500 365 16384 12288
t02 db01 adatbázis 1000 860 100 40

t03 bk01 mentés 100 88 100 12
t04 web02 web 100 84 100 12
"""


def _lines(out):
    return [line.strip() for line in out.splitlines() if line.strip()]


def _run(log, **others):
    """A program kiírása, a jelentés és a mappa a futás után."""
    given = {"meresek.log": log, **{name + ".txt": text for name, text in others.items()}}
    out, after = with_files(given)
    assert "jelentes.txt" in after, "nem készült el a jelentes.txt"
    return out, after["jelentes.txt"], after


def _state(text):
    return next((s for s in STATES if re.search(rf"\b{s}\b", text)), None)


def _server(out, name):
    """A szerver sora: a neve és egy állapot is benne van."""
    return [line for line in _lines(out) if name in line and _state(line)]


def _percents(out, name, disk, memory):
    """A szerver sorában ott a két foglaltság, és nincsenek felcserélve."""
    lines = _lines(out)
    row = _server(out, name)[0]
    shown = numbers(row)
    places = []
    for what, value in (("lemez", disk), ("memória", memory)):
        found = [k for k, n in enumerate(shown) if rounds_to(n, value)]
        assert found, f"a {name} sorában a {what} foglaltsága {value:.1f} kellene, de ezek a számok vannak ott: {shown}"
        places.append(found[0])
    titles = [line.lower() for line in [row, *reversed(lines[: lines.index(row)])] if "lemez" in line.lower() and "mem" in line.lower()]
    swapped = bool(titles) and titles[0].index("lemez") > titles[0].index("mem")
    assert disk == memory or (places[0] > places[1]) == swapped, f"a {name} sorában a lemez és a memória foglaltsága fel van cserélve: {row!r}"


def _summary(out):
    found = re.search(r"OK:\s*(\d+),\s*FIGYELEM:\s*(\d+),\s*KRITIKUS:\s*(\d+)", out)
    return tuple(int(x) for x in found.groups()) if found else None


def _servers(lines):
    """Szerepkörök, és mindkét határ mindkét oldala: egyszer a lemez, egyszer a memória éri el."""
    out = []
    for role, low, high in lines:
        for used, state in ((low - 1, "OK"), (low, "FIGYELEM"), (high - 1, "FIGYELEM"), (high, "KRITIKUS")):
            for disk, memory in ((10, used), (used, 10)):
                out.append((f"GEP{len(out) + 1:02}", role, disk, memory, state))
    return out


def _judge(out, servers):
    """Minden szerver állapota, és ugyanez az összesítésben, a sorrendben, a szerepköröknél és a teendőknél."""
    for name, role, disk, memory, state in servers:
        rows = _server(out, name)
        what = f"{role}, lemez {disk}%, memória {memory}%"
        assert len(rows) == 1 and _state(rows[0]) == state, f"{what}: {state} kellene, mert a rosszabbik számít; ez lett: {rows}"
    count = tuple(sum(s[4] == state for s in servers) for state in ("OK", "FIGYELEM", "KRITIKUS"))
    assert _summary(out) == count, f"az összesítés (OK, FIGYELEM, KRITIKUS) {count} kellene, ez lett: {_summary(out)}"
    want = [s[0] for s in sorted(servers, key=lambda s: (STATES.index(s[4]), -max(s[2], s[3]), s[0]))]
    names = {s[0] for s in servers}
    got = [word for line in _lines(out) if _state(line) for word in line.split() if word in names]
    assert got == want, f"egy állapoton belül a rosszabbik érték dönt a sorrendről, egyezésnél a név: {want} kellene, ez lett: {got}"
    for role in {s[1] for s in servers}:
        assert any(line.startswith(f"{role}:") and "KRITIKUS" in line for line in _lines(out)), f"{role}: ennek a szerepkörnek a legrosszabb állapota KRITIKUS"
    todo = next((line for line in _lines(out) if line.startswith("Teendő")), "")
    listed = [name for name in want if name in todo]
    need = [s[0] for s in servers if s[4] != "OK"]
    assert sorted(listed) == sorted(need), f"a Teendő sorban ezek kellenének: {need}, de ez áll ott: {todo!r}"


ROLES = (("web", 80, 90), ("adatbázis", 70, 85), ("mentés", 90, 95))


def _log(servers):
    return "".join(f"t {name} {role} 100 {disk} 100 {memory}\n" for name, role, disk, memory, _ in servers)


def check_limits_by_role(solution, stdout):
    """a jelentésben minden szerver állapota, a szerepköre szerint"""
    report = _run(LOG)[1]
    for name, state in (("DB01", "KRITIKUS"), ("BK01", "OK"), ("WEB02", "FIGYELEM"), ("WEB01", "OK")):
        rows = _server(report, name)
        assert len(rows) == 1 and _state(rows[0]) == state, f"{name}: egy sor kellene {state} állapottal, ez van: {rows}"
    for role, used, state in (("adatbázis", 70, "FIGYELEM"), ("mentés", 95, "KRITIKUS"), ("web", 90, "KRITIKUS")):
        rows = _server(_run(f"t gep1 {role} 100 {used} 100 5\n")[1], "GEP1")
        assert rows and _state(rows[0]) == state, f"{role}, {used}%: {state} kellene, ez lett: {rows}"


def check_worse_of_the_two(solution, stdout):
    """a lemez és a memória közül a rosszabbik dönt"""
    servers = _servers(ROLES)
    _judge(_run(_log(servers))[1], servers)


def check_percents(solution, stdout):
    """a két foglaltság a jelentésben"""
    report = _run(LOG)[1]
    for name, disk, memory in (("WEB01", 73, 75), ("DB01", 86, 40), ("BK01", 88, 12)):
        _percents(report, name, disk, memory)
    _percents(_run("t gep1 web 300 100 700 600\n")[1], "GEP1", 100 / 3, 600 / 7)


def check_rest_of_report(solution, stdout):
    """sorrend, összesítés, szerepkörök, átlag, teendő"""
    report = _run(LOG)[1]
    names = ("WEB01", "DB01", "BK01", "WEB02")
    order = [name for line in _lines(report) if _state(line) for name in names if name in line]
    assert order == ["DB01", "WEB02", "BK01", "WEB01"], f"a sorrend DB01, WEB02, BK01, WEB01 kellene, ez lett: {order}"
    assert _summary(report) == (2, 1, 1), f"OK: 2, FIGYELEM: 1, KRITIKUS: 1 kellene, ez lett: {_summary(report)}"
    roles = [line for line in _lines(report) if re.fullmatch(r"\S+: \d+ szerver, \w+", line)]
    want = ["adatbázis: 1 szerver, KRITIKUS", "mentés: 1 szerver, OK", "web: 2 szerver, FIGYELEM"]
    assert roles == want, f"a szerepkörök sorai {want} kellenének, ez lett: {roles}"
    row = next((line for line in _lines(report) if "átlag" in line.lower()), "")
    assert "82.8" in numbers(row), f"az átlagos lemezfoglaltság 82.8; az átlag sora: {row!r}"
    todo = next((line for line in _lines(report) if line.startswith("Teendő")), "")
    assert "DB01, WEB02" in todo and "BK01" not in todo, f"a Teendő sorban DB01, WEB02 kellene, ez lett: {todo!r}"
    assert "Teendő" not in _run("t a1 web 100 10 100 10\n")[1], "ha minden szerver OK, a Teendő sor maradjon el"


def check_latest(solution, stdout):
    """egy szerverről a később álló mérés számít"""
    out, report, _ = _run("t1 a1 web 100 95 100 10\nt2 b1 web 100 10 100 10\nt3 A1 web 100 20 100 10\n")
    assert _summary(report) == (2, 0, 0), f"az A1 utolsó mérése rendben van, mégis ez az összesítés: {_summary(report)}"
    assert "2 szerver, 0 hibás sor" in out, f"a képernyőn '2 szerver, 0 hibás sor' kellene, ez jött: {out!r}"


def check_bad_rows(solution, stdout):
    """hibás sorok a képernyőn, a fájl sorszámával"""
    bad = {
        3: "t a1 web 100 10 100",
        4: "t a1 web 100 10 100 10 5",
        5: "t a1 web 100 sok 100 10",
        6: "t a1 web 0 0 100 10",
        7: "t a1 web 100 10 0 0",
        8: "t a1 web 100 101 100 10",
        9: "t a1 web 100 10 100 101",
    }
    out, report, _ = _run("# fej\n\n" + "".join(f"{row}\n" for row in bad.values()) + "t9 ok1 web 100 100 7 7\n")
    got = [line for line in _lines(out) if line.startswith("Hibás sor")]
    want = [f"Hibás sor ({number}): {row}" for number, row in bad.items()]
    assert got == want, f"ezek hiányoznak vagy mások: {[row for row in want if row not in got]}; ez jött: {got}"
    assert _lines(out)[-1] == "1 szerver, 7 hibás sor", f"az utolsó sor '1 szerver, 7 hibás sor' kellene: {_lines(out)[-1]!r}"
    assert _summary(report) == (0, 0, 1), "a pontosan tele lemez (100/100) érvényes mérés, és KRITIKUS"


def check_new_report(solution, stdout):
    """a jelentes.txt minden futáskor újra készül, és nem kérdez semmit"""
    report = _run(LOG, jelentes="tegnapi jelentés\n")[1]
    assert "tegnapi" not in report, "a korábbi jelentés is benne maradt"


def check_history(solution, stdout):
    """elozmeny.txt: futásonként egy sor a végére"""
    after = _run(LOG, elozmeny="t00 OK: 1, FIGYELEM: 0, KRITIKUS: 0\n")[2]
    got = after["elozmeny.txt"].splitlines()
    want = ["t00 OK: 1, FIGYELEM: 0, KRITIKUS: 0", "t04 OK: 2, FIGYELEM: 1, KRITIKUS: 1"]
    assert got == want, f"{want} kellene, ez lett: {got}"
    after = _run(LOG + "t05 rossz sor\n")[2]
    got = after.get("elozmeny.txt", "").splitlines()
    assert got == want[1:], f"az utolsó jó mérés időpontja t04, és új fájlnál egy sor kell: {got}"


def check_nothing(solution, stdout):
    """jó mérés nélkül: Nincs mérés., és az előzmény marad"""
    for log in ("", "# csak megjegyzés\n", "t a1 web 100\n"):
        out, report, after = _run(log, elozmeny="régi\n")
        assert report.strip() == "Nincs mérés.", f"mérés nélkül a jelentés 'Nincs mérés.' legyen, ez lett: {report!r}"
        assert after.get("elozmeny.txt") == "régi\n", f"mérés nélkül az előzmény nem változhat: {after.get('elozmeny.txt')!r}"
        assert "0 szerver" in out, f"a képernyőn '0 szerver, …' kellene, ez jött: {out!r}"
