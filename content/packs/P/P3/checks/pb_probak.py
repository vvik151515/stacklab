"""P3 pb-probak: a próba annyit ér, amennyi hibás programot lebuktat."""

# ruff: noqa: F821 - the check runner provides solution


def _right(osszeg, torekeny):
    return osszeg >= 20000 and not torekeny


def _cases(solution):
    out = []
    for k in (1, 2, 3):
        osszeg, torekeny = getattr(solution, f"osszeg_{k}", None), getattr(solution, f"torekeny_{k}", None)
        assert isinstance(osszeg, int) and not isinstance(osszeg, bool), f"az osszeg_{k} egész szám legyen"
        assert isinstance(torekeny, bool), f"a torekeny_{k} True vagy False legyen"
        out.append((osszeg, torekeny))
    return out


def _caught(solution, wrong):
    return any(_right(*case) != wrong(*case) for case in _cases(solution))


def check_limit(solution, stdout):
    """a határnál tévedő program lebukik"""
    assert _caught(solution, lambda f, t: f > 20000 and not t), (
        "átcsúszott egy program, amely a szabályban szereplő összegre rosszul dönt; nála kisebbre és nagyobbra jól"
    )


def check_mistyped_limit(solution, stdout):
    """az elírt határ lebukik"""
    assert _caught(solution, lambda f, t: f >= 19500 and not t), (
        "átcsúszott egy program, amely valamivel kisebb összegnél is ingyen szállít"
    )


def check_fragile(solution, stdout):
    """a törékeny árut elfelejtő program lebukik"""
    assert _caught(solution, lambda f, t: f >= 20000), "átcsúszott egy program, amely nem is tud a törékeny áruról"


def check_one_answer(solution, stdout):
    """a mindig ugyanazt válaszoló programok lebuknak"""
    assert _caught(solution, lambda f, t: False), "átcsúszott egy program, amely soha nem szállít ingyen"
    assert _caught(solution, lambda f, t: True), "átcsúszott egy program, amely mindig ingyen szállít"
