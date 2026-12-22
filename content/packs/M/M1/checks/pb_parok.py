"""M1 pb-parok: mi következik a riasztás után?"""


def _utana(events):
    names, _ = run_with({"esemenyek": events})  # noqa: F821 - the check runner provides it
    return names.get("utana")


def check_shown(solution, stdout):
    """a megadott eseménysor"""
    assert solution.utana == {"újraindul": 2, "leáll": 1}, f"{{'újraindul': 2, 'leáll': 1}} kellene, de {solution.utana!r} lett"


def check_other(solution, stdout):
    """más eseménysorral is, a végén álló riasztással"""
    got = _utana(["riasztás", "riasztás", "fut", "leáll", "riasztás"])
    assert got == {"riasztás": 1, "fut": 1}, f"riasztás, riasztás, fut, leáll, riasztás után {{'riasztás': 1, 'fut': 1}} kellene, de {got!r} lett"


def check_none(solution, stdout):
    """riasztás nélkül üres szótár"""
    got = _utana(["indul", "fut", "leáll"])
    assert got == {}, f"riasztás nélkül üres szótár kellene, de {got!r} lett"
