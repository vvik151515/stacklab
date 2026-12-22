"""D1 gy-nemindul: a kapott kasszaprogram a leírás szerint induljon."""


def check_starts(folder):
    """a leírás parancsa a projekt mappájából működik"""
    text = folder.read("README.md")
    assert "python kassza.py" in text, "a leírásban maradjon a python kassza.py parancs"
    run = folder.run("kassza.py")
    last = (run.err.strip().split("\n") or [""])[-1]
    assert run.code == 0, f"a python kassza.py még hibával leáll: {last}"


def check_total(folder):
    """a kiírt összeg"""
    out = folder.run("kassza.py").out.strip()
    assert out == "Összesen: 1940 Ft", f"'Összesen: 1940 Ft' kellene, de {out!r} jelent meg"


def check_still_adds(folder):
    """az összeget a program számolja az árakból"""
    folder.replace("kassza.py", "450", "550")
    out = folder.run("kassza.py").out.strip()
    assert out == "Összesen: 2040 Ft", f"ha a 450 helyett 550 az első ár, 2040 kellene, de {out!r} jelent meg"
