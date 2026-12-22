"""E1a gy-allomas: hibás napi átlagok, naplóval és teszttel."""

ORIGINAL = '''"""Napi átlagok az óránkénti mérésekből."""


def napi_atlagok(meresek):
    atlagok = []
    for kezdet in range(0, len(meresek), 24):
        nap = meresek[kezdet : kezdet + 24]
        atlagok.append(round(sum(nap) / len(nap), 1))
    return atlagok
'''
KEEP = "nap = [m for m in meresek[kezdet : kezdet + 24] if m != -999]"
SLICE = "nap = meresek[kezdet : kezdet + 24]"
MEAN = "round(sum(nap) / len(nap), 1)"
FIXED = ORIGINAL.replace(SLICE, KEEP).replace(MEAN, MEAN + " if nap else None")

def _sections(text):
    """A napló részei: cím kisbetűvel -> a nem üres sorai."""
    out, title = {}, ""
    for line in text.split("\n"):
        if line.startswith("#"):
            title = line.strip("# ").lower()
            out.setdefault(title, [])
        elif line.strip():
            out.setdefault(title, []).append(line.strip())
    return out


def _check_log(text):
    parts = _sections(text)
    for title in ["Tünet", "Előidézés", "Feltevések", "Ok", "Javítás"]:
        assert parts.get(title.lower()), f"a hibanaplóban nincs kitöltött {title!r} rész (a címe egy # jellel kezdődő sor)"
    guesses = parts["feltevések"]
    assert len(guesses) >= 2, "legalább két feltevés kell, külön sorban"
    assert any("elvet" in line.lower() for line in guesses), "egyik feltevésnél sem írtad, hogy elvetve"
    return parts


def _last(run):
    return (run.err.strip().split("\n") or [""])[-1]


def _averages(folder, days):
    folder.write("proba_stacklab.py", f"from allomas import napi_atlagok\nprint(napi_atlagok({days!r}))")
    run = folder.run("proba_stacklab.py")
    folder.remove("proba_stacklab.py")
    assert run.code == 0, "az allomas.py hibával leáll: " + _last(run)
    return run.out.strip()


def _test_with(folder, code):
    mine = folder.read("allomas.py")
    folder.write("allomas.py", code)
    run = folder.run("teszt_allomas.py")
    folder.write("allomas.py", mine)
    return run.code


def check_program(folder):
    """a javított átlagok"""
    rows = [
        ([-4] * 24, "[-4.0]", "egy végig -4 fokos nap"),
        ([-4] * 23 + [-999], "[-4.0]", "egy hiányzó mérés"),
        ([-999] * 24 + [2] * 24, "[None, 2.0]", "egy nap mérés nélkül, utána egy rendes"),
        ([0] * 12 + [3] * 12, "[1.5]", "nulla fok is mérés"),
    ]
    for days, want, name in rows:
        got = _averages(folder, days)
        assert got == want, f"{name}: {want} kellene, de {got} lett"


def check_data(folder):
    """a meresek.py változatlan"""
    values = folder.read("meresek.py").replace("MERESEK = ", "").replace("[", "").replace("]", "").split(",")
    numbers = [float(v) for v in values if v.strip()]
    assert len(numbers) == 720 and numbers.count(-999) == 25, "a meresek.py megváltozott; az eredeti adatot hagyd érintetlenül"


def check_test(folder):
    """a teszt a javított programon lefut, az eredetin elbukik"""
    assert "MERESEK" not in folder.read("teszt_allomas.py"), "a teszt ne a 720 mérést használja, hanem kicsi, kézzel számolható adatot"
    run = folder.run("teszt_allomas.py")
    assert run.code == 0, "a teszt a javított programodon elbukik: " + _last(run)
    assert _test_with(folder, FIXED) == 0, "a teszt a bejelentés szerint jó programon is elbukik"
    assert _test_with(folder, ORIGINAL) != 0, "a teszt az eredeti, hibás programon is lefut"


def check_test_details(folder):
    """a teszt a hihető félmegoldásokat is megfogja"""
    no_empty = ORIGINAL.replace(SLICE, KEEP).replace(MEAN, MEAN + " if nap else 0")
    no_minus = FIXED.replace("m != -999", "m >= 0")
    whole_day = ORIGINAL.replace(MEAN, MEAN + " if -999 not in nap else None")
    assert _test_with(folder, no_empty) != 0, "ha mérés nélküli napra 0 kerül None helyett, a teszt nem szól"
    assert _test_with(folder, no_minus) != 0, "ha valaki minden mínusz fokot kihagy, a teszt nem szól"
    assert _test_with(folder, whole_day) != 0, "ha egyetlen hiányzó óra miatt az egész nap kimarad, a teszt nem szól"


def check_log(folder):
    """hibanaplo.md: öt rész, legalább két feltevés, köztük elvetett"""
    _check_log(folder.read("hibanaplo.md"))
