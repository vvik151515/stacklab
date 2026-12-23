"""D3 pj-monitor: időpontok eltolással, a legkésőbbi mérés számít, és látszik, ki hallgat."""

import os
import re

# ruff: noqa: F821 - the check runner provides numbers, rounds_to, with_files and ends_with
STATES = ("KRITIKUS", "FIGYELEM", "OK")
T = "2027-03-03T07:00Z"
LOG = """# fejléc
2027-03-03T08:01+01:00 web01 Web 500 365 16384 12288
2027-03-03T07:02Z db01 adatbázis 1000 860 100 40

2027-03-03T02:03-05:00 bk01 mentés 100 88 100 12
2027-03-03T08:04+01:00 web02 web 100 84 100 12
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
    return "".join(f"{T} {name} {role} 100 {disk} 100 {memory}\n" for name, role, disk, memory, _ in servers)


def check_limits_by_role(solution, stdout):
    """a jelentésben minden szerver állapota, a szerepköre szerint"""
    report = _run(LOG)[1]
    for name, state in (("DB01", "KRITIKUS"), ("BK01", "OK"), ("WEB02", "FIGYELEM"), ("WEB01", "OK")):
        rows = _server(report, name)
        assert len(rows) == 1 and _state(rows[0]) == state, f"{name}: egy sor kellene {state} állapottal, ez van: {rows}"
    for role, used, state in (("adatbázis", 70, "FIGYELEM"), ("mentés", 95, "KRITIKUS"), ("web", 90, "KRITIKUS")):
        rows = _server(_run(f"{T} gep1 {role} 100 {used} 100 5\n")[1], "GEP1")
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
    _percents(_run(f"{T} gep1 web 300 100 700 600\n")[1], "GEP1", 100 / 3, 600 / 7)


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
    assert "Teendő" not in _run(f"{T} a1 web 100 10 100 10\n")[1], "ha minden szerver OK, a Teendő sor maradjon el"


def check_latest(solution, stdout):
    """egy szerverről a legkésőbbi időpontú mérés számít, bárhol áll a fájlban"""
    rows = ["2027-03-03T08:10+01:00 a1 web 100 20 100 10", "2027-03-03T07:05Z b1 web 100 10 100 10", "2027-03-03T08:05+01:00 A1 web 100 95 100 10"]
    for order in (rows, rows[::-1], [rows[2], rows[0], rows[1]]):
        out, report, _ = _run("\n".join(order) + "\n")
        assert _summary(report) == (2, 0, 0), f"az A1 legkésőbbi mérése (7:10 világidő) rendben van, mégis ez az összesítés: {_summary(report)}; a sorok: {order}"
        assert "2 szerver, 0 hibás sor" in out, f"a képernyőn '2 szerver, 0 hibás sor' kellene, ez jött: {out!r}"
    text = "2027-03-03T10:00+09:00 a1 web 100 95 100 10\n2027-03-03T02:30+01:00 a1 web 100 20 100 10\n"
    assert _summary(_run(text)[1]) == (1, 0, 0), "a 10:00+09:00 korábbi pillanat, mint a 02:30+01:00, tehát a második mérés számít"
    same = f"{T} a1 web 100 95 100 10\n2027-03-03T08:00+01:00 a1 web 100 20 100 10\n"
    assert _summary(_run(same)[1]) == (1, 0, 0), "ha két mérés ugyanabban a pillanatban készült, a fájlban későbbi számít"


def check_last_time(solution, stdout):
    """a jelentés első sora: az utolsó mérés világidőben"""
    for text, want in ((LOG, "2027-03-03T07:04:00+00:00"), ("2027-03-03T00:10+01:00 a1 web 100 20 100 10\n2027-03-02T20:00Z b1 web 100 20 100 10\n", "2027-03-02T23:10:00+00:00")):
        first = (_lines(_run(text)[1]) or [""])[0]
        assert first == f"Utolsó mérés: {want}", f"a jelentes.txt első sora 'Utolsó mérés: {want}' kellene, ez lett: {first!r}"


def _silent(text):
    rows = [line for line in _lines(_run(text)[1]) if line.startswith("Hallgat")]
    assert len(rows) < 2, f"a Hallgat sor egyszer szerepeljen, most ez van: {rows}"
    return rows[0] if rows else ""


def check_silent(solution, stdout):
    """ki hallgat legalább 15 perce, a legrégebben hallgatóval kezdve"""
    row = "2027-03-03T{} {} web 100 20 100 10\n"
    text = row.format("07:35Z", "db01") + row.format("08:10+01:00", "web01") + row.format("07:05Z", "bk01") + row.format("08:30+01:00", "web02")
    want = "Hallgat: BK01 (30 perce), WEB01 (25 perce)"
    assert _silent(text) == want, f"{want!r} kellene, ez lett: {_silent(text)!r}"
    assert _lines(_run(text)[1])[-1] == want, "a Hallgat sor a jelentes.txt utolsó sora legyen"
    long = "2027-03-01T05:00Z b1 web 100 20 100 10\n2027-03-01T06:00+01:00 a1 web 100 20 100 10\n" + row.format("07:00Z", "c1")
    want = "Hallgat: A1 (3000 perce), B1 (3000 perce)"
    assert _silent(long) == want, f"két napja hallgató szervereknél {want!r} kellene, ez lett: {_silent(long)!r}"


def check_silent_limit(solution, stdout):
    """a 15 perces határ két oldala, és a lefelé kerekítés"""
    for time, want in (("07:15:00Z", "Hallgat: A1 (15 perce)"), ("07:14:59Z", ""), ("07:16:59Z", "Hallgat: A1 (16 perce)")):
        text = f"{T} a1 web 100 20 100 10\n2027-03-03T{time} b1 web 100 20 100 10\n"
        got = _silent(text)
        assert got == want, f"7:00-kor és {time[:-1]}-kor mért szervernél {want or 'nem kell Hallgat sor'!r}, ez lett: {got!r}"


def _stops(given, want):
    """Leáll ezzel az üzenettel, és egyik fájl sem változik."""
    given = {"jelentes.txt": "tegnapi\n", "elozmeny.txt": "régi\n", **given}
    out, after, left = ends_with(given)
    assert left.strip(), f"a programnak itt le kellene állnia ({want}), de a végéig futott; ezt írta ki: {out!r}"
    assert left.strip().startswith(want), f"{want!r} üzenettel kellene leállnia, ez jött: {left!r}"
    changed = [name for name in given if after.get(name, "").replace("\r\n", "\n") != given[name]]
    assert not changed, f"a leállás után ezek a fájlok nem változhatnak: {', '.join(changed)}"
    return out


def check_bad_rows(solution, stdout):
    """hibás sorok: a sorszám és az ok"""
    bad = {
        3: f"{T} a1 web 100 10 100",
        4: f"{T} a1 web 100 sok 100 10",
        5: f"{T} a1 web 0 0 100 10",
        6: f"{T} a1 web 100 101 100 10",
        7: "reggel a1 web 100 10 100 10",
        8: "2027-03-03T07:00 a1 web 100 10 100 10",
    }
    more = {9: f"{T} a1 web 100 10 100 10 5", 10: f"{T} a1 web 100 10 0 0", 11: f"{T} a1 web 100 10 100 101", 12: "2027-02-30T07:00Z a1 web 100 10 100 10"}
    rows = bad | more
    good = f"{T} ok0 web 100 0 7 0\n{T} ok1 web 100 100 7 7\n"
    out, report, _ = _run("# fej\n\n" + "".join(f"{row}\n" for row in rows.values()) + good)
    reasons = {}
    for line in _lines(out):
        found = re.match(r"Hibás sor \((\d+)\):\s*(.*)", line)
        if found:
            words = [w for w in re.findall(r"[^\W\d]+", found[2].lower()) if w not in ("t", "z", "a", "web", "sok", "reggel")]
            reasons[int(found[1])] = " ".join(words)
    assert list(reasons) == list(rows), f"ezek a sorok hibásak: {list(rows)}; a program ezeket jelezte: {list(reasons)}"
    empty = [n for n, reason in reasons.items() if not reason]
    assert not empty, f"ennél a sornál nem derül ki, miért hibás: {rows[empty[0]]}"
    kinds = [reasons[n] for n in bad]
    assert len(set(kinds)) == 6, f"a hatféle hibának hat különböző oka van, de ezeket írtad ki: {kinds}"
    assert _lines(out)[-1] == "2 szerver, 10 hibás sor", f"az utolsó sor '2 szerver, 10 hibás sor' kellene: {_lines(out)[-1]!r}"
    assert _summary(report) == (1, 0, 1), "a teljesen üres (0/100) és a pontosan tele lemez (100/100) is érvényes mérés"


def check_new_report(solution, stdout):
    """a jelentes.txt minden sikeres futáskor újra készül"""
    report = _run(LOG, jelentes="tegnapi jelentés\n")[1]
    assert "tegnapi" not in report, "a korábbi jelentés is benne maradt"


def check_history(solution, stdout):
    """elozmeny.txt: futásonként egy sor a végére, a legkésőbbi mérés világidejével"""
    old = "2027-03-02T07:00:00+00:00 OK: 1, FIGYELEM: 0, KRITIKUS: 0"
    late = "2027-03-03T06:50Z web01 web 100 10 100 10\n2027-03-03T09:00Z rossz sor\n"
    got = _run(LOG + late, elozmeny=old + "\n")[2]["elozmeny.txt"].splitlines()
    want = [old, "2027-03-03T07:04:00+00:00 OK: 2, FIGYELEM: 1, KRITIKUS: 1"]
    assert got == want, f"{want} kellene, ez lett: {got}"


def check_no_log(solution, stdout):
    """nincs meresek.log: üzenettel leáll, a korábbi eredmény marad"""
    _stops({}, "Nincs meresek.log.")


def check_nothing(solution, stdout):
    """egyetlen jó mérés sincs: a hibás sorok után leáll, a tegnapi jelentés marad"""
    for log in ("", "# csak megjegyzés\n"):
        _stops({"meresek.log": log}, "Nincs érvényes mérés.")
    out = _stops({"meresek.log": f"{T} a1 web 100\n"}, "Nincs érvényes mérés.")
    assert "Hibás sor (1)" in out, f"leállás előtt a hibás sornak is meg kell jelennie; ez jött: {out!r}"


def check_limits_file(solution, stdout):
    """hatarok.txt: ami benne van, az számít, a többire a beépített határ"""
    limits = "# szerepkör;figyelmeztetés;kritikus\n\nweb;70;75\n"
    report = _run(LOG, hatarok=limits)[1]
    for name, state in (("WEB01", "KRITIKUS"), ("WEB02", "KRITIKUS"), ("DB01", "KRITIKUS"), ("BK01", "OK")):
        rows = _server(report, name)
        assert len(rows) == 1 and _state(rows[0]) == state, f"{name}: 'web;70;75' határral {state} kellene, ez van: {rows}"
    for used, state in ((69, "OK"), (70, "FIGYELEM"), (74, "FIGYELEM"), (75, "KRITIKUS")):
        rows = _server(_run(f"{T} gep1 web 100 {used} 100 5\n", hatarok=limits)[1], "GEP1")
        assert rows and _state(rows[0]) == state, f"web;70;75 határral {used}%: {state} kellene, ez lett: {rows}"
    rows = _server(_run(f"{T} gep1 kamera 100 3 100 1\n", hatarok="kamera;1;100\n")[1], "GEP1")
    assert rows and _state(rows[0]) == "FIGYELEM", f"kamera;1;100 határral 3%: FIGYELEM kellene, ez lett: {rows}"


def check_exact_limits(solution, stdout):
    """a pontosan a határon álló foglaltság már számít, bármilyen határnál"""
    for limit in (29, 57, 58):
        log = f"{T} gep1 web 100 {limit} 100 1\n{T} gep2 web 200 {2 * limit - 1} 100 1\n"
        report = _run(log, hatarok=f"web;{limit};99\n")[1]
        for name, state in (("GEP1", "FIGYELEM"), ("GEP2", "OK")):
            row = _server(report, name)[0]
            assert _state(row) == state, (
                f"{limit}%-os határnál {name} állapota {state} kellene: {row!r}. A 100-ból {limit} pontosan {limit}%, "
                f"de {limit} / 100 * 100 értéke {limit / 100 * 100!r}"
            )


def check_bad_limits(solution, stdout):
    """hatarok.txt rossz sora: a sorszámmal leáll, és semmi nem változik"""
    for row in ("web;70", "web;70;80;90", "web;x;80", "web;0;80", "web;80;80", "web;90;80", "web;70;101"):
        _stops({"meresek.log": LOG, "hatarok.txt": f"# fej\nmentés;90;95\n\n{row}\n"}, "hatarok.txt, 4. sor:")


def check_whole_report(solution, stdout):
    """a jelentes.txt soha nem félkész: a cseréig a tegnapi, utána a teljes mai"""
    yesterday = "tegnapi jelentés\n"
    moved = []

    def read(path):
        with open(path, encoding="utf-8") as f:
            return f.read()

    def watch(real):
        def step(source, target, **options):
            if os.path.basename(os.fspath(target)) != "jelentes.txt":
                return real(source, target, **options)
            there = read(target) if os.path.exists(target) else None
            text = read(source)
            done = real(source, target, **options)
            moved.append((there, text))
            return done

        return step

    before = os.replace, os.rename
    os.replace, os.rename = watch(os.replace), watch(os.rename)
    try:
        report = _run(LOG, jelentes=yesterday)[1].replace("\r\n", "\n")
    finally:
        os.replace, os.rename = before
    assert moved, "a jelentés nem egyetlen cserével kerül a helyére; írd másik névre, és a kész fájlt a replace tegye a jelentes.txt helyére"
    there, text = moved[-1]
    assert text == report, "az áthelyezés pillanatában a jelentés még nem volt teljes"
    assert there is not None, "a program a csere előtt törli a tegnapi jelentést: ha épp ott szakad meg, egyik sem marad. A replace a meglévő fájl helyére is tud tenni"
    assert there == yesterday, f"a csere pillanatáig a tegnapi jelentésnek kell a helyén állnia, de addigra ez lett belőle: {there!r}"
