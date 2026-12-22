"""D1 gy-projekt: a túra projekt a tanuló saját mappájában."""


def _items(run):
    return [line for line in run.out.split("\n") if line.startswith("- ")]


def check_program(folder):
    """pakolas.py: elindul, és legalább négy tárgyat ír ki"""
    run = folder.run("pakolas.py")
    assert run.code == 0, "a pakolas.py hibával leáll: " + (run.err.strip().split("\n") or [""])[-1]
    items = _items(run)
    assert len(items) >= 4, f"a három tárgy mellé még legalább egy kell, de {len(items)} jelent meg; elmentetted a fájlt?"
    assert run.out.startswith(f"{len(items)} dolog"), "az első sorban a darabszám egyezzen a felsorolással"


def check_old_version(folder):
    """regi mappa: az első változat"""
    assert folder.exists("regi"), "nincs regi mappa a projekt mappájában; lehet, hogy mellé került"
    run = folder.run("regi/pakolas_elso.py")
    assert len(_items(run)) == 3, "a regi/pakolas_elso.py az első, háromtárgyas változat legyen"


def check_readme(folder):
    """README.md: cím, mondat és az indítás parancsa"""
    text = folder.read("README.md")
    lines = [line.strip() for line in text.split("\n") if line.strip()]
    assert any(line.startswith("# ") for line in lines), "a README címe egy # jellel kezdődő sor"
    assert "python pakolas.py" in text, "a README-ből hiányzik az indítás parancsa: python pakolas.py"
    rest = [line for line in lines if not line.startswith("#") and "python pakolas.py" not in line]
    assert rest, "írj egy mondatot arról, mit csinál a program"
