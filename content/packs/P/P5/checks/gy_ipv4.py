"""P5 gy-ipv4: összehasonlítás a standard könyvtár ipaddress moduljával."""

import ast
import ipaddress
import random


def _expected(text):
    try:
        ipaddress.IPv4Address(text)
    except ValueError:
        return False
    return True


def _compare(solution, text, reason):
    want = _expected(text)
    got = solution.ervenyes_ipv4(text)
    assert got is want, f"az ervenyes_ipv4({text!r}) értéke {want} kellene, de {got!r} lett: {reason}"


def check_valid(solution, stdout):
    """szabályos címek, a szélső értékekkel"""
    for text in ("192.168.0.1", "0.0.0.0", "255.255.255.255", "10.0.0.1", "8.8.8.8"):
        _compare(solution, text, "ez szabályos cím")


def check_count(solution, stdout):
    """pontosan négy szám kell"""
    for text in ("1.2.3", "1.2.3.4.5", "1234", ""):
        _compare(solution, text, "hány részből áll a cím?")


def check_last_part(solution, stdout):
    """az utolsó rész is számít"""
    for text in ("1.2.3.256", "1.2.3.", "1.2.3.a", "1.2.3.04"):
        _compare(solution, text, "az utolsó szám után nincs pont, azt a ciklus után kell ellenőrizni")


def check_parts(solution, stdout):
    """üres rész, túl nagy szám, kezdő nulla, idegen karakter"""
    cases = (
        ("1..2.3", "üres rész a két pont között"),
        (".1.2.3", "üres rész az elején"),
        ("256.1.1.1", "a 255-nél nagyobb szám nem jó"),
        ("192.168.01.1", "fölösleges kezdő nulla"),
        ("00.0.0.0", "fölösleges kezdő nulla"),
        ("1.2.x.4", "csak számjegy lehet benne"),
        ("1.2.-3.4", "csak számjegy lehet benne"),
        ("1.2. 3.4", "szóköz van benne"),
        ("1.2.3.\uff14", "csak a 0-9 jelek számítanak számjegynek"),
        ("1.2.\u00b2.4", "csak a 0-9 jelek számítanak számjegynek"),
    )
    for text, reason in cases:
        _compare(solution, text, reason)


def check_random(solution, stdout):
    """háromszáz véletlen cím"""
    rng = random.Random(5)
    for _ in range(300):
        parts = [
            str(rng.choice((rng.randint(0, 255), rng.randint(200, 300)))) for _ in range(rng.choice((3, 4, 4, 4, 5)))
        ]
        _compare(solution, ".".join(parts), "nézd meg, melyik szabály sérül, vagy melyik nem")


def check_split_up(solution, stdout):
    """legalább két függvény, és az egyik hívja a másikat"""
    with open(solution.__file__, encoding="utf-8") as f:
        tree = ast.parse(f.read())
    names = {n.name for n in tree.body if isinstance(n, ast.FunctionDef)}
    assert len(names) >= 2, "bontsd a megoldást legalább két függvényre: az egyik egyetlen számot ellenőrizzen"
    called = {
        c.func.id
        for n in tree.body
        if isinstance(n, ast.FunctionDef)
        for c in ast.walk(n)
        if isinstance(c, ast.Call) and isinstance(c.func, ast.Name) and c.func.id in names - {n.name}
    }
    assert called, "van több függvényed, de egyik sem hívja a másikat"
