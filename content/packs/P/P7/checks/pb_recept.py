"""P7 pb-recept: halmazkülönbség két listából."""

# ruff: noqa: F821 - the check runner provides run_with


def check_sample(solution, stdout):
    """a példa receptje"""
    assert stdout.strip() == "Venni kell: liszt, tojás", (
        f"'Venni kell: liszt, tojás' kellene, ez jött: {stdout.strip()!r}"
    )


def check_other(solution, stdout):
    """másik recept, név szerint rendezve"""
    out = run_with({"recept": ["só", "rizs", "hagyma", "borsó", "rizs"], "otthon": ["só"]})[1].strip()
    assert out == "Venni kell: borsó, hagyma, rizs", f"'Venni kell: borsó, hagyma, rizs' kellene, ez jött: {out!r}"


def check_all_there(solution, stdout):
    """minden megvan"""
    out = run_with({"recept": ["só", "víz"], "otthon": ["víz", "só", "cukor"]})[1].strip()
    assert out == "Minden megvan.", f"ha semmi nem hiányzik, 'Minden megvan.' kellene, ez jött: {out!r}"
