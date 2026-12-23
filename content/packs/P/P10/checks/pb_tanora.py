"""P10 pb-tanora: tanáronként az órák száma egy kétszintű órarendből."""

import json

# ruff: noqa: F821 - the check runner provides with_files


def _case(napok, want):
    orarend = {"osztaly": "9.B", "napok": [{"nap": str(k), "orak": [{"targy": "x", "tanar": t} for t in nap]} for k, nap in enumerate(napok)]}
    out = with_files({"orarend.json": json.dumps(orarend, ensure_ascii=False)})[0]
    got = [line.strip() for line in out.splitlines() if line.strip()]
    assert got == want, f"naponta ezek a tanárok: {napok}; {want} kellene, ez jött: {got}"


def check_given(solution, stdout):
    """a mellékelt órarend"""
    _case([["Kis Pál", "Nagy Éva", "Kis Pál"], [], ["Kis Pál", "Bán Zoé"]], ["Bán Zoé: 1", "Kis Pál: 3", "Nagy Éva: 1"])


def check_days(solution, stdout):
    """több nap összeadva, egy tanár csak az utolsó napon"""
    _case([["B"], ["B", "A"], ["B"], ["C", "B"]], ["A: 1", "B: 4", "C: 1"])


def check_empty(solution, stdout):
    """nincs egyetlen óra sem"""
    _case([[], []], [])
