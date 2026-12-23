"""P6 pb-kosar: minden hívásnak saját listája van."""


def check_fresh(solution, stdout):
    """kosár nélkül minden hívás új kosárral indul"""
    first = solution.kosarba("tej")
    second = solution.kosarba("vaj")
    assert first == ["tej"], f"kosarba('tej') értéke ['tej'] kellene, de {first!r} lett"
    assert second == ["vaj"], (
        f"kosarba('vaj') értéke ['vaj'] kellene, de {second!r} lett: az előző hívás áruja is benne van"
    )


def check_given(solution, stdout):
    """a megadott kosárba kerül az áru"""
    mine = ["só"]
    got = solution.kosarba("tej", mine)
    assert mine == ["só", "tej"], f"a megadott kosárban ['só', 'tej'] kellene, de {mine!r} van benne"
    assert got == ["só", "tej"], f"a visszaadott érték ['só', 'tej'] kellene, de {got!r} lett"


def check_given_empty(solution, stdout):
    """üres, de megadott kosár"""
    mine = []
    solution.kosarba("tej", mine)
    assert mine == ["tej"], "a hívó üres kosarába is bele kell kerülnie az árunak: is None a jó vizsgálat"


def check_output(solution, stdout):
    """a program kimenete"""
    assert stdout.strip() == "Béla: ['kenyér']", f"Béla: ['kenyér'] kellene, ez jött: {stdout.strip()!r}"
