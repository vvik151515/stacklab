"""D2 gy-uzemido: regressziós teszt a saját mappában."""

ORIGINAL = '''"""Üzemidő olvasható alakban."""


def olvashato(masodperc):
    nap, maradek = divmod(masodperc, 86400)
    ora, maradek = divmod(maradek, 3600)
    perc = maradek // 60
    reszek = []
    if nap > 1:
        reszek.append(f"{nap} nap")
    if ora > 0:
        reszek.append(f"{ora} óra")
    if perc > 0:
        reszek.append(f"{perc} perc")
    return ", ".join(reszek)
'''
DAY = ("if nap > 1:", "if nap > 0:")
EMPTY = ('return ", ".join(reszek)', 'return ", ".join(reszek) or "0 perc"')


def _run_test(folder, name, code):
    """A tanuló tesztje a megadott programmal; a mappában utána az eredeti marad."""
    mine = folder.read(name)
    folder.write(name, code)
    run = folder.run("teszt_uzemido.py")
    folder.write(name, mine)
    return run


def _last(run):
    return (run.err.strip().split("\n") or [""])[-1]


def check_program(folder):
    """a javított uzemido.py"""
    rows = [(86400, "1 nap"), (90000, "1 nap, 1 óra"), (59, "0 perc"), (0, "0 perc"), (60, "1 perc"), (3600, "1 óra")]
    rows += [(172800, "2 nap"), (183900, "2 nap, 3 óra, 5 perc"), (86460, "1 nap, 1 perc")]
    folder.write("proba_stacklab.py", f"from uzemido import olvashato\nfor s, want in {rows!r}:\n    print(olvashato(s))")
    run = folder.run("proba_stacklab.py")
    folder.remove("proba_stacklab.py")
    assert run.code == 0, "az uzemido.py hibával leáll: " + _last(run)
    for (seconds, want), got in zip(rows, run.out.split("\n")):
        assert got == want, f"olvashato({seconds}) értéke {want!r} kellene, de {got!r} lett"


def check_test_passes(folder):
    """a teszt_uzemido.py a javított programon lefut"""
    run = folder.run("teszt_uzemido.py")
    assert run.code == 0, "a teszt a javított programodon elbukik: " + _last(run)


def check_test_reported(folder):
    """a teszt mindkét bejelentett hibát kimutatja"""
    assert _run_test(folder, "uzemido.py", ORIGINAL).code != 0, "a teszt az eredeti, hibás programon is lefut; mit bizonyít így?"
    only_day, only_empty = ORIGINAL.replace(*DAY), ORIGINAL.replace(*EMPTY)
    assert _run_test(folder, "uzemido.py", only_empty).code != 0, "az 1. bejelentést (egy nap) a teszt nem mutatja ki"
    assert _run_test(folder, "uzemido.py", only_day).code != 0, "a 2. bejelentést (az első perc) a teszt nem mutatja ki"


def check_test_keeps(folder):
    """a teszt azt is őrzi, ami eddig jó volt"""
    fixed = ORIGINAL.replace(*DAY).replace(*EMPTY)
    assert _run_test(folder, "uzemido.py", fixed).code == 0, "a teszt a leírás szerint jó programon is elbukik"
    broken = fixed.replace(' óra")', ' óra")\n        perc = 0')
    text = "ha az óra kiírása elrontja a perceket, a teszt nem szól; legyen benne nap, óra és perc együtt is"
    assert _run_test(folder, "uzemido.py", broken).code != 0, text
