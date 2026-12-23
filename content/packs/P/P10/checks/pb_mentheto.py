"""P10 pb-mentheto: időpont és halmaz oda-vissza."""

import json
from datetime import datetime

CASES = (
    {"mikor": datetime(2026, 5, 4, 18, 30), "latogatok": {"Cili", "Anna"}},
    {"mikor": datetime(2027, 1, 1), "latogatok": set()},
    {"mikor": datetime(2026, 12, 31, 23, 59, 58), "latogatok": {"Őze", "Bán Zoé", "ádám", "Kis"}},
)


def check_text(solution, stdout):
    """szovegge: ISO-alak és rendezett nevek"""
    for naplo in CASES:
        text = solution.szovegge({"mikor": naplo["mikor"], "latogatok": set(naplo["latogatok"])})
        assert isinstance(text, str), f"szöveget kellene adnia, de {type(text).__name__} jött"
        want = {"mikor": naplo["mikor"].isoformat(), "latogatok": sorted(naplo["latogatok"])}
        assert json.loads(text) == want, f"a JSON tartalma {want} kellene, ez lett: {json.loads(text)}"


def check_back(solution, stdout):
    """vissza: datetime és halmaz"""
    for naplo in CASES:
        text = json.dumps({"mikor": naplo["mikor"].isoformat(), "latogatok": sorted(naplo["latogatok"])})
        got = solution.vissza(text)
        assert got == naplo, f"vissza({text!r}): {naplo} kellene, ez lett: {got}"


def check_untouched(solution, stdout):
    """a szovegge nem írja át a kapott szótárt"""
    naplo = {"mikor": datetime(2026, 5, 4), "latogatok": {"Anna"}}
    solution.szovegge(naplo)
    assert naplo == {"mikor": datetime(2026, 5, 4), "latogatok": {"Anna"}}, f"a hívó szótára megváltozott: {naplo}"
