"""E1a pj-hibanaplo: egy valódi hiba naplója és tesztje a saját projektben."""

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


def _log(folder):
    names = [n for n in folder.files() if n.split("/")[-1].lower() == "hibanaplo.md"]
    assert names, "nincs hibanaplo.md a mappában"
    return names[0], folder.read(names[0])


def check_log(folder):
    """hibanaplo.md: öt kitöltött rész, legalább két feltevés, köztük elvetett"""
    _check_log(_log(folder)[1])


def check_test(folder):
    """a Javítás rész tesztfájlt nevez meg, és az hiba nélkül lefut"""
    name, text = _log(folder)
    words = [word.strip("`.,;:()*\"") for line in _sections(text).get("javítás", []) for word in line.split()]
    tests = [word.split("/")[-1] for word in words if word.split("/")[-1].startswith("teszt_")]
    assert tests, "a Javítás részben nincs teszt_ kezdetű fájlnév"
    wanted = tests[0] if tests[0].endswith(".py") else tests[0] + ".py"
    found = [n for n in folder.files() if n.split("/")[-1] == wanted]
    assert found, f"a naplóban megnevezett tesztfájl nincs a mappában: {wanted}"
    where, _, program = found[0].rpartition("/")
    run = folder.run(program, cwd=where or ".")
    assert run.code == 0, f"ez a teszt elbukik: {wanted}; {_last(run)}"
    assert "assert" in folder.read(found[0]), f"egyetlen assert sincs ebben a fájlban: {wanted}"
