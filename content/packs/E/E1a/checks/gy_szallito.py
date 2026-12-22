"""E1a gy-szallito: egy hibás lépés az ötből."""


def _eq(got, want, call):
    assert got == want, f"{call} értéke {want!r} kellene, de {got!r} lett"


def check_report(solution, stdout):
    """a séf rendelése: 6 zsák"""
    _eq(solution.hagyma(solution.RENDELES), 6, "hagyma(RENDELES)")


def check_steps(solution, stdout):
    """a kiló nincs kerekítve, a többi lépés változatlan"""
    _eq(solution.grammok({"gulyás": 80, "hagymaleves": 67, "tea": 3}), {"gulyás": 12000, "hagymaleves": 13400}, "a grammok értéke")
    _eq(solution.kilok({"a": 12000, "b": 13400}), 25.4, "a kilok értéke")
    _eq(solution.zsakok(25.4), 6, "zsakok(25.4)")
    _eq(solution.zsakok(25), 5, "zsakok(25)")


def check_others(solution, stdout):
    """más rendelések"""
    _eq(solution.hagyma([]), 0, "üres rendelésnél a zsákok száma")
    _eq(solution.hagyma(["hagymaleves:1"]), 1, "egyetlen adag levesnél a zsákok száma")
    _eq(solution.hagyma(["hagymaleves:25"]), 1, "pontosan 5 kilónál a zsákok száma")
    _eq(solution.hagyma(["hagymaleves:26"]), 2, "5,2 kilónál a zsákok száma")
