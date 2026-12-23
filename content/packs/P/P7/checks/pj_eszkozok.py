"""P7 pj-eszkozok: parancsokat olvasó nyilvántartó, csak a kiírtak alapján."""

import re

STDIN = "ki laptop07 Kiss Anna\nki laptop07 Nagy Béla\nvissza laptop07\nlista\n\n"


def _run(*commands):
    text = "".join(f"{c}\n" for c in [*commands, ""])
    try:
        return run_program(text)  # noqa: F821 - the check runner provides it
    except AssertionError:
        raise
    except Exception as exc:
        raise AssertionError(f"a {list(commands)} parancsoknál leáll: {type(exc).__name__}: {exc}") from None


def _has(out, text, commands):
    assert text in out, f"{commands} után ennek is meg kellene jelennie: {text!r}. A kimenet: {out!r}"


def _end(out, issued, left):
    _has(out, f"Kiadások összesen: {issued}", "a befejezés")
    _has(out, f"Kint maradt: {left}", "a befejezés")


def check_issue(solution, stdout):
    """kiadás, többszavas névvel is"""
    commands = ["ki laptop01 Kiss Anna Mária"]
    out = _run(*commands)
    _has(out, "KIADVA laptop01: Kiss Anna Mária", commands)
    _end(out, 1, 1)


def check_taken(solution, stdout):
    """foglalt eszköz: marad az eredeti embernél"""
    commands = ["ki laptop01 Kiss Anna", "ki laptop01 Nagy Béla", "lista"]
    out = _run(*commands)
    _has(out, "FOGLALT laptop01: Kiss Anna", commands)
    assert "laptop01: Nagy Béla" not in out, "a foglalt eszköz nem kerülhet át a második emberhez"
    _end(out, 1, 1)


def check_return(solution, stdout):
    """visszavétel, utána újra kiadható"""
    commands = ["ki laptop01 Kiss Anna", "vissza laptop01", "ki laptop01 Nagy Béla"]
    out = _run(*commands)
    _has(out, "VISSZA laptop01: Kiss Anna", commands)
    _has(out, "KIADVA laptop01: Nagy Béla", commands)
    _end(out, 2, 1)


def check_not_out(solution, stdout):
    """ami nincs kint, azt nem lehet visszahozni"""
    commands = ["vissza dokk02", "ki laptop01 Kiss Anna", "vissza laptop01", "vissza laptop01"]
    out = _run(*commands)
    _has(out, "NINCS KINT dokk02", commands)
    _has(out, "NINCS KINT laptop01", commands)
    _end(out, 1, 0)


def check_list(solution, stdout):
    """a lista eszköz szerint rendezett, és csak a kint lévőket mutatja"""
    commands = ["ki vetito02 Nagy Béla", "ki dokk01 Kiss Anna", "ki laptop01 Kiss Anna", "vissza dokk01", "lista"]
    rest = re.sub(r"(KIADVA|VISSZA) .*", "", _run(*commands))
    places = [rest.find(t) for t in ("laptop01: Kiss Anna", "vetito02: Nagy Béla")]
    assert -1 not in places and places == sorted(places), f"laptop01, majd vetito02 kellene a listában: {rest!r}"
    assert "dokk01" not in rest, "a visszahozott dokk01 nem szerepelhet a listában"


def check_empty_list(solution, stdout):
    """üres lista: a lista és az emberek parancsnál is"""
    for command in ("lista", "emberek"):
        _has(_run(command), "Minden eszköz bent van.", [command])


def check_people(solution, stdout):
    """emberek: darabszám szerint csökkenő, egyezésnél név szerint"""
    commands = ["ki a1 Nagy Béla", "ki a2 Zsolt", "ki a3 Kiss Anna", "ki a4 Zsolt", "emberek"]
    out = _run(*commands)
    places = [out.find(t) for t in ("Zsolt - 2 db", "Kiss Anna - 1 db", "Nagy Béla - 1 db")]
    assert -1 not in places, f"mindhárom embernek szerepelnie kell a darabszámmal: {out!r}"
    assert places == sorted(places), "a sorrend: Zsolt (2), Kiss Anna (1), Nagy Béla (1)"


def check_unknown(solution, stdout):
    """ismeretlen és hiányos parancs: Nem értem, és nem változik semmi"""
    for command in ("törlés laptop01", "ki", "ki laptop01", "vissza", "kiad laptop01 Kiss Anna"):
        out = _run(command)
        _has(out, "Nem értem", [command])
        _end(out, 0, 0)


def check_spaces(solution, stdout):
    """több szóköz is csak elválaszt"""
    commands = ["ki  laptop07   Kiss Anna", "vissza   laptop07"]
    out = _run(*commands)
    _has(out, "KIADVA laptop07: Kiss Anna", commands)
    _has(out, "VISSZA laptop07: Kiss Anna", commands)
    out = _run("ki  Kiss")
    _has(out, "Nem értem", ["ki  Kiss"])
    _end(out, 0, 0)
