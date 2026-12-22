"""P1 pb-kiiras: szöveg és számítás."""

def _lines(text):
    return [line.strip() for line in text.strip().splitlines()]


def check_second(solution, stdout):
    """a második sor az eredmény: 135"""
    lines = _lines(stdout)
    assert len(lines) > 1 and lines[1] == "135", f"a második sorban 135 kellene; most ezek a sorok vannak: {lines}"


def check_third(solution, stdout):
    """a harmadik sor: Szabad: 135 GB"""
    lines = _lines(stdout)
    assert len(lines) > 2 and lines[2] == "Szabad: 135 GB", f"a harmadik sor 'Szabad: 135 GB' legyen; most: {lines[2:]}"


def check_computed(solution, stdout):
    """a 135-öt a gép számolja ki"""
    with open(solution.__file__, encoding="utf-8") as f:
        assert "135" not in f.read(), "a 135 helyére a számítást írd: 500 - 365"
