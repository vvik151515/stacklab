"""P10 pb-kolcsonzes: a három legtöbbször kivitt könyv."""

# ruff: noqa: F821 - the check runner provides with_files

HEAD = "datum,cim,tag\n"


def _case(titles, want):
    rows = "".join(f'2026-09-{k:02},"{cim}",Anna\n' for k, cim in enumerate(titles, 1))
    out = [line.strip() for line in with_files({"kolcsonzesek.csv": HEAD + rows})[0].splitlines() if line.strip()]
    assert out == want, f"a kölcsönzések: {titles}; {want} kellene, ez jött: {out}"


def check_given(solution, stdout):
    """a mellékelt fájl"""
    titles = ["Egri csillagok", "Ég, föld, tenger", "Tüskevár", "Egri csillagok", "Ég, föld, tenger", "Abigél", "Egri csillagok", "Abigél"]
    _case(titles, ["Egri csillagok: 3", "Ég, föld, tenger: 2", "Abigél: 2"])


def check_tie(solution, stdout):
    """egyenlőségnél az előbb kikölcsönzött"""
    _case(["Z", "A", "M", "B"], ["Z: 1", "A: 1", "M: 1"])
    _case(["A", "Z", "M", "Z", "M", "Q", "Q"], ["Z: 2", "M: 2", "Q: 2"])


def check_few(solution, stdout):
    """háromnál kevesebb könyv, és sok azonos"""
    _case(["Csak ez"] * 12, ["Csak ez: 12"])
    _case(["Kettő", "Egy", "Kettő"], ["Kettő: 2", "Egy: 1"])
    _case([], [])
