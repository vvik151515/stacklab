"""P8 pb-atnevez: terv a képek új nevéről."""

# ruff: noqa: F821 - the check runner provides with_files


def _plan(names):
    return [sor.strip() for sor in with_files({f"kepek/{name}": "x" for name in names})[0].splitlines() if sor.strip()]


def check_shown(solution, stdout):
    """a mellékelt mappa"""
    want = ["IMG_7.jpg -> tura_007.jpg", "IMG_12.jpg -> tura_012.jpg", "IMG_103.jpg -> tura_103.jpg"]
    got = [sor.strip() for sor in stdout.splitlines() if sor.strip()]
    assert got == want, f"{want} kellene, ez jött: {got}"


def check_order(solution, stdout):
    """más számok, az új név szerint rendezve"""
    want = [f"IMG_{n}.jpg -> tura_{n:03}.jpg" for n in (1, 9, 10, 20, 100, 200)]
    got = _plan([f"IMG_{n}.jpg" for n in (200, 10, 9, 100, 1, 20)])
    assert got == want, f"{want} kellene, ez jött: {got}"


def check_others(solution, stdout):
    """ami nem IMG_ kezdetű .jpg fájl, az kimarad"""
    got = _plan(["IMG_5.jpg", "regi_IMG_6.jpg", "IMG_8.png", "lista.txt", "macska.jpg"])
    assert got == ["IMG_5.jpg -> tura_005.jpg"], f"csak az IMG_5.jpg kell, ez jött: {got}"


def check_nothing_renamed(solution, stdout):
    """a fájlok a helyükön maradnak"""
    before = {"kepek/IMG_5.jpg": "x", "kepek/IMG_6.jpg": "y"}
    after = with_files(before)[1]
    names = sorted(name for name in after if name.startswith("kepek/"))
    assert names == sorted(before), f"csak tervet kértünk, de a mappában most ez van: {names}"
