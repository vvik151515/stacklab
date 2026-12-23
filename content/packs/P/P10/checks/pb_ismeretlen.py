"""P10 pb-ismeretlen: egyforma adatból egyforma JSON-szöveg."""

import json


def _same(solution, a, b):
    one, two = solution.szabvanyos(a), solution.szabvanyos(b)
    assert isinstance(one, str), f"szöveget kellene adnia, de {type(one).__name__} jött"
    assert one == two, f"ugyanaz az adat két különböző szöveget adott: {one} és {two}"
    assert json.loads(one) == a, f"a szövegből más adat olvasható vissza: {one}"


def check_flat(solution, stdout):
    """egy szint, más sorrendben"""
    _same(solution, {"port": 8080, "nev": "főoldal"}, {"nev": "főoldal", "port": 8080})


def check_nested(solution, stdout):
    """belső szótárak"""
    _same(solution, {"b": {"y": 1, "x": [{"d": 1, "c": 2}]}, "a": None}, {"a": None, "b": {"x": [{"c": 2, "d": 1}], "y": 1}})


def check_different(solution, stdout):
    """valódi eltérésnél különböző szöveg"""
    for a, b in (({"x": [1, 2]}, {"x": [2, 1]}), ({"x": 1}, {"x": "1"}), ({"x": 1}, {"X": 1})):
        assert solution.szabvanyos(a) != solution.szabvanyos(b), f"{a} és {b} különböző adat, mégis ugyanaz a szövegük"


def check_readable(solution, stdout):
    """ékezetek olvashatóan, egyetlen sorban"""
    text = solution.szabvanyos({"nev": "Őrség", "b": 2})
    assert "Őrség" in text, f"az ékezetek maradjanak olvashatók; ez lett: {text}"
    assert "\n" not in text, f"tördelés nélkül kellene; ez lett: {text!r}"
