"""P3 pb-ertesites: döntés egy táblázatból."""

# ruff: noqa: F821 - the check runner provides decides and run_with
ALL = ("telefon", "e-mail", "reggeli lista")


def _expect(sulyos, munkaido, want):
    names, out = run_with({"sulyos": sulyos, "munkaido": munkaido})
    given = f"súlyos: {sulyos}, munkaidő: {munkaido}"
    assert names.get("modja") == want, f"{given}: a modja {want!r} legyen, de {names.get('modja')!r} lett"
    decides(out, want, ALL, given)


def check_serious(solution, stdout):
    """súlyos hiba: mindig telefon"""
    _expect(True, True, "telefon")
    _expect(True, False, "telefon")


def check_others(solution, stdout):
    """nem súlyos: a munkaidő dönt"""
    _expect(False, True, "e-mail")
    _expect(False, False, "reggeli lista")
