"""P9 gy-kartyak: hálózati címek egységes alakja, hibás címnél ValueError."""

GOOD = "3C:52:82:0A:F1:07"


def _refuses(solution, cim, miert):
    try:
        got = solution.egyseges(cim)
    except ValueError as hiba:
        assert cim in str(hiba), (
            f"egyseges({cim!r}): az üzenetből nem derül ki, melyik szöveg volt rossz: {str(hiba)!r}"
        )
        return
    except Exception as hiba:
        raise AssertionError(f"egyseges({cim!r}): ValueError kellene, de {type(hiba).__name__} jött") from None
    raise AssertionError(f"egyseges({cim!r}): {miert}, ezért ValueError kellene, de az eredmény {got!r}")


def check_one_form(solution, stdout):
    """minden írásmódból ugyanaz az alak lesz"""
    for cim in (GOOD, GOOD.lower(), GOOD.replace(":", "-"), "3c-52-82-0a-f1-07"):
        got = solution.egyseges(cim)
        assert got == GOOD, f"egyseges({cim!r}) értéke {GOOD!r} kellene, de {got!r} lett"


def check_pieces(solution, stdout):
    """a hat bájt darabszáma és elválasztója"""
    _refuses(solution, "3C:52:82:0A:F1", "csak öt bájt van benne")
    _refuses(solution, "3C:52:82:0A:F1:07:99", "hét bájt van benne")
    _refuses(solution, "3C:52:82-0A-F1-07", "kétféle elválasztó van benne")
    _refuses(solution, "", "üres")


def check_digits(solution, stdout):
    """minden bájt pontosan két tizenhatos jegy"""
    _refuses(solution, "3C:52:82:OA:F1:07", "O betű áll nulla helyett")
    _refuses(solution, "3C:52:82:0G:F1:07", "a G nem tizenhatos jegy")
    _refuses(solution, "3C:52:82:A:F1:07", "az egyik bájt egyjegyű")
    _refuses(solution, "3C:52:82:00A:F1:07", "az egyik bájt háromjegyű")


def check_almost(solution, stdout):
    """szóköz és előjel sem lehet egy jegy helyén"""
    _refuses(solution, "3C:52:82: A:F1:07", "szóköz áll az egyik jegy helyén")
    _refuses(solution, "3C:52:82:+A:F1:07", "előjel áll az egyik jegy helyén")


def check_program(solution, stdout):
    """a főprogram kiírása"""
    sorok = [sor.strip() for sor in stdout.splitlines() if sor.strip()]
    hibas = [sor for sor in sorok if sor.startswith("Hibás:")]
    assert len(hibas) == 2, f"két hibás cím van a listában, a kiírásban {len(hibas)} ilyen sor áll"
    assert sorok[-1] == "Kártyák: 2", f"az utolsó sor 'Kártyák: 2' kellene, de {sorok[-1]!r} lett"
