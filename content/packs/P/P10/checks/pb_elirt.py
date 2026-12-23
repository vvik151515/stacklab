"""P10 pb-elirt: a beállítások közül az ismeretlenek útja."""

import copy

ALAP = {"perc": 15, "alap": {"figyelem": 80, "kritikus": 90}, "gepek": []}


def _case(solution, sajat, want):
    alap = copy.deepcopy(ALAP)
    got = solution.ismeretlen(alap, copy.deepcopy(sajat))
    assert got == want, f"{sajat}: {want} kellene, de {got!r} lett"
    assert alap == ALAP, f"a függvény megváltoztatta az alapértékeket: {alap}"


def check_given(solution, stdout):
    """a leírás példája"""
    _case(solution, {"prec": 5, "alap": {"kritkus": 95}}, ["alap.kritkus", "prec"])


def check_known(solution, stdout):
    """minden ismert, vagy nincs semmi"""
    _case(solution, {}, [])
    _case(solution, {"perc": 1, "alap": {"figyelem": 1}, "gepek": ["a"]}, [])


def check_table(solution, stdout):
    """ismeretlen tábla: elég a neve"""
    _case(solution, {"szinek": {"hatter": "kék", "betu": "fekete"}, "alap": {}}, ["szinek"])


def check_many(solution, stdout):
    """több elírás, ábécérendben"""
    _case(solution, {"zaj": 1, "alap": {"b": 1, "a": 2, "kritikus": 3}, "bolt": 2}, ["alap.a", "alap.b", "bolt", "zaj"])


def check_type(solution, stdout):
    """tábla helyett egyszerű érték, és fordítva"""
    _case(solution, {"alap": 5, "perc": 2}, [])
    _case(solution, {"perc": {"ora": 1}}, [])
