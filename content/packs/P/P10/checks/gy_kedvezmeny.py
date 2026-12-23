"""P10 gy-kedvezmeny: kedvezmény, vendég és hiányos rendelés."""

import csv
import io
import json

# ruff: noqa: F821 - the check runner provides ends_with


def _order(szam, vevo, *tetelek, **more):
    items = [{"nev": "t", "db": db, "ar": ar} if ar is not None else {"nev": "t", "db": db} for db, ar in tetelek]
    return {"szam": szam, "vevo": vevo and {"nev": vevo}, "tetelek": items, **more}


def _case(orders, rows, said):
    out, after, left = ends_with({"rendelesek.json": json.dumps(orders, ensure_ascii=False)})
    assert not left, f"a program itt nem állhatna le, mégis ezzel ért véget: {left!r}"
    assert "rendelesek.csv" in after, "nem készült el a rendelesek.csv"
    got = list(csv.reader(io.StringIO(after["rendelesek.csv"].removeprefix("\ufeff"), newline=""), delimiter=";"))
    assert got == [["szam", "vevo", "db", "osszeg"], *rows], f"a táblázatban {rows} kellene, ez lett: {got[1:]}"
    lines = [line.strip() for line in out.splitlines() if line.strip()]
    assert lines == said, f"a képernyőn {said} kellene, ez jött: {lines}"


def check_given(solution, stdout):
    """mindhárom változás egyszerre"""
    orders = [_order(1042, "Tóth Lili", (1, 7210), (4, 1900), kedvezmeny=15), _order(1044, "Kis Pál", (1, None), (2, 450)), _order(1045, None, (2, 1480), kedvezmeny=None)]
    _case(orders, [["1042", "Tóth Lili", "5", "12588"], ["1045", "vendég", "2", "2960"]], ["Hiányos rendelés: 1044", "2 rendelés, 15548 Ft"])


def check_discount(solution, stdout):
    """kedvezmény: hiányzik, null, nulla, száz; lefelé kerekítve, és ez dönt a sorrendről"""
    orders = [_order(1, "A", (1, 1000)), _order(2, "B", (1, 1094), kedvezmeny=10), _order(3, "C", (1, 500), kedvezmeny=100), _order(4, "D", (3, 333), kedvezmeny=0)]
    _case(orders, [["1", "A", "1", "1000"], ["4", "D", "3", "999"], ["2", "B", "1", "984"], ["3", "C", "1", "0"]], ["4 rendelés, 2983 Ft"])


def check_missing_price(solution, stdout):
    """hiányzó és null ár, a fájl sorrendjében; a nulla forint nem hiányzó"""
    orders = [_order(9, "A", (1, 100), (1, None)), _order(3, None, (1, 0)), _order(5, "B", (2, None))]
    _case(orders, [["3", "vendég", "1", "0"]], ["Hiányos rendelés: 9", "Hiányos rendelés: 5", "1 rendelés, 0 Ft"])
    orders[2]["tetelek"][0]["ar"] = None
    _case(orders[2:], [], ["Hiányos rendelés: 5", "0 rendelés, 0 Ft"])
