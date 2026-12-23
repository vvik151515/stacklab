"""P7 pj-monitor: szerepkörök, saját határértékek, frissítés név alapján."""

import re

# ruff: noqa: F821 - the check runner provides numbers, rounds_to and run_program
STATES = ("KRITIKUS", "FIGYELEM", "OK")


def _lines(out):
    return [line.strip() for line in out.splitlines() if line.strip()]


def _run(*answers):
    return run_program("".join(f"{a}\n" for a in answers))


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


def check_percents(solution, stdout):
    """a két foglaltság minden szerver sorában"""
    for name, disk, memory in (("WEB01", 73, 75), ("DB01", 86, 40), ("BK01", 88, 12)):
        _percents(stdout, name, disk, memory)
    _percents(_run("gep1", "web", 300, 100, 700, 600, ""), "GEP1", 100 / 3, 600 / 7)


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


def check_worse_of_the_two(solution, stdout):
    """a lemez és a memória közül a rosszabbik dönt"""
    servers = _servers(ROLES)
    answers = [a for name, role, disk, memory, _ in servers for a in (name, role, 100, disk, 100, memory)]
    _judge(_run(*answers, ""), servers)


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
    assert "82.8" in numbers(row), f"a 73, 86, 88 és 84 átlaga 82.8; az átlagot tartalmazó sor: {row!r}"
    todo = next((line for line in _lines(stdout) if line.startswith("Teendő")), "")
    assert "DB01, WEB02" in todo and "BK01" not in todo, f"a Teendő sorban DB01, WEB02 kellene, de ez lett: {todo!r}"
    assert "Teendő" not in _run("a1", "web", 100, 10, 100, 10, ""), "ha minden szerver OK, a Teendő sor maradjon el"


def check_spaces(solution, stdout):
    """a válaszok körüli szóközök nem számítanak"""
    spaced = _run(" web01 ", " web ", " 100 ", " 85", "100 ", " 10 ", "  ")
    assert spaced == _run("web01", "web", 100, 85, 100, 10, ""), "a szóközökkel beírt válaszokra más jelentés készül, mint nélkülük"


def check_nothing(solution, stdout):
    """szerver nélkül sem áll le hibával"""
    try:
        _run("")
    except Exception as exc:
        raise AssertionError(f"üres bevitelnél a program leáll: {type(exc).__name__}: {exc}") from None
