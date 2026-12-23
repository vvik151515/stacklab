"""P10 gy-rendeles: beágyazott rendelésekből rendezett CSV."""

import csv
import io
import json

# ruff: noqa: F821 - the check runner provides ends_with


def _order(szam, nev, *tetelek):
    return {"szam": szam, "vevo": {"nev": nev, "varos": "X"}, "tetelek": [{"nev": "t", "db": db, "ar": ar} for db, ar in tetelek]}


def _case(orders, rows, last):
    out, after, left = ends_with({"rendelesek.json": json.dumps(orders, ensure_ascii=False)})
    assert not left, f"a program itt nem állhatna le, mégis ezzel ért véget: {left!r}"
    assert "rendelesek.csv" in after, "nem készült el a rendelesek.csv"
    text = after["rendelesek.csv"].removeprefix("\ufeff")
    assert "\r\r" not in text, "minden sor után üres sor lenne a táblázatkezelőben; nézd meg, hogyan nyitod meg a fájlt"
    got = list(csv.reader(io.StringIO(text, newline=""), delimiter=";"))
    assert got[:1] == [["szam", "vevo", "db", "osszeg"]], f"a fejléc szam;vevo;db;osszeg kellene, ez lett: {got[:1]}"
    assert got[1:] == rows, f"a táblázat sorai {rows} kellenének, ez lett: {got[1:]}"
    said = [line.strip() for line in out.splitlines() if line.strip()]
    assert said == [last], f"a képernyőn {last!r} kellene, ez jött: {said}"


def check_given(solution, stdout):
    """a mellékelt fájl"""
    orders = [_order(1042, "Tóth Lili", (1, 7200), (4, 1900)), _order(1041, "Kék Kávézó; Eger", (10, 1480)), _order(1043, "Bán Zoé", (6, 450), (1, 200))]
    rows = [["1041", "Kék Kávézó; Eger", "10", "14800"], ["1042", "Tóth Lili", "5", "14800"], ["1043", "Bán Zoé", "7", "2900"]]
    _case(orders, rows, "3 rendelés, 32500 Ft")


def check_numbers(solution, stdout):
    """szám szerinti sorrend, nem betűrend"""
    orders = [_order(9, "A", (1, 900)), _order(10, "B", (3, 400)), _order(100, "C", (1, 900)), _order(7, "D", (2, 5000)), _order(8, "E", (1, 3500))]
    rows = [["7", "D", "2", "10000"], ["8", "E", "1", "3500"], ["10", "B", "3", "1200"], ["9", "A", "1", "900"], ["100", "C", "1", "900"]]
    _case(orders, rows, "5 rendelés, 16500 Ft")


def check_edges(solution, stdout):
    """üres rendelés és üres lista"""
    _case([_order(1, "A")], [["1", "A", "0", "0"]], "1 rendelés, 0 Ft")
    _case([], [], "0 rendelés, 0 Ft")
