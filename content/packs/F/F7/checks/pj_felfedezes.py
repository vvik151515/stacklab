"""F7 pj-felfedezes: kísérletek és jegyzet egy önállóan megtanult függvényről."""

HEADINGS = ("## Forrás", "## Szignatúra", "## Mire jó", "## Ami meglepett")


def check_experiments(folder):
    """kiserlet.py: legalább négy kísérlet, várt és kapott értékkel"""
    run = folder.run("kiserlet.py")
    assert run.code == 0, "a kiserlet.py hibával leáll: " + (run.err.strip().split("\n") or [""])[-1]
    lines = {line.strip() for line in run.out.split("\n") if "várt:" in line and "kapott:" in line}
    assert len(lines) >= 4, f"legalább négy különböző sor kell a várt: és a kapott: szóval, de {len(lines)} van"


def _sections(text):
    found, name = {}, None
    for line in text.split("\n"):
        if line.startswith("## "):
            name = line.strip()
            found[name] = []
        elif name and line.strip():
            found[name].append(line.strip())
    return found


def check_note(folder):
    """jegyzet.md: mind a négy cím, alattuk szöveggel"""
    sections = _sections(folder.read("jegyzet.md"))
    for heading in HEADINGS:
        assert heading in sections, f"hiányzik ez a cím a jegyzetből: {heading}"
        assert sections[heading], f"nincs semmi a cím alatt: {heading}"


def check_source(folder):
    """a forrás a hivatalos dokumentáció"""
    lines = _sections(folder.read("jegyzet.md")).get("## Forrás", [])
    assert any("https://docs.python.org/" in line for line in lines), "a Forrás alatt egy docs.python.org link álljon"
