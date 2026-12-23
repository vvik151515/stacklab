"""P10 pb-ketbolt: az alapértékek nem változhatnak meg."""

import copy

# ruff: noqa: F821 - the check runner provides run_with
ALAP = {"penznem": "Ft", "ar": {"kedvezmeny": 0, "kerekites": 5}}


def _function():
    env = run_with()[0]
    assert env["ALAP"] == ALAP, f"a program végére az ALAP megváltozott: {env['ALAP']}"
    return env["beallitas"], env["ALAP"]


def check_second_shop(solution, stdout):
    """egymás utáni hívások nem hatnak egymásra"""
    beallitas, alap = _function()
    first = beallitas({"ar": {"kedvezmeny": 10}})
    assert first == {"penznem": "Ft", "ar": {"kedvezmeny": 10, "kerekites": 5}}, f"az első bolt beállítása rossz: {first}"
    second = beallitas({})
    assert second == ALAP, f"a második bolt semmit nem állított be, mégis ezt kapta: {second}"
    assert alap == ALAP, f"az ALAP megváltozott: {alap}"


def check_merge(solution, stdout):
    """külső és belső értékek együtt"""
    beallitas, alap = _function()
    got = beallitas({"penznem": "EUR", "ar": {"kerekites": 1}})
    assert got == {"penznem": "EUR", "ar": {"kedvezmeny": 0, "kerekites": 1}}, f"ez lett: {got}"
    sajat = {"ar": {"kedvezmeny": 20}}
    before = copy.deepcopy(sajat)
    beallitas(sajat)
    assert sajat == before and alap == ALAP, "a függvény a kapott szótárt sem írhatja át"


def check_result_is_own(solution, stdout):
    """az eredményt a hívó szabadon átírhatja"""
    beallitas, alap = _function()
    beallitas({"ar": {"kedvezmeny": 5}})["ar"]["kedvezmeny"] = 99
    assert alap == ALAP, f"az eredmény átírása az alapértékeket is megváltoztatta: {alap}"


def check_printed(solution, stdout):
    """a két bolt sora"""
    got = [line.split() for line in stdout.splitlines() if line.strip()]
    assert got == [["Győr:", "10", "%"], ["Pécs:", "0", "%"]], f"Győr 10, Pécs 0 százalékot kapna; ez jelent meg: {stdout!r}"
